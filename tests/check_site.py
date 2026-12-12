#!/usr/bin/env python3
"""Dependency-free static checks for the ProteoBuild repository."""

from pathlib import Path
import re
import sys
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = ROOT / "index.html"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicate_ids = set()
        self.title_count = 0
        self.lang = None
        self.local_refs = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "title":
            self.title_count += 1
        element_id = attrs.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicate_ids.add(element_id)
            self.ids.add(element_id)
        for attr in ("src", "href"):
            value = attrs.get(attr, "").strip()
            if not value or value.startswith(("#", "http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
                continue
            # Ignore template expressions and query-only references.
            if value.startswith("${") or value.startswith("?"):
                continue
            path = value.split("#", 1)[0].split("?", 1)[0]
            if path:
                self.local_refs.append((tag, attr, value, path))


def main():
    failures = []
    if not HTML_FILE.is_file():
        print("FAIL: index.html is missing")
        return 1

    source = HTML_FILE.read_text(encoding="utf-8")
    parser = PageParser()
    try:
        parser.feed(source)
        parser.close()
    except Exception as exc:
        failures.append(f"HTML parser error: {exc}")

    if parser.lang:
        if parser.lang.lower() != "en":
            failures.append(f"Unexpected document language: {parser.lang}")
    else:
        failures.append("Missing lang attribute on <html>")

    if parser.title_count != 1:
        failures.append(f"Expected one <title>, found {parser.title_count}")

    if parser.duplicate_ids:
        failures.append("Duplicate IDs: " + ", ".join(sorted(parser.duplicate_ids)))

    for tag, attr, value, path in parser.local_refs:
        target = (ROOT / path).resolve()
        if ROOT.resolve() not in target.parents and target != ROOT.resolve():
            failures.append(f"Local reference escapes repository: {value}")
        elif not target.exists():
            failures.append(f"Broken local {attr} on <{tag}>: {value}")

    for required in ("<main", "<h1", "prefers-reduced-motion", "3Dmol"):
        if required not in source:
            failures.append(f"Missing expected page feature: {required}")

    if failures:
        print("ProteoBuild checks failed:")
        for failure in failures:
            print(f" - {failure}")
        return 1

    print(f"ProteoBuild checks passed: {len(parser.local_refs)} local references checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
