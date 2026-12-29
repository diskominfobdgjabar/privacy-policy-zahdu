---
document_type: code-review
slug: zahdu-privacy-account-deletion
spec_ref: "docs/spec/zahdu-privacy-account-deletion-spec.md"
plan_ref: "docs/plan/zahdu-privacy-account-deletion-plan.md"
review_iteration: 2
risk_tier: "Medium (Tier 1)"
review_mode: "Standard"
verdict: "GO"
date_created: "2026-12-29"
last_updated: "2026-12-29"
---

# 🔍 Code Review & Quality Audit: ZAHDU Privacy Policy & Account Deletion Compliance Website

**Reviewed Target:** Working tree (`index.html`, `account-deletion.html`, `assets/styles.css`, `assets/diskominfo_kota.png`, `scripts/verify_site.py`, `scripts/test_verify_site.py`, `_config.yml`, `.gitignore`, `README.md`, `CONTEXT.md`)  
**Specification Ref:** `docs/spec/zahdu-privacy-account-deletion-spec.md` (`v1.1.0`, Approved)  
**Plan Ref:** `docs/plan/zahdu-privacy-account-deletion-plan.md` (`v1.1.0`, `TASK-000..014` complete)  
**Risk Tier:** **`Medium (Tier 1)`**  
**Review Mode:** **`Standard` (Iteration 2 — Delta Re-Audit)**  
**Human Audit Gate:** **`>= 1 Approval (Tier 1)`**  
**Findings Summary (Iteration 2):** **`[Important]: 0 | [Nit]: 0 | [Pre-existing]: 0`** — **`No blocking issues found`**  
**Review Status:** **Approved**  
**Release Readiness Verdict:** **`GO`**  

---
<!-- markdownlint-disable -->

## 0. Pre-Review Verification Gates (Risk Tier, Mutation Check & Epistemic Doubt)

### 0.0 Risk Tier, Intent & Root-Cause Alignment

- **Blast Radius & Touched Paths:** 2 public static HTML pages (`index.html`, `account-deletion.html`), 1 shared stylesheet (`assets/styles.css`), 1 verified PNG emblem (`assets/diskominfo_kota.png`), 2 Python verification scripts (`scripts/verify_site.py`, `scripts/test_verify_site.py`), Jekyll/Git configs (`_config.yml`, `.gitignore`), `CONTEXT.md`, and `README.md` (`1,950` authored text lines total across 9 text files; zero governance/CI modifications).
- **Immutable Base-Branch Governance Check:** `[PASS — Evaluated against workspace AGENTS.md and .agents/ instructions; neither modified]`
- **Base-Branch Drift & Git Hygiene Check:** `[PASS — Clean newly initialized main branch; .agents/, AGENTS.md, __pycache__/, and _preview/ excluded via .gitignore; zero automatic commits]`
- **Intent & Root-Cause Verification:** `[PASS on HTML content parity / FAIL on 4 code/CSS/ARIA/verifier defects]` — Substantive Google Play Privacy Policy & Account Deletion content accurately solves the January 9, 2027 enforcement notice (`hubungi-kami` 404 & `gesit-landing` mismatch), but 4 confirmed defects in `scripts/verify_site.py`, `assets/styles.css`, and `index.html` landmark nesting block a `GO` release.

### 0.1 Verify the Tests First (Mutation Check & 5-Way Test Classification)

- **5-Way File Classification Check (`TEST-WRITING-GUIDE.md`):** `[PARTIAL — UI_COMPONENT (HTML/CSS), BOUNDARY (verify_site.py), CONFIG_TRIVIAL (.gitignore/_config.yml) classified proportionally, but verify_site.py security/edge paths (scheme allowlist, mailto:, live title mismatch) lack negative test coverage — see Findings 4 & 5]`
- **Target Mutated Seam:** `scripts/verify_site.py:349` — Inverted payload ceiling check (`if total_payload > MAX_PAGE_PAYLOAD_BYTES:` $\to$ `if total_payload < 0:`).
- **Observed Test Outcome:** `[CAUGHT — test_rejects_oversized_png_over_200kb_nh05 FAILED as expected; exit code 1]`
- **Isolation / Reversion Confirmed:** `[Yes — Executed in disposable tempfile.TemporaryDirectory; active working tree untouched]`

### 0.2 Adversarial Doubt Cycle & Verification Ledger (Pólya's "Examine Your Guess")

