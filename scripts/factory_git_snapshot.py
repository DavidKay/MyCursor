"""Materialise exact Git blobs for factory verification without checkout filters."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path, PureWindowsPath


class SnapshotError(ValueError):
    """A revision could not be used as a verification input."""


class Repository:
    def __init__(self, root: Path):
        self.root = root.resolve(strict=True)
        self.git = shutil.which("git.exe" if os.name == "nt" else "git")
        if not self.git:
            raise SnapshotError("Git is unavailable")
        self.env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
        self.env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
        top = Path(os.fsdecode(self.read("rev-parse", "--show-toplevel").rstrip(b"\r\n")))
        if not top.samefile(self.root):
            raise SnapshotError("pass the root of a Git checkout")

    def command(self, *args: str) -> list[str]:
        return [self.git, "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", str(self.root), *args]

    def read(self, *args: str) -> bytes:
        result = subprocess.run(
            self.command(*args), env=self.env, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60,
        )
        if result.returncode:
            raise SnapshotError(f"Git {args[0]} could not read the requested repository state")
        return result.stdout

    def require_commit(self, revision: str) -> None:
        if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", revision):
            raise SnapshotError("baseline and candidate must be full lowercase commit IDs")
        if self.read("rev-parse", "--verify", f"{revision}^{{commit}}").strip().decode("ascii") != revision:
            raise SnapshotError("expected a commit object")

    def require_current(self, candidate: str) -> None:
        if self.read("rev-parse", "HEAD").strip().decode("ascii") != candidate:
            raise SnapshotError("candidate does not match checkout HEAD; evidence for the old revision is stale")
        if self.read("status", "--porcelain=v1", "-z", "--untracked-files=all"):
            raise SnapshotError("candidate checkout has uncommitted changes; evidence applies to a committed candidate")

    def materialise(self, revision: str, destination: Path) -> None:
        entries = self.read("ls-tree", "-r", "-z", "--full-tree", revision).split(b"\0")
        destination.mkdir()
        spellings: dict[str, str] = {}
        with subprocess.Popen(
            self.command("cat-file", "--batch"), env=self.env,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        ) as git:
            try:
                for entry in entries[:-1]:
                    descriptor, relative = entry.split(b"\t", 1)
                    mode, kind, oid = descriptor.split()
                    if kind != b"blob" or mode not in (b"100644", b"100755"):
                        raise SnapshotError("verification snapshots support regular files only, without symlinks or submodules")
                    parts = relative.decode("utf-8").split("/")
                    for part in parts:
                        if (
                            not part or part in (".", "..") or part.casefold() == ".git"
                            or any(char in part for char in '<>:"\\|?*')
                            or part.endswith((" ", ".")) or PureWindowsPath(part).is_reserved()
                        ):
                            raise SnapshotError("Git tree contains a non-portable path")
                    for index in range(1, len(parts) + 1):
                        spelling = "/".join(parts[:index])
                        if spellings.setdefault(spelling.casefold(), spelling) != spelling:
                            raise SnapshotError("Git tree contains case-colliding paths")
                    target = destination.joinpath(*parts)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    self.write_blob(git, oid, target)
                    if mode == b"100755" and os.name != "nt":
                        target.chmod(0o755)
            finally:
                git.stdin.close()
            if git.wait(timeout=5):
                raise SnapshotError("Git could not materialise the requested tree")

    @staticmethod
    def write_blob(git: subprocess.Popen, oid: bytes, target: Path) -> None:
        git.stdin.write(oid + b"\n")
        git.stdin.flush()
        header = git.stdout.readline(256).split()
        if len(header) != 3 or header[:2] != [oid, b"blob"]:
            raise SnapshotError("Git blob is missing or could not be read")
        remaining = int(header[2])
        with target.open("xb") as output:
            while remaining:
                data = git.stdout.read(min(remaining, 65536))
                if not data:
                    raise SnapshotError("Git returned an incomplete blob")
                output.write(data)
                remaining -= len(data)
        if git.stdout.read(1) != b"\n":
            raise SnapshotError("Git blob framing is invalid")
