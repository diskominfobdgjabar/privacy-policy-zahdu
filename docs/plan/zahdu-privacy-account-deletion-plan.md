---
goal: "Ship the ZAHDU public Privacy Policy and Account Deletion pages to GitHub Pages and remediate Google Play Console before January 9, 2027"
version: "1.1.0"
date_created: "2026-12-29"
last_updated: "2026-12-29"
status: "In Progress"
spec_ref: "docs/spec/zahdu-privacy-account-deletion-spec.md"
decisions_ref: "docs/audit/zahdu-privacy-account-deletion-spec-decisions.md"
plan_decisions_ref: "docs/audit/zahdu-privacy-account-deletion-plan-decisions.md"
compliance_deadline: "2027-01-09"
tags: ["polya", "plan", "tracer-bullets", "vertical-slicing", "static-web", "google-play-compliance"]
---
<!-- markdownlint-disable -->

# Implementation Plan: ZAHDU Privacy Policy & Account Deletion Compliance Website

> [!IMPORTANT]
> **THE PAUSE RULE & VERTICAL SLICING MANDATE:**  
> Every task is a vertical slice that ends in a page a reviewer can open and a check that can fail. Horizontal slicing ("all CSS first, then all HTML") is prohibited.  
> Execution MUST halt at every `APPROVAL` gate. No functional file may be written until this plan is approved.

---

## 1. Overview & High-Level Mental Model

The deadline-critical artifact is the **Account Deletion Request Page**, because that is the URL Google Play flagged. It therefore lands first as a complete tracer bullet: brand emblem, design tokens, the page itself, and the verifier that proves it. The Privacy Policy page then reuses the same stylesheet and verifier. Hardening, negative self-tests, and responsive browser checks follow. The plan ends with an operator runbook and a manual publish-and-submit step.

### Topological Data Flow Diagram

```text
                      ┌───────────────────────── Authoring (this repo) ─────────────────────────┐
                      │                                                                          │
 assets/diskominfo_kota.png ──┐                                                                  │
 assets/styles.css ───────────┼──▶ account-deletion.html ◀──▶ index.html                         │
                              │            ▲                       ▲                             │
                              │            └──── scripts/verify_site.py (check:task) ────┘       │
                              │                  scripts/test_verify_site.py (check:full)        │
                      └──────────────────────────────────────────────────────────────────────────┘
                                                   │  git push (operator)
                                                   ▼
             GitHub Pages: https://diskominfobdgjabar.github.io/privacy-policy-zahdu/
                                                   │  verify_site.py --live (HTTP 200 x2)
                                                   ▼
             Google Play Console: Privacy Policy URL + Data Safety Account Deletion URL ──▶ Submit
```

### Verification Command Tiers

`docs/ARCHITECTURE.md` does not exist yet for this greenfield repository, so this plan defines the speed-tiered commands. `scripts/verify_site.py` is pure Python standard library and has zero pip dependencies.

| Tier | Command | Scope | Target Time |
| :--- | :--- | :--- | :---: |
| `check:task` | Phase 1: `python scripts/verify_site.py --pages account-deletion.html`<br>Phase 2+: `python scripts/verify_site.py` | Static structure, `<head>` metadata, links, CSS zero-CDN scan, assets, budget, Data Safety Parity (fail-fast; both pages strictly mandatory from Phase 2+) | < 2 s |
| `check:full` | `python scripts/verify_site.py && python -m unittest discover -s scripts -p "test_*.py" -v` | `check:task` + negative mutation self-tests proving the verifier rejects broken HTML & CSS | < 5 s |
| `check:browser` | Local subpath preview (Section 3, `TASK-011`) inspected at `320×568`, `375×812`, and `1280×800` | Responsive overflow (including `320px` email wrap per Spec §7), image load, console errors (`AC-006`) | Manual / browser agent |
| `check:live` | `python scripts/verify_site.py --live https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` | `HTTP 200` + title match on both public URLs (trailing-slash normalized) after deployment | < 10 s |

---

## 2. 📏 Task Sizing Matrix

| Size   | Files Impacted | Scope                                           | Example                                         |
| :----- | :------------: | :---------------------------------------------- | :---------------------------------------------- |
| **XS** |       1        | Single focused file change                      | Add regression rule to verifier                 |
| **S**  |      1-2       | Small focused vertical interaction              | New page reusing existing tokens                |
| **M**  |      3-5       | Standard Vertical Feature Slice (Tracer Bullet) | Emblem + tokens + page + verifier               |
| **L**  |      5-8       | Multi-component vertical flow                   | Not used in this plan                           |
| **XL** |       8+       | **Strictly Prohibited (Too Large)**             | Must be decomposed                              |

