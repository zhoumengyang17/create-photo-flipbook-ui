# -*- coding: utf-8 -*-
"""Synthetic, cross-platform tests for the photobook skill repository."""
from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_CORE = ROOT / "create-photo-flipbook-ui" / "scripts"
SCRIPTS_ZINE = ROOT / "photo-zine-flipbook" / "scripts"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_script(script: Path, *args, cwd=None, env=None):
    return subprocess.run(
        [sys.executable, str(script), *map(str, args)],
        cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )


class RepoLayoutTests(unittest.TestCase):
    def test_skill_frontmatter(self):
        for folder, name in (("create-photo-flipbook-ui", "create-photo-flipbook-ui"),
                             ("photo-zine-flipbook", "photo-zine-flipbook")):
            text = (ROOT / folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), folder)
            front = text.split("---", 2)[1]
            self.assertRegex(front, rf"(?m)^name:\s*{re.escape(name)}\s*$")
            self.assertRegex(front, r"(?m)^license:\s*MIT\s*$")
            self.assertIn("description:", front)

    def test_marketplace_version_and_skills(self):
        manifest = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["metadata"]["version"], "1.0.0.2")
        plugin = manifest["plugins"][0]
        self.assertEqual(plugin["name"], "create-photo-flipbook-ui")
        self.assertEqual(plugin["skills"], ["./create-photo-flipbook-ui", "./photo-zine-flipbook"])
        for skill in plugin["skills"]:
            self.assertTrue((ROOT / skill / "SKILL.md").is_file(), skill)

    def test_required_community_files(self):
        required = [
            "CHANGELOG.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md",
            ".github/workflows/ci.yml", ".github/pull_request_template.md",
            ".github/ISSUE_TEMPLATE/config.yml", ".github/ISSUE_TEMPLATE/bug_report.yml",
            ".github/ISSUE_TEMPLATE/feature_request.yml",
            "examples/README.md", "examples/sample_book_data.js",
            "create-photo-flipbook-ui/LOCAL-ENV.md",
        ]
        for rel in required:
            path = ROOT / rel
            self.assertTrue(path.is_file(), rel)
            self.assertGreater(path.stat().st_size, 0, rel)
        for readme in ("README.md", "README.zh-CN.md"):
            text = (ROOT / readme).read_text(encoding="utf-8")
            self.assertIn("actions/workflows/ci.yml/badge.svg", text)
            self.assertIn("v2026-11-29.2", text)
            self.assertIn("CHANGELOG.md", text)
            self.assertIn("CONTRIBUTING.md", text)

    def test_no_personal_paths_outside_historical_records(self):
        forbidden = [
            "sandbox_" + "runtime",
            "WinGet\\" + "Packages",
            "Users\\" + "zmy",
            "Gyan." + "FFmpeg",
        ]
        scanned = []
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            rel = path.relative_to(ROOT)
            parts = set(rel.parts)
            if parts & {".git", "project-records", "__pycache__"}:
                continue
            if rel.as_posix() == "docs/index.html" or "assets/vendor" in rel.as_posix() or "assets/fonts" in rel.as_posix():
                continue
            if path.suffix.lower() not in {".md", ".py", ".ps1", ".yml", ".yaml", ".json", ".txt", ".html", ".js", ".css"}:
                continue
            if path.stat().st_size > 2_000_000:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            scanned.append(str(rel))
            hits = [p for p in forbidden if p in text]
            self.assertEqual(hits, [], f"{rel}: {hits}")
        self.assertTrue(any(name.endswith("LOCAL-ENV.md") for name in scanned))

    def test_python_sources_compile(self):
        import ast
        checked = 0
        for base in (SCRIPTS_CORE, SCRIPTS_ZINE, ROOT / "tests"):
            for path in base.rglob("*.py"):
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
                checked += 1
        self.assertGreaterEqual(checked, 6)

    def test_serve_book_ps1_checks(self):
        text = (SCRIPTS_ZINE / "serve_book.ps1").read_text(encoding="utf-8-sig")
        self.assertIn("Mandatory", text)
        self.assertIn("$rootPrefix", text)
        self.assertIn("$full.StartsWith($rootPrefix", text)
        self.assertNotIn(".StartsWith($rootFull,", text)
        self.assertIn("TrimEnd", text)

    def test_bundled_javascript_syntax(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not installed")
        book_dir = ROOT / "create-photo-flipbook-ui" / "assets" / "3d-book"
        for name in ("book.js", "book-data.js"):
            result = subprocess.run([node, "--check", str(book_dir / name)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, f"{name}: {result.stderr}")

    def test_example_book_data_parses(self):
        verify = load_module(SCRIPTS_ZINE / "verify_book.py", "verify_book_example")
        data = verify.load_book_data(ROOT / "examples" / "sample_book_data.js")
        self.assertEqual(data["id"], "sample-book")
        self.assertEqual(len(data["spreads"]), 1)
        self.assertEqual(data["frontCover"]["file"], "cover-right.png")


class ToolTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _make_images(self, directory: Path, names, size=(64, 48)):
        directory.mkdir(parents=True, exist_ok=True)
        out = []
        for i, name in enumerate(names):
            path = directory / name
            Image.new("RGB", size, (40 + i * 60, 80, 120)).save(path)
            out.append(path)
        return out

    # ---- make_contact_sheet.py ----

    def test_make_contact_sheet_output_and_columns(self):
        mod = load_module(SCRIPTS_CORE / "make_contact_sheet.py", "make_contact_sheet_mod")
        images = self._make_images(self.tmp / "imgs", ["a.jpg", "b.png", "c.webp"])
        out = mod.make_contact_sheet(images, self.tmp / "out" / "sheet.jpg", columns=2)
        self.assertTrue(out.is_file())
        with Image.open(out) as im:
            self.assertEqual(im.size, (768, 672))
        with self.assertRaises(ValueError):
            mod.make_contact_sheet([], self.tmp / "x.jpg")
        with self.assertRaises(ValueError):
            mod.make_contact_sheet(images, self.tmp / "x.jpg", columns=11)

    def test_make_contact_sheet_cli_errors_are_clean(self):
        missing = run_script(SCRIPTS_CORE / "make_contact_sheet.py", self.tmp / "missing.jpg", "-o", self.tmp / "o.jpg")
        self.assertEqual(missing.returncode, 2)
        self.assertIn("not found", missing.stderr.lower())
        self.assertNotIn("Traceback", missing.stderr)

        images = self._make_images(self.tmp / "imgs", ["a.jpg", "b.jpg", "c.jpg"])
        ok = run_script(SCRIPTS_CORE / "make_contact_sheet.py", *images, "-o", self.tmp / "cli" / "sheet.jpg", "--columns", "3")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertTrue((self.tmp / "cli" / "sheet.jpg").is_file())

    # ---- verify_book.py ----

    def _write_book(self, root: Path, *, duplicate=False, size=(10, 12), missing=False, escape=False, malformed=False):
        pages = root / "assets" / "pages"
        pages.mkdir(parents=True, exist_ok=True)
        for name in ("cover-right.png", "cover-left.png", "s01-left.png", "s01-right.png"):
            Image.new("RGB", size, (200, 190, 170)).save(pages / name)
        if missing:
            (pages / "s01-right.png").unlink()
        second_id = "s01" if duplicate else "s02"
        left_file = "../outside.png" if escape else "s01-left.png"
        if escape:
            Image.new("RGB", size, (1, 2, 3)).save(root / "assets" / "outside.png")
        if malformed:
            text = "window.PHOTOBOOK = {\n  id: 'broken',\n  spreads: [\n"
        else:
            text = textwrap.dedent(f"""
                // JS-style literal: unquoted keys, comments, trailing commas, URL with //
                window.PHOTOBOOK = {{
                  id: 'sample',
                  title: "Sample https://example.com/a//b",
                  pageWidth: 10,
                  pageHeight: 12,
                  frontCover: {{ file: 'cover-right.png', alt: "front" }},
                  spreads: [
                    {{
                      id: 's01',
                      left: {{ file: '{left_file}', alt: 'left', }},
                      right: {{ file: 's01-right.png', alt: 'right' }},
                    }},
                    {{
                      id: '{second_id}',
                      left: {{ file: 's01-left.png', alt: 'left 2' }},
                      right: {{ file: 's01-right.png', alt: 'right 2' }},
                    }},
                  ],
                  backCover: {{ file: 'cover-left.png', alt: 'back' }},
                }};
            """)
        (root / "book-data.js").write_text(text, encoding="utf-8")

    def test_verify_book_js_literal_success(self):
        book = self.tmp / "book"
        self._write_book(book)
        verify = load_module(SCRIPTS_ZINE / "verify_book.py", "verify_book_mod")
        data = verify.load_book_data(book / "book-data.js")
        self.assertEqual(data["title"], "Sample https://example.com/a//b")
        self.assertEqual([s["id"] for s in data["spreads"]], ["s01", "s02"])
        result = run_script(SCRIPTS_ZINE / "verify_book.py", book, "--page", "10x12", "--expect-spreads", "2")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK", result.stdout)

    def test_verify_book_failures_are_reported(self):
        cases = {
            "duplicate": dict(duplicate=True),
            "wrong size": dict(size=(5, 5)),
            "missing": dict(missing=True),
            "escape": dict(escape=True),
            "malformed": dict(malformed=True),
        }
        expected = {
            "duplicate": "duplicate ids",
            "wrong size": "wrong size",
            "missing": "missing",
            "escape": "escapes assets/pages",
            "malformed": "parse error",
        }
        for name, kwargs in cases.items():
            with self.subTest(name=name):
                book = self.tmp / name.replace(" ", "_")
                self._write_book(book, **kwargs)
                result = run_script(SCRIPTS_ZINE / "verify_book.py", book, "--page", "10x12")
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Traceback", result.stderr + result.stdout)
                self.assertIn(expected[name], result.stdout + result.stderr)

    # ---- render_spreads.py ----

    def test_render_spreads_demo_and_font_fallback(self):
        empty_fonts = self.tmp / "no-fonts"
        empty_fonts.mkdir()
        env = os.environ.copy()
        env["PHOTOBOOK_FONT_DIR"] = str(empty_fonts)
        result = run_script(SCRIPTS_ZINE / "render_spreads.py", "--demo", self.tmp / "nested" / "demo.jpg", env=env)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        out = self.tmp / "nested" / "demo.jpg"
        self.assertTrue(out.is_file())
        with Image.open(out) as im:
            self.assertEqual(im.size, (1880, 1254))

    # ---- retouch_paper.py ----

    def test_retouch_paper_cli_and_validation(self):
        src = self.tmp / "src.png"
        im = Image.new("RGB", (120, 100), (232, 220, 202))
        for x in range(30, 70):
            for y in range(25, 55):
                im.putpixel((x, y), (40, 35, 30))
        im.save(src)
        out = self.tmp / "out" / "cleaned.png"
        result = run_script(SCRIPTS_ZINE / "retouch_paper.py", "--src", src, "--box", "20,20,80,60", "--out", out)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(out.is_file())
        with Image.open(out) as cleaned:
            pixel = cleaned.convert("RGB").getpixel((50, 40))
        self.assertGreater(sum(pixel), sum((40, 35, 30)))

        for bad_args, needle in (
            (("--box", "1,2,3"), "--box"),
            (("--box", "0,0,500,500"), "must satisfy"),
            (("--paper", "300,0,0"), "--paper"),
        ):
            with self.subTest(args=bad_args):
                cmd = ["--src", src, "--out", self.tmp / "bad.jpg"]
                if "--box" not in bad_args:
                    cmd += ["--box", "20,20,80,60"]
                cmd += bad_args
                bad = run_script(SCRIPTS_ZINE / "retouch_paper.py", *cmd)
                self.assertEqual(bad.returncode, 2)
                self.assertIn(needle, bad.stderr)
                self.assertNotIn("Traceback", bad.stderr)

    # ---- photo_library.py ----

    def test_index_lock_and_contention(self):
        mod = load_module(SCRIPTS_CORE / "photo_library.py", "photo_library_mod")
        collection = self.tmp / "collection"
        collection.mkdir()
        with mod.index_lock(collection):
            pass
        with mod.index_lock(collection):
            pass
        self.assertTrue((collection / ".index.lock").exists())

        helper = self.tmp / "hold_lock.py"
        signal_file = self.tmp / "locked.txt"
        helper.write_text(textwrap.dedent("""
            import sys, time
            from photo_library import index_lock
            collection, signal_file = sys.argv[1], sys.argv[2]
            with index_lock(collection):
                with open(signal_file, "w", encoding="utf-8") as fh:
                    fh.write("locked")
                time.sleep(15)
        """), encoding="utf-8")
        env = os.environ.copy()
        env["PYTHONPATH"] = str(SCRIPTS_CORE)
        proc = subprocess.Popen([sys.executable, str(helper), str(collection), str(signal_file)],
                                env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            deadline = time.time() + 10
            while time.time() < deadline and not signal_file.exists():
                if proc.poll() is not None:
                    out, err = proc.communicate()
                    self.fail(f"lock helper exited early: {out}\n{err}")
                time.sleep(0.05)
            self.assertTrue(signal_file.exists(), "lock helper did not acquire the lock")
            with self.assertRaises(RuntimeError):
                with mod.index_lock(collection):
                    pass
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            for stream in (proc.stdout, proc.stderr):
                if stream:
                    stream.close()

    def test_photo_library_cli_clean_errors(self):
        help_result = run_script(SCRIPTS_CORE / "photo_library.py", "--help")
        self.assertEqual(help_result.returncode, 0)
        no_engine = run_script(SCRIPTS_CORE / "photo_library.py", "doctor")
        self.assertEqual(no_engine.returncode, 2)
        self.assertIn("engine-dir", no_engine.stderr)
        self.assertNotIn("Traceback", no_engine.stderr)

        scan = load_module(SCRIPTS_CORE / "photo_library.py", "photo_library_scan")
        folder = self.tmp / "photos"
        self._make_images(folder / "sub", ["a.jpg", "b.jpg"])
        found = scan.scan(folder)
        self.assertEqual(len(found), 2)
        self.assertTrue(all(Path(p).is_absolute() for p in found))

        # A relative/non-resolved folder argument must resolve to the same root;
        # short Windows temp paths (RUNNER~1) previously caused scan() to return {}.
        old_cwd = os.getcwd()
        try:
            os.chdir(self.tmp)
            relative_found = scan.scan(Path("photos"))
        finally:
            os.chdir(old_cwd)
        self.assertEqual(set(relative_found), set(found))
        with self.assertRaises(ValueError):
            scan.scan(self.tmp / "does-not-exist")


if __name__ == "__main__":
    unittest.main()