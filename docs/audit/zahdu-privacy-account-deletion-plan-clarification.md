---
document_type: clarification-report
target_document: "docs/plan/zahdu-privacy-account-deletion-plan.md"
slug: zahdu-privacy-account-deletion
phase: plan
review_iteration: 2
readiness_score: 100
status: "Resolved — Approved (100/100)"
date_created: "2026-12-29"
---

> [!SUCCESS]
> **REMEDIATION STATUS: RESOLVED**
> This implementation plan has been remediated by Pólya Tactical Planner (`v1.1.0`, fully synced with Spec `v1.1.0`).
> - **Projected Readiness Score:** 100/100 (`Completeness 40/40`, `Clarity 30/30`, `Alignment 30/30`, `Critical Flaw Veto: None`)

# 🔍 Clarification Report [Review Iteration 1]

**Target Document:** `docs/plan/zahdu-privacy-account-deletion-plan.md`  
**Canonical Output Path:** `docs/audit/zahdu-privacy-account-deletion-plan-clarification.md`  
**Readiness Score:** **87 / 100**  
**Status:** **Ready to Proceed (Score >= 80)**  

---
<!-- markdownlint-disable -->

## 📊 Score Breakdown (Quality Gate Rubric)

- **Completeness (40%):** `34` / 40  
  *Rationale:* Vertical tracer bullets (`TASK-000` through `TASK-016`), speed-tiered verification commands (`check:task`, `check:full`, `check:browser`, `check:live`), Contingency Plan B, Rollback Strategy, and Traceability Coverage Matrix cover every `REQ-001..006`, `CON-001..004`, and `AC-001..008`. Minor deductions (`-6`) for: (a) omitting `REQ-006` `<meta name="description">`, Open Graph (`og:title`/`og:description`), and favicon `<link rel="icon">` from `TASK-001`/`TASK-004`/`verify_site.py`; (b) omitting `.gitignore` for `scripts/__pycache__/`, `*.pyc`, and `_preview/`; (c) omitting the `320px` extreme viewport boundary required by Spec §7 and `CON-002` in `TASK-011`; and (d) not scanning `assets/styles.css` for external `@import` / `url(http...)` calls.
- **Clarity (30%):** `25` / 30  
  *Rationale:* Sizing, dependencies, and owners/dates are crisp and concrete. Minor deductions (`-5`) for: (a) **Phase 1 `index.html` 0-byte ambiguity** — the repo currently contains an empty 0-byte `index.html` `[VERIFIED: disk check]`, so running `check:task` "on every existing page" in `TASK-002` will either fail on empty `index.html` or falsely pass link-existence checks on a blank page; (b) `--live <base_url>` concatenation hazard if trailing `/` is omitted in `TASK-013`; (c) `codelite.id` email match needing strict regex (`@codelite\.id`) so `id.codelite.zahdu` is not falsely flagged; and (d) `TASK-015` Step 2 omitting `git remote add origin` and selective `git add` (Rule 11).
- **Alignment (30%):** `28` / 30  
  *Rationale:* Strong alignment with Spec `v1.1.0` (`Approved`, 100/100), `docs/audit/zahdu-privacy-account-deletion-spec-decisions.md`, Scope Proportionality, and `AGENTS.md` Rule 11 (no auto-commit). Minor deductions (`-2`) for: (a) `TASK-004` prose mentioning `SIMPELMAN` without noting full canonical form `Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)` on first use per `CONTEXT.md`; and (b) Plan B prose saying "the same three files" instead of "the same four files" (`index.html`, `account-deletion.html`, `assets/styles.css`, `assets/diskominfo_kota.png`).
- **Critical Flaw Veto:** `None`  
  *(No blocking architectural contradiction, horizontal slicing violation, XL task, or security defect detected.)*

---

## 🧭 5-Axis Structured Interrogation & Epistemic Doubt Matrix