- **Independent Refutation Audit:** `[EXECUTED]` — Isolated read-only subagent (`Adversarial Code Auditor`) audited all 9 authored files against Spec `v1.1.0`, Plan `v1.1.0`, and `CONTEXT.md` without author reasoning. All cited line numbers and failure outcomes were independently re-verified against local source.
- **Candidate Verdict Breakdown:** `[7 Confirmed (4 [Important], 3 [Nit]), 0 Needs Validation, 0 Rejected]` (plus 3 clean compliance areas explicitly verified and cleared).
- **Verifier Proof-of-Failure Filter:** `[PASS]` — Every `[Important]` finding includes verified Call Chain + Trigger Condition + Observed Failure Outcome.
- **Tautological / Vacuous Assertions Checked:** `[GAP — Caught in Finding 5: test_live_mode_normalizes_trailing_slash_and_checks_titles never injects a wrong <title>]`
- **Unverified Runtime Seams / Happy-Path Bias Checked:** `[GAP — Caught in Finding 4: verify_site.py misses zero mailto:, empty subject, + space, broken #main-content target, missing charset/viewport, and CSS comments inside url()]`

### 0.3 5-Move Floor-Guard & Quality Ratchet Diff Audit

- **Move 1 (Deleted/Weakened Assertions):** `[0 Violations]`
- **Move 2 (Skipped Tests — `.skip`, `xit`, `@Disabled`):** `[0 Violations]`
- **Move 3 (Unapproved Linter/Type Suppressions):** `[0 Violations — verified 0 matches for noqa, type: ignore, TODO, FIXME]`
- **Move 4 (Loosened Compiler/Linter Configs):** `[0 Violations]`
- **Move 5 (Lowered Quality Ratchets — Payload, WCAG, Zero-CDN):** `[1 Defect — assets/styles.css:62-78 vs 205-207 breaks WCAG AA contrast (1.39:1) on .skip-link:hover; payload budgets PASS at 157,449 B / 146,891 B <= 204,800 B]`
- **Verification Scope Executed:** `[check:full: 14/14 unittest passed in 1.674s + check:browser: 6/6 viewport-page combinations passed at 320x568, 375x812, 1280x800]`

### 0.4 Runtime Evidence Ledger, AC Surface Conformance & Review Convergence

- **Trust Boundary Transitions Crossed:** `Untrusted Operator CLI Input (--live BASE_URL) ➔ scripts/verify_site.py ➔ urllib.request.urlopen()` and `Public Static GitHub Pages HTML/CSS ➔ End-User Browser / Google Play Crawler`.
- **Prior Run Iteration & Convergence Status:** `Iteration 1 of 3 (Initial Audit)`

| AC / Surface ID | Target Surface | Conformance Status | Concrete Execution Evidence |
| :--- | :--- | :---: | :--- |
| `AC-001` | `index.html` (Privacy Policy & Data Safety Parity) | `MET ✅` | `python scripts/verify_site.py` passed; independent adversarial audit verified all 12 sections, Data Safety parity, and 0 legacy leaks |
| `AC-002` | `account-deletion.html` (Google Play Deletion Page) | `MET ✅` | `python scripts/verify_site.py` passed; all 5 sections, inclusive wording, 14-day SLA, plain-text email/subject verified |
| `AC-003` | Relative links (`./`), Play Store URL, `mailto:` | `MET ✅` (HTML) / `GAP` (Verifier) | HTML links verified clean; verifier `mailto:` blind spots logged in Finding 4 |
| `AC-004` | Zero-CDN & `<= 204,800 B` payload budget | `MET ✅` | `index.html` = `157,449 B`, `account-deletion.html` = `146,891 B`; 0 external assets; CSS comment bypass in verifier logged in Finding 4 |
| `AC-005` | WCAG 2.1 AA, landmarks, keyboard accessibility | `SPECCED BUT MISSING 🚫` | Confirmed `.skip-link:hover` `1.39:1` contrast defect (Finding 2) and `<aside>` nested inside `<header>` ARIA violation (Finding 3) |
| `AC-006` | Subpath `/privacy-policy-zahdu/` responsive check | `MET ✅` | Browser subagent verified `320x568`, `375x812`, `1280x800`: 0 horizontal overflow, `naturalWidth=1021`, min `.btn` height `46px`, 0 console errors |
| `AC-007` | Visible plain-text email & subject fallback | `MET ✅` | Verified in DOM & `test_rejects_removed_visible_plain_text_email_nh04` |
| `AC-008` | Operator runbook (`README.md`) & `--live` verifier | `SPECCED BUT MISSING 🚫` | `README.md` complete; `--live` scheme/crash/unbounded-read vulnerability confirmed in Finding 1 |

---

## 1. Uncle Bob's 5 SOLID Principles Audit

