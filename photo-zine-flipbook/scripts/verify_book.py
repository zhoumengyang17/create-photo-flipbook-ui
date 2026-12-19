# -*- coding: utf-8 -*-
"""Validate that a 3D flipbook is complete: every page referenced by book-data.js exists, sizes are right, ids are unique.

Usage:
    python verify_book.py <book_dir> [--expect-spreads 33] [--page 940x1254]
"""
import argparse
import json
import os
import re
import sys

from PIL import Image


def load_book_data(path):
    raw = open(path, encoding="utf-8").read()
    m = re.search(r"window\.PHOTOBOOK\s*=\s*(\{.*\})\s*;?\s*$", raw, re.S)
    body = m.group(1) if m else raw[raw.index("{"):]
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        # book-data.js may contain trailing commas/comments; do a minimal cleanup
        body = re.sub(r"//.*", "", body)
        body = re.sub(r",(\s*[}\]])", r"\1", body)
        return json.loads(body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book_dir")
    ap.add_argument("--expect-spreads", type=int, default=0)
    ap.add_argument("--page", default="940x1254")
    a = ap.parse_args()

    root = os.path.abspath(a.book_dir)
    data = load_book_data(os.path.join(root, "book-data.js"))
    pages_dir = os.path.join(root, "assets", "pages")
    pw, ph = (int(v) for v in a.page.lower().split("x"))

    errors, files = [], []
    for key in ("frontCover", "backCover"):
        if data.get(key, {}).get("file"):
            files.append(data[key]["file"])
    ids = []
    for sp in data["spreads"]:
        ids.append(sp["id"])
        for side in ("left", "right"):
            f = sp.get(side, {}).get("file")
            if f:
                files.append(f)

    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        errors.append(f"duplicate ids: {dup}")

    if a.expect_spreads and len(data["spreads"]) != a.expect_spreads:
        errors.append(f"spread count {len(data['spreads'])} != expected {a.expect_spreads}")

    missing, wrong = [], []
    for f in files:
        p = os.path.join(pages_dir, f)
        if not os.path.exists(p):
            missing.append(f)
            continue
        with Image.open(p) as im:
            if im.size != (pw, ph):
                wrong.append(f"{f} {im.size}")

    print(f"book: {root}")
    print(f"spreads: {len(data['spreads'])}  page files: {len(files)}  required page size: {pw}x{ph}")
    if missing:
        print("missing:", *missing, sep="\n  ")
    if wrong:
        print("wrong size:", *wrong, sep="\n  ")
    if errors:
        print("structure issues:", *errors, sep="\n  ")
    if missing or wrong or errors:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
