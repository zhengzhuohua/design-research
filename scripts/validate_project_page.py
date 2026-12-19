#!/usr/bin/env python3
"""Validate a Design Research project HTML page."""

from __future__ import annotations

import argparse
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


REQUIRED_SECTIONS = [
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

LEGACY_SECTION_ALIASES = {
    "delivery": ("construction",),
    "performance": ("feedback",),
    "design-lessons": ("methodology",),
    "actors": ("roles",),
    "data-notes": ("numbers",),
}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.hrefs: list[str] = []
        self.images: list[dict] = []
        self.image_storage: str | None = None
        self._figure_images: list[list[dict]] = []
        self._figure_has_caption: list[bool] = []
        self.figure_image_has_caption: list[bool] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key.lower(): value or "" for key, value in attrs}
        if tag.lower() == "body":
            self.image_storage = (data.get("data-image-storage") or "").strip().lower() or None
        if data.get("id"):
            self.ids.add(data["id"])
        if tag.lower() == "a" and "href" in data:
            self.hrefs.append(data["href"])
        if tag.lower() == "figure":
            self._figure_images.append([])
            self._figure_has_caption.append(False)
        if tag.lower() == "figcaption" and self._figure_has_caption:
            self._figure_has_caption[-1] = True
        if tag.lower() == "img":
            image = {
                "src": data.get("src", ""),
                "alt": data.get("alt", ""),
                "has_caption": False,
            }
            self.images.append(image)
            if self._figure_images:
                self._figure_images[-1].append(image)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "figure" and self._figure_images:
            images = self._figure_images.pop()
            has_caption = self._figure_has_caption.pop()
            for image in images:
                image["has_caption"] = has_caption


def is_external(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https", "mailto", "tel", "data"}


def is_remote_image(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a project HTML page.")
    parser.add_argument("page", help="Path to the HTML file")
    parser.add_argument(
        "--allow-placeholders",
        action="store_true",
        help="Allow TODO markers and missing final visual evidence",
    )
    return parser.parse_args()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    args = parse_args()
    page_path = Path(os.path.abspath(Path(args.page).expanduser()))
    if not page_path.exists():
        print(f"Page not found: {page_path}", file=sys.stderr)
        return 1

    text = page_path.read_text(encoding="utf-8")
    parser = PageParser()
    parser.feed(text)
    image_storage = parser.image_storage or "remote"

    errors: list[str] = []
    warnings: list[str] = []

    missing_sections = [
        section
        for section in REQUIRED_SECTIONS
        if section not in parser.ids
        and not any(alias in parser.ids for alias in LEGACY_SECTION_ALIASES.get(section, ()))
    ]
    if missing_sections:
        errors.append("Missing required sections: " + ", ".join(missing_sections))

    addon_marker = 'id="drSourceAddon"'
    if addon_marker not in text:
        errors.append("Missing editable sources add-on in section 10 (id=drSourceAddon)")
    if image_storage not in {"remote", "local-assets"}:
        errors.append(
            "Unsupported data-image-storage value: "
            f"{image_storage!r}; use 'remote' or 'local-assets'"
        )

    unresolved = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", text)))
    if unresolved:
        errors.append("Unresolved placeholders: " + ", ".join(unresolved))

    todo_count = len(re.findall(r"\bTODO\b", text))
    if todo_count and not args.allow_placeholders:
        errors.append(f"Unresolved TODO markers: {todo_count}")

    for href in parser.hrefs:
        if not href or is_external(href):
            continue
        if href.startswith("#"):
            if href[1:] and href[1:] not in parser.ids:
                errors.append(f"Broken internal anchor: {href}")
            continue
        target = (page_path.parent / href.split("#", 1)[0]).resolve()
        if not target.exists():
            if args.allow_placeholders:
                warnings.append(f"Local link not resolved in scaffold: {href}")
            else:
                errors.append(f"Broken local link: {href}")

    remote_images = 0
    local_images = 0
    for image in parser.images:
        src = image["src"]
        if not src:
            errors.append("Image with empty src")
            continue
        if not image["alt"].strip():
            errors.append(f"Image missing alt text: {src}")
        if not image["has_caption"]:
            errors.append(f"Image is not inside a figure with figcaption: {src}")
        if image_storage == "remote":
            if not is_remote_image(src):
                errors.append(f"Image must use an http/https remote URL in remote mode: {src}")
                continue
            remote_images += 1
        else:
            if is_remote_image(src):
                errors.append(f"Image must use a local assets/ path in local-assets mode: {src}")
                continue
            target = (page_path.parent / src).resolve()
            assets_root = (page_path.parent / "assets").resolve()
            if assets_root not in target.parents:
                errors.append(f"Local image must stay under assets/: {src}")
                continue
            if not target.exists():
                errors.append(f"Broken local image: {src}")
                continue
            local_images += 1

    if not args.allow_placeholders:
        if image_storage == "remote" and remote_images < 3:
            errors.append(
                f"Expected at least 3 remote visual-evidence images, found {remote_images}"
            )
        elif image_storage == "local-assets" and local_images < 3:
            errors.append(
                f"Expected at least 3 local visual-evidence images, found {local_images}"
            )

    source_ids = [identifier for identifier in parser.ids if identifier.startswith("src-")]
    if len(source_ids) < 3 and not args.allow_placeholders:
        errors.append(f"Expected at least 3 numbered sources, found {len(source_ids)}")

    if "TODO" not in text and "figure-slot" in text and not args.allow_placeholders:
        errors.append("Template still contains empty figure-slot placeholders")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- ERROR: {error}")
        for warning in warnings:
            print(f"- WARN: {warning}")
        return 1

    print("VALIDATION PASSED")
    print(f"- Sections: {len(REQUIRED_SECTIONS)}")
    print(f"- Image storage: {image_storage}")
    print(f"- Remote images: {remote_images}")
    print(f"- Local images: {local_images}")
    print(f"- Sources: {len(source_ids)}")
    if warnings:
        for warning in warnings:
            print(f"- WARN: {warning}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
