#!/usr/bin/env python3
"""Validate a target repository's Software Factory configuration (schema v1 or v2)."""

from __future__ import annotations

import argparse
import datetime
import re
import sys
from pathlib import Path, PureWindowsPath


CONFIG = ".factory/factory.yaml"
CLASSES = ("lightweight", "standard", "high-risk")
HARNESS_LEVELS = {"none": 0, "subagent": 1, "cli-process": 2, "cloud-agent": 3, "ci-job": 4}
LENSES = ("general", "security", "policy-architecture")
RUNNER = ".factory/enforce/Invoke-FactoryEnforcement.ps1"
MISSING = object()  # marks an absent field; never a legal configuration value
RULE_ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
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
        if type(config) is dict and type(config.get("schema_version")) is int and config["schema_version"] == 2:
            self.check_config_v2(config)
            return
        # Existing v1 contracts may omit the optional patterns list.
        if type(config) is dict:
            config = {"patterns": [], **config}
        fields = self.fields(
            config, "", schema_version=int, status=str, profile=str, domain=dict,
            policies=list, standards=list, processes=list, templates=list, patterns=list,
            verification=dict, execution=dict, delivery=dict,
        )
        if "schema_version" in fields and fields["schema_version"] != 1:
            self.error("schema_version", f"unsupported version {fields['schema_version']!r}; expected 1 or 2")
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

    def check_verification(
        self, data: dict, profile: str | None, status: str | None, **extra: type | tuple[type, ...]
    ) -> dict:
        verification = self.fields(data, "verification", checks=list, independent_review=(bool, str), **extra)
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
        return verification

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

    # ----- schema version 2 -------------------------------------------------

    def quiet_file(self, value: object) -> bool:
        before = len(self.errors)
        found = self.resolve_path(value, "_") is not None
        del self.errors[before:]
        return found

    def glob_ok(self, value: object, field: str) -> None:
        parts = value.split("/") if isinstance(value, str) else []
        if (
            not isinstance(value, str) or not value.strip() or value.startswith("/") or "\\" in value
            or "\0" in value or ".." in parts
        ):
            self.error(field, f"invalid glob: {value!r}")

    @staticmethod
    def norm(value: object) -> str | None:
        return "/".join(PureWindowsPath(value).parts) if isinstance(value, str) else None

    def check_config_v2(self, config: dict) -> None:
        fields = self.fields(
            config, "", schema_version=int, status=str, profile=str, domain=dict,
            policies=list, standards=list, processes=list, templates=list, patterns=list,
            verification=dict, risk=dict, enforcement=dict, intake=dict, harnesses=dict,
            acceptance_tests=dict, execution=dict, delivery=dict, proven=dict,
        )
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
        documents = {
            self.norm(value) for key in ("policies", "standards") for value in fields.get(key, [])
            if isinstance(value, str)
        }
        profile, status = fields.get("profile"), fields.get("status")

        verification = {}
        if "verification" in fields:
            verification = self.check_verification(
                fields["verification"], profile, status,
                ci_checks=list, ci_checks_reason=(str, type(None)),
            )
            self.check_ci_checks(verification)
        required_ci = {
            item["name"] for item in verification.get("ci_checks", [])
            if type(item) is dict and item.get("required") is True and isinstance(item.get("name"), str)
        }
        review = verification.get("independent_review")
        review_classes = (
            set(CLASSES) if review is True else {"standard", "high-risk"} if review == "risk-based" else set()
        )

        if "risk" in fields:
            self.check_risk(fields["risk"])
        if "enforcement" in fields:
            self.check_enforcement(fields["enforcement"], profile, documents, required_ci)
        if "intake" in fields:
            self.check_intake(fields["intake"])
        if "harnesses" in fields:
            self.check_harnesses(fields["harnesses"], profile, review_classes, required_ci)
        if "acceptance_tests" in fields:
            self.check_acceptance(fields["acceptance_tests"])
        if "execution" in fields:
            self.check_execution(fields["execution"])
        if "delivery" in fields:
            self.check_delivery(fields["delivery"])
        if "proven" in fields:
            self.check_proven(fields["proven"], status)

    def check_ci_checks(self, verification: dict) -> None:
        names = set()
        items = verification.get("ci_checks")
        for index, value in enumerate(items or []):
            location = f"verification.ci_checks[{index}]"
            check = self.fields(
                value, location, name=str, required=bool, source=str, accept_conclusions=list
            )
            if "name" in check:
                if not check["name"].strip() or "\0" in check["name"]:
                    self.error(f"{location}.name", "expected a non-blank name")
                elif check["name"] in names:
                    self.error(f"{location}.name", f"duplicate CI check name {check['name']!r}")
                names.add(check["name"])
            if "source" in check and check["source"] != "github-check-run":
                self.error(f"{location}.source", "expected github-check-run")
            if "accept_conclusions" in check:
                accepted = check["accept_conclusions"]
                if (
                    "success" not in accepted
                    or any(item not in ("success", "neutral", "skipped") for item in accepted)
                ):
                    self.error(
                        f"{location}.accept_conclusions",
                        "must contain success and only success, neutral, skipped",
                    )
        reason = verification.get("ci_checks_reason", MISSING)
        if items == []:
            if reason is None or (isinstance(reason, str) and not reason.strip()):
                self.error("verification.ci_checks_reason", "required when ci_checks is empty")
            self.warnings.append("verification.ci_checks: empty; CI results will not be evaluated")
        elif items and reason is not None and reason is not MISSING:
            self.error("verification.ci_checks_reason", "must be null when ci_checks is not empty")

    def check_risk(self, data: dict) -> None:
        risk = self.fields(data, "risk", default_class=str, path_rules=list, override_by=list)
        if "default_class" in risk and risk["default_class"] not in CLASSES:
            self.error("risk.default_class", f"expected one of {', '.join(CLASSES)}")
        ids = set()
        for index, value in enumerate(risk.get("path_rules", [])):
            location = f"risk.path_rules[{index}]"
            rule = self.fields(value, location, id=str, globs=list, **{"class": str})
            if "id" in rule:
                if not rule["id"].strip() or rule["id"] in ids:
                    self.error(f"{location}.id", "expected a unique non-blank id")
                ids.add(rule["id"])
            if "class" in rule and rule["class"] not in CLASSES:
                self.error(f"{location}.class", f"expected one of {', '.join(CLASSES)}")
            if "globs" in rule:
                if not rule["globs"]:
                    self.error(f"{location}.globs", "expected a non-empty list")
                for position, glob in enumerate(rule["globs"]):
                    self.glob_ok(glob, f"{location}.globs[{position}]")
        for index, login in enumerate(risk.get("override_by", [])):
            if not isinstance(login, str) or not login.strip() or any(c.isspace() for c in login):
                self.error(f"risk.override_by[{index}]", "expected GitHub logins without whitespace")

    def check_enforcement(self, data: dict, profile: str | None, documents: set, required_ci: set) -> None:
        enforcement = self.fields(
            data, "enforcement", runner=str, ci_ref=(str, type(None)), ci_check_name=(str, type(None)),
            rules=list, unenforced=list,
        )
        if "runner" in enforcement:
            if enforcement["runner"] != RUNNER:
                self.error("enforcement.runner", f"must be {RUNNER}")
            else:
                self.resolve_path(RUNNER, "enforcement.runner")

        listed: dict[str, str] = {}
        ids = set()
        blocking = []
        for index, value in enumerate(enforcement.get("rules", [])):
            location = f"enforcement.rules[{index}]"
            rule = self.fields(
                value, location, id=str, policy=str, policy_refs=list, script=str, mode=str
            )
            rule_id, mode = rule.get("id"), rule.get("mode")
            if rule_id is not None:
                if not RULE_ID.match(rule_id) or rule_id in ids:
                    self.error(f"{location}.id", "invalid or duplicate rule id")
                ids.add(rule_id)
            if mode is not None and mode not in ("blocking", "advisory"):
                self.error(f"{location}.mode", "expected blocking or advisory")
            if "policy" in rule:
                self.resolve_path(rule["policy"], f"{location}.policy")
                if self.norm(rule["policy"]) not in documents:
                    self.error(f"{location}.policy", "policy must also be listed in policies or standards")
            if "policy_refs" in rule and (
                not rule["policy_refs"]
                or any(not isinstance(ref, str) or not ref.strip() for ref in rule["policy_refs"])
            ):
                self.error(f"{location}.policy_refs", "expected a non-empty list of non-blank strings")
            if "script" in rule:
                expected = f".factory/enforce/rules/{mode}/{rule_id}.ps1"
                if (
                    rule_id is None or mode not in ("blocking", "advisory")
                    or self.norm(rule["script"]) != expected or not self.quiet_file(rule["script"])
                ):
                    self.error(
                        f"{location}.script",
                        "script must be .factory/enforce/rules/<mode>/<id>.ps1 and exist",
                    )
                listed[self.norm(rule["script"])] = mode
            if rule_id is not None and RULE_ID.match(rule_id):
                fixtures = self.root / ".factory" / "enforce" / "fixtures" / rule_id
                if not all(
                    (fixtures / kind).is_dir() and any(p.is_file() for p in (fixtures / kind).rglob("*"))
                    for kind in ("pass", "fail")
                ):
                    self.error(location, f"fixtures missing for rule {rule_id}")
            if mode == "blocking" and rule_id is not None:
                blocking.append(rule_id)

        for directory in ("blocking", "advisory"):
            base = self.root / ".factory" / "enforce" / "rules" / directory
            if base.is_dir():
                for script in sorted(base.rglob("*.ps1")):
                    relative = script.relative_to(self.root).as_posix()
                    if listed.get(relative) != directory:
                        self.error("enforcement.rules", f"unlisted or misplaced rule script {relative}")

        ci_ref, ci_name = enforcement.get("ci_ref"), enforcement.get("ci_check_name")
        if "ci_ref" in enforcement and "ci_check_name" in enforcement and (ci_ref is None) != (ci_name is None):
            self.error("enforcement.ci_ref", "ci_ref and ci_check_name must both be set or both be null")
        if ci_ref is not None:
            workflow = self.resolve_path(ci_ref, "enforcement.ci_ref")
            if workflow is not None:
                try:
                    text = workflow.read_text(encoding="utf-8")
                except (OSError, UnicodeDecodeError):
                    text = ""
                if "Invoke-FactoryEnforcement.ps1" not in text:
                    self.error("enforcement.ci_ref", "workflow does not call the runner")
        if ci_name is not None and ci_name not in required_ci:
            self.error("enforcement.ci_check_name", "must name a required entry in verification.ci_checks")
        if ci_ref is None:
            for rule_id in blocking:
                self.warnings.append(
                    f"enforcement: blocking rule {rule_id} has strength local (no CI wiring); a bypass is possible"
                )

        unenforced = enforcement.get("unenforced", [])
        if enforcement.get("rules") == [] and unenforced == [] and profile != "prototype":
            self.error("enforcement.rules", "no rules and no unenforced policies recorded")
        for index, value in enumerate(unenforced):
            location = f"enforcement.unenforced[{index}]"
            item = self.fields(value, location, policy=str, reason=str)
            if "policy" in item:
                self.resolve_path(item["policy"], f"{location}.policy")
                if self.norm(item["policy"]) not in documents:
                    self.error(f"{location}.policy", "policy must also be listed in policies or standards")
            if "reason" in item and not item["reason"].strip():
                self.error(f"{location}.reason", "expected a non-blank reason")

    def check_intake(self, data: dict) -> None:
        intake = self.fields(
            data, "intake", tracker=str, reason=(str, type(None)), scope=(str, type(None)),
            id_template=(str, type(None)), risk_labels=(dict, type(None)),
            definition_of_ready=(str, type(None)), link_back=list,
            status_names=(dict, type(None)), notify=dict,
        )
        tracker = intake.get("tracker")
        if tracker is not None and tracker not in ("linear", "ado", "github", "none"):
            self.error("intake.tracker", "expected one of linear, ado, github, none")
        blank = lambda value: value is None or not str(value).strip()
        link_back = intake.get("link_back", [])
        if tracker == "none":
            if "reason" in intake and blank(intake["reason"]):
                self.error("intake.reason", "required when tracker is none")
            for key in ("scope", "id_template", "risk_labels", "status_names", "definition_of_ready"):
                if intake.get(key) is not None:
                    self.error(f"intake.{key}", "must be null when tracker is none")
            if link_back:
                self.error("intake.link_back", "must be [] when tracker is none")
            self.warnings.append("intake: tracker is none; requirement text must be supplied inline")
        elif tracker in ("linear", "ado", "github"):
            if intake.get("reason") is not None:
                self.error("intake.reason", "must be null unless tracker is none")
            if "scope" in intake and blank(intake["scope"]):
                self.error("intake.scope", "required")
            template = intake.get("id_template")
            if template is None or template.count("{n}") != 1:
                self.error("intake.id_template", "must contain {n} exactly once")
        labels = intake.get("risk_labels")
        if labels is not None:
            values = list(labels.values())
            if (
                set(labels) != set(CLASSES)
                or any(not isinstance(v, str) or not v.strip() for v in values)
                or len(set(values)) != 3
            ):
                self.error("intake.risk_labels", "expected three distinct non-blank labels")
        if intake.get("definition_of_ready") is not None:
            self.resolve_path(intake["definition_of_ready"], "intake.definition_of_ready")
        for value in link_back:
            if value not in ("pr_link_comment", "evidence_comment", "status_transition"):
                self.error(
                    "intake.link_back",
                    "expected a subset of pr_link_comment, evidence_comment, status_transition",
                )
        if "status_names" in intake:
            names = intake["status_names"]
            if "status_transition" in link_back:
                valid = (
                    type(names) is dict
                    and set(names) == {"in_progress", "in_review"}
                    and all(isinstance(v, str) and v.strip() for v in names.values())
                )
                if not valid:
                    self.error("intake.status_names", "required when status_transition is in link_back")
            elif names is not None:
                self.error("intake.status_names", "must be null unless status_transition is in link_back")
        if "notify" in intake:
            notify = self.fields(intake["notify"], "intake.notify", kind=str, target=(str, type(None)))
            if notify.get("kind") not in (None, "none", "slack"):
                self.error("intake.notify.kind", "expected none or slack")
            if notify.get("kind") == "slack" and blank(notify.get("target")):
                self.error("intake.notify.target", "required for slack")
            if notify.get("kind") == "none" and notify.get("target") is not None:
                self.error("intake.notify.target", "must be null when kind is none")

    def check_harnesses(self, data: dict, profile: str | None, review: set, required_ci: set) -> None:
        harnesses = self.fields(
            data, "harnesses", verifier_preference=list, cli=list, ci_job=(dict, type(None)),
            independence_floor=dict, verifier_count=dict,
        )
        preference = harnesses.get("verifier_preference")
        names = [h for h in HARNESS_LEVELS if h != "none"]
        preference_ok = (
            preference is not None and bool(preference) and len(set(map(str, preference))) == len(preference)
            and all(item in names for item in preference)
        )
        if preference is not None and not preference_ok:
            self.error(
                "harnesses.verifier_preference",
                "expected a non-empty unique list of ci-job, cloud-agent, cli-process, subagent",
            )
        preferred = preference if preference_ok else []
        if "cli" in harnesses:
            cli = harnesses["cli"]
            unknown = any(item not in ("codex", "claude", "cursor-agent") for item in cli)
            mismatch = preference_ok and ("cli-process" in preferred) != bool(cli)
            if unknown or mismatch:
                self.error("harnesses.cli", "cli list must match cli-process preference and contain supported identifiers")
            elif len(set(cli)) != len(cli):
                self.error("harnesses.cli", "cli identifiers must be unique in preference order")
        if "ci_job" in harnesses:
            job = harnesses["ci_job"]
            if preference_ok and (job is not None) != ("ci-job" in preferred):
                self.error("harnesses.ci_job", "must be set only when ci-job is preferred")
            if job is not None:
                job = self.fields(job, "harnesses.ci_job", workflow=str, check_name=str, lenses=list)
                if "workflow" in job:
                    self.resolve_path(job["workflow"], "harnesses.ci_job.workflow")
                if "check_name" in job and job["check_name"] not in required_ci:
                    self.error(
                        "harnesses.ci_job.check_name", "must name a required entry in verification.ci_checks"
                    )
                if "lenses" in job and (not job["lenses"] or any(l not in LENSES for l in job["lenses"])):
                    self.error("harnesses.ci_job.lenses", f"expected a non-empty subset of {', '.join(LENSES)}")

        best = max((HARNESS_LEVELS[h] for h in preferred), default=0)
        if "independence_floor" in harnesses:
            floors = self.fields(
                harnesses["independence_floor"], "harnesses.independence_floor",
                **{c: str for c in CLASSES},
            )
            for name, floor in floors.items():
                location = f"harnesses.independence_floor.{name}"
                if floor not in HARNESS_LEVELS:
                    self.error(location, f"expected one of {', '.join(HARNESS_LEVELS)}")
                elif floor == "none":
                    if name in review:
                        self.error(location, "floor none not allowed because review is required for this class")
                    elif profile == "high-risk":
                        self.error(location, "floor none not allowed for high-risk profile")
                elif name in review and preference_ok and best < HARNESS_LEVELS[floor]:
                    self.error(location, "no preferred harness meets the floor")
        if "verifier_count" in harnesses:
            counts = self.fields(
                harnesses["verifier_count"], "harnesses.verifier_count", **{c: int for c in CLASSES}
            )
            for name, count in counts.items():
                location = f"harnesses.verifier_count.{name}"
                if not 0 <= count <= 3:
                    self.error(location, "expected 0 to 3")
                elif count == 0 and name in review:
                    self.error(location, "must be at least 1 when review is required")
        if preferred == ["subagent"] and review:
            self.warnings.append(
                "harnesses: only subagent is preferred; verification independence is the lowest level"
            )

    def check_acceptance(self, data: dict) -> None:
        acceptance = self.fields(
            data, "acceptance_tests", separate_author=str, paths=list, reason=(str, type(None))
        )
        mode = acceptance.get("separate_author")
        if mode is not None and mode not in ("required", "requested", "not-applicable"):
            self.error("acceptance_tests.separate_author", "expected required, requested or not-applicable")
            return
        paths, reason = acceptance.get("paths"), acceptance.get("reason")
        for index, glob in enumerate(paths or []):
            self.glob_ok(glob, f"acceptance_tests.paths[{index}]")
        if mode == "not-applicable":
            if paths or reason is None or not reason.strip():
                self.error("acceptance_tests", "paths must be empty and reason set when not-applicable")
        elif mode is not None and (paths == [] or reason is not None):
            self.error("acceptance_tests", "paths required and reason must be null")

    def check_execution(self, data: dict) -> None:
        execution = self.fields(data, "execution", max_rework_attempts=int, ci_wait=dict)
        if execution.get("max_rework_attempts", 0) < 0:
            self.error("execution.max_rework_attempts", "must be non-negative")
        if "ci_wait" in execution:
            wait = self.fields(
                execution["ci_wait"], "execution.ci_wait", mode=str, poll_interval_seconds=int,
                max_wait_seconds=int,
            )
            if "mode" in wait and wait["mode"] not in ("event", "poll"):
                self.error("execution.ci_wait.mode", "expected event or poll")
            interval, maximum = wait.get("poll_interval_seconds"), wait.get("max_wait_seconds")
            if interval is not None and not 60 <= interval <= 3600:
                self.error("execution.ci_wait.poll_interval_seconds", "out of range")
            if maximum is not None and (maximum > 21600 or (interval is not None and maximum < interval)):
                self.error("execution.ci_wait.max_wait_seconds", "out of range")

    def check_proven(self, data: dict, status: str | None) -> None:
        proven = self.fields(
            data, "proven", state=str, last_run_date=(str, type(None)), run_ref=(str, type(None)),
            base_sha=(str, type(None)), max_age_days=int,
        )
        state = proven.get("state")
        if state is not None and state not in ("unproven", "proven"):
            self.error("proven.state", "expected unproven or proven")
        details = ("last_run_date", "run_ref", "base_sha")
        if state == "proven":
            if any(proven.get(k) is None for k in details if k in proven):
                self.error("proven", "required when proven")
            if status == "draft":
                self.error("proven.state", "a draft cannot be proven")
        elif state == "unproven" and any(proven.get(k) is not None for k in details):
            self.error("proven", "must be null when unproven")
        proof_date = None
        if isinstance(proven.get("last_run_date"), str):
            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", proven["last_run_date"]):
                    raise ValueError
                proof_date = datetime.date.fromisoformat(proven["last_run_date"])
            except ValueError:
                self.error("proven.last_run_date", "expected YYYY-MM-DD")
        if isinstance(proven.get("base_sha"), str) and not re.fullmatch(r"[0-9a-f]{40}", proven["base_sha"]):
            self.error("proven.base_sha", "expected 40 lowercase hex")
        age = proven.get("max_age_days")
        if age is not None and not 1 <= age <= 365:
            self.error("proven.max_age_days", "expected 1 to 365")
        if state == "unproven" and status == "commissioned":
            self.warnings.append("proven: factory is unproven; run the smoke test")
        if state == "proven" and proof_date is not None and age is not None and 1 <= age <= 365:
            if (datetime.date.today() - proof_date).days > age:
                self.warnings.append("proven: last proof is older than max_age_days")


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