---

## 3. Phased Implementation Sequence (Vertical Tracer Bullets)

> **EXECUTION DIRECTIVE FOR AI AGENTS (`/to-code` & `/to-code auto`):**  
> - **Interactive Mode (`/to-code`):** Execute ticket by ticket. Run `check:task` after each slice and pause at each `APPROVAL` gate.  
> - **Autonomous Mode (`/to-code auto`):** Advance through green tickets until done or one of the **4 Circuit Breakers** triggers (*Ambiguous Spec*, *3x Verification Failure*, *Ratchet Regression*, *Untracked Dependency/Architecture Change*).  
> - **Never commit automatically.** `TASK-000` only initializes the repository. Commits happen on explicit user request (Rule 11).

### Implementation Phase 0: Prefactor — Make the Change Easy

*Goal: Give every later task a safe rollback point and keep internal SDLC files off the public site.*

| Task | Description | Ref ID | AC Ref | Dep | Files | Completed | Date |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| TASK-000 | Repository Baseline Slice: run `git init -b main` (no commit); create `.gitignore` ignoring `.agents/`, `AGENTS.md`, `__pycache__/`, `*.pyc`, and `_preview/`; and create `_config.yml` with `exclude: [docs, scripts, CONTEXT.md, README.md, .gitignore]` so GitHub Pages' Jekyll build publishes only the two HTML pages and `assets/` while versioned `scripts/`, `docs/`, and `CONTEXT.md` remain available to maintainers in the repo. | CON-004 | AC-003 | - | 2 (S) | [x] | 2026-12-29 |

### Implementation Phase 1: Land — Account Deletion Page Tracer Bullet (Deadline-Critical)

*Goal: Produce a complete, verifiable `account-deletion.html` that could be published today and clear the January 9, 2027 notice by itself.*

| Task | Description | Ref ID | AC Ref | Dep | Files | Completed | Date |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| TASK-001 | **Account Deletion End-to-End Slice.** (1) Download `assets/diskominfo_kota.png` from `https://raw.githubusercontent.com/diskominfobdgjabar/privacy-policy-halobandung/main/assets/diskominfo_kota.png` and confirm `131,854` bytes and `1021×846` px. (2) Create `assets/styles.css` with the verified token table from Spec §4.3, system font stack, hero, card grid (`4/4/4` deletion cards), button states, and `object-fit: contain` emblem. (3) Create `account-deletion.html` per Spec §4.1 Page 2 and `REQ-006`: `<meta name="description">`, `og:title`, `og:description`, favicon `<link rel="icon" type="image/png" href="./assets/diskominfo_kota.png">`, skip link, hero with emblem `width="87" height="72"`, 3 CTAs, `#how-to-request` (inclusive wording for self-registered and UPTD/admin-provisioned accounts, visible plain-text email and subject `Account Deletion Request - Zahdu`), `#processing-time` (14 business days), `#what-is-deleted`, `#what-is-retained` (first mention `Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)` per `CONTEXT.md`), `#need-help`, footer. (4) Create baseline `scripts/verify_site.py` supporting `--pages <file...>` (fail-fast; zero silent skips for 0-byte files): well-formedness, `lang="en"`, `<title>`, `<meta name="description">`, `og:title`, `og:description`, favicon link, single `<h1>`, relative-only internal `href`/`src`, local file existence, zero external stylesheet/script/font/img in HTML, zero external `@import` or `url(http|https|//)` in `assets/styles.css`, zero `<script>`, zero inline `style=`, `rel="noopener noreferrer"` on `target="_blank"`, `<img>` width/height/alt, per-page payload ≤ 204,800 bytes. Exit `0` on pass, `1` with a readable failure list otherwise. | REQ-002, REQ-005, REQ-006, CON-001, CON-003, CON-004 | AC-002, AC-003, AC-004, AC-007 | TASK-000 | 4 (M) | [x] | 2026-12-29 |
| TASK-002 | **VERIFY (`check:task`):** `python scripts/verify_site.py --pages account-deletion.html` exits `0`, then open `http://localhost:8000/account-deletion.html` via `python -m http.server 8000` and confirm the page renders styled with the emblem. | - | - | TASK-001 | - | [x] | 2026-12-29 |
| TASK-003 | **APPROVAL:** 🛑 Stop and wait for explicit user confirmation to proceed to Phase 2 (unless `/to-code auto`). | - | - | TASK-002 | - | [x] | 2026-12-29 |

