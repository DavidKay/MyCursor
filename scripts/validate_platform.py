#!/usr/bin/env python3
"""Validate the A*A platform artifacts.

This repository ships no compiled application; it is a portable package of
AI-agent artifacts (rules, skills, commands, specialist specs) and documentation.
"Running the app" therefore means validating that the shipped artifacts are
structurally sound so a host tool can load them. This harness checks:

  1. JSON manifests parse (`.cursor-plugin/*.json`).
  2. The plugin manifest points at directories that actually exist.
  3. YAML files and template payloads parse.
  4. Rule (`.mdc`) and specialist agent files carry well-formed frontmatter.
  5. Relative Markdown navigation links resolve to real files in the repository.

Two kinds of paths are intentionally NOT treated as repository links:

  * Host `@`-references (e.g. `@.cursor/skills/...`) describe the layout a host
    tool sees once the plugin is installed, not paths inside this repository.
  * Illustrative links inside skill `references/` and `templates/` bodies (and
    inside fenced code blocks) describe generated artifact trees a workflow
    produces at runtime (e.g. a Test Assurance Pack), not files shipped here.
    Link resolution is therefore scoped to real navigation surfaces.

Exit code is non-zero when any error is found so it can gate CI or local checks.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.parse
from pathlib import Path

try:
    import yaml  # type: ignore

    _HAVE_YAML = True
except Exception:  # pragma: no cover - yaml is expected but degrade gracefully
    _HAVE_YAML = False

REPO_ROOT = Path(__file__).resolve().parent.parent

# Directories that are not part of the shipped/authored payload.
EXCLUDED_DIRS = {".git", "node_modules", ".cursor-plugin/node_modules"}

# Markdown inline link: [text](target). Excludes images handled the same way.
LINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)]+)\)")

# Link targets we never resolve against the filesystem.
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "#", "@")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.checks = 0

    def check(self, ok: bool, ctx: str) -> None:
        self.checks += 1
        if not ok:
            self.errors.append(ctx)

    def fail(self, ctx: str) -> None:
        self.checks += 1
        self.errors.append(ctx)


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(REPO_ROOT))
    except ValueError:
        return str(p)


def is_excluded(p: Path) -> bool:
    parts = set(p.relative_to(REPO_ROOT).parts)
    return bool(parts & {"node_modules"}) or ".git" in parts


def iter_files(suffixes: tuple[str, ...]) -> list[Path]:
    out: list[Path] = []
    for p in REPO_ROOT.rglob("*"):
        if p.is_file() and p.suffix in suffixes and not is_excluded(p):
            out.append(p)
    return sorted(out)


def parse_frontmatter(text: str) -> tuple[bool, str | None, dict | None]:
    """Return (has_frontmatter, error, data)."""
    if not text.startswith("---"):
        return False, None, None
    # Split off the leading frontmatter block delimited by --- lines.
    lines = text.splitlines()
    if lines[0].strip() != "---":
        return False, None, None
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return True, "frontmatter opening '---' has no closing '---'", None
    block = "\n".join(lines[1:end])
    if not _HAVE_YAML:
        return True, None, None
    try:
        data = yaml.safe_load(block)
    except yaml.YAMLError as exc:  # type: ignore
        return True, f"invalid YAML frontmatter: {exc}", None
    if data is not None and not isinstance(data, dict):
        return True, "frontmatter is not a mapping", None
    return True, None, data


def validate_json(report: Report) -> None:
    for p in iter_files((".json",)):
        try:
            p.read_text(encoding="utf-8")
            json.loads(p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            report.fail(f"[json] {rel(p)}: {exc}")
        else:
            report.check(True, rel(p))


def validate_yaml(report: Report) -> None:
    if not _HAVE_YAML:
        report.fail("[yaml] PyYAML not available; cannot validate YAML files")
        return
    for p in iter_files((".yaml", ".yml")):
        try:
            list(yaml.safe_load_all(p.read_text(encoding="utf-8")))
        except yaml.YAMLError as exc:  # type: ignore
            report.fail(f"[yaml] {rel(p)}: {exc}")
        else:
            report.check(True, rel(p))


def validate_plugin_manifest(report: Report) -> None:
    manifest = REPO_ROOT / ".cursor-plugin" / "plugin.json"
    if not manifest.exists():
        report.fail("[manifest] .cursor-plugin/plugin.json missing")
        return
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        report.fail(f"[manifest] plugin.json is not valid JSON: {exc}")
        return
    for key in ("skills", "rules", "agents", "commands"):
        target = data.get(key)
        if not target:
            report.fail(f"[manifest] plugin.json missing '{key}'")
            continue
        path = REPO_ROOT / target
        if path.is_dir():
            report.check(True, f"manifest:{key}")
        else:
            report.fail(f"[manifest] plugin.json '{key}' -> '{target}' is not a directory")


def validate_frontmatter(report: Report) -> None:
    required = []
    required += [(p, True) for p in iter_files((".mdc",))]
    agents_dir = REPO_ROOT / ".agents" / "agents"
    if agents_dir.is_dir():
        required += [
            (p, True)
            for p in sorted(agents_dir.glob("*.md"))
            if not is_excluded(p)
        ]
    for p, must_have in required:
        text = p.read_text(encoding="utf-8")
        has, err, _ = parse_frontmatter(text)
        if must_have and not has:
            report.fail(f"[frontmatter] {rel(p)}: missing YAML frontmatter block")
        elif err:
            report.fail(f"[frontmatter] {rel(p)}: {err}")
        else:
            report.check(True, rel(p))


def strip_code_fences(text: str) -> str:
    """Blank out fenced code blocks so illustrative code samples are ignored."""
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else line)
    return "\n".join(out)


def is_navigation_doc(p: Path) -> bool:
    """Doctrine bodies under references/ or templates/ contain illustrative
    example links to runtime-generated artifact trees, so only real navigation
    surfaces are link-checked."""
    parts = set(p.relative_to(REPO_ROOT).parts)
    return not (parts & {"references", "templates"})


def validate_links(report: Report) -> None:
    for p in iter_files((".md", ".mdc")):
        if not is_navigation_doc(p):
            continue
        text = strip_code_fences(p.read_text(encoding="utf-8"))
        for m in LINK_RE.finditer(text):
            raw = m.group(1).strip()
            if not raw:
                continue
            # Angle-bracket links: [x](<path with spaces>)
            if raw.startswith("<") and raw.endswith(">"):
                raw = raw[1:-1]
            # Drop optional link title: [x](path "title")
            target = raw.split(" ", 1)[0]
            if target.lower().startswith(EXTERNAL_PREFIXES):
                continue
            # Strip anchor and query.
            target = target.split("#", 1)[0].split("?", 1)[0]
            if not target:
                continue
            target = urllib.parse.unquote(target)
            resolved = (p.parent / target).resolve()
            if not resolved.exists():
                report.fail(
                    f"[link] {rel(p)}: broken link -> '{raw}'"
                )
            else:
                report.check(True, f"link:{rel(p)}")


def main() -> int:
    report = Report()
    print(f"A*A platform validation  (repo: {REPO_ROOT})")
    print(f"PyYAML available: {_HAVE_YAML}")
    print("-" * 60)

    validate_json(report)
    validate_yaml(report)
    validate_plugin_manifest(report)
    validate_frontmatter(report)
    validate_links(report)

    print(f"Checks run: {report.checks}")
    if report.errors:
        print(f"Errors: {len(report.errors)}")
        for e in report.errors:
            print(f"  FAIL {e}")
        print("-" * 60)
        print("VALIDATION FAILED")
        return 1
    print("Errors: 0")
    print("-" * 60)
    print("VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