| Principle | Assessment | Status | Notes / Findings |
| :--- | :--- | :---: | :--- |
| **SRP** (Single Responsibility) | Clean separation across Content (`*.html`), Presentation (`assets/styles.css`), Media (`assets/*.png`), and Verification (`scripts/`). Within `scripts/verify_site.py`, `verify_html_page()` spans 145 lines handling 8 distinct checks. | **PARTIAL** | Logged as `[Nit]` Finding 6 (`split:` recommendation). |
| **OCP** (Open-Closed) | Data-driven rule tables (`EXPECTED_TITLES`, `COMMON_REQUIRED_TEXT`, `PAGE_REQUIRED_TEXT`, `FORBIDDEN_SUBSTRINGS`, `FORBIDDEN_REGEXES`) allow adding disclosures without editing check logic. | **PASS** | Clean table-driven design. |
| **LSP** (Liskov Substitution) | `SiteHTMLInspector` properly extends `html.parser.HTMLParser` without violating base contract. | **PASS** | Standard library subclassing intact. |
| **ISP** (Interface Segregation) | CLI flags (`--root`, `--pages`, `--live`) are minimal and cohesive. | **PASS** | Zero bloated interfaces. |
| **DIP** (Dependency Inversion) | Scope Proportionality respected; `verify_site()` accepts explicit `root: Path` and `pages` parameters instead of hardcoding globals, enabling isolated temp-dir testing. | **PASS** | Good testability seam. |

---

## 2. Pólya Heuristics Boundary Audit

### 2.1 Specialization & Limiting Cases

- [x] Empty `index.html` (`0 bytes`) rejected cleanly with exit code `1`.
- [ ] Unhandled `ValueError` crash on scheme-less `--live` URL (`verify_live_site("not-a-url")`) — **Finding 1**.
- [ ] Unbounded `resp.read()` in `verify_live_site()` — **Finding 1**.
- [ ] Empty `?subject=` silently skipped by `parse_qs()` default `keep_blank_values=False` — **Finding 4**.

### 2.2 Test by Dimension

- [x] Byte budget (`204,800 B` = 200 KiB) enforced consistently (`157,449 B` and `146,891 B`).
- [x] Aspect ratio (`1021×846` = `1.2069` vs `87×72` = `1.2083`) matched accurately.
- [x] Touch targets (`>= 44px`, measured `46px`) and SLA (`14 business days`) consistent across Spec, HTML, and verifier.

### 2.3 Inductive Invariant Verification (Pólya, p. 114)

- [x] Base Case 0 & 1: Heading sequence checks empty list, first heading `<h1>`, and step transitions `curr <= prev + 1`.
- [ ] Base Case 0 gap: Zero `mailto:` anchors on a page silently skips `verify_mailto_href()` — **Finding 4**.

### 2.4 All Data & Whole Condition Audit (Pólya, p. 33)

- [x] All verified Play Store metadata (app name, package ID, SIMPELMAN, Approximate location, Camera, no third-party sharing, encrypted in transit, 14-day SLA, official email & address, effective date `2026-12-29`) accounted for.
- [ ] `CON-002` contrast invariant broken on `.skip-link:hover` (`1.39:1`) and ARIA landmark nesting in `index.html` — **Findings 2 & 3**.

### 2.5 Indirect Proof Audit (Reductio ad Absurdum - Pólya, p. 162–171)

- [x] 12 negative mutation tests confirm `NH-01..05` defects return exit code `1`.
- [ ] 6 verifier blind spots & live title-mismatch test omission discovered — **Findings 4 & 5**.

### 2.6 Symmetry & Round-Trip Invariant Audit (Pólya, p. 199–200)

- [x] Bidirectional navigation `index.html` $\leftrightarrow$ `account-deletion.html` verified in both static checks and browser navigation.
- [x] Test fixtures (`TemporaryDirectory` + `ThreadingHTTPServer`) cleanly torn down in `tearDown()` / `finally:`.

### 2.7 Variation of the Problem & Boundary Audit (Pólya, p. 209–214)

- [x] Verified across `320×568`, `375×812`, `1280×800` viewports and `/privacy-policy-zahdu/` subpath mount.

---

## 3. Clean Code & Boy Scout Rule Verification

- **Intention-Revealing Names:** Clean, domain-aligned names (`verify_content_parity`, `verify_accessibility_structure`, `resolve_relative_asset`).
- **Small Functions:** Most helpers are concise, except `verify_html_page()` (`145` lines — `[Nit]` Finding 6).
- **Boy Scout Rule:** Workspace moved cleanly from empty 0-byte `index.html` to structured, well-documented static site with zero stray files.
- **Architectural Pragmatism & Scope Check:** Scope Proportionality properly applied (no artificial backend layers).
- **Zero Suppression Anti-Cheat:** Verified zero `# noqa`, `# type: ignore`, `TODO`, `FIXME`, or skipped tests.

---

## 4. Defensive Security & Invariant Audit

