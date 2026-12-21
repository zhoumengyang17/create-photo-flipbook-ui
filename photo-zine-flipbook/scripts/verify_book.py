# -*- coding: utf-8 -*-
"""Validate that a 3D flipbook is complete: every page referenced by book-data.js exists, sizes are right, ids are unique.

Usage:
    python verify_book.py <book_dir> [--expect-spreads 33] [--page 940x1254]
"""
import argparse
import os
import re
import sys
from pathlib import Path

from PIL import Image


class _JSParser:
    """Small recursive-descent parser for the JavaScript object literal used by book-data.js.

    Supports unquoted/quoted keys, single/double-quoted strings, comments, trailing
    commas, numbers, booleans and null. Keeps verify_book.py dependency-free and
    avoids fragile regex rewrites that corrupt URLs or strings containing ``//``.
    """

    def __init__(self, text):
        self.text = text.lstrip("\ufeff")
        self.pos = 0
        self.length = len(self.text)

    def _error(self, message):
        line = self.text.count("\n", 0, self.pos) + 1
        raise ValueError(f"book-data.js parse error at line {line}: {message}")

    def _peek(self):
        return self.text[self.pos] if self.pos < self.length else ""

    def _skip_space(self):
        while self.pos < self.length:
            ch = self.text[self.pos]
            if ch in " \t\r\n":
                self.pos += 1
            elif self.text.startswith("//", self.pos):
                end = self.text.find("\n", self.pos + 2)
                self.pos = self.length if end < 0 else end + 1
            elif self.text.startswith("/*", self.pos):
                end = self.text.find("*/", self.pos + 2)
                if end < 0:
                    self._error("unterminated block comment")
                self.pos = end + 2
            else:
                break

    def parse(self):
        self._skip_space()
        value = self._parse_value()
        self._skip_space()
        if self._peek() == ";":
            self.pos += 1
            self._skip_space()
        if self.pos < self.length:
            self._error("unexpected trailing characters")
        return value

    def _parse_value(self):
        self._skip_space()
        ch = self._peek()
        if not ch:
            self._error("unexpected end of input")
        if ch == "{":
            return self._parse_object()
        if ch == "[":
            return self._parse_array()
        if ch in "\"'":
            return self._parse_string()
        if ch == "-" or ch.isdigit():
            return self._parse_number()
        ident = self._parse_identifier()
        if ident == "true":
            return True
        if ident == "false":
            return False
        if ident in ("null", "undefined"):
            return None
        self._error(f"unexpected identifier {ident!r}")

    def _parse_object(self):
        self.pos += 1  # {
        result = {}
        self._skip_space()
        if self._peek() == "}":
            self.pos += 1
            return result
        while True:
            self._skip_space()
            if self._peek() in "\"'":
                key = self._parse_string()
            else:
                key = self._parse_identifier()
            self._skip_space()
            if self._peek() != ":":
                self._error("expected ':' after object key")
            self.pos += 1
            result[key] = self._parse_value()
            self._skip_space()
            if self._peek() == ",":
                self.pos += 1
                self._skip_space()
                if self._peek() == "}":
                    self.pos += 1
                    return result
                continue
            if self._peek() == "}":
                self.pos += 1
                return result
            self._error("expected ',' or '}' in object")

    def _parse_array(self):
        self.pos += 1  # [
        result = []
        self._skip_space()
        if self._peek() == "]":
            self.pos += 1
            return result
        while True:
            result.append(self._parse_value())
            self._skip_space()
            if self._peek() == ",":
                self.pos += 1
                self._skip_space()
                if self._peek() == "]":
                    self.pos += 1
                    return result
                continue
            if self._peek() == "]":
                self.pos += 1
                return result
            self._error("expected ',' or ']' in array")

    def _parse_identifier(self):
        start = self.pos
        if not (self._peek().isalpha() or self._peek() in "_$"):
            self._error("expected an identifier")
        self.pos += 1
        while self.pos < self.length and (self.text[self.pos].isalnum() or self.text[self.pos] in "_$"):
            self.pos += 1
        return self.text[start:self.pos]

    def _parse_string(self):
        quote = self.text[self.pos]
        self.pos += 1
        out = []
        escapes = {"n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f",
                   "v": "\v", "0": "\0", "\\": "\\", "'": "'", '"': '"', "/": "/"}
        while self.pos < self.length:
            ch = self.text[self.pos]
            self.pos += 1
            if ch == quote:
                return "".join(out)
            if ch != "\\":
                if ch in "\r\n":
                    self._error("unterminated string literal")
                out.append(ch)
                continue
            if self.pos >= self.length:
                self._error("unterminated escape sequence")
            esc = self.text[self.pos]
            self.pos += 1
            if esc == "u":
                hex_digits = self.text[self.pos:self.pos + 4]
                if len(hex_digits) != 4 or not re.fullmatch(r"[0-9a-fA-F]{4}", hex_digits):
                    self._error("invalid unicode escape")
                out.append(chr(int(hex_digits, 16)))
                self.pos += 4
            elif esc == "x":
                hex_digits = self.text[self.pos:self.pos + 2]
                if len(hex_digits) != 2 or not re.fullmatch(r"[0-9a-fA-F]{2}", hex_digits):
                    self._error("invalid hex escape")
                out.append(chr(int(hex_digits, 16)))
                self.pos += 2
            elif esc in escapes:
                out.append(escapes[esc])
            else:
                out.append(esc)
        self._error("unterminated string literal")

    def _parse_number(self):
        match = re.match(r"-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?", self.text[self.pos:])
        if not match:
            self._error("invalid number")
        token = match.group(0)
        self.pos += len(token)
        if any(ch in token for ch in ".eE"):
            return float(token)
        return int(token)


