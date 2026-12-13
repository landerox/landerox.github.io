#!/usr/bin/env python3
"""Check bilingual Blog ratings and order tables from highest to lowest.

A table qualifies when its header has a Rating/Calificación column. Rows are
sorted by that column (the `data-rating` attribute when present, otherwise
the cell's leading number); equal ratings keep their authored order. Run with
`--check` to report ordering, arithmetic and translation errors without edits.
"""
import argparse
import re
import sys
from pathlib import Path

HEADERS = {"rating", "calificación"}
ROW = re.compile(r"^(\s*)\|")
BADGE = re.compile(
    r'\[([^\]]+)\]\([^)]+\)\s*(?:\|\s*)?'
    r'<span class="tool-rating" data-rating="([1-5](?:\.5)?)">'
    r'<span class="tool-rating__stars" aria-hidden="true">★★★★★</span>'
    r'<span class="tool-rating__value">([^<]+)</span></span>'
)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def score(cell):
    match = re.search(r'data-rating="([\d.]+)"', cell) or re.match(r"\s*([\d]+(?:[.,]\d+)?)", cell)
    if not match:
        raise ValueError(f"No rating in cell: {cell[:60]}")
    return float(match.group(1).replace(",", "."))


def sort_tables(text):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        if ROW.match(lines[i]) and i + 1 < len(lines) and re.match(r"^\s*\|\s*:?-", lines[i + 1]):
            start = i
            while i < len(lines) and ROW.match(lines[i]):
                i += 1
            block = lines[start:i]
            header = [c.lower() for c in cells(block[0])]
            column = next((n for n, c in enumerate(header) if c in HEADERS), None)
            if column is None:
                out.extend(block)
                continue
            rows = block[2:]
            rows = sorted(rows, key=lambda row: -score(cells(row)[column]))
            out.extend(block[:2] + rows)
        else:
            out.append(lines[i])
            i += 1
    return "\n".join(out)


def ratings(text, locale):
    """Pair one visible badge per tool with its five authored criterion scores."""
    half = "0,5" if locale == "es" else "0.5"
    cap = "tope desde" if locale == "es" else "capped from"
    criteria = {}
    breakdown = False
    for number, line in enumerate(text.splitlines(), 1):
        if not ROW.match(line):
            breakdown = False
            continue
        values = cells(line)
        if len(values) == 7 and values[-1].lower() in HEADERS:
            breakdown = True
            continue
        if not breakdown or values[0].startswith((":", "-")):
            continue
        if len(values) != 7 or any(v not in {"0", half, "1"} for v in values[1:-1]):
            raise ValueError(f"line {number}: expected five localized scores of 0, {half} or 1")
        name = values[0]
        if name in criteria:
            raise ValueError(f"line {number}: duplicate breakdown for {name}")
        points = tuple(float(v.replace(",", ".")) for v in values[1:-1])
        total = sum(points)
        rating = score(values[-1])
        expected = f"{rating:g}"
        if rating < total and (rating == 2.5 or (rating in (1, 2) and points[0] == 0)):
            expected += f" ({cap} {total:g})"
        elif rating != total:
            raise ValueError(f"line {number}: {name} adds up to {total:g}")
        if locale == "es":
            expected = expected.replace(".", ",")
        if not 1 <= rating <= 5 or (points[0] == 0 and rating > 2) or values[-1] != expected:
            raise ValueError(f"line {number}: invalid rating or cap for {name}, expected {expected}")
        criteria[name] = (*points, rating)

    # A version may follow a tool name, or a qualifier may follow it in
    # parentheses in the breakdown. Match names, never just a bag of totals.
    remaining = set(criteria)
    badges = BADGE.findall(text)
    if len(badges) != text.count('class="tool-rating"'):
        raise ValueError("malformed rating badge or missing adjacent project link")
    for label, data, visible in badges:
        matches = [name for name in remaining if re.search(
            rf"(?<!\w){re.escape(name.partition(' (')[0])}(?!\w)", label
        )]
        if len(matches) != 1:
            raise ValueError(f"{label}: expected one matching breakdown")
        name = matches[0]
        remaining.remove(name)
        value = f"{criteria[name][-1]:g}"
        localized = value.replace(".", ",") if locale == "es" else value
        if data != value or visible != f"{localized}/5":
            raise ValueError(f"{label}: stars and visible rating must match {localized}/5")
    if remaining:
        raise ValueError(f"missing rating for {', '.join(sorted(remaining))}")
    return criteria


def main(check, root=Path("content")):
    stale = []
    errors = []
    scores = {}
    for path in sorted(root.glob("*/blog/*.md")):
        text = path.read_text(encoding="utf-8")
        locale = path.parents[1].name
        try:
            if check and path.name != "index.md":
                breakdown = ratings(text, locale)
                if not breakdown:
                    raise ValueError("missing rating breakdown")
                scores.setdefault(path.name, {})[locale] = breakdown
            ordered = sort_tables(text)
        except (ValueError, IndexError) as error:
            errors.append(f"{path}: {error}")
            continue
        if ordered != text:
            stale.append(path)
            if not check:
                path.write_text(ordered, encoding="utf-8")
    verb = "Out of order" if check else "Sorted"
    for path in stale:
        print(f"{verb}: {path}")
    for article, locales in scores.items():
        if set(locales) != {"en", "es"}:
            errors.append(f"{article}: missing English or Spanish rating table")
            continue
        en, es = locales["en"], locales["es"]
        for name in sorted(en.keys() | es.keys()):
            if en.get(name) != es.get(name):
                errors.append(f"{article}: {name} criteria or rating differ in EN and ES")
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors or (check and stale)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate scores and ordering without rewriting")
    sys.exit(main(parser.parse_args().check))