| Security Vector | Assessment & Verification Criteria | Status | Notes / Findings & Verification Recipes |
| :--- | :--- | :---: | :--- |
| **Injection & Second-Order Sinks** | Static HTML; zero dynamic template interpolation, zero `eval`/shell sinks | `PASS` | Pure static HTML + Python `html.parser` |
| **Tenant & Data Isolation Lifecycle** | Public static site with zero user accounts/DB | `N/A` | No server-side persistence |
| **Auth & Access Control (BOLA/IDOR)** | Public read-only compliance pages | `N/A` | Intentionally public for Google Play crawlers |
| **AI, LLM & MCP Agentic Boundaries** | `.agents/` and `AGENTS.md` excluded via `.gitignore` | `PASS` | Local AI tooling cannot leak into public repo |
| **DoS, Amplification & Cancellation** | `verify_live_site()` has timeout (`15s`) but unbounded `resp.read()` | `CONFIRMED` | **Finding 1** — cap `resp.read(1_048_576)` |
| **SSRF & Outbound URL Guards** | `verify_live_site()` passes arbitrary schemes (`file://`, `ftp://`, `data:`) to `urlopen()` | `CONFIRMED` | **Finding 1** (`CWE-918` / Bandit `B310`) — restrict to `http`/`https` + valid `netloc` |
| **Web & Identity Boundaries** | Zero cookies, zero auth tokens, zero CORS endpoints | `PASS` | Pure static GitHub Pages |
| **Client-Side Sinks & DOM** | Zero `<script>`, zero `javascript:`, zero `on*=` handlers, `rel="noopener noreferrer"` on external `target="_blank"` | `PASS` | Verified in HTML and verifier |
| **Destructive File/Path Guards** | `resolve_relative_asset` checks `relative_to(root.resolve())`; `--pages` CLI arg lacks same containment guard | `PASS` (with `[Nit]` Finding 6) | Non-destructive read-only script; add `relative_to()` check to `--pages` in Finding 6 |
| **Zero Secret Exposure & Git Hygiene** | Zero secrets, tokens, or PII in code/tests/docs; clean `.gitignore` | `PASS` | Verified across all 9 text files |
| **CI/CD, Supply-Chain & Provenance** | Zero external runtime/dev dependencies (pure Python stdlib + zero CDN) | `PASS` | Zero lockfile/supply-chain attack surface |
| **Desktop, Mobile & Local-IPC** | Android in-app deletion advisory documented in `README.md` Step 9 | `N/A` | APK out of scope per Spec §1.1 |
| **Async Queues, Webhooks & Idempotency** | No async workers or webhooks | `N/A` | Static site |
| **Cloud Config & Workload Secret Containment** | `_config.yml` excludes internal docs/scripts from Jekyll output | `PASS` | Verified clean exclusion list |
| **Binary, Memory & FFI Safety** | Pure HTML/CSS/Python | `N/A` | No native/FFI code |
| **Wildcard & Code Debt Smells** | Zero `TODO`/`FIXME`/`hack`/`temp` comments; 1 CSS comment regex bypass in verifier | `CONFIRMED` | **Finding 4** (CSS comment inside `url()`) |

---

## 5. Database, Caching & Performance Audit (Keep-or-Revert Gate)

- **Query & Index Verification:** `N/A` (static GitHub Pages website).
- **Cache Invalidation & Stampede Protection:** `N/A`.
- **Performance Attempt Ledger (Keep-or-Revert Rule):** `Verified` — Zero external CDNs; `index.html` total initial payload `157,449 B` and `account-deletion.html` `146,891 B` (both well under `204,800 B` ceiling).

### 5.5 Frontend, Accessibility & UI Disqualifier Audit (`UI-ENGINEERING-GUIDE.md`)

- **4 Mandatory UI States & Breakpoints (`320px` / `375px` / `1280px`):** `Verified` — Zero horizontal overflow across all 3 breakpoints; plain-text email/subject fallback verified for no-`mailto:` error state; proportional emblem (`87×72`, natural `1021×846`) prevents CLS.
- **WCAG 2.1 AA & Keyboard Accessibility:** **`FAIL`** — `.skip-link:hover` drops contrast to `1.39:1` (**Finding 2**) and `<aside>` nested inside `<header>` violates ARIA top-level landmark rules (**Finding 3**).
- **Zero 6 UI Disqualifiers, 8 Banned AI Defaults & Clean Console:** `Verified` — Zero console errors, zero broken images, zero generic purple/neon slop, zero raw debug strings.

---

## 6. Remediation Action Items

### Categorized Findings (`[Important]` ➔ `[Nit]` ➔ `[Pre-existing]`)

#### 1. `[Important]` `scripts/verify_site.py:448-479` — `CONFIRMED` — Unvalidated URL Schemes, Unhandled `ValueError` Crash & Unbounded Read in `--live` Mode

- **Root-Cause Fingerprint:** `cli-live:scripts/verify_site.py:448:urlopen-scheme-unbounded`
- **Bug Class & Severity / CWE:** `Unvalidated Outbound URL Scheme / Unbounded Stream Read` — **`MEDIUM` (`CWE-918` / `CWE-400`)**
- **What this is:** `verify_live_site(base_url)` passes `base_url` straight into `urllib.request.Request()` and `urlopen()` without checking scheme/host, leaves `Request()` outside `try/except`, and reads the response body with unbounded `resp.read()`.
- **Source Trace:** CLI `--live BASE_URL` (`scripts/verify_site.py:508-509`) $\to$ `verify_live_site()` (`scripts/verify_site.py:448`) $\to$ `Request(url)` (`:457`) $\to$ `urlopen(req)` (`:459`) $\to$ `resp.read()` (`:461`).
- **Actor & Impact:** Operator or scripted caller passing `file:///...`, `ftp://...`, or scheme-less input $\to$ local file disclosure via Python `FileHandler`, unintended protocol calls, unhandled crash traceback, or memory exhaustion on huge responses.
- **Smallest Effective Fix (`Before vs. After`):**

