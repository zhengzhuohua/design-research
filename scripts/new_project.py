#!/usr/bin/env python3
"""Create a Design Research project page from the bundled template."""

from __future__ import annotations

import argparse
import datetime as dt
import html
import re
import sys
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATE = SKILL_ROOT / "assets" / "project-template.html"


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a project HTML page."
    )
    parser.add_argument("--title", required=True, help="Project title")
    parser.add_argument("--firm", required=True, help="Architecture firm")
    parser.add_argument("--location", default="", help="City, country")
    parser.add_argument("--year", default="", help="Completion or key year")
    parser.add_argument("--type", dest="project_type", default="", help="Project type")
    parser.add_argument("--output", required=True, help="Directory for the HTML page")
    parser.add_argument(
        "--slug",
        help="ASCII filename stem. Required when --title has no ASCII slug.",
    )
    parser.add_argument(
        "--template",
        default=str(DEFAULT_TEMPLATE),
        help="HTML template path",
    )
    parser.add_argument("--date", default=dt.date.today().isoformat(), help="Research date")
    parser.add_argument(
        "--image-storage",
        choices=("remote", "local-assets"),
        default="remote",
        help="Image storage mode: remote URLs (default) or local assets under assets/<slug>/",
    )
    parser.add_argument("--overwrite", action="store_true", help="Overwrite an existing page")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_dir = Path(args.output).expanduser().resolve()
    template_path = Path(args.template).expanduser().resolve()

    if not template_path.exists():
        print(f"Template not found: {template_path}", file=sys.stderr)
        return 1

    slug = args.slug or slugify(args.title)
    if not slug:
        print(
            "Could not derive an ASCII slug from --title. Pass --slug explicitly.",
            file=sys.stderr,
        )
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    page_path = output_dir / f"{slug}.html"
    asset_dir = output_dir / "assets" / slug
    if args.image_storage == "local-assets":
        asset_dir.mkdir(parents=True, exist_ok=True)

    if page_path.exists() and not args.overwrite:
        print(f"Page already exists: {page_path}", file=sys.stderr)
        print("Use --overwrite to replace it.", file=sys.stderr)
        return 1

    template = template_path.read_text(encoding="utf-8")
    values = {
        "TITLE": html.escape(args.title),
        "FIRM": html.escape(args.firm),
        "LOCATION": html.escape(args.location),
        "YEAR": html.escape(args.year),
        "TYPE": html.escape(args.project_type),
        "SLUG": html.escape(slug),
        "IMAGE_STORAGE": html.escape(args.image_storage),
        "DATE": html.escape(args.date),
    }

    for key, value in values.items():
        template = template.replace("{{" + key + "}}", value)

    unresolved = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", template)))
    if unresolved:
        print(
            "Template contains unresolved placeholders: " + ", ".join(unresolved),
            file=sys.stderr,
        )
        return 1

    page_path.write_text(template, encoding="utf-8")

    print(f"Created page: {page_path}")
    if args.image_storage == "local-assets":
        print(f"Created asset folder: {asset_dir}")
    print("Next: research the project, replace all TODO markers, then run the validator.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
