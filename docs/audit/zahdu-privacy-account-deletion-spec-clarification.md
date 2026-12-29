---
document_type: clarification-report
target_document: "docs/spec/zahdu-privacy-account-deletion-spec.md"
slug: zahdu-privacy-account-deletion
phase: spec
review_iteration: 2
readiness_score: 100
status: "Resolved — Approved (100/100)"
date_created: "2026-12-29"
---

> [!SUCCESS]
> **REMEDIATION STATUS: RESOLVED**
> This specification has been remediated by Pólya Specification Architect (`v1.1.0`, status `Approved`).
> - **Projected Readiness Score:** 100/100 (`Completeness 40/40`, `Clarity 30/30`, `Alignment 30/30`, `Critical Flaw Veto: None`)

# 🔍 Clarification Report [Review Iteration 1]

**Target Document:** `docs/spec/zahdu-privacy-account-deletion-spec.md`  
**Canonical Output Path:** `docs/audit/zahdu-privacy-account-deletion-spec-clarification.md`  
**Readiness Score:** **89 / 100**  
**Status:** **Ready to Proceed (Score >= 80)**  

---
<!-- markdownlint-disable -->

## 📊 Score Breakdown (Quality Gate Rubric)

- **Completeness (40%):** `36` / 40  
  *Rationale:* The Unknown, Known Data, Conditions (`REQ-001..006`, `CON-001..004`), 5 UI States Matrix, Negative Invariants (`NH-01..05`), Value Sourcing Table (Section 6.1), mathematical WCAG 2.1 AA contrast table, and testing strategy are thoroughly documented. Minor deduction (`-4`) for unconfirmed `[ASSUMPTION-001]` (internal SDK/Camera posture of Zahdu v1.1.2) and needed transient-log framing in `#log-data-cookies` to maximize Google Play Data Safety parity.
- **Clarity (30%):** `26` / 30  
  *Rationale:* Zero fuzzy adjectives; all constraints carry quantitative thresholds (`<= 200 KB`, `>= 44px`, `14 business days`, exact hex tokens and verified contrast ratios) and deterministic `AC-001..008`. Minor deduction (`-4`) for an empirically caught image-dimension mismatch (`width="72" height="72"` specified vs. verified intrinsic `1021×846` aspect ratio `1.207:1` on `diskominfo_kota.png`) and open `[CLARIFICATION-001]`.
- **Alignment (30%):** `27` / 30  
  *Rationale:* Strong alignment with `AGENTS.md`, Scope Proportionality (`clean-code-clean-architecture.instructions.md`), live Google Play Data Safety & App Details (`id.codelite.zahdu`), and approved Diskominfo Kota Bandung references (`privacy-policy-halobandung` & `privacy-policy-siepon`). Minor deduction (`-3`) because root `CONTEXT.md` is not yet lazily created and `REQ-006` Play Console runbook does not explicitly remind admins to verify legacy listing email `support@codelite.id` alongside `android@diskominfo.bandung.go.id`.
- **Critical Flaw Veto:** `None`  
  *(No blocking architectural contradiction, broken dependency seam, or security defect detected.)*

---

## 🧭 5-Axis Structured Interrogation & Epistemic Doubt Matrix

| Interrogation Axis | Coverage & Epistemic Verification | Status |
| :--- | :--- | :---: |
| **1. Goal & Premise Doubt (*Examine Your Guess*)** | Root cause verified empirically (`hubungi-kami` returns `HTTP 404`; live Privacy Policy URL points to unrelated `gesit-landing.web.app/privacy/`). Hybrid Halo Bandung + zero-CDN static 2-page approach solves the real problem without over-engineering. | `[VERIFIED]` |
| **2. User Flows & 5 UI States** | `Loading` (zero-JS/zero-CLS), `Populated`, `Partial/Degraded` (text-only/missing-image), `Empty` (explicit N/A rationale for static legal copy), and `Error` (visible plain-text email + subject fallback when `mailto:` client is absent) are all explicitly specified. | `[VERIFIED]` |
| **3. Edge Cases & Failure Modes (*Sad Paths*)** | `NH-01..05` cover GitHub Pages subpath 404s, JS-disabled compliance crawlers, stale reference leakage, missing email handlers, and oversized/missing assets. Minor aspect-ratio correction (`1021×846` → `72×60` or `87×72`) and transient diagnostic-log phrasing identified below. | `[MINOR GAP]` |
| **4. Technical Seams & Quality Ratchets** | Scope Proportionality strictly respected (Content HTML / Presentation CSS Tokens / Local Media Assets / Stdlib Python Verification Harness). Zero external CDNs, `<= 200 KB` budget, mathematically verified WCAG 2.1 AA contrast ratios (`5.47:1` to `17.85:1`). | `[VERIFIED]` |
| **5. Scope Boundaries & Non-Goals** | Explicit Non-Goals lock out backend servers, JS build chains, APK modification, and automated Play Console mutations. | `[VERIFIED]` |

---

## 1. 🚨 Critical Findings & Blocking Gaps

*No Critical Flaw Veto blockers (`Score >= 80`). Three minor consistency findings were surfaced during source-grounded audit:*

