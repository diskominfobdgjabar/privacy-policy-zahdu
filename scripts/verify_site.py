#!/usr/bin/env python3
"""Static compliance verifier for the ZAHDU Privacy Policy & Account Deletion site.

Pure Python standard library (zero external dependencies). Enforces REQ-001..006
and CON-001..004 from docs/spec/zahdu-privacy-account-deletion-spec.md.
"""

from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, unquote, urlparse
from urllib.request import Request, urlopen

MAX_PAGE_PAYLOAD_BYTES = 204_800  # 200 KiB ceiling (CON-001)
MAX_LIVE_RESPONSE_BYTES = 1_048_576  # 1 MiB response cap for --live (CWE-400)
DEFAULT_PAGES = ("index.html", "account-deletion.html")
OFFICIAL_EMAIL = "android@diskominfo.bandung.go.id"
PLAY_STORE_URL = "https://play.google.com/store/apps/details?id=id.codelite.zahdu"
EXTERNAL_URL_PREFIXES = ("http://", "https://", "//")
CSS_COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)
CSS_EXTERNAL_REF_RE = re.compile(
    r"""(?:@import\s+(?:url\()?['"]?\s*(?:https?:|//)|url\(\s*['"]?\s*(?:https?:|//))""",
    re.IGNORECASE,
)

EXPECTED_TITLES: Dict[str, str] = {
    "index.html": "Privacy Policy for Zahdu",
    "account-deletion.html": "Account Deletion Request for Zahdu",
}

REQUIRED_CROSS_LINKS: Dict[str, str] = {
    "index.html": "./account-deletion.html",
    "account-deletion.html": "./index.html",
}

COMMON_REQUIRED_TEXT: Tuple[str, ...] = (
    "Zahdu",
    "id.codelite.zahdu",
    "Diskominfo Kota Bandung",
    "Sistem Informasi Pelayanan Pemakaman",
    "SIMPELMAN",
    OFFICIAL_EMAIL,
    "Account Deletion Request - Zahdu",
    "14 business days",
)

PAGE_REQUIRED_TEXT: Dict[str, Tuple[str, ...]] = {
    "index.html": (
        "Approximate location",
        "Camera",
        "encrypted in transit",
        "No data shared with third parties",
        "2026-12-29",
    ),
    "account-deletion.html": (
        "Processing Time",
        "What Will Be Deleted",
        "What May Be Retained",
    ),
}

FORBIDDEN_SUBSTRINGS: Tuple[str, ...] = (
    "Halo Bandung",
    "Si Epon",
    "BWM",
    "Firebase",
    "Fabric",
    "Mapbox",
    "gesit",
    "hubungi-kami",
)

FORBIDDEN_REGEXES: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("legacy vendor email (@codelite.id)", re.compile(r"@codelite\.id\b", re.IGNORECASE)),
)