def load_book_data(path):
    """Read and parse book-data.js assignment into a Python dict."""
    try:
        raw = Path(path).read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    match = re.search(r"window\.PHOTOBOOK\s*=", raw)
    if match:
        start = raw.find("{", match.end())
    else:
        start = raw.find("{")
    if start < 0:
        raise ValueError("book-data.js does not contain an object literal")
    data = _JSParser(raw[start:]).parse()
    if not isinstance(data, dict):
        raise ValueError("book-data.js must evaluate to an object")
    return data


def _inside_dir(base_dir, path):
    try:
        base = os.path.normcase(os.path.realpath(base_dir))
        target = os.path.normcase(os.path.realpath(path))
        return os.path.commonpath([base, target]) == base
    except ValueError:
        return False


def main():
    ap = argparse.ArgumentParser(description="Validate a 3D flipbook directory.")
    ap.add_argument("book_dir")
    ap.add_argument("--expect-spreads", type=int, default=0)
    ap.add_argument("--page", default="940x1254", help="expected leaf size, e.g. 940x1254")
    a = ap.parse_args()

    try:
        pw, ph = (int(v) for v in a.page.lower().split("x"))
        if pw <= 0 or ph <= 0:
            raise ValueError
    except ValueError:
        ap.error("--page must be WxH with positive integers, e.g. 940x1254")

    root = os.path.abspath(a.book_dir)
    data_path = os.path.join(root, "book-data.js")
    try:
        data = load_book_data(data_path)
    except ValueError as exc:
        raise SystemExit(f"error: {exc}")

    pages_dir = os.path.join(root, "assets", "pages")
    errors, files = [], []

    def add_file(entry, label):
        if not isinstance(entry, dict):
            errors.append(f"{label} must be an object")
            return
        f = entry.get("file")
        if not f or not isinstance(f, str):
            errors.append(f"{label} is missing a string 'file'")
            return
        files.append((f, label))

    for key in ("frontCover", "backCover"):
        if key in data and data[key] is not None:
            add_file(data[key], key)

    spreads = data.get("spreads")
    if not isinstance(spreads, list):
        errors.append("spreads must be an array")
        spreads = []
    ids = []
    for idx, sp in enumerate(spreads, 1):
        if not isinstance(sp, dict):
            errors.append(f"spread #{idx} must be an object")
            continue
        sid = sp.get("id")
        if not isinstance(sid, str) or not sid.strip():
            errors.append(f"spread #{idx} is missing a string id")
            sid_label = f"#{idx}"
        else:
            ids.append(sid)
            sid_label = sid
        for side in ("left", "right"):
            if side not in sp:
                errors.append(f"spread {sid_label} is missing '{side}'")
            else:
                add_file(sp[side], f"spread {sid_label} {side}")

    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        errors.append(f"duplicate ids: {dup}")

    if a.expect_spreads and len(spreads) != a.expect_spreads:
        errors.append(f"spread count {len(spreads)} != expected {a.expect_spreads}")

    missing, wrong, unreadable = [], [], []
    for f, _label in files:
        p = os.path.abspath(os.path.join(pages_dir, f))
        if not _inside_dir(pages_dir, p):
            errors.append(f"page path escapes assets/pages: {f}")
            continue
        if not os.path.exists(p):
            missing.append(f)
            continue
        try:
            with Image.open(p) as im:
                if im.size != (pw, ph):
                    wrong.append(f"{f} {im.size}")
        except OSError as exc:
            unreadable.append(f"{f}: {exc}")

    print(f"book: {root}")
    print(f"spreads: {len(spreads)}  page files: {len(files)}  required page size: {pw}x{ph}")
    if missing:
        print("missing:", *missing, sep="\n  ")
    if wrong:
        print("wrong size:", *wrong, sep="\n  ")
    if unreadable:
        print("unreadable:", *unreadable, sep="\n  ")
    if errors:
        print("structure issues:", *errors, sep="\n  ")
    if missing or wrong or unreadable or errors:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()