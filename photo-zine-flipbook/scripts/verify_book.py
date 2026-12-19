# -*- coding: utf-8 -*-
"""校验一本 3D 翻页书是否完整：book-data.js 引用的页都存在、尺寸正确、id 唯一。

用法：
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
        # book-data.js 里可能有尾逗号/注释，做一次最小清洗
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
        errors.append(f"重复 id: {dup}")

    if a.expect_spreads and len(data["spreads"]) != a.expect_spreads:
        errors.append(f"spread 数 {len(data['spreads'])} != 期望 {a.expect_spreads}")

    missing, wrong = [], []
    for f in files:
        p = os.path.join(pages_dir, f)
        if not os.path.exists(p):
            missing.append(f)
            continue
        with Image.open(p) as im:
            if im.size != (pw, ph):
                wrong.append(f"{f} {im.size}")

    print(f"书: {root}")
    print(f"跨页: {len(data['spreads'])}  页文件: {len(files)}  页尺寸要求: {pw}x{ph}")
    if missing:
        print("缺失:", *missing, sep="\n  ")
    if wrong:
        print("尺寸不对:", *wrong, sep="\n  ")
    if errors:
        print("结构问题:", *errors, sep="\n  ")
    if missing or wrong or errors:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