class SiteHTMLInspector(HTMLParser):
    """Collects structural tags, links, metadata, images, and visible text from HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.html_lang: Optional[str] = None
        self.title_parts: List[str] = []
        self._in_title = False
        self._in_ignored_text = False
        self.visible_text_parts: List[str] = []
        self.h1_count = 0
        self.headings: List[int] = []
        self.landmarks: List[str] = []
        self.scripts: List[Dict[str, Optional[str]]] = []
        self.style_tags = 0
        self.inline_style_tags: List[str] = []
        self.inline_event_handlers: List[str] = []
        self.links: List[Dict[str, Optional[str]]] = []
        self.anchors: List[Dict[str, Optional[str]]] = []
        self.images: List[Dict[str, Optional[str]]] = []
        self.meta_by_name: Dict[str, str] = {}
        self.meta_by_property: Dict[str, str] = {}
        self.meta_charset: Optional[str] = None
        self.element_ids: set[str] = set()
        self.header_depth = 0
        self.aside_in_header = False
        self.has_doctype = False
        self.first_focusable_tag: Optional[Tuple[str, Dict[str, Optional[str]]]] = None

    def handle_decl(self, decl: str) -> None:
        if decl.strip().lower() == "doctype html":
            self.has_doctype = True

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        attr_map = {k.lower(): v for k, v in attrs}

        elem_id = (attr_map.get("id") or "").strip()
        if elem_id:
            self.element_ids.add(elem_id)

        if "style" in attr_map:
            self.inline_style_tags.append(tag)
        for key in attr_map:
            if key.startswith("on"):
                self.inline_event_handlers.append(f"{tag}[{key}]")

        if tag == "html":
            self.html_lang = attr_map.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "script":
            self.scripts.append(attr_map)
            self._in_ignored_text = True
        elif tag == "style":
            self.style_tags += 1
            self._in_ignored_text = True
        elif tag == "meta":
            if attr_map.get("charset"):
                self.meta_charset = (attr_map.get("charset") or "").strip().lower()
            content = (attr_map.get("content") or "").strip()
            if attr_map.get("name"):
                self.meta_by_name[attr_map["name"].lower()] = content
            if attr_map.get("property"):
                self.meta_by_property[attr_map["property"].lower()] = content
        elif tag == "link":
            self.links.append(attr_map)
        elif tag == "a":
            self.anchors.append(attr_map)
            if self.first_focusable_tag is None and attr_map.get("href") is not None:
                self.first_focusable_tag = (tag, attr_map)
        elif tag in ("button", "input", "select", "textarea"):
            if self.first_focusable_tag is None:
                self.first_focusable_tag = (tag, attr_map)
        elif tag == "img":
            self.images.append(attr_map)
        elif tag in ("header", "main", "footer", "nav", "aside"):
            self.landmarks.append(tag)
            if tag == "header":
                self.header_depth += 1
            elif tag == "aside" and self.header_depth > 0:
                self.aside_in_header = True
        elif re.fullmatch(r"h[1-6]", tag):
            level = int(tag[1])
            self.headings.append(level)
            if level == 1:
                self.h1_count += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        elif tag in ("script", "style"):
            self._in_ignored_text = False
        elif tag == "header" and self.header_depth > 0:
            self.header_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_parts.append(data)
        elif not self._in_ignored_text:
            self.visible_text_parts.append(data)

    @property
    def title(self) -> str:
        return "".join(self.title_parts).strip()

    @property
    def visible_text(self) -> str:
        return " ".join("".join(self.visible_text_parts).split())


def is_external_url(value: str) -> bool:
    return value.lower().startswith(EXTERNAL_URL_PREFIXES)


def resolve_relative_asset(root: Path, page_path: Path, ref: str) -> Tuple[Optional[Path], Optional[str]]:
    """Validate that an internal path is strictly relative (./) and exists on disk."""
    if ref.startswith("/"):
        return None, f"root-absolute internal path forbidden (CON-004): '{ref}'"
    if not ref.startswith("./"):
        return None, f"internal path must start with './' (CON-004): '{ref}'"
    clean_ref = ref.split("#", 1)[0].split("?", 1)[0]
    target = (page_path.parent / clean_ref).resolve()
    try:
        target.relative_to(root.resolve())
    except ValueError:
        return None, f"path escapes repository root: '{ref}'"
    if not target.is_file():
        return None, f"referenced local file does not exist: '{ref}'"
    return target, None


def verify_css_file(css_path: Path) -> List[str]:
    """Ensure stylesheet has zero external CDN references (even around comments) and required WCAG rules."""
    errors: List[str] = []
    if not css_path.is_file():
        return [f"Missing stylesheet: {css_path}"]
    content = css_path.read_text(encoding="utf-8")
    cleaned = CSS_COMMENT_RE.sub("", content)
    matches = CSS_EXTERNAL_REF_RE.findall(cleaned)
    if matches:
        errors.append(
            f"{css_path.name}: external CDN reference forbidden in CSS (CON-001): {matches[0]!r}"
        )
    for required_css in (
        ":focus-visible",
        "min-height: 44px",
        "overflow-wrap: anywhere",
        "prefers-reduced-motion: reduce",
    ):
        if required_css not in content:
            errors.append(f"{css_path.name}: missing required accessibility rule {required_css!r} (CON-002)")
    return errors


def verify_head_metadata(page_name: str, inspector: SiteHTMLInspector) -> List[str]:
    """Validate doctype, language, title, charset, viewport, and Open Graph metadata (REQ-006)."""
    errors: List[str] = []
    if not inspector.has_doctype:
        errors.append(f"{page_name}: missing <!doctype html> declaration")

    if inspector.html_lang != "en":
        errors.append(f"{page_name}: expected <html lang=\"en\">, got {inspector.html_lang!r}")

    if not inspector.title:
        errors.append(f"{page_name}: missing or empty <title>")
    elif page_name in EXPECTED_TITLES and inspector.title != EXPECTED_TITLES[page_name]:
        errors.append(
            f"{page_name}: expected title {EXPECTED_TITLES[page_name]!r}, got {inspector.title!r}"
        )

    if inspector.meta_charset != "utf-8":
        errors.append(f"{page_name}: missing <meta charset=\"utf-8\"> (REQ-006)")

    if not inspector.meta_by_name.get("viewport"):
        errors.append(f"{page_name}: missing <meta name=\"viewport\"> (REQ-006)")

    if not inspector.meta_by_name.get("description"):
        errors.append(f"{page_name}: missing <meta name=\"description\"> (REQ-006)")

    if not inspector.meta_by_property.get("og:title"):
        errors.append(f"{page_name}: missing <meta property=\"og:title\"> (REQ-006)")

    if not inspector.meta_by_property.get("og:description"):
        errors.append(f"{page_name}: missing <meta property=\"og:description\"> (REQ-006)")

    return errors


def verify_links_and_assets(
    root: Path, page_path: Path, page_name: str, inspector: SiteHTMLInspector, referenced_assets: Dict[Path, int]
) -> List[str]:
    """Validate <link> tags, zero-CDN CSS, and local favicon presence (REQ-005, REQ-006, CON-001)."""
    errors: List[str] = []
    has_favicon = False
    has_stylesheet = False

    for link in inspector.links:
        rel = (link.get("rel") or "").lower()
        href = (link.get("href") or "").strip()
        if not href:
            errors.append(f"{page_name}: <link rel={rel!r}> missing href")
            continue
        if is_external_url(href):
            errors.append(f"{page_name}: external <link rel={rel!r}> forbidden (CON-001): '{href}'")
            continue
        target, err = resolve_relative_asset(root, page_path, href)
        if err:
            errors.append(f"{page_name}: {err}")
            continue
        assert target is not None
        referenced_assets[target] = target.stat().st_size
        if "stylesheet" in rel:
            has_stylesheet = True
            errors.extend(verify_css_file(target))
        if "icon" in rel:
            has_favicon = True

    if not has_stylesheet:
        errors.append(f"{page_name}: missing local stylesheet <link rel=\"stylesheet\">")

    if not has_favicon:
        errors.append(f"{page_name}: missing local favicon <link rel=\"icon\"> (REQ-006)")

    return errors


def verify_images(
    root: Path, page_path: Path, page_name: str, inspector: SiteHTMLInspector, referenced_assets: Dict[Path, int]
) -> List[str]:
    """Validate local image resolution, alt text, and proportional intrinsic dimensions (CON-001, CON-003)."""
    errors: List[str] = []
    for img in inspector.images:
        src = (img.get("src") or "").strip()
        if not src:
            errors.append(f"{page_name}: <img> missing src")
            continue
        if is_external_url(src):
            errors.append(f"{page_name}: external <img> src forbidden (CON-001): '{src}'")
            continue
        target, err = resolve_relative_asset(root, page_path, src)
        if err:
            errors.append(f"{page_name}: {err}")
        elif target is not None:
            referenced_assets[target] = target.stat().st_size

        if not (img.get("alt") or "").strip():
            errors.append(f"{page_name}: <img> '{src}' missing descriptive alt attribute")
        if not (img.get("width") or "").strip() or not (img.get("height") or "").strip():
            errors.append(f"{page_name}: <img> '{src}' missing explicit width/height (CON-003)")
        elif src == "./assets/diskominfo_kota.png" and (
            img.get("width") != "87" or img.get("height") != "72"
        ):
            errors.append(
                f"{page_name}: emblem '{src}' must use proportional width=\"87\" height=\"72\" (AC-005)"
            )
    return errors


def verify_anchors(
    root: Path, page_path: Path, page_name: str, inspector: SiteHTMLInspector
) -> List[str]:
    """Validate internal/external links, #fragment targets, target=\"_blank\" rel, and mailto: links."""
    errors: List[str] = []
    anchor_hrefs: List[str] = []
    mailto_count = 0

    for anchor in inspector.anchors:
        href = (anchor.get("href") or "").strip()
        if not href:
            errors.append(f"{page_name}: <a> missing href")
            continue
        anchor_hrefs.append(href)
        if href.lower().startswith("javascript:"):
            errors.append(f"{page_name}: javascript: URI forbidden (CON-003)")
            continue
        if (anchor.get("target") or "").lower() == "_blank":
            rel_tokens = set((anchor.get("rel") or "").lower().split())
            if not {"noopener", "noreferrer"}.issubset(rel_tokens):
                errors.append(
                    f"{page_name}: target=\"_blank\" link '{href}' missing rel=\"noopener noreferrer\" (CON-003)"
                )
        if href.startswith("#"):
            target_id = href[1:]
            if target_id and target_id not in inspector.element_ids:
                errors.append(f"{page_name}: broken in-page anchor target '{href}' (CON-002)")
            continue
        if href.lower().startswith("mailto:"):
            mailto_count += 1
            errors.extend(verify_mailto_href(page_name, href))
            continue
        if is_external_url(href):
            continue
        _, err = resolve_relative_asset(root, page_path, href)
        if err:
            errors.append(f"{page_name}: {err}")

    if mailto_count == 0:
        errors.append(f"{page_name}: missing official mailto: link (REQ-004)")

    expected_cross = REQUIRED_CROSS_LINKS.get(page_name)
    if expected_cross and expected_cross not in anchor_hrefs:
        errors.append(f"{page_name}: missing bidirectional cross-link '{expected_cross}' (REQ-004)")

    if PLAY_STORE_URL not in anchor_hrefs:
        errors.append(f"{page_name}: missing exact Google Play Store URL '{PLAY_STORE_URL}' (REQ-004)")

    return errors