| Interrogation Axis | Coverage & Epistemic Verification | Status |
| :--- | :--- | :---: |
| **1. Goal & Premise Doubt (*Examine Your Guess*)** | Delivering `account-deletion.html` first in Phase 1 directly targets the active Google Play enforcement flag (`January 9, 2027`). Submitting by `2027-01-05` leaves a 4-day review buffer. Premise is sound. | `[VERIFIED]` |
| **2. User Flows & 5 UI States** | Static page states (`Loading`, `Populated`, `Partial/Degraded`, `Empty` N/A, `Error` plain-text email fallback) are carried cleanly from Spec §4.3. `REQ-006` metadata (Open Graph/description/favicon) should be explicitly bound into `TASK-001`, `TASK-004`, and `verify_site.py`. | `[MINOR GAP]` |
| **3. Edge Cases & Failure Modes (*Sad Paths*)** | `NH-01..05` are explicitly tested by `TASK-009` mutation self-tests. Four edge gaps caught: 0-byte `index.html` during Phase 1 `check:task`, CSS `@import`/`url(http...)` leak check, missing trailing `/` in `--live <base_url>`, and `320px` narrow-screen overflow check in `TASK-011`. | `[MINOR GAP]` |
| **4. Technical Seams & Quality Ratchets** | Clean 4-way SRP separation (`HTML` / `styles.css` / `diskominfo_kota.png` / `scripts/`). Payload budget math holds: `131,854 B` emblem leaves `72,946 B` (`~71 KB`) for HTML + CSS within `204,800 B` ceiling. Zero external CDNs; Python 3.12.10 and Git 2.56.1 verified installed locally `[VERIFIED: shell check]`. | `[VERIFIED]` |
| **5. Scope Boundaries & Non-Goals** | Strictly honors Spec Non-Goals (no backend, no APK edits, no JS build pipeline, no auto-Play-Console mutation, no auto-commit). `_config.yml` excludes internal SDLC files from Jekyll output. Needs `.gitignore` for `__pycache__/` and `_preview/`. | `[MINOR GAP]` |

---

## 1. 🚨 Findings & Non-Blocking Gaps

*No Critical Flaw Veto blockers (`Score >= 80`). Seven concrete precision fixes will prevent friction during `/to-code`:*

- **Finding 1 — Phase 1 `index.html` 0-Byte Paradox (`TASK-001` & `TASK-002`):**  
  *Plan text:* `check:task` runs *"on every existing page"* and `TASK-001` checks *"local file existence"*.
  - **The Flaw:** `[VERIFIED: filesystem]` `index.html` already exists on disk as a **`0-byte` file**. Running `verify_site.py` against all existing `.html` files in Phase 1 will either fail immediately on empty `index.html` (`lang="en"`, `<title>`, `<h1>` missing) or silently pass `account-deletion.html`'s `./index.html` link while pointing to a blank file.
  - **Impact:** Unnecessary Phase 1 `check:task` failure or false confidence in `TASK-002`.

- **Finding 2 — Missing `REQ-006` Head Metadata Checks (`TASK-001`, `TASK-004`, `TASK-005`):**  
  *Spec `REQ-006` requires:* `<meta name="description">`, Open Graph `og:title`/`og:description`, and favicon `<link rel="icon" href="./assets/diskominfo_kota.png">`.
  - **The Flaw:** None of `TASK-001`, `TASK-004`, or `TASK-005` explicitly instruct adding or asserting those tags.
  - **Impact:** Spec compliance gap on static metadata unless checked during implementation.

- **Finding 3 — Missing CSS External Reference Check (`CON-001` & `TASK-001`):**  
  *Plan text:* Checks *"zero external stylesheet/script/font/img"* in HTML.
  - **The Flaw:** Does not inspect `assets/styles.css` for `@import url("https://...")` or `url("http...")`.
  - **Impact:** An accidental font CDN import inside CSS would bypass `verify_site.py`.

- **Finding 4 — `--live <base_url>` Trailing-Slash Bug (`TASK-013`):**  
  *Plan text:* *"fetches `<base_url>` and `<base_url>account-deletion.html`"*.
  - **The Flaw:** Passing `https://diskominfobdgjabar.github.io/privacy-policy-zahdu` without a trailing `/` produces `.../privacy-policy-zahduaccount-deletion.html` (`HTTP 404`).
  - **Impact:** False live-check failure during `TASK-015` Step 4.

- **Finding 5 — `codelite.id` Forbidden Pattern Precision (`TASK-005`):**  
  *Plan text:* Forbidden string *"codelite.id as an email"*.
  - **The Flaw:** A naive substring check for `codelite.id` fails on nothing right now, wait — `id.codelite.zahdu` does not contain `codelite.id`, **however** a loose pattern matching `codelite` would falsely fail on `id.codelite.zahdu`. Specify exact regex `r"@codelite\.id\b"` (and allow `https://play.google.com/store/apps/details?id=id.codelite.zahdu` + text `id.codelite.zahdu`).
  - **Impact:** Clearer verifier implementation with zero false positives.