### Implementation Phase 2: Core Experience — Privacy Policy Page & Data Safety Parity

*Goal: Ship `index.html` with all 12 sections, bidirectional navigation, and automated proof that the copy matches Zahdu's live Data Safety declaration.*

| Task | Description | Ref ID | AC Ref | Dep | Files | Completed | Date |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| TASK-004 | **Privacy Policy Page Slice.** Write `index.html` per Spec §4.1 Page 1 and `REQ-006`: `<meta name="description">`, `og:title`, `og:description`, favicon `<link rel="icon" type="image/png" href="./assets/diskominfo_kota.png">`, hero (`8/4` with Quick Summary aside, emblem `width="87" height="72"`), `#account-deletion`, `#information-collection` (first mention `Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)` per `CONTEXT.md`, Approximate location for App functionality, user-initiated Camera, network permissions), `#data-sharing` (Google Play Services + SIMPELMAN/Diskominfo only, no data shared with third parties), `#log-data-cookies` (transient operational & security diagnostics, no advertising cookies), `#disclosure`, `#opt-out-retention`, `#deletion-procedure`, `#security` (encrypted in transit), `#childrens-privacy`, `#external-links-changes` (effective `2026-12-29`), `#consent`, `#contact-us` (email + office address), footer. Extend `assets/styles.css` only for the `8/4` hero and `6/6` grid. | REQ-001, REQ-003, REQ-004, REQ-006 | AC-001, AC-003, AC-007 | TASK-003 | 2 (S) | [x] | 2026-12-29 |
| TASK-005 | **Data Safety Parity Regression Slice.** Extend `scripts/verify_site.py` so default no-flag execution strictly requires both `index.html` and `account-deletion.html` non-empty and enforces per-page content rules: required strings (`Zahdu`, `id.codelite.zahdu`, `Diskominfo Kota Bandung`, `Sistem Informasi Pelayanan Pemakaman`, `SIMPELMAN`, `android@diskominfo.bandung.go.id`, `Account Deletion Request - Zahdu`, `14 business days`; on `index.html` also `Approximate location`, `Camera`, `encrypted in transit`, `No data shared with third parties`, `2026-12-29`), forbidden strings on both pages (`Halo Bandung`, `Si Epon`, `BWM`, `Firebase`, `Fabric`, `Mapbox`, `gesit`, `hubungi-kami`, plus strict case-insensitive regex `r"@codelite\.id\b"` so `id.codelite.zahdu` stays allowed), bidirectional cross-links (`./index.html` ↔ `./account-deletion.html`), exact Play Store URL, and `mailto:` recipient plus percent-encoded subject. | REQ-003, REQ-004, REQ-006 | AC-001, AC-002, AC-003 | TASK-004 | 1 (XS) | [x] | 2026-12-29 |
| TASK-006 | **VERIFY (`check:task`):** `python scripts/verify_site.py` exits `0` on both pages. | - | - | TASK-005 | - | [x] | 2026-12-29 |
| TASK-007 | **APPROVAL:** 🛑 Stop and wait for explicit user confirmation to proceed to Phase 3 (unless `/to-code auto`). | - | - | TASK-006 | - | [x] | 2026-12-29 |

### Implementation Phase 3: Expand — Accessibility, Resilience & Anti-Tautology Proof

*Goal: Prove the pages hold up for keyboard users, narrow screens, and subpath hosting, and prove the verifier actually fails on broken input.*