def verify_html_page(root: Path, page_name: str) -> List[str]:
    """Run structural, metadata, asset, link, security, and payload checks on one HTML page."""
    root_resolved = root.resolve()
    page_path = (root / page_name).resolve()
    try:
        page_path.relative_to(root_resolved)
    except ValueError:
        return [f"{page_name}: page path escapes repository root"]

    if not page_path.is_file():
        return [f"{page_name}: file does not exist"]

    raw_bytes = page_path.read_bytes()
    if len(raw_bytes) == 0:
        return [f"{page_name}: file is empty (0 bytes)"]

    html_text = raw_bytes.decode("utf-8")
    inspector = SiteHTMLInspector()
    inspector.feed(html_text)
    inspector.close()

    errors: List[str] = []
    errors.extend(verify_head_metadata(page_name, inspector))

    if inspector.h1_count != 1:
        errors.append(f"{page_name}: expected exactly 1 <h1>, found {inspector.h1_count}")

    errors.extend(verify_accessibility_structure(page_name, inspector))

    if inspector.scripts:
        errors.append(f"{page_name}: <script> tags are forbidden (CON-001/CON-003)")
    if inspector.style_tags > 0:
        errors.append(f"{page_name}: inline <style> blocks forbidden; use ./assets/styles.css")
    if inspector.inline_style_tags:
        errors.append(f"{page_name}: inline style=\"...\" attributes forbidden on {inspector.inline_style_tags}")
    if inspector.inline_event_handlers:
        errors.append(f"{page_name}: inline event handlers forbidden: {inspector.inline_event_handlers}")

    referenced_assets: Dict[Path, int] = {page_path: len(raw_bytes)}
    errors.extend(verify_links_and_assets(root, page_path, page_name, inspector, referenced_assets))
    errors.extend(verify_images(root, page_path, page_name, inspector, referenced_assets))
    errors.extend(verify_anchors(root, page_path, page_name, inspector))
    errors.extend(verify_content_parity(page_name, html_text, inspector.visible_text))

    total_payload = sum(referenced_assets.values())
    if total_payload > MAX_PAGE_PAYLOAD_BYTES:
        errors.append(
            f"{page_name}: total payload {total_payload:,} bytes exceeds {MAX_PAGE_PAYLOAD_BYTES:,} byte budget (CON-001)"
        )

    return errors


