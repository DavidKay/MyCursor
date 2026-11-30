#!/usr/bin/env python3
"""Validate a target repository's v1 Software Factory configuration."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path, PureWindowsPath


CONFIG = ".factory/factory.yaml"
PROFILES = ("prototype", "production", "high-risk")
STATUSES = ("draft", "commissioned")
TYPE_NAMES = {str: "string", int: "integer", bool: "boolean", dict: "mapping", list: "list", type(None): "null"}


def load_yaml(text: str) -> object:
    import yaml

    class UniqueKeyLoader(yaml.SafeLoader):
        def construct_object(self, node, deep=False):
            if not isinstance(node, yaml.ScalarNode):
                return super().construct_object(node, deep=deep)

            try:
                # The safe null constructor otherwise discards any tagged text.
                if node.tag == "tag:yaml.org,2002:null" and node.value not in ("", "~", "null", "Null", "NULL"):
                    raise ValueError("invalid null spelling")
                return super().construct_object(node, deep=deep)
            except (AttributeError, IndexError, KeyError, OverflowError, ValueError) as error:
                # Some PyYAML scalar constructors raise native exceptions for invalid values.
                tag = node.tag.removeprefix("tag:yaml.org,2002:")
                raise yaml.constructor.ConstructorError(
                    None, None, f"invalid scalar for YAML tag {tag!r}", node.start_mark
                ) from error

        def construct_mapping(self, node, deep=False):
            keys = set()
            for key_node, _ in node.value:
                if key_node.tag != "tag:yaml.org,2002:str":
                    reason = (
                        "YAML merge keys are unsupported"
                        if key_node.tag == "tag:yaml.org,2002:merge"
                        else "mapping keys must be strings"
                    )
                    raise yaml.constructor.ConstructorError(None, None, reason, key_node.start_mark)
                key = key_node.value
                if key in keys:
                    raise yaml.constructor.ConstructorError(
                        None, None, f"duplicate key {key!r}", key_node.start_mark
                    )
                keys.add(key)
            return super().construct_mapping(node, deep=deep)

    try:
        return yaml.load(text, Loader=UniqueKeyLoader)
    except yaml.YAMLError as error:
        mark = getattr(error, "problem_mark", None)
        where = f" at line {mark.line + 1}, column {mark.column + 1}" if mark else ""
        problem = getattr(error, "problem", None) or "invalid document"
        raise ValueError(f"invalid YAML{where}: {problem}") from error
    except (RecursionError, ValueError) as error:
        raise ValueError("invalid YAML: nesting or scalar exceeds parser limits") from error


class Validation:
    def __init__(self, root: Path):
        self.root = root
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, field: str, message: str) -> None:
        self.errors.append(f"{field}: {message}")

    def fields(self, value: object, field: str, **expected: type | tuple[type, ...]) -> dict:
        if type(value) is not dict:
            self.error(field or "configuration", "expected a mapping")
            return {}

        prefix = f"{field}." if field else ""
        for key in sorted(value.keys() - expected.keys()):
            self.error(field or "configuration", f"unknown field {key!r}")
        valid = {}
        for key, types in expected.items():
            allowed = types if isinstance(types, tuple) else (types,)
            location = prefix + key
            if key not in value:
                self.error(location, "required field is missing")
            elif type(value[key]) not in allowed:
                names = " or ".join(TYPE_NAMES[kind] for kind in allowed)
                self.error(location, f"expected {names}")
            else:
                valid[key] = value[key]
        return valid

    def resolve_path(self, value: object, field: str, *, directory: bool = False) -> Path | None:
        if not isinstance(value, str) or not value.strip() or "\0" in value:
            self.error(field, "expected a non-empty repository-relative path")
            return None

        relative = PureWindowsPath(value)
        if relative.anchor or any(part == ".." or ":" in part for part in relative.parts):
            self.error(field, f"expected a repository-relative path without traversal: {value!r}")
            return None

        try:
            resolved = self.root.joinpath(*relative.parts).resolve(strict=True)
            # Windows path equality folds case even on case-sensitive directories.
            ancestors = (resolved, *resolved.parents)
            if not any(parent == self.root and parent.samefile(self.root) for parent in ancestors):
                self.error(field, f"path resolves outside the repository: {value!r}")
                return None
            correct_kind = resolved.is_dir() if directory else resolved.is_file()
        except (OSError, RuntimeError, ValueError):
            self.error(field, f"path does not exist or cannot be resolved: {value!r}")
            return None

        if not correct_kind:
            kind = "directory" if directory else "file"
            self.error(field, f"expected a {kind}: {value!r}")
            return None
        return resolved

    def check_config(self, config: object) -> None:
        # Existing v1 contracts may omit the optional patterns list.
        if type(config) is dict:
            config = {"patterns": [], **config}
        fields = self.fields(
            config, "", schema_version=int, status=str, profile=str, domain=dict,
            policies=list, standards=list, processes=list, templates=list, patterns=list,
            verification=dict, execution=dict, delivery=dict,
        )
        if "schema_version" in fields and fields["schema_version"] != 1:
            self.error("schema_version", f"unsupported version {fields['schema_version']!r}; expected 1")
        for key, options in (("status", STATUSES), ("profile", PROFILES)):
            if key in fields and fields[key] not in options:
                self.error(key, f"expected one of {', '.join(options)}")

        if "domain" in fields:
            domain = self.fields(fields["domain"], "domain", specification=str, architecture=(str, type(None)))
            for name, value in domain.items():
                if value is not None:
                    self.resolve_path(value, f"domain.{name}")
        for key in ("policies", "standards", "processes", "templates", "patterns"):
            for index, value in enumerate(fields.get(key, [])):
                self.resolve_path(value, f"{key}[{index}]")

        if "verification" in fields:
            self.check_verification(fields["verification"], fields.get("profile"), fields.get("status"))
        if "execution" in fields:
            execution = self.fields(fields["execution"], "execution", max_rework_attempts=int)
            if execution.get("max_rework_attempts", 0) < 0:
                self.error("execution.max_rework_attempts", "must be non-negative")
        if "delivery" in fields:
            self.check_delivery(fields["delivery"])

    def check_verification(self, data: dict, profile: str | None, status: str | None) -> None:
        verification = self.fields(data, "verification", checks=list, independent_review=(bool, str))
        if isinstance(verification.get("independent_review"), str) and verification["independent_review"] != "risk-based":
            self.error("verification.independent_review", "expected boolean or risk-based")
        if profile == "high-risk" and verification.get("independent_review") is False:
            self.error("verification.independent_review", "must be true for the high-risk profile")

        ids = set()
        has_required = False
        for index, value in enumerate(verification.get("checks", [])):
            location = f"verification.checks[{index}]"
            check = self.fields(value, location, id=str, argv=list, cwd=str, required=bool)

            if "id" in check:
                identifier = check["id"]
                if not identifier.strip() or "\0" in identifier:
                    self.error(f"{location}.id", "expected a non-blank check ID without NUL")
                elif identifier in ids:
                    self.error(f"{location}.id", f"duplicate check ID {identifier!r}")
                ids.add(identifier)
            if "argv" in check:
                argv = check["argv"]
                if (
                    not argv
                    or any(not isinstance(arg, str) or "\0" in arg for arg in argv)
                    or not argv[0].strip()
                ):
                    self.error(f"{location}.argv", "expected a string array with a non-blank executable and no NUL")
            if "cwd" in check:
                self.resolve_path(check["cwd"], f"{location}.cwd", directory=True)
            has_required |= check.get("required", False)

        checks = verification.get("checks")
        if checks == [] and status == "commissioned":
            self.warnings.append(
                "verification.checks: empty commissioned configuration requires an owner-documented "
                "exception and mandatory alternative evidence"
            )
        elif checks is not None and not has_required and profile in ("production", "high-risk"):
            self.warnings.append(
                f"verification.checks: {profile} has no required executable check; resolve the verification gap with the owner"
            )

    def check_delivery(self, data: dict) -> None:
        delivery = self.fields(
            data, "delivery", allow_branch=bool, allow_commit=bool, allow_push=bool,
            allow_draft_pr=bool, auto_merge=bool,
        )
        if delivery.get("auto_merge"):
            self.error("delivery.auto_merge", "must be false in schema v1")
        if delivery.get("allow_draft_pr"):
            for prerequisite in ("allow_branch", "allow_commit", "allow_push"):
                if delivery.get(prerequisite) is False:
                    self.error("delivery.allow_draft_pr", f"requires delivery.{prerequisite}: true")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path, help="target repository root")
    args = parser.parse_args()

    try:
        root = args.repository.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("expected a directory")
    except (OSError, RuntimeError, ValueError) as error:
        print(f"error: repository: {error}", file=sys.stderr)
        return 1

    validation = Validation(root)
    path = validation.resolve_path(CONFIG, CONFIG)
    if path is not None:
        try:
            config = load_yaml(path.read_text(encoding="utf-8"))
        except ModuleNotFoundError as error:
            if error.name != "yaml":
                raise
            print("error: PyYAML is required in the local Python environment", file=sys.stderr)
            return 2
        except (OSError, ValueError) as error:
            validation.error(CONFIG, str(error))
        else:
            validation.check_config(config)

    if validation.errors:
        for error in validation.errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    for warning in validation.warnings:
        print(f"warning: {warning}", file=sys.stderr)
    print(f"{CONFIG}: structurally valid (status: {config['status']}). Run readiness and approval were not evaluated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