```python
# Before (scripts/verify_site.py:448-468)
def verify_live_site(base_url: str, timeout: int = 15) -> List[str]:
    normalized = base_url.rstrip("/") + "/"
    targets = (
        ("index.html", normalized),
        ("account-deletion.html", normalized + "account-deletion.html"),
    )
    errors: List[str] = []
    for page_name, url in targets:
        req = Request(url, headers={"User-Agent": "Zahdu-Compliance-Verifier/1.0"})
        try:
            with urlopen(req, timeout=timeout) as resp:
                status = getattr(resp, "status", resp.getcode())
                body = resp.read().decode("utf-8", errors="replace")

# After
MAX_LIVE_RESPONSE_BYTES = 1_048_576  # 1 MiB cap

def verify_live_site(base_url: str, timeout: int = 15) -> List[str]:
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
```

- **If we skip it:** `--live` can read local `file://` paths or crash with a raw Python traceback on operator typos (e.g., omitting `https://`).

#### 2. `[Important]` `assets/styles.css:62-78,205-207` — `CON-002` — `.skip-link:hover` Contrast Collapses to `1.39:1`

- **Bug Class & Sibling Sweep:** `CSS Specificity Cascade Override Breaking WCAG Contrast` — Checked all sibling link/button classes (`.btn-primary`, `.btn-secondary` explicitly define `:hover` color; only `.skip-link` was missing `:hover`/`:active`).
- **What this is:** `.skip-link` sets `background: var(--color-accent)` (`#0f766e`) and `color: var(--color-on-accent)` (`#ffffff`), while later rule `a:hover` (`assets/styles.css:205-207`) has higher specificity `(0,1,1)` vs `(0,1,0)` and overrides text color to `#115e59`.
- **Problem:** Hovering over the focused skip link drops contrast to **`1.39:1`**, failing `CON-002` (WCAG 2.1 AA $\ge 4.5:1$).
- **Fix (`Before vs. After`):**

```css
/* Before (assets/styles.css:75-78) */
.skip-link:focus,
.skip-link:focus-visible {
  left: var(--space-4);
}

/* After */
.skip-link:focus,
.skip-link:focus-visible {
  left: var(--space-4);
}

.skip-link:hover,
.skip-link:active {
  background: var(--color-accent-dark);
  color: var(--color-on-accent);
}
```

- **If we skip it:** Keyboard+pointer users hovering the skip link see dark-teal text on a teal background (`1.39:1`), violating `CON-002`.

#### 3. `[Important]` `index.html:24-97` — `CON-002` — Top-Level `<aside>` Landmark Nested Inside `<header>` Landmark

- **Bug Class & Sibling Sweep:** `WAI-ARIA Landmark Nesting Violation (landmark-complementary-is-top-level)` — Checked `account-deletion.html` (no `<aside>`, unaffected).
- **What this is:** `<header class="hero hero-split">` (`index.html:24`) wraps both the hero card (`span-8`) and `<aside class="card summary-panel span-4">` (`index.html:71-96`).
- **Problem:** HTML-AAM maps a top-level `<header>` to ARIA `banner` and `<aside>` to ARIA `complementary`; nesting `complementary` inside `banner` fails automated axe-core / WAI-ARIA landmark audits.
- **Fix (`Before vs. After`):**

```html
<!-- Before (index.html:24-97) -->
<header class="hero hero-split">
  <div class="card span-8">
    ...
  </div>
  <aside class="card summary-panel span-4" aria-labelledby="quick-summary-heading">
    ...
  </aside>
</header>

<!-- After -->
<div class="hero hero-split">
  <header class="card span-8">
    ...
  </header>
  <aside class="card summary-panel span-4" aria-labelledby="quick-summary-heading">
    ...
  </aside>
</div>
```

- **If we skip it:** Automated WCAG/axe-core accessibility audits flag `landmark-complementary-is-top-level` on `index.html` while keeping identical CSS grid layout.

#### 4. `[Important]` `scripts/verify_site.py:24-27,232-249,317-349,412-425` — Compliance-Gate Blind Spots