def verify_accessibility_structure(page_name: str, inspector: SiteHTMLInspector) -> List[str]:
    """Assert skip-link order, semantic landmarks, and non-skipping heading hierarchy (CON-002)."""
    errors: List[str] = []

    first = inspector.first_focusable_tag
    if not first:
        errors.append(f"{page_name}: missing skip-to-content link as first focusable element (CON-002)")
    else:
        tag, attrs = first
        classes = set((attrs.get("class") or "").split())
        if tag != "a" or attrs.get("href") != "#main-content" or "skip-link" not in classes:
            errors.append(
                f"{page_name}: first focusable element must be <a class=\"skip-link\" href=\"#main-content\"> (CON-002)"
            )

    present_landmarks = set(inspector.landmarks)
    for required_landmark in ("header", "main", "footer"):
        if required_landmark not in present_landmarks:
            errors.append(f"{page_name}: missing semantic landmark <{required_landmark}> (CON-002)")

    if inspector.aside_in_header:
        errors.append(
            f"{page_name}: <aside> (complementary) landmark must not be nested inside <header> (banner) (CON-002)"
        )

    if not inspector.headings:
        errors.append(f"{page_name}: no heading elements found (CON-002)")
    else:
        if inspector.headings[0] != 1:
            errors.append(f"{page_name}: first heading must be <h1>, found <h{inspector.headings[0]}>")
        for prev, curr in zip(inspector.headings, inspector.headings[1:]):
            if curr > prev + 1:
                errors.append(
                    f"{page_name}: heading hierarchy skips level (<h{prev}> followed by <h{curr}>) (CON-002)"
                )

    return errors


