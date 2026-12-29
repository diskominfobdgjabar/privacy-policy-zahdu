---
document_type: grilling-decisions-log
target_document: "docs/plan/zahdu-privacy-account-deletion-plan.md"
slug: zahdu-privacy-account-deletion
phase: plan
date_created: "2026-12-29"
---

<!-- markdownlint-disable -->

# 🥊 Pólya Grilling Alignment Log

**Session Focus:** Phase 2 Implementation Plan — ZAHDU Privacy Policy & Account Deletion Compliance Website (`docs/plan/zahdu-privacy-account-deletion-plan.md`)

---

## Key Decisions Settled

1. **Phase 1 `index.html` 0-Byte Verification Strategy (`TASK-001`, `TASK-002`, `TASK-005`):** Chosen **Option A**.
   - *Rationale:* Add an explicit `--pages <file...>` CLI flag to `scripts/verify_site.py`. In Phase 1 (`TASK-002`), `check:task` invokes `python scripts/verify_site.py --pages account-deletion.html` so the verifier remains strictly *fail-fast* (zero silent-skip logic for 0-byte files). From Phase 2 (`TASK-005` / `TASK-006`) onward, running `python scripts/verify_site.py` without `--pages` strictly requires both `index.html` and `account-deletion.html` to be non-empty, valid, and bidirectionally cross-linked.
   - *Trade-Off Accepted:* Adds one small CLI argument (`argparse`) to `verify_site.py` in exchange for clean incremental Phase 1 verification with zero weakened guards.

2. **Public GitHub Repository Hygiene & `.gitignore` Boundary (`TASK-000`, `TASK-013`, `TASK-015`):** Chosen **Option A**.
   - *Rationale:* Keep local AI agent tooling and ephemeral cache/preview artifacts strictly out of Git via `.gitignore` (`.agents/`, `AGENTS.md`, `__pycache__/`, `*.pyc`, `_preview/`), while versioning and pushing the production site (`index.html`, `account-deletion.html`, `assets/`), automated verification harness (`scripts/`), compliance documentation (`docs/`, `CONTEXT.md`, `README.md`), and `_config.yml`. Jekyll's `_config.yml` `exclude:` list (`[docs, scripts, CONTEXT.md, README.md, .gitignore]`) guarantees the rendered GitHub Pages website publishes **only** the two HTML pages and `assets/`.
   - *Trade-Off Accepted:* `docs/`, `scripts/`, and `CONTEXT.md` are readable in the public GitHub source repo (safe: zero secrets or PII), giving Diskominfo maintainers durable access to automated verification and audit history.

---

## Mechanical Spec-Alignment Fixes Confirmed (100% Parity with Spec `v1.1.0`)

1. **`REQ-006` `<head>` Metadata Coverage (`TASK-001`, `TASK-004`, `TASK-005`):** Explicitly include and assert `<meta name="description">`, `<meta property="og:title">`, `<meta property="og:description">`, and `<link rel="icon" type="image/png" href="./assets/diskominfo_kota.png">` on both HTML pages.
2. **CSS Zero-CDN Scan (`CON-001` & `TASK-001`):** Extend `verify_site.py` to scan `assets/styles.css` and fail on any `@import` or `url(...)` targeting `http://`, `https://`, or `//`.
3. **Strict Email Forbidden Pattern (`REQ-003` & `TASK-005`):** Enforce case-insensitive regex `r"@codelite\.id\b"` so legacy vendor email leakage fails while canonical package ID `id.codelite.zahdu` remains valid.
4. **320px Extreme Viewport Boundary (`CON-002`, Spec §7, `TASK-011`):** Include `320×568` alongside `375×812` and `1280×800` in `check:browser` to verify `overflow-wrap: anywhere` on `android@diskominfo.bandung.go.id`.
5. **`--live <base_url>` Trailing-Slash Normalization (`TASK-013`):** Normalize via `base_url.rstrip("/") + "/"` before joining `account-deletion.html`.
6. **Git Remote & Selective Staging in Runbook (`TASK-013`, `TASK-015` Step 2):** Document `git remote add origin https://github.com/diskominfobdgjabar/privacy-policy-zahdu.git` and selective `git add <specific-files>` (honoring Rule 11 — never `git add -A` / `git add .`).
7. **Terminology & Plan B File Count (`CONTEXT.md`, `TASK-004`, Section 4):** Spell out `Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)` on first use in both pages, and update Plan B prose from *"the same three files"* to **the same four site files** (`index.html`, `account-deletion.html`, `assets/styles.css`, `assets/diskominfo_kota.png`).

---

## Actionable Document Diffs (For `/to-plan` Post-Audit Remediation)

Apply these surgical updates to `docs/plan/zahdu-privacy-account-deletion-plan.md` (`v1.0.0` → `v1.1.0`) to reach **100 / 100 Readiness Score**:

1. **Front Matter & Section 1 (`Verification Command Tiers`):** Bump `version: "1.1.0"`, add `plan_decisions_ref`, clarify Phase 1 `check:task` uses `python scripts/verify_site.py --pages account-deletion.html` while Phase 2+ uses `python scripts/verify_site.py` (all pages mandatory).
2. **`TASK-000` (Files `2 (S)`):** Add `.gitignore` (`.agents/`, `AGENTS.md`, `__pycache__/`, `*.pyc`, `_preview/`) alongside `_config.yml` (`exclude: [docs, scripts, CONTEXT.md, README.md, .gitignore]`).
3. **`TASK-001` & `TASK-002`:** Add `REQ-006` metadata tags (description, `og:title`, `og:description`, favicon) to `account-deletion.html`, add CSS external `@import`/`url(http|//)` scan and `--pages` flag to `verify_site.py`, and bind `TASK-002` to `python scripts/verify_site.py --pages account-deletion.html`.
4. **`TASK-004` & `TASK-005`:** Add `REQ-006` metadata tags and first-mention `Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)` to `index.html`; assert metadata tags + strict `r"@codelite\.id\b"` regex + non-empty both-pages mode in `verify_site.py`.
5. **`TASK-009`:** Add CSS external `@import` / `url(https://...)` mutation test case to `scripts/test_verify_site.py`.
6. **`TASK-011`:** Add `320×568` extreme narrow-screen check alongside `375×812` and `1280×800` per Spec §7.
7. **`TASK-013`, Section 3.1 Step 2, & Section 4 Plan B:** Specify `base_url.rstrip("/") + "/"` normalization for `--live`, include `git remote add origin` + selective `git add` in `README.md` / Step 2, and update Plan B wording to **four site files**.
8. **ADRs Required (`docs/adr/`):** **No** (routine reversible static site planning details).
