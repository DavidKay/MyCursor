"""Bound an approved check's lifetime and discard its raw output."""

from __future__ import annotations

import ctypes
import os
import signal
import subprocess
import sys
import threading
from pathlib import Path


def windows_job() -> None:
    """Put this trusted launcher and its descendants in a kill-on-close job."""
    from ctypes import wintypes

    class BasicLimits(ctypes.Structure):
        _fields_ = [
            ("process_time", ctypes.c_longlong), ("job_time", ctypes.c_longlong),
            ("flags", wintypes.DWORD), ("min_working_set", ctypes.c_size_t),
            ("max_working_set", ctypes.c_size_t), ("active_processes", wintypes.DWORD),
            ("affinity", ctypes.c_size_t), ("priority", wintypes.DWORD), ("scheduling", wintypes.DWORD),
        ]

    class ExtendedLimits(ctypes.Structure):
        _fields_ = [
            ("basic", BasicLimits), ("io_counters", ctypes.c_ulonglong * 6),
            ("process_memory", ctypes.c_size_t), ("job_memory", ctypes.c_size_t),
            ("peak_process_memory", ctypes.c_size_t), ("peak_job_memory", ctypes.c_size_t),
        ]

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.CreateJobObjectW.argtypes = (ctypes.c_void_p, wintypes.LPCWSTR)
    kernel.CreateJobObjectW.restype = wintypes.HANDLE
    kernel.SetInformationJobObject.argtypes = (wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD)
    kernel.AssignProcessToJobObject.argtypes = (wintypes.HANDLE, wintypes.HANDLE)
    kernel.GetCurrentProcess.restype = wintypes.HANDLE
    job = kernel.CreateJobObjectW(None, None)
    limits = ExtendedLimits()
    limits.basic.flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    if (
        not job
        or not kernel.SetInformationJobObject(job, 9, ctypes.byref(limits), ctypes.sizeof(limits))
        or not kernel.AssignProcessToJobObject(job, kernel.GetCurrentProcess())
    ):
        raise ctypes.WinError(ctypes.get_last_error())
    # The launcher owns the non-inheritable handle until its process exits.


def launch_on_windows(marker: Path, argv: list[str]) -> int:
    try:
        windows_job()
        with subprocess.Popen(argv, executable=argv[0], stdin=subprocess.DEVNULL, shell=False) as process:
            marker.touch(exist_ok=False)
            return process.wait()
    except (OSError, ValueError):
        return 125


def check_environment(executable: Path, scratch: Path) -> dict[str, str]:
    env = {name: os.environ[name] for name in ("SYSTEMROOT", "WINDIR") if os.name == "nt" and name in os.environ}
    env.update(
        PATH=str(executable.parent), HOME=str(scratch), USERPROFILE=str(scratch),
        TMPDIR=str(scratch), TMP=str(scratch), TEMP=str(scratch),
        PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1",
    )
    if os.name == "nt":
        env.update(APPDATA=str(scratch), LOCALAPPDATA=str(scratch))
    return env


def run_check(argv: list[str], executable: Path, cwd: Path, scratch: Path, timeout: int) -> dict:
    marker = scratch / "check-started"
    command = [str(executable), *argv[1:]]
    if os.name == "nt":
        command = [sys.executable, "-I", "-S", str(Path(__file__).resolve()), str(marker), *command]
    try:
        process = subprocess.Popen(
            command, executable=command[0], cwd=cwd, env=check_environment(executable, scratch), shell=False,
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            start_new_session=os.name != "nt", bufsize=0,
        )
    except (OSError, ValueError):
        return {"status": "unavailable", "reason": "approved command could not start"}

    count = 0
    complete = False

    def discard_output() -> None:
        nonlocal count, complete
        with process.stdout as stream:
            try:
                while chunk := stream.read(65536):
                    count += len(chunk)
                complete = True
            except OSError:
                pass

    reader = threading.Thread(target=discard_output, daemon=True)
    reader.start()
    timed_out = False
    try:
        process.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
    finally:
        try:
            if os.name == "nt":
                if process.poll() is None:
                    process.kill()
            else:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            process.wait(timeout=5)
            reader.join(timeout=1)
        except (OSError, subprocess.TimeoutExpired) as error:
            raise RuntimeError("check process cleanup could not be confirmed") from error
        if reader.is_alive():
            raise RuntimeError("check output did not close after process cleanup")

    output = {"bytes": count, "complete": complete, "text": "[redacted]"}
    if timed_out:
        return {"status": "timeout", "output": output, "reason": "check exceeded its timeout"}
    if not complete or (os.name == "nt" and not marker.is_file()):
        return {"status": "unavailable", "output": output, "reason": "check launch or cleanup could not be confirmed"}
    return {"status": "pass" if process.returncode == 0 else "fail", "exit_code": process.returncode, "output": output}


if __name__ == "__main__":
    raise SystemExit(launch_on_windows(Path(sys.argv[1]), sys.argv[2:]))