def verify_mailto_href(page_name: str, href: str) -> List[str]:
    """Ensure mailto: anchors target OFFICIAL_EMAIL and use RFC 6068 %20 encoding with non-empty subject."""
    errors: List[str] = []
    parsed = urlparse(href)
    recipient = parsed.path.strip().lower()
    if recipient != OFFICIAL_EMAIL:
        errors.append(f"{page_name}: unexpected mailto recipient '{recipient}' (expected '{OFFICIAL_EMAIL}')")
    if parsed.query:
        if " " in parsed.query:
            errors.append(f"{page_name}: raw unencoded space in mailto query '{href}'")
        if "+" in parsed.query:
            errors.append(f"{page_name}: use '%20' instead of '+' in mailto query '{href}' (RFC 6068)")
        params = parse_qs(parsed.query, keep_blank_values=True)
        for subject in params.get("subject", []):
            if not subject.strip() or "zahdu" not in unquote(subject).lower():
                errors.append(
                    f"{page_name}: mailto subject must be non-empty and reference 'Zahdu': {subject!r}"
                )
    return errors


def verify_content_parity(page_name: str, raw_html: str, visible_text: str) -> List[str]:
    """Verify Data Safety Parity required strings and zero legacy forbidden leakage."""
    errors: List[str] = []
    visible_lower = visible_text.lower()
    raw_lower = raw_html.lower()

    for required in COMMON_REQUIRED_TEXT + PAGE_REQUIRED_TEXT.get(page_name, ()):
        if required.lower() not in visible_lower:
            errors.append(f"{page_name}: missing required visible disclosure {required!r} (REQ-001..003)")

    for forbidden in FORBIDDEN_SUBSTRINGS:
        if forbidden.lower() in raw_lower:
            errors.append(f"{page_name}: forbidden legacy reference {forbidden!r} found (REQ-003)")

    for label, pattern in FORBIDDEN_REGEXES:
        if pattern.search(raw_html):
            errors.append(f"{page_name}: forbidden pattern ({label}) found (REQ-003)")

    return errors