- **Finding 6 — Missing `.gitignore`, `git remote add`, and `320px` Viewport Check (`TASK-000`, `TASK-011`, `TASK-015`):**  
  - Running `python -m unittest` in `TASK-009` creates `scripts/__pycache__/` and `TASK-011` creates `_preview/`. A minimal `.gitignore` prevents accidental staging of build/preview artifacts.
  - `TASK-011` tests `375×812` and `1280×800`, omitting the `320px` extreme narrow-screen boundary listed in Spec §7 (`overflow-wrap: anywhere` on `android@diskominfo.bandung.go.id`).
  - `TASK-015` Step 2 should remind the operator to run `git remote add origin https://github.com/diskominfobdgjabar/privacy-policy-zahdu.git` and use selective `git add` (per `AGENTS.md` Rule 11).

- **Finding 7 — Minor Terminology & Count Alignment (`CONTEXT.md` & Plan B):**  
  - `TASK-004` mentions `SIMPELMAN` — ensure `index.html` spells out **`Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)`** on first mention per `CONTEXT.md`.
  - Section 4 Plan B says *"the same three files"* — actually **four** published files (`index.html`, `account-deletion.html`, `assets/styles.css`, `assets/diskominfo_kota.png`), or *"the two HTML pages plus `assets/`"*.
  - Add a subtle awareness note on `_config.yml`: Jekyll `exclude:` hides `docs/`, `scripts/`, `AGENTS.md`, `CONTEXT.md`, and `README.md` from the rendered GitHub Pages site, though they remain viewable inside the **public** GitHub source repository (acceptable because zero secrets or PII are stored).

---

## 2. 🧩 Resolved Items & Agreements (Verified Against Reality)

- **Environment Check:** `[VERIFIED: shell]` `git version 2.56.1.windows.1` and `Python 3.12.10` are installed and ready on Windows PowerShell.
- **No Existing Config Conflicts:** `[VERIFIED: filesystem]` `_config.yml` does not exist yet; `CONTEXT.md` exists; `index.html` is `0` bytes; `docs/audit/` contains the two prior Spec audit artifacts (`spec-clarification.md`, `spec-decisions.md`).
- **Jekyll vs. `.nojekyll` Choice:** `_config.yml` with `exclude:` is **strictly better** than `.nojekyll` here because `.nojekyll` would publish `docs/`, `scripts/`, and `AGENTS.md` as browsable GitHub Pages URLs.
- **Deadline Math:** From `2026-12-29` to `2027-01-09` is 11 calendar days; target submission `2027-01-05` preserves a 4-day review buffer.

---

## 3. ⚠️ Assumed / Auto-Resolved / Out of Scope (The 20% We Skip if PROCEED Selected)

*If the user chooses **PROCEED**, `/to-code` applies these 7 concrete micro-refinements automatically while executing the existing tasks — zero extra planning round needed:*

- **Resolution 1 — Phase 1 `index.html` Scope:** `[Assumed / Auto-Resolved]` — `scripts/verify_site.py` accepts `--pages <list>` (or skips `0-byte` `index.html` with a clear `SKIP (pending TASK-004)` warning in Phase 1 only); from `TASK-005` onward, both pages are strictly mandatory (0-byte fails).
- **Resolution 2 — `REQ-006` Head Metadata:** `[Assumed / Auto-Resolved]` — Include `<meta name="description">`, `og:title`, `og:description`, and `<link rel="icon" type="image/png" href="./assets/diskominfo_kota.png">` in both pages and assert them in `verify_site.py`.
- **Resolution 3 — CSS External Scan:** `[Assumed / Auto-Resolved]` — `verify_site.py` reads `assets/styles.css` and fails on `@import` or `url(...)` pointing to `http://`, `https://`, or `//`.
- **Resolution 4 — `--live` URL Normalization:** `[Assumed / Auto-Resolved]` — Normalize `<base_url>` via `base_url.rstrip("/") + "/"` before joining `account-deletion.html`.
- **Resolution 5 — Forbidden Email Regex:** `[Assumed / Auto-Resolved]` — Match `r"@codelite\.id\b"` (case-insensitive) so `id.codelite.zahdu` stays allowed while vendor email leakage fails.
- **Resolution 6 — `.gitignore` & `320px` Check & Selective `git add`:** `[Assumed / Auto-Resolved]` — Create `.gitignore` (`__pycache__/`, `*.pyc`, `_preview/`) in `TASK-000`; include `320×568` in `TASK-011` browser check; document `git remote add origin` + selective `git add` in `README.md` (`TASK-013`).
- **Resolution 7 — `CONTEXT.md` First-Mention Form & Plan B Wording:** `[Assumed / Auto-Resolved]` — Use `Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)` on first mention in `index.html` and `account-deletion.html`, and copy all four site files (`index.html`, `account-deletion.html`, `assets/styles.css`, `assets/diskominfo_kota.png`) if invoking Plan B.

---