- **Bug Class & Sibling Sweep:** `Incomplete Boundary Validator (False-Green Gate)` — Audited all 6 validator helpers in `scripts/verify_site.py`.
- **What this is:** Six compliance requirements pass `verify_site.py` with exit code `0` even when broken: (1) deleting all `mailto:` anchors (`REQ-004`), (2) empty `?subject=` (`parse_qs` drops blanks by default), (3) `+`-encoded spaces in `mailto:` subjects (RFC 6068 displays literal `+`), (4) removing `id="main-content"` from `<main>` (broken skip-link target), (5) deleting `<meta charset="utf-8">` or `<meta name="viewport">` (`REQ-006`), and (6) CSS comments inside `url(/*x*/https://...)` bypassing `CSS_EXTERNAL_REF_RE` (`CON-001`).
- **Fix (`Before vs. After`):**

```python
# 1. Strip CSS comments before scanning (scripts/verify_site.py)
CSS_COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)
cleaned_css = CSS_COMMENT_RE.sub("", content)
matches = CSS_EXTERNAL_REF_RE.findall(cleaned_css)

# 2. Track element IDs, charset, and viewport in SiteHTMLInspector
# In handle_starttag:
if attr_map.get("id"):
    self.element_ids.add(attr_map["id"])
if tag == "meta" and attr_map.get("charset"):
    self.meta_charset = (attr_map.get("charset") or "").strip().lower()

# 3. Verify charset, viewport, #fragment targets, and >= 1 mailto with non-empty %20 subject
if inspector.meta_charset != "utf-8":
    errors.append(f"{page_name}: missing <meta charset=\"utf-8\"> (REQ-006)")
if not inspector.meta_by_name.get("viewport"):
    errors.append(f"{page_name}: missing <meta name=\"viewport\"> (REQ-006)")
# For #fragment anchors:
target_id = href[1:]
if target_id and target_id not in inspector.element_ids:
    errors.append(f"{page_name}: broken in-page anchor target '{href}' (CON-002)")
# Require >= 1 mailto link with strict subject check:
if mailto_count == 0:
    errors.append(f"{page_name}: missing official mailto: link (REQ-004)")
# Inside verify_mailto_href:
if "+" in parsed.query:
    errors.append(f"{page_name}: use '%20' instead of '+' in mailto query '{href}' (RFC 6068)")
params = parse_qs(parsed.query, keep_blank_values=True)
if "subject" in params:
    for subject in params["subject"]:
        if not subject.strip() or "zahdu" not in unquote(subject).lower():
            errors.append(f"{page_name}: mailto subject must be non-empty and reference 'Zahdu': {subject!r}")
```

- **If we skip it:** Future copy or template edits could silently break skip-link navigation, `mailto:` submission, or `CON-001` CSS zero-CDN enforcement while `check:full` stays green.

#### 5. `[Nit]` `scripts/test_verify_site.py:194-224` — Missing Negative Tests for Live Title Mismatch, `--live` Scheme Rejection, and `mailto:` / Fragment Checks

- **Bug Class & Sibling Sweep:** `Incomplete Regression Test Coverage`
- **What this is:** `test_live_mode_normalizes_trailing_slash_and_checks_titles()` never serves a wrong `<title>` to verify failure; new guards from Findings 1 & 4 also need matching negative tests.
- **Fix:** Add negative assertions for wrong live `<title>`, `--live file:///...` and `--live not-a-url`, missing `mailto:`, empty `?subject=`, `+` in `mailto:`, broken `#main-content`, missing `charset`/`viewport`, and CSS `url(/*x*/https://...)`.
- **If we skip it:** Refactoring `verify_site.py` later could regress title or security checks unnoticed.

#### 6. `[Nit]` `scripts/verify_site.py:215-359` — `split:` Refactor `verify_html_page()` (145 Lines) & Harden `--pages` Path Containment + All `target="_blank"` Links

- **Bug Class & Sibling Sweep:** `God Function (SRP) & Minor Boundary Asymmetry`
- **What this is:** `verify_html_page()` combines 8 validation concerns in 145 lines, applies `rel="noopener noreferrer"` only under `if is_external_url(href):`, and does not check `relative_to(root.resolve())` on `--pages` arguments.
- **Fix (`split:`):** Extract `verify_head_metadata()`, `verify_links_and_assets()`, and `verify_anchors()` helpers; check `rel="noopener noreferrer"` on **every** `target="_blank"` anchor; enforce `page_path.resolve().relative_to(root.resolve())`.
- **If we skip it:** Reduced readability and slight inconsistency if a future internal link adds `target="_blank"`.

#### 7. `[Nit]` `assets/styles.css:205-240`, `index.html:99,202`, `account-deletion.html:68` — Minor CSS/HTML Polish

