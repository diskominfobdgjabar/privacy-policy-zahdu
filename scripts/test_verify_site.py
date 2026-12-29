#!/usr/bin/env python3
"""Negative mutation self-tests proving scripts/verify_site.py rejects broken inputs.

Covers NH-01..05, REQ-001..006, CON-001..004, and AC-001..007.
"""

from __future__ import annotations

import functools
import http.server
import shutil
import sys
import tempfile
import threading
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import verify_site


class VerifySiteMutationTests(unittest.TestCase):
    """Copies the live site into a temp workspace and injects isolated defects."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.site_root = Path(self._tmp.name)
        shutil.copy2(REPO_ROOT / "index.html", self.site_root / "index.html")
        shutil.copy2(REPO_ROOT / "account-deletion.html", self.site_root / "account-deletion.html")
        shutil.copytree(REPO_ROOT / "assets", self.site_root / "assets")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _run_verifier(self, extra_args: list[str] | None = None) -> tuple[int, list[str]]:
        pages = tuple(extra_args) if extra_args else verify_site.DEFAULT_PAGES
        errors = verify_site.verify_site(self.site_root, pages)
        return (1 if errors else 0), errors

    def test_clean_site_passes(self) -> None:
        code, errors = self._run_verifier()
        self.assertEqual(code, 0, f"Expected untouched site to pass, got: {errors}")

    def test_phase1_single_page_flag_and_empty_index_fails_default(self) -> None:
        (self.site_root / "index.html").write_bytes(b"")
        code_phase1, errors_phase1 = self._run_verifier(["account-deletion.html"])
        self.assertEqual(code_phase1, 0, f"Phase 1 single-page check failed: {errors_phase1}")

        code_default, errors_default = self._run_verifier()
        self.assertEqual(code_default, 1)
        self.assertTrue(any("empty (0 bytes)" in e for e in errors_default), errors_default)

    def test_rejects_root_absolute_path_nh01(self) -> None:
        path = self.site_root / "index.html"
        path.write_text(
            path.read_text(encoding="utf-8").replace("./assets/styles.css", "/assets/styles.css"),
            encoding="utf-8",
        )
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("root-absolute" in e for e in errors), errors)

    def test_rejects_external_cdn_link_nh02(self) -> None:
        path = self.site_root / "account-deletion.html"
        path.write_text(
            path.read_text(encoding="utf-8").replace(
                "</head>",
                '<link rel="stylesheet" href="https://cdn.example.com/bootstrap.min.css" /></head>',
            ),
            encoding="utf-8",
        )
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("external <link" in e for e in errors), errors)

    def test_rejects_script_tag_nh02(self) -> None:
        path = self.site_root / "index.html"
        path.write_text(
            path.read_text(encoding="utf-8").replace("</body>", "<script>void 0;</script></body>"),
            encoding="utf-8",
        )
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("<script>" in e for e in errors), errors)

    def test_rejects_css_external_import_and_url_nh02(self) -> None:
        css = self.site_root / "assets" / "styles.css"
        original = css.read_text(encoding="utf-8")

        css.write_text('@import url("https://fonts.googleapis.com/css2?family=Inter");\n' + original, encoding="utf-8")
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("external CDN reference forbidden in CSS" in e for e in errors), errors)

        css.write_text(original + "\nbody { background: url(https://cdn.example.com/bg.png); }\n", encoding="utf-8")
        code2, errors2 = self._run_verifier()
        self.assertEqual(code2, 1)
        self.assertTrue(any("external CDN reference forbidden in CSS" in e for e in errors2), errors2)

    def test_rejects_forbidden_legacy_strings_nh03(self) -> None:
        for bad_token in ("Mapbox", "Halo Bandung", "Firebase", "support@codelite.id"):
            with self.subTest(bad_token=bad_token):
                self.tearDown()
                self.setUp()
                path = self.site_root / "index.html"
                path.write_text(
                    path.read_text(encoding="utf-8").replace("Your Consent", f"Your Consent {bad_token}"),
                    encoding="utf-8",
                )
                code, errors = self._run_verifier()
                self.assertEqual(code, 1, f"Expected verifier to reject {bad_token!r}")
                self.assertTrue(any("forbidden" in e.lower() for e in errors), errors)

    def test_rejects_removed_visible_plain_text_email_nh04(self) -> None:
        path = self.site_root / "account-deletion.html"
        text = path.read_text(encoding="utf-8")
        # Remove visible email text while leaving mailto: href attributes intact
        mutated = text.replace(">android@diskominfo.bandung.go.id<", ">Email Support<")
        path.write_text(mutated, encoding="utf-8")
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("android@diskominfo.bandung.go.id" in e for e in errors), errors)

    def test_rejects_missing_img_width_or_alt_nh05(self) -> None:
        path = self.site_root / "index.html"
        original = path.read_text(encoding="utf-8")

        path.write_text(original.replace('width="87"', ""), encoding="utf-8")
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("width/height" in e for e in errors), errors)

        path.write_text(original.replace('alt="Diskominfo Kota Bandung emblem"', 'alt=""'), encoding="utf-8")
        code2, errors2 = self._run_verifier()
        self.assertEqual(code2, 1)
        self.assertTrue(any("alt" in e for e in errors2), errors2)

    def test_rejects_oversized_png_over_200kb_nh05(self) -> None:
        (self.site_root / "assets" / "diskominfo_kota.png").write_bytes(b"\x89PNG\r\n\x1a\n" + b"0" * 210_000)
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("exceeds" in e and "budget" in e for e in errors), errors)

    def test_rejects_missing_noopener_noreferrer(self) -> None:
        path = self.site_root / "index.html"
        path.write_text(
            path.read_text(encoding="utf-8").replace('rel="noopener noreferrer"', 'rel="external"'),
            encoding="utf-8",
        )
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("noopener noreferrer" in e for e in errors), errors)

    def test_rejects_missing_req006_metadata(self) -> None:
        for snippet, expected_msg in (
            ('name="description"', 'name="description"'),
            ('property="og:title"', 'property="og:title"'),
            ('property="og:description"', 'property="og:description"'),
            ('rel="icon"', 'rel="icon"'),
        ):
            with self.subTest(snippet=snippet):
                self.tearDown()
                self.setUp()
                path = self.site_root / "account-deletion.html"
                path.write_text(
                    path.read_text(encoding="utf-8").replace(snippet, 'data-removed="1"'),
                    encoding="utf-8",
                )
                code, errors = self._run_verifier()
                self.assertEqual(code, 1)
                self.assertTrue(any(expected_msg in e for e in errors), errors)

    def test_rejects_skipped_heading_and_missing_skip_link(self) -> None:
        path = self.site_root / "account-deletion.html"
        original = path.read_text(encoding="utf-8")

        path.write_text(
            original.replace("<h2 id=\"how-to-request-heading\">", "<h3 id=\"how-to-request-heading\">").replace(
                "How to Request Account Deletion</h2>", "How to Request Account Deletion</h3>"
            ),
            encoding="utf-8",
        )
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("heading hierarchy skips level" in e for e in errors), errors)

        path.write_text(
            original.replace('<a class="skip-link" href="#main-content">Skip to main content</a>', ""),
            encoding="utf-8",
        )
        code2, errors2 = self._run_verifier()
        self.assertEqual(code2, 1)
        self.assertTrue(any("skip-link" in e for e in errors2), errors2)

    def test_live_mode_normalizes_trailing_slash_and_checks_titles(self) -> None:
        subpath_root = self.site_root / "serve" / "privacy-policy-zahdu"
        subpath_root.mkdir(parents=True)
        shutil.copy2(self.site_root / "index.html", subpath_root / "index.html")
        shutil.copy2(self.site_root / "account-deletion.html", subpath_root / "account-deletion.html")

        class QuietHandler(http.server.SimpleHTTPRequestHandler):
            def log_message(self, _fmt: str, *args: object) -> None:
                return

        handler = functools.partial(QuietHandler, directory=str(self.site_root / "serve"))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_address[1]
            # Works identically with and without trailing slash
            self.assertEqual(verify_site.verify_live_site(f"http://127.0.0.1:{port}/privacy-policy-zahdu"), [])
            self.assertEqual(verify_site.verify_live_site(f"http://127.0.0.1:{port}/privacy-policy-zahdu/"), [])
            # Missing path returns HTTP 404 errors
            missing_errors = verify_site.verify_live_site(f"http://127.0.0.1:{port}/nonexistent")
            self.assertEqual(len(missing_errors), 2)
            self.assertTrue(all("HTTP 404" in e for e in missing_errors), missing_errors)
            # Wrong <title> is rejected
            bad_root = self.site_root / "serve" / "wrong-title"
            bad_root.mkdir()
            (bad_root / "index.html").write_text("<html><head><title>Wrong App</title></head></html>", encoding="utf-8")
            (bad_root / "account-deletion.html").write_text(
                "<html><head><title>Wrong Deletion</title></head></html>", encoding="utf-8"
            )
            title_errors = verify_site.verify_live_site(f"http://127.0.0.1:{port}/wrong-title")
            self.assertEqual(len(title_errors), 2)
            self.assertTrue(all("expected title" in e for e in title_errors), title_errors)
        finally:
            server.shutdown()
            server.server_close()

    def test_live_mode_rejects_non_http_schemes_and_invalid_urls(self) -> None:
        for bad_url in (
            f"file://{self.site_root.as_posix()}",
            "ftp://example.com/privacy-policy-zahdu",
            "data:text/html,<title>x</title>",
            "diskominfobdgjabar.github.io/privacy-policy-zahdu",
            "not-a-url",
        ):
            with self.subTest(bad_url=bad_url):
                errors = verify_site.verify_live_site(bad_url)
                self.assertEqual(len(errors), 1)
                self.assertIn("http:// or https://", errors[0])
        self.assertEqual(verify_site.main(["--live", "file:///etc/passwd"]), 1)

    def test_rejects_css_comment_bypass_in_url(self) -> None:
        css = self.site_root / "assets" / "styles.css"
        css.write_text(
            css.read_text(encoding="utf-8") + "\nbody { background: url(/*x*/https://cdn.evil.test/bg.png); }\n",
            encoding="utf-8",
        )
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("external CDN reference forbidden in CSS" in e for e in errors), errors)

    def test_rejects_mailto_blind_spots(self) -> None:
        # 1. Zero mailto anchors
        path = self.site_root / "account-deletion.html"
        original = path.read_text(encoding="utf-8")
        no_mailto = original.replace('href="mailto:android@diskominfo.bandung.go.id?subject=Account%20Deletion%20Request%20-%20Zahdu"', 'href="#how-to-request"')
        no_mailto = no_mailto.replace('href="mailto:android@diskominfo.bandung.go.id"', 'href="#need-help"')
        path.write_text(no_mailto, encoding="utf-8")
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("missing official mailto:" in e for e in errors), errors)

        # 2. Empty ?subject=
        path.write_text(
            original.replace("?subject=Account%20Deletion%20Request%20-%20Zahdu", "?subject="),
            encoding="utf-8",
        )
        code2, errors2 = self._run_verifier()
        self.assertEqual(code2, 1)
        self.assertTrue(any("non-empty" in e for e in errors2), errors2)

        # 3. '+' encoded space in mailto query (RFC 6068 violation)
        path.write_text(
            original.replace("Account%20Deletion%20Request%20-%20Zahdu", "Account+Deletion+Request+-+Zahdu"),
            encoding="utf-8",
        )
        code3, errors3 = self._run_verifier()
        self.assertEqual(code3, 1)
        self.assertTrue(any("'%20' instead of '+'" in e for e in errors3), errors3)

    def test_rejects_broken_fragment_missing_charset_viewport_and_nested_aside(self) -> None:
        path = self.site_root / "account-deletion.html"
        original = path.read_text(encoding="utf-8")

        path.write_text(original.replace('id="main-content"', ""), encoding="utf-8")
        code, errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("broken in-page anchor target '#main-content'" in e for e in errors), errors)

        path.write_text(original.replace('<meta charset="utf-8" />', ""), encoding="utf-8")
        code2, errors2 = self._run_verifier()
        self.assertEqual(code2, 1)
        self.assertTrue(any('charset="utf-8"' in e for e in errors2), errors2)

        path.write_text(original.replace('name="viewport"', 'data-removed="1"'), encoding="utf-8")
        code3, errors3 = self._run_verifier()
        self.assertEqual(code3, 1)
        self.assertTrue(any('name="viewport"' in e for e in errors3), errors3)

        # Nested <aside> inside <header>
        idx = self.site_root / "index.html"
        idx_orig = idx.read_text(encoding="utf-8")
        idx.write_text(
            idx_orig.replace('<div class="hero hero-split">', '<header class="hero hero-split">').replace(
                "        </aside>\n      </div>", "        </aside>\n      </header>"
            ).replace("<header class=\"card span-8\">", "<div class=\"card span-8\">").replace(
                "        </header>\n\n        <aside", "        </div>\n\n        <aside"
            ),
            encoding="utf-8",
        )
        code4, errors4 = self._run_verifier()
        self.assertEqual(code4, 1)
        self.assertTrue(any("must not be nested inside <header>" in e for e in errors4), errors4)

    def test_rejects_pages_traversal_and_relative_target_blank_without_rel(self) -> None:
        errors = verify_site.verify_site(self.site_root, ("../outside.html",))
        self.assertTrue(any("escapes repository root" in e for e in errors), errors)

        path = self.site_root / "account-deletion.html"
        path.write_text(
            path.read_text(encoding="utf-8").replace(
                '<a class="btn btn-secondary" href="./index.html"',
                '<a class="btn btn-secondary" href="./index.html" target="_blank"',
            ),
            encoding="utf-8",
        )
        code, rel_errors = self._run_verifier()
        self.assertEqual(code, 1)
        self.assertTrue(any("noopener noreferrer" in e for e in rel_errors), rel_errors)


if __name__ == "__main__":
    unittest.main()
