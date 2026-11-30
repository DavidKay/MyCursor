#!/usr/bin/env python3
"""Run explicitly approved Software Factory checks and verify their revision binding."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
from factory_check_process import run_check
from factory_git_snapshot import Repository
from validate_factory import CONFIG, Validation, load_yaml


STATUSES = {"pass", "fail", "unavailable", "timeout", "not-run"}


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_contract(repository: Repository, baseline: str, scratch: Path) -> tuple[dict, str]:
    root = scratch / "baseline"
    repository.materialise(baseline, root)
    validation = Validation(root)
    path = validation.resolve_path(CONFIG, CONFIG)
    if path is None:
        raise ValueError("governing baseline has no readable factory configuration")
    raw = path.read_bytes()
    config = load_yaml(raw.decode("utf-8"))
    validation.check_config(config)
    if validation.errors:
        raise ValueError("invalid governing configuration: " + "; ".join(validation.errors))
    if config["status"] != "commissioned":
        raise ValueError("governing configuration must be commissioned")
    if not any(check["required"] for check in config["verification"]["checks"]):
        raise ValueError("governing configuration has no required check; resolve alternative evidence with the owner")
    return config, digest(raw)


def parse_tools(bindings: list[str], repository: Path) -> dict[str, Path]:
    tools = {}
    for binding in bindings:
        name, separator, path = binding.partition("=")
        if not separator or not name or not Path(path).is_absolute() or name in tools:
            raise ValueError("each --tool must provide a unique NAME=ABSOLUTE_PATH binding")
        tool = Path(path).resolve()
        if tool.is_relative_to(repository):
            raise ValueError("trusted executables must be outside the candidate checkout")
        tools[name] = tool
    return tools


def describe(check: dict) -> dict:
    argv = check["argv"]
    return {
        "id": check["id"], "required": check["required"], "cwd": check["cwd"],
        "command": {
            "executable": argv[0],
            "argv_sha256": digest(json.dumps(argv, ensure_ascii=True, separators=(",", ":")).encode("ascii")),
            "argument_count": len(argv) - 1,
        },
    }


def execute(repository: Repository, candidate: str, check: dict, tool: Path | None,
            scratch: Path, timeout: int) -> dict:
    if tool is None or not tool.is_file() or (os.name == "nt" and tool.suffix.lower() != ".exe"):
        return {"status": "unavailable", "reason": "no usable trusted executable binding"}
    working_tree = scratch / "candidate"
    repository.materialise(candidate, working_tree)
    cwd = Validation(working_tree).resolve_path(check["cwd"], "cwd", directory=True)
    if cwd is None:
        return {"status": "unavailable", "reason": "approved cwd is unavailable in the candidate"}
    private = scratch / "process"
    private.mkdir()
    fingerprint = hashlib.sha256()
    with tool.open("rb") as executable:
        for chunk in iter(lambda: executable.read(65536), b""):
            fingerprint.update(chunk)
    program = {"filename": tool.name, "sha256": fingerprint.hexdigest()}
    return {**run_check(check["argv"], tool, cwd, private, timeout), "program": program}


def mandatory_passed(entries: list[dict]) -> bool:
    return all(
        entry["status"] == "pass" and type(entry["exit_code"]) is int and entry["exit_code"] == 0
        for entry in entries if entry["required"]
    )


def run(args: argparse.Namespace, repository: Repository, checks: list[dict], contract_digest: str) -> int:
    selected = set(args.check)
    if selected - {check["id"] for check in checks}:
        raise ValueError("selected check ID is absent from the governing baseline")
    tools = parse_tools(args.tool, repository.root)
    evidence = {
        "schema_version": 1, "baseline": args.baseline, "candidate": args.candidate,
        "configuration_sha256": contract_digest, "platform": sys.platform,
        "started_at": now(), "timeout_seconds": args.timeout, "checks": [],
    }

    for check in checks:
        entry = {
            **describe(check), "started_at": None, "finished_at": None, "exit_code": None, "output": None,
            "program": None, "status": "not-run", "reason": "check was not explicitly selected",
        }
        if check["id"] in selected:
            entry.update(started_at=now())
            with tempfile.TemporaryDirectory(prefix="factory-check-") as temporary:
                try:
                    result = execute(repository, args.candidate, check, tools.get(check["argv"][0]),
                                     Path(temporary), args.timeout)
                except (OSError, ValueError, subprocess.SubprocessError):
                    result = {"status": "unavailable", "reason": "candidate snapshot or check could not be prepared"}
            entry.pop("reason")
            entry.update(result, finished_at=now())
        evidence["checks"].append(entry)

    repository.require_current(args.candidate)
    evidence["finished_at"] = now()
    evidence["mandatory_checks_passed"] = mandatory_passed(evidence["checks"])
    print(json.dumps(evidence, indent=2))
    return 0 if evidence["mandatory_checks_passed"] else 1


def unique_json_object(pairs: list[tuple[str, object]]) -> dict:
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("evidence contains duplicate JSON fields")
    return obj


def timestamps(record: dict) -> tuple[datetime, datetime]:
    values = []
    for label in ("started_at", "finished_at"):
        value = record.get(label)
        if not isinstance(value, str):
            raise ValueError(f"missing or invalid {label} timestamp in evidence")
        date = datetime.fromisoformat(value)
        if date.utcoffset() != timezone.utc.utcoffset(None):
            raise ValueError(f"{label} must be UTC in evidence")
        values.append(date)
    start, end = values
    if start > end:
        raise ValueError("evidence timestamps are out of order")
    return start, end


def verify_details(entry: dict, scope: tuple[datetime, datetime]) -> None:
    status = entry.get("status")
    if not isinstance(status, str) or status not in STATUSES:
        raise ValueError("invalid check outcome in evidence")
    fields = ("started_at", "finished_at", "exit_code", "output", "program")
    if any(field not in entry for field in fields):
        raise ValueError("check outcome is missing runtime fields")
    if status == "not-run":
        if any(entry[field] is not None for field in fields):
            raise ValueError("unselected check must not claim runtime data")
        return

    start, end = timestamps(entry)
    if not scope[0] <= start <= end <= scope[1]:
        raise ValueError("check timestamps fall outside the run")
    output = entry["output"]
    if output is not None and (
        not isinstance(output, dict) or output.keys() != {"bytes", "complete", "text"}
        or type(output.get("bytes")) is not int or output["bytes"] < 0
        or type(output.get("complete")) is not bool or output.get("text") != "[redacted]"
    ):
        raise ValueError("invalid redacted output metadata in evidence")
    program = entry["program"]
    if program is not None and (
        not isinstance(program, dict) or not isinstance(program.get("filename"), str) or not program["filename"]
        or not isinstance(program.get("sha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", program["sha256"])
    ):
        raise ValueError("invalid tool fingerprint in evidence")

    if status in ("pass", "fail"):
        if (
            type(entry["exit_code"]) is not int or (entry["exit_code"] == 0) != (status == "pass")
            or output is None or not output["complete"] or program is None
        ):
            raise ValueError("check outcome is incomplete or inconsistent")
    elif entry["exit_code"] is not None:
        raise ValueError("non-executed or timed-out check must not claim an exit code")


def verify(args: argparse.Namespace, repository: Repository, checks: list[dict], contract_digest: str) -> int:
    evidence = json.loads(args.evidence.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_json_object)
    expected = {
        "schema_version": 1, "baseline": args.baseline, "candidate": args.candidate,
        "configuration_sha256": contract_digest,
    }
    if not isinstance(evidence, dict) or any(
        type(evidence.get(key)) is not type(value) or evidence[key] != value for key, value in expected.items()
    ):
        raise ValueError("evidence is invalid or stale for the candidate or governing baseline")
    if (
        not isinstance(evidence.get("platform"), str) or not evidence["platform"]
        or type(evidence.get("timeout_seconds")) is not int or not 1 <= evidence["timeout_seconds"] <= 300
    ):
        raise ValueError("invalid platform or timeout metadata in evidence")
    scope = timestamps(evidence)
    entries = evidence.get("checks")
    if not isinstance(entries, list) or len(entries) != len(checks):
        raise ValueError("evidence does not cover the governing checks")
    for entry, check in zip(entries, checks):
        if not isinstance(entry, dict) or any(
            type(entry.get(key)) is not type(value) or entry[key] != value for key, value in describe(check).items()
        ):
            raise ValueError("evidence check does not match the governing contract")
        verify_details(entry, scope)
    if not mandatory_passed(entries) or evidence.get("mandatory_checks_passed") is not True:
        raise ValueError("mandatory checks did not pass")
    repository.require_current(args.candidate)
    print("Mandatory check evidence matches the candidate and governing baseline.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    run_parser = commands.add_parser("run", help="execute only explicitly approved, applicable checks")
    verify_parser = commands.add_parser("verify", help="check saved evidence against the current pins")
    for command in (run_parser, verify_parser):
        command.add_argument("repository", type=Path, help="Git checkout at the exact candidate commit")
        command.add_argument("--git", type=Path, required=True, help="absolute path to the trusted Git executable")
        command.add_argument("--baseline", required=True, help="full approved governing commit ID")
        command.add_argument("--candidate", required=True, help="full candidate commit ID")
    run_parser.add_argument("--check", action="append", default=[], help="explicitly approve a baseline check ID")
    run_parser.add_argument("--tool", action="append", default=[], help="bind an approved executable: NAME=ABSOLUTE_PATH")
    run_parser.add_argument("--timeout", type=int, default=60, help="per-check timeout in seconds (1–300)")
    verify_parser.add_argument("evidence", type=Path, help="UTF-8 JSON produced by a trusted prior run")
    args = parser.parse_args()
    if args.mode == "run" and not 1 <= args.timeout <= 300:
        parser.error("--timeout must be from 1 to 300 seconds")

    try:
        repository = Repository(args.repository, args.git)
        repository.require_commit(args.baseline)
        repository.require_commit(args.candidate)
        repository.require_current(args.candidate)
        with tempfile.TemporaryDirectory(prefix="factory-contract-") as temporary:
            config, contract_digest = load_contract(repository, args.baseline, Path(temporary))
        checks = config["verification"]["checks"]
        if args.mode == "run":
            return run(args, repository, checks, contract_digest)
        return verify(args, repository, checks, contract_digest)
    except ModuleNotFoundError as error:
        if error.name != "yaml":
            raise
        print("error: PyYAML is required in the runner environment", file=sys.stderr)
        return 2
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