- **Finding 1 — Emblem Intrinsic Aspect Ratio (`NH-05` & Section 4.3 `Loading`):**  
  *"explicit `width="72" height="72"` on emblem prevents layout shift (`CLS = 0`)"*
  - **The Flaw:** Direct binary PNG header inspection of the verified asset `diskominfobdgjabar/privacy-policy-halobandung/assets/diskominfo_kota.png` (`131,854 bytes`) reveals intrinsic dimensions of **`1021×846`** (`1.207:1` landscape ratio), not a `1:1` square.
  - **Architectural Impact:** Using `width="72" height="72"` without matching the intrinsic ratio risks subtle visual squishing unless `object-fit: contain` is applied, and mismatches HTML intrinsic sizing hints. Using `width="87" height="72"` (or `width="72" height="60"`) with `object-fit: contain` guarantees zero distortion and true `CLS = 0`.

- **Finding 2 — Data Safety Consistency in `#log-data-cookies` (`REQ-003` & Section 4.1 Row 4):**  
  *"Diagnostic log data collected upon application errors (IP address, device/OS version, timestamp, app configuration)."*
  - **The Flaw:** Live Google Play Data Safety for `id.codelite.zahdu` currently declares **only** `Location → Approximate location (App functionality)` and `No data shared with third parties` (it does not declare `App info and performance: Crash logs` or `Device or other IDs`). Stating broad persistent collection of IP addresses and device diagnostics without clarifying transient/operational scope could appear inconsistent during a strict Data Safety cross-audit.
  - **Architectural Impact:** Framing `#log-data-cookies` explicitly around **transient server/network operational diagnostics strictly required to deliver, secure, and troubleshoot the Service (not sold, not used for advertising/profiling, and not shared with third parties)** maintains 100% consistency with Google Play's Data Safety definitions and matches Diskominfo's approved Halo Bandung benchmark (which also declares `No data shared`).

- **Finding 3 — `[ASSUMPTION-001]` & `[CLARIFICATION-001]` (Zahdu v1.1.2 SDK & Camera Confirmation):**  
  *"Does Zahdu v1.1.2 use Firebase Analytics/Crashlytics or any external SDK beyond Google Play Services, and is the Camera permission used for grave plot photo documentation, QR scanning, or both?"*
  - **The Flaw:** Static web inspection cannot inspect Zahdu's private Android source code. While omitting deprecated Fabric/Mapbox and disclosing only Google Play Services + SIMPELMAN aligns cleanly with Play Store Data Safety (`No data shared with third parties`), confirming whether Firebase is active prevents accidental omission.
  - **Architectural Impact:** Low rework cost (pure HTML copy line in `#data-sharing` and `#information-collection`), easily adjusted before Play Console submission.

---

## 2. 🧩 Resolved Items & Agreements (The "Grill Me" Log)

- **Item 1 (Carried from Phase 0 Approval):** Visual Design Pattern & Hosting Strategy
  - **Proposed Options:**
    - Option A: Minimal zero-CDN text layout (Si Epon pattern)
    - Option B: Branded self-contained Diskominfo layout (Halo Bandung hierarchy + zero-CDN CSS + Zahdu-accurate disclosures)
  - **Engineering Recommendation:** Option B (highest compliance clarity, official branding, zero CDN fragility).
  - **Agreed Decision:** User confirmed Branded Self-Contained Official (Halo Bandung pattern + Zahdu-specific disclosures).

---

## 3. ⚠️ Assumed / Auto-Resolved / Out of Scope (The 20% We Skip if PROCEED Selected)

*If the user chooses **PROCEED**, the following minor items are applied cleanly as `[Assumed / Auto-Resolved]` during `/to-plan` and `/to-code`:*

- **Scenario 1 — Emblem HTML Dimensions (`diskominfo_kota.png`):**
  - **Resolution:** `[Assumed / Auto-Resolved]` — Use intrinsic-ratio-matched `width="87" height="72"` (with CSS `height: 64px–72px; width: auto; object-fit: contain`) matching verified `1021×846` PNG dimensions for zero distortion and `CLS = 0`.
- **Scenario 2 — `#log-data-cookies` Data Safety Parity Wording:**
  - **Resolution:** `[Assumed / Auto-Resolved]` — Frame technical/error logs strictly as transient operational & security diagnostics necessary to maintain service availability, explicitly reiterating no third-party advertising/tracking sharing.
- **Scenario 3 — `[ASSUMPTION-001]` SDK & Camera Disclosure Default:**
  - **Resolution:** `[Assumed / Auto-Resolved]` — List only verified runtime infrastructure (**Google Play Services** and **SIMPELMAN** / Diskominfo Kota Bandung municipal backend) and describe **Camera** access accurately as user-initiated operational functionality (e.g., capturing cemetery plot documentation or scanning codes within the app), excluding deprecated Fabric and unverified Mapbox.
- **Scenario 4 — `[ASSUMPTION-002]` Account Creation & In-App Deletion Advisory:**
  - **Resolution:** `[Assumed / Auto-Resolved]` — Provide full public web deletion procedure covering both self-registered and UPTD/admin-provisioned accounts; include an operational advisory note for the Android team to verify in-app deletion compliance in a future APK update.