| Task | Description | Ref ID | AC Ref | Dep | Files | Completed | Date |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| TASK-008 | **Accessibility Hardening Slice.** In `assets/styles.css`: visible `:focus-visible` (`3px solid var(--color-accent)`, offset `2px`), `min-height: 44px` on all CTAs, `overflow-wrap: anywhere` on email/subject text for `320px` screens, `prefers-reduced-motion: reduce` disables transitions, stacked full-width buttons below `640px`. In `scripts/verify_site.py`: assert skip link is the first focusable element, landmarks `header`/`main`/`footer` exist, heading order never skips a level. | CON-002, CON-003 | AC-005 | TASK-007 | 2 (S) | [x] | 2026-12-29 |
| TASK-009 | **Verifier Negative Self-Test Slice.** Create `scripts/test_verify_site.py` (`unittest`). Each test copies the site into a temp dir, injects one defect, and asserts `verify_site.py` returns `1`: root-absolute `/assets/styles.css` (NH-01), external CDN `<link>`, `<script>`, and CSS `@import`/`url(https://...)` (NH-02), forbidden string `Mapbox`, `Halo Bandung`, and `support@codelite.id` (NH-03), removed visible plain-text email (NH-04), removed `width`/`alt` and an oversized dummy PNG > 200 KB (NH-05), missing `rel="noopener noreferrer"`, and missing `REQ-006` `<meta name="description">`/Open Graph/favicon. A final test asserts the untouched site returns `0`. | CON-001, CON-002, CON-003, CON-004 | AC-003, AC-004, AC-005, AC-007 | TASK-008 | 1 (XS) | [x] | 2026-12-29 |
| TASK-010 | **VERIFY (`check:full`):** `python scripts/verify_site.py && python -m unittest discover -s scripts -p "test_*.py" -v` all green. | - | - | TASK-009 | - | [x] | 2026-12-29 |
| TASK-011 | **VERIFY (`check:browser`) — Subpath & Responsive.** Copy `index.html`, `account-deletion.html`, `assets/` into a temp folder `_preview/privacy-policy-zahdu/`, serve `_preview/` with `python -m http.server 8000`, and open `http://localhost:8000/privacy-policy-zahdu/` and `.../account-deletion.html` at `320×568` (extreme narrow check per Spec §7 verifying `overflow-wrap: anywhere` on `android@diskominfo.bandung.go.id`), `375×812`, and `1280×800`. Pass when `scrollWidth <= innerWidth` at all three viewports, the emblem loads (`naturalWidth > 0`), keyboard Tab reaches the skip link first, and the console has zero errors. Delete `_preview/` afterwards. | CON-002, CON-004 | AC-005, AC-006 | TASK-010 | - | [x] | 2026-12-29 |
| TASK-012 | **APPROVAL:** 🛑 Stop and wait for explicit user confirmation to proceed to Phase 4 (unless `/to-code auto`). | - | - | TASK-011 | - | [x] | 2026-12-29 |

### Implementation Phase 4: Release — Operator Runbook, Publish & Play Console Remediation

*Goal: Turn a green local site into a live, Play-Console-accepted compliance resource before January 9, 2027.*

| Task | Description | Ref ID | AC Ref | Dep | Files | Completed | Date |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| TASK-013 | **Live Check & Runbook Slice.** Add a `--live <base_url>` mode to `scripts/verify_site.py` that normalizes `base_url = base_url.rstrip("/") + "/"` before fetching `<base_url>` and `<base_url>account-deletion.html` with `urllib`, and passes only when both return `HTTP 200` and the expected `<title>`. Write `README.md` with the operator checklist in Section 3.1 below (including `git remote add origin https://github.com/diskominfobdgjabar/privacy-policy-zahdu.git` and selective `git add <specific-files>` per Rule 11). | REQ-006 | AC-008 | TASK-012 | 2 (S) | [x] | 2026-12-29 |
| TASK-014 | **VERIFY (`check:full`):** Re-run `check:full` to confirm the `--live` addition did not regress the static checks. | - | - | TASK-013 | - | [x] | 2026-12-29 |
| TASK-015 | **OPERATOR (Manual, User-Executed): Publish & Submit.** Follow Section 3.1 steps 1–9. Done when `check:live` exits `0` and Play Console shows the App content declaration submitted. | REQ-006 | AC-008 | TASK-014 | - | [ ] | |
| TASK-016 | **APPROVAL:** 🛑 Confirm Play Console submission and declare the plan complete. | - | - | TASK-015 | - | [ ] | |

### 3.1 Google Play Console Remediation Checklist (Content for `README.md`, Executed in `TASK-015`)

Target dates leave buffer for Google review before the **January 9, 2027** deadline.