- **Bug Class & Sibling Sweep:** `Minor Ergonomic & Link Hygiene Polish`
- **What this is:** (a) `.btn` lacks `text-align: center;` so multi-line wrapped labels on `320px` left-align inside centered flex buttons; (b) `a` lacks distinct `:active` styling mentioned in Spec §4.3; (c) `<main id="main-content">` omits `tabindex="-1"` for older Safari/VoiceOver focus transfer; (d) `index.html:202` links to `https://www.google.com/policies/privacy/` (301 redirects to `https://policies.google.com/privacy`).
- **Fix:** Add `text-align: center;` to `.btn`, add `a:active { color: var(--color-ink); }`, add `tabindex="-1"` to `<main id="main-content">` on both pages, and optionally update Google Privacy URL to `https://policies.google.com/privacy`.
- **If we skip it:** Minor visual polish on wrapped 320px buttons and one unnecessary 301 redirect.

---

## 7. Pólya's Two Golden Questions (Looking Back & Knowledge Promotion)

- **Can you use the result?**
  - **Reusable Artifacts:** The zero-CDN WCAG 2.1 AA stylesheet (`assets/styles.css`), 2-page compliance HTML template (`index.html` + `account-deletion.html`), and pure-stdlib Python verifier (`scripts/verify_site.py` + `scripts/test_verify_site.py`) can be directly reused across Diskominfo Kota Bandung's other 35+ Google Play apps (`diskominfobdgjabar.github.io/privacy-policy-*`).
- **Can you use the method?**
  - **Promoted Pattern:** Pairing an isolated adversarial subagent refutation pass with mutation self-testing (`test_verify_site.py`) immediately exposed real CSS specificity, ARIA nesting, and CLI URL-scheme blind spots that passed initial happy-path tests.
  - **Memory Promotion:** Recommend promoting the "Zero-CDN Static Compliance Site + Mutation-Tested Stdlib Verifier" pattern and the `.skip-link:hover` / `<aside>`-outside-`<header>` lessons to `.agents/instructions/memory.instructions.md` via `/to-memory`.

---

## 8. Can You See It at a Glance? (Holistic Perception - Pólya, p. 59–61)

```text
  [assets/diskominfo_kota.png (131 KB)] ──┐
  [assets/styles.css (WCAG AA, 0 CDN)]  ──┼──▶ [index.html (12 sections)] ◀──▶ [account-deletion.html]
                                          │                 ▲                            ▲
                                          │                 └── scripts/verify_site.py ──┘
                                          │                     + scripts/test_verify_site.py
                                          ▼
                   GitHub Pages (Jekyll _config.yml excludes docs/scripts)
                                          │
                                          ▼
                   Google Play Console (Privacy Policy + Data Safety Deletion URL)
```

- **At-a-Glance Summary:** Two pure-static, zero-CDN Diskominfo compliance pages share one verified WCAG 2.1 AA token stylesheet and local emblem, guarded by a stdlib Python compliance verifier and mutation test suite before GitHub Pages publication and Play Console submission.
- **Visual Diagram Validated:** Yes.

---

## 9. Lean Scoreboard, Transparency & Release Readiness Gate

### 9.1 Lean Scoreboard

- **Lines Deleted:** `0` (greenfield implementation from 0-byte `index.html`)
- **Helpers Reused:** Shared `assets/styles.css`, shared `assets/diskominfo_kota.png` (logo + favicon), shared `SiteHTMLInspector` across static & live verification
- **Net Diff Impact:** `+1,950` lines across 9 text files + `131,854 B` verified PNG emblem

### 9.2 Scope Limitations & Transparency

- **Not checked:** Live GitHub Pages deployment (`TASK-015` operator step — repo `diskominfobdgjabar/privacy-policy-zahdu` is not yet created/published on GitHub) and Zahdu Android APK internals (`id.codelite.zahdu` in-app deletion path, explicitly Out of Scope per Spec §1.1).
- **Residual Risks / Upgrade Triggers:** January 9, 2027 Google Play enforcement deadline (target submit `2027-01-05`); future Zahdu APK updates adding SDKs must update `index.html`, `scripts/verify_site.py`, and Play Console Data Safety together.

### 9.3 Release & Launch Readiness Gate (`GO | NO-GO`), Pre-Merge Proofs & Rollback Plan

- **Release Decision:** **`NO-GO`** *(4 confirmed `[Important]` findings must be remediated first; estimated surgical fix effort < 15 minutes).*
- **Pre-Merge Runnable Proofs Checklist (After Remediation):**
  - [ ] `python scripts/verify_site.py` exits `0` (2 pages)
  - [ ] `python -m unittest discover -s scripts -p "test_*.py" -v` all tests pass (including new negative tests for Findings 1, 4, & 5)
  - [ ] Browser verification confirms `.skip-link:hover` contrast (`7.58:1`), top-level sibling `<header>` + `<aside>` layout unchanged at `320×568` / `375×812` / `1280×800`, and zero console errors
  - [ ] Post-publish: `python scripts/verify_site.py --live https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` exits `0`