## 4. 📚 Domain Glossary (`CONTEXT.md`) & ADR Alignment

- **Domain Glossary Updates:** None required (`CONTEXT.md` already matches all canonical terms; ensured first-mention expansion of `Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)` in Resolution 7).
- **ADRs Required:** None (reversible static HTML architecture).

---

## 5. 📝 Next Actions

- **If User Chooses PROCEED:** Move directly to `/to-code @docs/plan/zahdu-privacy-account-deletion-plan.md` applying Resolutions 1–7 seamlessly during task execution.
- **If User Chooses REFINE:** Invoke `/to-plan` (Post-Audit Remediation) to fold Findings 1–7 into `docs/plan/zahdu-privacy-account-deletion-plan.md` v1.1.0 before coding, or answer a focused question on any single trade-off (e.g., public vs. private source repo visibility).

---

> **User Decision Prompt:**  
> *The document has achieved a Readiness Score of **87/100**. It is officially viable for the next phase. Do you want to **PROCEED** to the next phase, or do you want to **REFINE** and clarify further?*


---

# 🔍 Clarification Report [Review Iteration 2]

**Target Document:** `docs/plan/zahdu-privacy-account-deletion-plan.md`  
**Decisions Log Reference:** `docs/audit/zahdu-privacy-account-deletion-plan-decisions.md`  
**Readiness Score (Pre-Plan Sync):** **93 / 100**  
**Projected Readiness Score (After `/to-plan` Surgical Sync):** **100 / 100**  
**Status:** **Ready to Proceed (All Plan Tensions & Spec Alignments Settled via `/to-grill-me`)**  

---

## 📊 Updated Score Breakdown [Review Iteration 2]

- **Completeness (40%):** `37` / 40 *(Projected post-sync: `40 / 40`)*  
  *Rationale:* All missing checks (`REQ-006` `<head>` metadata, CSS `@import`/`url()` zero-CDN scan, `.gitignore`, `320×568` extreme viewport check, and CSS negative mutation test) are explicitly settled in `docs/audit/zahdu-privacy-account-deletion-plan-decisions.md`. Remaining `-3` reflects pending surgical sync into `docs/plan/zahdu-privacy-account-deletion-plan.md`.
- **Clarity (30%):** `27` / 30 *(Projected post-sync: `30 / 30`)*  
  *Rationale:* Phase 1 0-byte `index.html` paradox cleanly solved via `--pages account-deletion.html` (fail-fast, zero silent skips), `--live` trailing-slash normalization specified, `r"@codelite\.id\b"` regex locked, and `git remote add origin` + selective `git add` documented. Remaining `-3` reflects pending surgical sync into the Plan file.
- **Alignment (30%):** `29` / 30 *(Projected post-sync: `30 / 30`)*  
  *Rationale:* Public repo hygiene policy settled (`.agents/` and `AGENTS.md` gitignored; `scripts/`, `docs/`, `CONTEXT.md` preserved with `_config.yml` exclusion from Pages), first-mention `Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)` aligned with `CONTEXT.md`, and Plan B four-file count corrected. Remaining `-1` reflects pending surgical sync into the Plan file.
- **Critical Flaw Veto:** `None`

---

## 🧩 Newly Resolved Items (From `/to-grill-me` Session)

1. **Phase 1 `index.html` 0-Byte Verification (`TASK-001`, `TASK-002`, `TASK-005`):** Settled on **Option A** — `--pages account-deletion.html` in Phase 1 (strict fail-fast), full mandatory two-page validation from Phase 2 onward.
2. **Public GitHub Repo Hygiene & `.gitignore` (`TASK-000`, `TASK-013`, `TASK-015`):** Settled on **Option A** — `.gitignore` hides `.agents/`, `AGENTS.md`, `__pycache__/`, `*.pyc`, `_preview/`; GitHub repo versions site + `scripts/` + `docs/` + `CONTEXT.md` + `README.md` + `_config.yml`; GitHub Pages serves only the 2 HTML pages and `assets/`.
3. **7 Mechanical Spec-Parity Diffs:** Confirmed (`REQ-006` metadata, CSS external URL scan, `r"@codelite\.id\b"`, `320×568` check, `--live` trailing-slash normalization, selective `git add` + remote setup, `CONTEXT.md` full name + Plan B four-file wording).

---

## 📝 Next Action to Lock 100/100

Invoke `/to-plan` Post-Audit Remediation to apply all settled diffs from `docs/audit/zahdu-privacy-account-deletion-plan-decisions.md` into `docs/plan/zahdu-privacy-account-deletion-plan.md` (`v1.1.0`), locking **Readiness Score: 100/100** before entering `/to-code`.