| Step | Action | Owner | Target Date | Done When |
| :---: | :--- | :--- | :---: | :--- |
| 1 | Create public repository `diskominfobdgjabar/privacy-policy-zahdu` on GitHub. | Diskominfo GitHub admin | 2026-12-31 | Repo exists and is public |
| 2 | Review the working tree, run `git remote add origin https://github.com/diskominfobdgjabar/privacy-policy-zahdu.git`, stage selectively (`git add index.html account-deletion.html assets/ scripts/ docs/ CONTEXT.md README.md _config.yml .gitignore` — never `git add -A`), commit on request, and push `main`. | Developer | 2026-12-31 | `main` visible on GitHub |
| 3 | Settings → Pages → Source: *Deploy from a branch*, branch `main`, folder `/ (root)`. | Diskominfo GitHub admin | 2026-12-31 | Pages shows the live URL |
| 4 | Run `python scripts/verify_site.py --live https://diskominfobdgjabar.github.io/privacy-policy-zahdu/`. | Developer | 2027-01-02 | Exit `0`; both pages `HTTP 200` |
| 5 | Play Console → **Policy and programs → App content → Privacy policy**: set `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` (replaces `https://gesit-landing.web.app/privacy/`). | Play Console admin | 2027-01-03 | Field saved |
| 6 | Play Console → **App content → Data safety → Data deletion**: set the account deletion URL to `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/account-deletion.html` (replaces `https://diskominfo.bandung.go.id/hubungi-kami`). Keep collection answers unchanged: Approximate location (App functionality), no data shared, encrypted in transit, deletion requestable. | Play Console admin | 2027-01-03 | Form saved without validation errors |
| 7 | Play Console → **Store presence → Store settings → Store listing contact details**: review legacy email `support@codelite.id` and align with `android@diskominfo.bandung.go.id` if appropriate. | Play Console admin | 2027-01-03 | Decision recorded |
| 8 | Submit the changes for review (Publishing overview → *Send for review*) and reply to the policy notice if Play Console offers it. | Play Console admin | **2027-01-05 (latest)** | Status shows *In review* or *Approved* |
| 9 | Notify the Zahdu Android team: verify an in-app account deletion path exists if the app allows in-app account creation; schedule for a future APK release if missing. | Developer | 2027-01-05 | Advisory sent |

---

## 4. Contingency Plan B (Have Two Strings to Your Bow)

- **Risk / Failure Point:** The repository `diskominfobdgjabar/privacy-policy-zahdu` cannot be created or Pages cannot be enabled in time (org permission delay).
  - **Plan A:** Dedicated repository at `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/`.
  - **Plan B:** Publish the same four site files (`index.html`, `account-deletion.html`, `assets/styles.css`, `assets/diskominfo_kota.png`) into an existing Diskominfo Pages repo the developer already controls, under a `zahdu/` subfolder. Relative `./` paths (`CON-004`) make this zero-edit; only the URLs typed into Play Console change.
  - **Trigger:** No working Pages URL by **2027-01-03**.
- **Risk / Failure Point:** Google rejects the declaration again after submission.
  - **Plan A:** Dedicated English pages as specified.
  - **Plan B:** Read the new rejection reason, patch the specific clause, re-run `check:full` and `check:live`, and resubmit the same day. Fallback content precedent is the already-approved Si Epon page structure.
  - **Trigger:** Any new policy email or Play Console status *Rejected*.
- **Risk / Failure Point:** The emblem download from `raw.githubusercontent.com` fails or the file differs.
  - **Plan A:** Download and confirm `131,854` bytes and `1021×846`.
  - **Plan B:** Ask the user for the official emblem file locally; keep `width`/`height` matched to its real ratio.
  - **Trigger:** Size or dimension mismatch, or HTTP error, in `TASK-001`.

---

## 5. Symmetry, Invariants & Problem Variation (Pólya, p. 199–214)

- **Symmetric Operations & Round-Trip Invertibility:**
  - Navigation: `index.html → ./account-deletion.html → ./index.html` returns to the start (enforced in `TASK-005`).
  - Deployment: Play Console URL swap is reversible; old values are recorded in Section 3.1 steps 5–6.
  - Verifier: for every defect `d`, `verify(inject(site, d)) = 1` and `verify(site) = 0` (enforced in `TASK-009`).
- **Variation of the Problem:**
  - Viewport `320px`, `375px`, `1280px`; served at root and at `/privacy-policy-zahdu/` subpath; CSS disabled (semantic HTML stays readable); emblem missing (alt text shown).
