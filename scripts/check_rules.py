#!/usr/bin/env python3
"""Check that every B31 number Manifold checks is shown on the study site.

Loads docs/data/b31-rules.json and fails (exit 1) if any number in it is not in
the Value column of the "Numbers Manifold checks" table in
docs/study/manifold.md, or any paragraph, edition or source string is not in
its Where column.

A number may be written as it is in the JSON or with trailing zeros and
thousands separators: 0.8 matches 0.80, 1 matches 1.000, 35000 matches 35,000.

Standard library only. Run from anywhere: python3 scripts/check_rules.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "docs" / "data" / "b31-rules.json"
PAGE = ROOT / "docs" / "study" / "manifold.md"
SECTION = "## Numbers Manifold checks"
STRING_KEYS = {"para", "hold_para", "edition", "source"}


def walk(node, path=""):
    """Yield (path, value) for every number and every checked string."""
    if isinstance(node, dict):
        for key, value in node.items():
            sub = f"{path}.{key}" if path else key
            if isinstance(value, str):
                if key in STRING_KEYS:
                    yield sub, value
            else:
                yield from walk(value, sub)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            yield from walk(value, f"{path}[{i}]")
    elif isinstance(node, bool):
        return
    elif isinstance(node, (int, float)):
        yield path, node


def number_forms(value):
    """Ways a number may be written on the page: 0.8 -> 0.8, 0.80, 0.800."""
    text = repr(float(value)).rstrip("0").rstrip(".") if isinstance(value, float) else str(value)
    whole, _, frac = text.partition(".")
    forms = set()
    for digits in range(len(frac), 4):
        f = frac.ljust(digits, "0")
        for w in {whole, f"{int(whole):,}"}:
            forms.add(f"{w}.{f}" if f else w)
    return forms


def number_found(value, text):
    for form in number_forms(value):
        if re.search(r"(?<![\d.,])" + re.escape(form) + r"(?![\d]|[.,]\d)", text):
            return True
    return False


def main():
    rules = json.loads(RULES.read_text(encoding="utf-8"))
    page = PAGE.read_text(encoding="utf-8")
    if SECTION not in page:
        print(f"check_rules: {PAGE.relative_to(ROOT)} has no '{SECTION}' section.")
        return 1
    section = page.split(SECTION, 1)[1].split("\n## ", 1)[0]
    rows = [line.strip().strip("|").split("|") for line in section.splitlines()
            if line.strip().startswith("|") and not line.strip().startswith("| ---")]
    if len(rows) < 2 or any(len(r) != 3 for r in rows):
        print(f"check_rules: the '{SECTION}' table in {PAGE.relative_to(ROOT)} "
              "must have three columns: What | Value | Where (edition).")
        return 1
    values = "\n".join(r[1] for r in rows[1:])
    wheres = "\n".join(r[2] for r in rows[1:])

    missing = []
    count = 0
    for path, value in walk(rules):
        count += 1
        if isinstance(value, str):
            ok = value in wheres
        else:
            ok = number_found(value, values)
        if not ok:
            missing.append(f"  {path} = {value!r}")

    if missing:
        print(f"check_rules: {len(missing)} value(s) from {RULES.relative_to(ROOT)} "
              f"are not in the '{SECTION}' table of {PAGE.relative_to(ROOT)} "
              "(numbers in its Value column, paragraphs in its Where column):")
        print("\n".join(missing))
        print("Add each to the table with its paragraph and edition, or fix the JSON.")
        return 1
    print(f"check_rules: all {count} values in {RULES.relative_to(ROOT)} appear in "
          f"{PAGE.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