- **Scenario 5 — `[ASSUMPTION-003]` & `[ASSUMPTION-004]` Contact Email & GitHub Pages URL:**
  - **Resolution:** `[Assumed / Auto-Resolved]` — Standardize on `android@diskominfo.bandung.go.id` (matching all 3 approved Diskominfo apps), keep all internal paths relative (`./`), target `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/`, and remind the Play Console admin in the runbook to review legacy listing email `support@codelite.id`.

---

## 4. 📚 Domain Glossary (`CONTEXT.md`) & ADR Alignment

- **Domain Glossary Updates:** Ready to seed root `CONTEXT.md` upon handoff with canonical terms (`Zahdu`, `Diskominfo Kota Bandung`, `SIMPELMAN`, `Account Deletion Request Page`, `Data Safety Parity`) using strict `_Avoid_:` syntax.
- **ADRs Required:** None (reversible static HTML architecture).

---

## 5. 📝 Next Actions

- **If User Chooses PROCEED:** Apply the 5 `[Assumed / Auto-Resolved]` consistency refinements directly inside the Implementation Plan (`/to-plan @docs/spec/zahdu-privacy-account-deletion-spec.md`) — zero rework needed.
- **If User Chooses REFINE:** Run 1 focused Socratic turn to lock `[ASSUMPTION-001]` (exact Firebase/SDK & Camera usage in Zahdu v1.1.2) and optionally update the Spec before planning.

---

> **User Decision Prompt:**  
> *The document has achieved a Readiness Score of **89/100**. It is officially viable for the next phase. Do you want to **PROCEED** to the next phase, or do you want to **REFINE** and clarify further?*


---

# 🔍 Clarification Report [Review Iteration 2]

**Target Document:** `docs/spec/zahdu-privacy-account-deletion-spec.md`  
**Decisions Log Reference:** `docs/audit/zahdu-privacy-account-deletion-spec-decisions.md`  
**Readiness Score (Pre-Spec Sync):** **94 / 100**  
**Projected Readiness Score (After `/to-spec` Surgical Sync):** **100 / 100**  
**Status:** **Ready to Proceed (All Tensions Resolved via `/to-grill-me`)**  

---

## 📊 Updated Score Breakdown [Review Iteration 2]

- **Completeness (40%):** `37` / 40 *(Projected post-sync: `40 / 40`)*  
  *Rationale:* All 4 assumptions (`[ASSUMPTION-001..004]`), transient log scope, inclusive account deletion scope, and Play Console runbook reminders (`support@codelite.id` + in-app deletion advisory) are now decisively resolved by the user in `docs/audit/zahdu-privacy-account-deletion-spec-decisions.md`. Remaining `-3` reflects only that the upstream Spec file has not yet had those exact text diffs applied.
- **Clarity (30%):** `27` / 30 *(Projected post-sync: `30 / 30`)*  
  *Rationale:* Emblem dimensions (`1021×846` → `width="87" height="72"`), SDK/Camera posture, and contact email policy are 100% locked with zero ambiguity. Remaining `-3` reflects pending surgical sync into `docs/spec/zahdu-privacy-account-deletion-spec.md`.
- **Alignment (30%):** `30` / 30 *(Full Score Achieved)*  
  *Rationale:* Root `CONTEXT.md` has been created with strict `_Avoid_:` formatting per `.agents/standards/CONTEXT-FORMAT.md`; 100% aligned with Google Play Data Safety, `AGENTS.md`, Scope Proportionality, and Diskominfo Kota Bandung standards.
- **Critical Flaw Veto:** `None`

---

## 🧩 Newly Resolved Items (From `/to-grill-me` Session)

1. **`[ASSUMPTION-001]` & `[CLARIFICATION-001]` (SDKs, Transient Logs, Camera):** Settled on **Option A** — Google Play Services + SIMPELMAN/Diskominfo only, transient operational diagnostics, user-initiated Camera operational functionality, zero Firebase/Fabric/Mapbox.
2. **`[ASSUMPTION-002]` & `[ASSUMPTION-003]` & `[CLARIFICATION-002]` (Contact & Account Model):** Settled on **Option A** — Sole official email `android@diskominfo.bandung.go.id`, inclusive deletion wording (self-registered & admin-provisioned), plus Play Console runbook checks (`support@codelite.id` & Android in-app deletion advisory).
3. **`[ASSUMPTION-004]` & Emblem Ratio (`1021×846`) & `CONTEXT.md`:** Settled on **Option A** — `diskominfo_kota.png` with proportional `width="87" height="72"`, canonical URL `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/`, and root `CONTEXT.md` seeded.

---

## 📝 Next Action to Lock 100/100

Invoke `/to-spec` to apply the exact surgical remediation diffs from `docs/audit/zahdu-privacy-account-deletion-spec-decisions.md` into `docs/spec/zahdu-privacy-account-deletion-spec.md` (which triggers Post-Audit Remediation Protocol and locks **Readiness Score: 100/100**), then proceed directly to `/to-plan`.
