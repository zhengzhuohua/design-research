#!/usr/bin/env python3
"""Validate the Design Research skill package."""

from __future__ import annotations

import argparse
import os
import py_compile
import re
import sys
from pathlib import Path


REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "CHANGELOG.md",
    "agents/openai.yaml",
    "references/research-framework.md",
    "references/evidence-policy.md",
    "references/html-blueprint.md",
    "references/dossier-architecture.md",
    "references/critical-commentary-policy.md",
    "references/design-theory-glossary.md",
    "assets/project-template.html",
    "assets/sources-addon.html",
    "scripts/new_project.py",
    "scripts/validate_project_page.py",
    "scripts/validate_skill.py",
]

TEMPLATE_PLACEHOLDERS = [
    "{{TITLE}}",
    "{{FIRM}}",
    "{{LOCATION}}",
    "{{YEAR}}",
    "{{TYPE}}",
    "{{DATE}}",
    "{{IMAGE_STORAGE}}",
]

REQUIRED_TEMPLATE_IDS = [
    "method",
    "overview",
    "brief",
    "concept",
    "development",
    "delivery",
    "performance",
    "critical-reading",
    "design-lessons",
    "actors",
    "data-notes",
    "sources",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate the skill package.")
    parser.add_argument("path", nargs="?", default=".", help="Skill root directory")
    return parser.parse_args()


def frontmatter(text: str) -> str:
    match = re.match(r"^---\s*\n(.*?)\n---", text, flags=re.S)
    return match.group(1) if match else ""


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    args = parse_args()
    root = Path(os.path.abspath(Path(args.path).expanduser()))
    errors: list[str] = []

    for relative in REQUIRED_FILES:
        if not (root / relative).exists():
            errors.append(f"Missing required file: {relative}")

    skill_path = root / "SKILL.md"
    if skill_path.exists():
        text = skill_path.read_text(encoding="utf-8")
        meta = frontmatter(text)
        if not meta:
            errors.append("SKILL.md has no YAML frontmatter")
        if "name: design-research" not in meta:
            errors.append("SKILL.md frontmatter name must be design-research")
        if "description:" not in meta:
            errors.append("SKILL.md frontmatter description is missing")
        if "version:" not in meta:
            errors.append("SKILL.md metadata.version is missing")
        if "## Evidence Before Narrative" not in text:
            errors.append("SKILL.md is missing the Evidence Before Narrative guardrail")
        if "TODO" in text or "[TODO" in text:
            errors.append("SKILL.md still contains TODO markers")

    for relative in [
        "README.md",
        "references/research-framework.md",
        "references/evidence-policy.md",
        "references/html-blueprint.md",
        "references/critical-commentary-policy.md",
        "references/design-theory-glossary.md",
    ]:
        path = root / relative
        if path.exists():
            text = path.read_text(encoding="utf-8")
            if "TODO" in text:
                errors.append(f"{relative} still contains TODO markers")

    template_path = root / "assets/project-template.html"
    if template_path.exists():
        template = template_path.read_text(encoding="utf-8")
        for placeholder in TEMPLATE_PLACEHOLDERS:
            if placeholder not in template:
                errors.append(f"Template missing placeholder: {placeholder}")
        for section_id in REQUIRED_TEMPLATE_IDS:
            if f'id="{section_id}"' not in template:
                errors.append(f"Template missing section id: {section_id}")
        if "figure-slot" not in template:
            errors.append("Template has no visual-evidence placeholders")
        if "原版方案推演图" in template or template.count('class="mass-card"') > 1:
            errors.append("Template still prescribes a massing-generation sequence")
        if 'id="drSourceAddon"' not in template:
            errors.append("Template is missing the editable sources add-on")

    openai_yaml = root / "agents/openai.yaml"
    if openai_yaml.exists():
        text = openai_yaml.read_text(encoding="utf-8")
        if 'display_name: "Design Research"' not in text:
            errors.append("agents/openai.yaml display_name mismatch")

    scripts_dir = root / "scripts"
    for script in sorted(scripts_dir.glob("*.py")):
        if script.name.startswith("._"):
            continue
        try:
            py_compile.compile(str(script), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Python compile error in {script.name}: {exc}")

    if errors:
        print("SKILL VALIDATION FAILED")
        for error in errors:
            print(f"- ERROR: {error}")
        return 1

    print("SKILL VALIDATION PASSED")
    print(f"- Root: {root}")
    print(f"- Required files: {len(REQUIRED_FILES)}")
    print(f"- Template sections: {len(REQUIRED_TEMPLATE_IDS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