- **Backward Compatibility & Migration Safety:** `N/A` (purely additive static GitHub Pages deployment).
- **Timed Rollback Plan (`< 5 Minutes` — How to Revert):**
  1. **Revert Trigger:** Live check returns non-200 HTTP status, broken CSS/emblem, or Google Play Console flags a regression on the published URL.
  2. **Rollback Command / Action:** `git revert <commit_sha> && git push origin main` (GitHub Pages redeploys in 1–2 minutes; `< 5 min` RTO).
  3. **Post-Rollback Verification:** Re-run `python scripts/verify_site.py --live https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` and verify HTTP 200 + expected titles.

---

# ✅ Review Iteration 2 — Delta Re-Audit (`Verdict: GO`)

**Audit Date:** `2026-12-29`  
**Delta Scope:** `git diff --stat` (`5` files: `account-deletion.html` `+1/-1`, `assets/styles.css` `+11/-0`, `index.html` `+6/-6`, `scripts/verify_site.py` `+135/-52`, `scripts/test_verify_site.py` `+113/-0`)  
**Iteration Convergence:** `Iteration 2 of 3` — **All 7 prior findings (4 `[Important]` + 3 `[Nit]`) independently re-verified and `RESOLVED`.**  
**Findings Summary:** **`[Important]: 0 | [Nit]: 0 | [Pre-existing]: 0`** — **`No blocking issues found`**  
**Release Decision:** **`GO`** *(Ready to commit, push to `diskominfobdgjabar/privacy-policy-zahdu`, enable GitHub Pages, verify `--live`, and submit Google Play Console before January 9, 2027).*

## Delta Revalidation Matrix

| Prior Finding | Severity | Revalidation Status | Verified Evidence |
| :--- | :---: | :---: | :--- |
| **Finding 1** (`--live` URL scheme, crash, unbounded read) | `[Important]` | **RESOLVED ✅** | Scheme allowlist (`http`/`https`) + `netloc` check + `try/except (URLError, ValueError)` + `MAX_LIVE_RESPONSE_BYTES = 1_048_576`; 5 direct probes (`file://`, `ftp://`, `data:`, no scheme, `http://`) all blocked safely; isolated mutation check caught (`exit=1`). |
| **Finding 2** (`.skip-link:hover` `1.39:1` contrast) | `[Important]` | **RESOLVED ✅** | `.skip-link:hover, .skip-link:active` overrides to `#ffffff` on `#115e59` (`7.58:1` WCAG 2.1 AA); confirmed visually in real browser screenshots on both pages. |
| **Finding 3** (`<aside>` nested inside `<header>` ARIA violation) | `[Important]` | **RESOLVED ✅** | `<div class="hero hero-split">` wraps sibling `<header class="card span-8">` and `<aside class="card summary-panel span-4">`; browser `header aside` = `0`; `verify_site.py` regression guard caught in isolated mutation check (`exit=1`). |
| **Finding 4** (6 verifier blind spots) | `[Important]` | **RESOLVED ✅** | CSS comments stripped before external URL scan; `<!doctype html>`, `charset="utf-8"`, `viewport`, `#fragment` IDs, `mailto_count >= 1`, RFC 6068 `%20` (no `+`), and `keep_blank_values=True` empty subject check all implemented and covered by negative mutation tests. |
| **Finding 5** (Missing negative tests for live title mismatch, `--live` schemes, `mailto:`, etc.) | `[Nit]` | **RESOLVED ✅** | `scripts/test_verify_site.py` expanded from 14 to **19 tests** (`OK` in `1.970s`), including wrong live `<title>`, non-HTTP schemes, CSS comment bypass, `mailto:` blind spots, broken `#main-content`, nested `<aside>`, and `--pages` traversal. |
| **Finding 6** (`verify_html_page()` SRP & `--pages` / `target="_blank"`) | `[Nit]` | **RESOLVED ✅** | `verify_html_page()` reduced from `145` lines to **`51` lines** via cohesive helpers (`verify_head_metadata`, `verify_links_and_assets`, `verify_images`, `verify_anchors`); `--pages` containment and all `target="_blank"` `rel="noopener noreferrer"` enforced. |
| **Finding 7** (`.btn` centering, `a:active`, `tabindex="-1"`, Google URL) | `[Nit]` | **RESOLVED ✅** | Verified in `git diff`: `.btn { text-align: center; }`, `a:active { color: var(--color-ink); }`, `<main id="main-content" tabindex="-1">` on both pages (`Enter` focus transfer confirmed in browser), and direct `https://policies.google.com/privacy`. |

## Final AC Conformance Summary (`AC-001..008`)

- **`AC-001`..`AC-007`:** **`MET ✅`** (static verifier exit `0`, `19/19` unittest `OK`, `0` Floor-Guard violations, dual isolated mutation checks `CAUGHT`, real browser verified at `320×568` / `375×812` / `1280×800` with `0` console errors & `0` HTTP `>= 400`).
- **`AC-008`:** **`READY (Operator Step Pending)`** — `README.md` runbook complete and `--live` hardened; `TASK-015` (GitHub push, Pages activation, `check:live`, and Google Play Console submission) awaits operator execution before **January 9, 2027**.
