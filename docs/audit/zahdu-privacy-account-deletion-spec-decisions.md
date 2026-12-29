---
document_type: grilling-decisions-log
target_document: "docs/spec/zahdu-privacy-account-deletion-spec.md"
slug: zahdu-privacy-account-deletion
phase: spec
date_created: "2026-12-29"
---

<!-- markdownlint-disable -->

# 🥊 Pólya Grilling Alignment Log

**Session Focus:** Phase 1 Technical Specification — ZAHDU Privacy Policy & Account Deletion Compliance Website (`docs/spec/zahdu-privacy-account-deletion-spec.md`)

---

## Key Decisions Settled

1. **Third-Party SDKs, Diagnostic Logs, & Camera Permission Scope (`[ASSUMPTION-001]` / `[CLARIFICATION-001]`):** Chosen **Option A**.
   - *Rationale:* Disclose only verified runtime infrastructure (**Google Play Services** + **SIMPELMAN / Diskominfo Kota Bandung** municipal backend), frame technical/error logs strictly as **transient operational & security diagnostics** (zero third-party tracking/advertising sharing), describe **Camera** access as user-initiated operational functionality (grave-plot documentation or in-app scanning), and strictly exclude Firebase Analytics/Crashlytics, deprecated Fabric, and Mapbox. Maintains 100% parity with Zahdu's live Google Play Data Safety declaration (`No data shared with third parties`, `Location → Approximate location`).
   - *Trade-Off Accepted:* If a future Zahdu APK update introduces Firebase Analytics/Crashlytics, both `index.html` and Play Console Data Safety must be updated together.

2. **Official Privacy/Deletion Contact & Inclusive Account Model (`[ASSUMPTION-002]` / `[ASSUMPTION-003]` / `[CLARIFICATION-002]`):** Chosen **Option A**.
   - *Rationale:* Standardize exclusively on Diskominfo Kota Bandung's official inbox (`android@diskominfo.bandung.go.id`) across both pages (consistent with Halo Bandung, BWM Monitoring, and Si Epon). Word `account-deletion.html` inclusively for all Zahdu account holders (whether self-registered or provisioned by UPTD Pengelolaan Pemakaman / Diskominfo admins). Include explicit runbook reminders for Play Console admins to review legacy listing email `support@codelite.id` and advise the Android team to verify in-app deletion compliance in a future APK release.
   - *Trade-Off Accepted:* Legacy vendor inbox `support@codelite.id` is not listed on the compliance website; all user privacy inquiries route centrally through Diskominfo Kota Bandung.

3. **Proportional Brand Emblem, Canonical GitHub Pages URL, & Domain Glossary (`[ASSUMPTION-004]` & Clarification Finding 1):** Chosen **Option A**.
   - *Rationale:* Reuse Diskominfo's verified official emblem `diskominfo_kota.png` (`131,854 bytes`, intrinsic `1021×846`) with proportional HTML sizing `width="87" height="72"` and CSS `object-fit: contain` (eliminating aspect distortion and guaranteeing `CLS = 0` within the `<= 200 KB` budget). Lock canonical deployment target to `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` (and `/account-deletion.html`) with strictly relative `./` paths for full portability. Seed root `CONTEXT.md` immediately.
   - *Trade-Off Accepted:* Uses the municipal Diskominfo Kota Bandung emblem rather than a separate Zahdu-specific app icon (matching Halo Bandung's approved visual precedent).

---

## Assumptions Updated

- `[ASSUMPTION-001]` & `[CLARIFICATION-001]`: **Resolved** — Confirmed Option A (Google Play Services + SIMPELMAN/Diskominfo only; transient operational diagnostic logs; user-initiated Camera operational functionality; zero Firebase/Fabric/Mapbox).
- `[ASSUMPTION-002]` & `[CLARIFICATION-002]`: **Resolved** — Confirmed inclusive web account-deletion wording covering both self-registered and admin-provisioned accounts + Android team advisory for in-app deletion in runbook.
- `[ASSUMPTION-003]`: **Resolved** — Confirmed sole official email `android@diskominfo.bandung.go.id` + official `diskominfo_kota.png` reuse + Play Console runbook check for `support@codelite.id`.
- `[ASSUMPTION-004]`: **Resolved** — Confirmed target URL `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` (with relative `./` links preserving full portability).

---

## Actionable Document Diffs (For `/to-spec` Remediation)

Apply these exact surgical edits to `docs/spec/zahdu-privacy-account-deletion-spec.md` to bring Spec Readiness Score from **94/100 → 100/100**:

1. **Section 1.3 (`REQ-003` & `REQ-006`) & Section 4.1 (`#log-data-cookies` & `#how-to-request`):**
   - Update `#log-data-cookies` to explicitly state transient operational & security diagnostic logs only (not shared with third parties, not used for advertising/profiling).
   - Update `account-deletion.html` wording requirement to explicitly cover all account holders (both self-registered and UPTD/admin-provisioned accounts).
   - Add two explicit operator checklist items under `REQ-006`: (a) verify/update legacy listing email `support@codelite.id` in Play Console Store Settings if appropriate, and (b) notify the Android team to verify in-app deletion compliance in a future APK update.
2. **Section 1.5 (`NH-05`) & Section 4.3 (`Loading`):**
   - Update emblem intrinsic dimensions from `width="72" height="72"` to `width="87" height="72"` (matching verified `1021×846` aspect ratio `1.207:1` with `object-fit: contain`).
3. **Section 2 (`Ubiquitous Language`) & Section 3 (`Assumptions & Open Clarifications`):**
   - Cross-reference seeded root `CONTEXT.md` (using full canonical term `Sistem Informasi Pelayanan Pemakaman` per `CONTEXT-FORMAT.md`).
   - Mark `[ASSUMPTION-001..004]` and `[CLARIFICATION-001..002]` as **Resolved** (zero open `[ASSUMPTION-XXX]` warnings remaining), and update Section 6.1 Value Sourcing Table sources from `[ASSUMPTION-XXX]` to `[VERIFIED: docs/audit/zahdu-privacy-account-deletion-spec-decisions.md]`.
4. **ADRs Required (`docs/adr/`):** **No** (routine reversible static HTML architecture).