- **SOLID Checks at Blueprint Stage:**
  - *SRP:* HTML holds content, `styles.css` holds presentation, `verify_site.py` holds checks, `test_verify_site.py` proves the checks.
  - *OCP:* New required/forbidden strings are data entries in the verifier's rule tables, not new code paths.

---

## 6. Risks & Extracted Assumptions

The approved Spec (`v1.1.0`) contains zero open `[ASSUMPTION-XXX]` tags. All four were resolved in `docs/audit/zahdu-privacy-account-deletion-spec-decisions.md`. Remaining operational risks:

- **[RISK-001] Deadline Compression:** 11 calendar days remain, including New Year holidays. — *Mitigation:* Phase 1 ships the deadline-critical page first; target submission **2027-01-05**.
- **[RISK-002] SDK Drift in a Future APK:** If a future Zahdu release adds Firebase or another SDK, the policy and Data Safety form go stale. — *Mitigation:* `README.md` instructs maintainers to update `index.html`, the verifier forbidden list, and the Data Safety form together.
- **[RISK-003] In-App Deletion Gap:** Fixing the web link does not cover a possible in-app deletion requirement. — *Mitigation:* Step 9 advisory to the Android team; explicitly a Spec Non-Goal for this repo.
- **[RISK-004] Internal Docs on the Public Site:** Without exclusion, Jekyll would render `docs/` and `scripts/` on the live website, and local AI tooling (`.agents/`, `AGENTS.md`) could accidentally be pushed. — *Mitigation:* `.gitignore` keeps `.agents/`, `AGENTS.md`, `__pycache__/`, `*.pyc`, and `_preview/` strictly local; `_config.yml` excludes `docs/`, `scripts/`, `CONTEXT.md`, `README.md`, and `.gitignore` from the rendered GitHub Pages site (`TASK-000`); `check:live` confirms only the expected pages are published.

---

## 7. Rollback & Recovery Strategy

1. **Local:** Revert working-tree changes with `git restore <file>` (or `git revert <commit>` once commits exist). `TASK-000` makes this possible.
2. **GitHub Pages:** Revert the offending commit on `main`; Pages redeploys automatically in 1–2 minutes. Re-run `check:live`.
3. **Play Console:** Put back the previous field values recorded in Section 3.1 steps 5–6 only if the new URLs are down. The old deletion URL is `HTTP 404`, so the realistic recovery is fixing forward on GitHub Pages.
4. **No database, cache, or migration exists**, so there is nothing else to roll back.

---

## 8. 🚩 Pre-Flight Self-Correction Checklist (Anti-Patterns)

- [x] **No Horizontal Slicing:** Phase 1 ships emblem, tokens, page, and verifier together as one runnable slice; Phase 2 adds a second complete page.
- [x] **No Bloated Tasks (XL):** Largest task is `TASK-001` at 4 files (M).
- [x] **Strict Traceability:** Every functional task carries `REQ`/`CON` and `AC` references; all of `REQ-001..006`, `CON-001..004`, and `AC-001..008` are covered.
- [x] **Deterministic Dependencies:** `Dep` points only to earlier tasks.
- [x] **Mandatory Verification & Approval:** Every phase ends with `VERIFY` and `APPROVAL`.

### 8.1 Traceability Coverage Matrix

| Spec ID | Covered By |
| :--- | :--- |
| REQ-001 | TASK-004 |
| REQ-002 | TASK-001 |
| REQ-003 | TASK-004, TASK-005 |
| REQ-004 | TASK-004, TASK-005 |
| REQ-005 | TASK-001 |
| REQ-006 | TASK-001, TASK-004, TASK-005, TASK-013, TASK-015 |
| CON-001 | TASK-001, TASK-009 |
| CON-002 | TASK-008, TASK-009, TASK-011 |
| CON-003 | TASK-001, TASK-008, TASK-009 |
| CON-004 | TASK-000, TASK-001, TASK-009, TASK-011 |
| AC-001 | TASK-004, TASK-005 |
| AC-002 | TASK-001, TASK-005 |
| AC-003 | TASK-000, TASK-001, TASK-004, TASK-005, TASK-009 |
| AC-004 | TASK-001, TASK-009 |
| AC-005 | TASK-008, TASK-009, TASK-011 |
| AC-006 | TASK-011 |
| AC-007 | TASK-001, TASK-004, TASK-009 |
| AC-008 | TASK-013, TASK-015 |