def verify_site(root: Path, pages: Tuple[str, ...]) -> List[str]:
    """Run verification across all requested pages."""
    errors: List[str] = []
    for page in pages:
        errors.extend(verify_html_page(root, page))
    return errors


def verify_live_site(base_url: str, timeout: int = 15) -> List[str]:
    """Verify both live public URLs return HTTP 200 with expected titles (REQ-006)."""
    normalized = base_url.strip().rstrip("/") + "/"
    parsed = urlparse(normalized)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return [f"{base_url!r}: --live URL must use http:// or https:// with a valid host"]

    targets = (
        ("index.html", normalized),
        ("account-deletion.html", normalized + "account-deletion.html"),
    )
    errors: List[str] = []
    for page_name, url in targets:
        try:
            req = Request(url, headers={"User-Agent": "Zahdu-Compliance-Verifier/1.0"})
            with urlopen(req, timeout=timeout) as resp:
                status = getattr(resp, "status", resp.getcode())
                body = resp.read(MAX_LIVE_RESPONSE_BYTES).decode("utf-8", errors="replace")
        except HTTPError as exc:
            errors.append(f"{url}: HTTP {exc.code} (expected 200)")
            continue
        except (URLError, ValueError) as exc:
            errors.append(f"{url}: request error ({exc})")
            continue

        if status != 200:
            errors.append(f"{url}: HTTP {status} (expected 200)")
            continue

        inspector = SiteHTMLInspector()
        inspector.feed(body)
        inspector.close()
        expected_title = EXPECTED_TITLES[page_name]
        if inspector.title != expected_title:
            errors.append(f"{url}: expected title {expected_title!r}, got {inspector.title!r}")
    return errors


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Verify ZAHDU static compliance website.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory containing HTML pages and assets/.",
    )
    parser.add_argument(
        "--pages",
        nargs="+",
        default=list(DEFAULT_PAGES),
        help="HTML page filenames to verify (default: index.html account-deletion.html).",
    )
    parser.add_argument(
        "--live",
        metavar="BASE_URL",
        default=None,
        help="Verify deployed live site URLs (HTTP 200 + expected titles) instead of local files.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    if args.live:
        errors = verify_live_site(args.live)
        if errors:
            print("LIVE VERIFICATION FAILED:")
            for err in errors:
                print(f"  - {err}")
            return 1
        normalized = args.live.rstrip("/") + "/"
        print(f"LIVE VERIFICATION PASSED ({normalized} & {normalized}account-deletion.html)")
        return 0

    errors = verify_site(args.root, tuple(args.pages))
    if errors:
        print("VERIFICATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"VERIFICATION PASSED ({len(args.pages)} page(s): {', '.join(args.pages)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
