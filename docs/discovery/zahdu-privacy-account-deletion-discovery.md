---
document_type: discovery-draft
slug: zahdu-privacy-account-deletion
status: Approved for Spec
target_repository: privacy-policy-zahdu
app_package_id: id.codelite.zahdu
created_date: 2026-12-29
compliance_deadline: 2027-01-09
---

<!-- markdownlint-disable -->

# 🔭 Project Discovery Draft: ZAHDU Privacy Policy & Account Deletion Compliance Site

**Document Type:** Phase 0 Discovery Draft  
**Target Repository:** `privacy-policy-zahdu` (Public GitHub Pages site for Google Play package `id.codelite.zahdu`)  
**Status:** **Approved for Spec**  
**Architect:** Veteran Principal Fullstack Engineer  

---

## 1. Problem Statement & Business Opportunity (Getting Acquainted)

*Pólya Heuristic: Familiarity and Conception (Pólya, 1945, p. 33). Understand the problem as a whole, its primary purpose, and its overarching value.*

- **The Problem:** The Android application **Zahdu** (`id.codelite.zahdu`), published by **Diskominfo Kota Bandung** on Google Play, currently fails Google Play's **User Data — Account Deletion Requirement** and has a mismatched **Privacy Policy URL**:
  1. **Broken Account Deletion Link (Active Enforcement — Deadline: January 9, 2027):** `[VERIFIED: Google Play Console policy notice screenshot]` The Data Safety form declares that Zahdu allows users to create an account, and points the Account Deletion Link to `https://diskominfo.bandung.go.id/hubungi-kami`. Live HTTP verification confirms this URL returns **HTTP 404 (Not Found)**. Failure to remediate by **January 9, 2027** risks app update rejection or store enforcement action.
  2. **Mismatched Privacy Policy URL on Play Store:** `[VERIFIED: play.google.com/store/apps/datasafety?id=id.codelite.zahdu]` The live Play Store listing currently points its Privacy Policy link to `https://gesit-landing.web.app/privacy/`, which serves a completely unrelated application page (`<title>Gesit Banget</title>` — a legacy vendor landing page) instead of an official Diskominfo Kota Bandung privacy policy for Zahdu.
  3. **Empty Local Repository:** `[VERIFIED: index.html:1]` The local workspace `d:\DeployAplikasi\privacy-policy-zahdu` currently contains a 0-byte `index.html`, no `account-deletion.html`, no initialized Git repository, and no published `diskominfobdgjabar/privacy-policy-zahdu` GitHub Pages repository (`HTTP 404` on GitHub API check).
- **Business Value & Why Now:** Publishing a compliant, accurate, and dedicated public Privacy Policy + Account Deletion web resource (matching the proven pattern already approved by Google Play for other Diskominfo Kota Bandung apps) resolves the **January 9, 2027** compliance deadline, prevents Play Store enforcement against an active civic service (5,000+ downloads), and aligns Zahdu's public disclosures with Diskominfo Kota Bandung's official standards.
- **Target Persona & Users:**
  - **Primary Users:** Citizens/heirs and UPTD Pengelolaan Pemakaman staff using Zahdu (cemetery plot control & burial reuse prioritization integrated with SIMPELMAN) who need transparent privacy disclosures and a reliable way to request account and data deletion.
  - **Compliance Reviewers:** Google Play automated crawlers and manual policy reviewers auditing Data Safety declarations, Privacy Policy accuracy, and Account Deletion accessibility.
  - **Maintainers:** Diskominfo Kota Bandung mobile app administrators updating Play Console App Content declarations and maintaining GitHub Pages repositories under `diskominfobdgjabar.github.io`.

### 1.1 Anti-"Yes-Man" Premise Critique & Failure Inversion

- **Problem vs. Solution:** Building a static 2-page GitHub Pages site (`index.html` + `account-deletion.html`) is the right lightweight technical solution—there is no need for a backend server, database, or JavaScript framework. However, **blindly cloning** one of the reference HTML templates (Halo Bandung, BWM Monitoring, or Si Epon) without reconciling Zahdu's actual Play Store declarations will introduce factual contradictions.
- **Inversion ("Why Might This Fail in Production / Play Review?"):**
  1. **Operational Gap (Highest Risk):** Writing HTML files in the local workspace alone does **not** clear the January 9, 2027 enforcement. Remediation only succeeds if all three steps occur: (a) deploying to public HTTPS GitHub Pages returning `HTTP 200`, (b) updating both the **Privacy Policy URL** and **Data Safety Account Deletion URL** in Google Play Console, and (c) submitting the App Content declaration for review before the deadline.
  2. **Data Safety Contradiction:** Copying Halo Bandung or Si Epon verbatim would claim *"third-party services that collect information to identify users (Firebase, Fabric, Mapbox)"* and *"does not collect location"*—which directly contradicts Zahdu's live Play Store Data Safety declaration (**No data shared with third parties**; **Collects Approximate location for App functionality**) and its declared **Camera** permission.
  3. **In-App Account Deletion Requirement:** Google Play's User Data policy requires apps that allow in-app account creation to provide **both** a web deletion link (addressed by this repo) **and** an in-app deletion path. While the current notice specifically flags the broken web URL, a subsequent review could audit the in-app flow inside the Zahdu Android APK.
- **Simpler Alternative (20/80 Baseline):** A zero-dependency, self-contained 2-file static site (`index.html` + `account-deletion.html`) deployed to `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` satisfies 100% of Google Play's web compliance criteria with zero build pipeline or hosting cost.

---

## 2. The Unknown, Known Data, and Operational Bounds

*Pólya Heuristic: Isolate the principal parts of the problem: What is the unknown? What are the data? What is the condition?*

| Element | Description |
| :--- | :--- |
| **The Unknown** | The exact information architecture, legal/policy disclosure content, visual design system, and deployment URLs for Zahdu's public **Privacy Policy** (`index.html`) and **Account Deletion Request** (`account-deletion.html`) pages so they pass Google Play Policy review and accurately reflect `id.codelite.zahdu`. |
| **Known Data** | **Workspace:** Empty 0-byte `index.html` `[VERIFIED: index.html:1]`; `AGENTS.md` project description `[VERIFIED: AGENTS.md:4]`; no `docs/ARCHITECTURE.md` yet.<br>**Google Play Listing (`id.codelite.zahdu`, v1.1.2, updated Jul 29, 2024, 5,000+ downloads):** `[VERIFIED: play.google.com/store/apps/details?id=id.codelite.zahdu]` App name `Zahdu`; Developer `Diskominfo Kota Bandung` (`Dinas Komunikasi dan Informatika Kota Bandung`); Category `Tools`; Rated `3+`; Purpose: grave plot control & overlap prioritization (2 years 6 months unvisited criteria, integrating with SIMPELMAN); Declared permissions: `Camera` (take pictures and videos), `view network connections`, `full network access`, `read Google service configuration`; Support emails on listing: `support@codelite.id` and `android@diskominfo.bandung.go.id`; Office address: `Jl. Wastukancana No.2, Babakan Ciamis, Sumur Bandung, Kota Bandung, Jawa Barat 40117, Indonesia`.<br>**Google Play Data Safety:** `[VERIFIED: play.google.com/store/apps/datasafety?id=id.codelite.zahdu]` Data shared: `No data shared with third parties`; Data collected: `Location → Approximate location (App functionality)`; Security: `Data is encrypted in transit`, `You can request that data be deleted`.<br>**Broken Policy Links:** Privacy Policy currently `https://gesit-landing.web.app/privacy/` (wrong app: *Gesit Banget*); Data Safety Deletion URL currently `https://diskominfo.bandung.go.id/hubungi-kami` (`HTTP 404`).<br>**Approved Diskominfo Prior Art:** 3 live GitHub Pages references (`privacy-policy-halobandung`, `privacy-policy-bwmmonitoring`, `privacy-policy-siepon`) plus 40+ existing repos under `diskominfobdgjabar`. |
| **The Conditions & Invariants** | 1. **Google Play Privacy Policy Rules:** Must be hosted on an active, publicly accessible HTTPS URL (no login wall, no PDF-only requirement, `HTTP 200`), explicitly reference `Zahdu` and/or `Diskominfo Kota Bandung`, include a valid privacy contact (`android@diskominfo.bandung.go.id`), and remain consistent with the Play Console Data Safety form.<br>2. **Google Play Account Deletion Rules:** Must have a dedicated, active HTTPS URL explicitly naming `Zahdu` and `Diskominfo Kota Bandung`, detailing clear steps to request account/data deletion, specifying what data is deleted, what data may be retained (and why), and typical processing timeframe (e.g., up to 14 business days).<br>3. **Deadline Constraint:** Live URLs must be published and updated in Google Play Console before **January 9, 2027**.<br>4. **Static Hosting Constraint:** Pure static HTML/CSS (and optional local assets) compatible with GitHub Pages at `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` without requiring a build step.<br>5. **Accessibility & Responsiveness:** Mobile-first readable layout (`viewport`, semantic landmarks `<main>`, `<section>`, `<article>`, `<h1>`–`<h2>` hierarchy, WCAG AA color contrast). |

---

## 3. Codebase Exploration & Architectural Critique

*Pólya Heuristic: Decomposing and Recombining (p. 75) & Analogy (p. 37). Examine existing components, critique architectural debt, and look for analogous solutions.*

### 3.1 Existing Topography Analysis

> [!NOTE]
> **Greenfield Project & Architecture Map Notice:** This workspace is effectively a greenfield static website repository (`index.html` is 0 bytes `[VERIFIED: index.html:1]`, Git is not yet initialized, and `docs/ARCHITECTURE.md` does not exist). Once the file structure is finalized, `/to-map` can optionally record the minimal static-site topography in `docs/ARCHITECTURE.md` (applying Scope Proportionality from `.agents/instructions/clean-code-clean-architecture.instructions.md` — no artificial 4-layer backend directories for a static HTML site).

- **Relevant Files in Workspace:**
  - `index.html` `[VERIFIED: index.html:1]`: Currently empty (`0 bytes`). Target entry point for the Zahdu Privacy Policy page.
  - `AGENTS.md` `[VERIFIED: AGENTS.md:4]`: Confirms project purpose (`id.codelite.zahdu`, cemetery-management app for burial plots and heirs' visitation history).
  - Missing files: `account-deletion.html` (dedicated public account deletion page), optional `assets/` (official Diskominfo emblem / favicon), and Git repository remote targeting `diskominfobdgjabar/privacy-policy-zahdu`.
- **Architectural & Compliance Vulnerabilities Identified:**
  - **Broken External Dependency:** Relying on external portal routes (`diskominfo.bandung.go.id/hubungi-kami`) or third-party vendor domains (`gesit-landing.web.app/privacy/`) caused silent `404` breakage and app-identity mismatch outside the mobile team's control.
  - **Template Drift Risk in Reference Repos:** `[VERIFIED: halobandung.html, bwmmonitoring.html, siepon.html]` The older/copied templates include deprecated **Fabric** SDK references (sunset in 2020) and inconsistent third-party SDK lists (e.g., Mapbox) that do not match Zahdu's declared Data Safety posture.

### 3.2 Analogous Solutions & Prior Art

Comparison of the three approved Diskominfo Kota Bandung reference sites verified via live fetch and GitHub API inspection:

| Attribute | Halo Bandung (`privacy-policy-halobandung`) | Si Epon (`privacy-policy-siepon`) | BWM Monitoring (`privacy-policy-bwmmonitoring`) |
| :--- | :--- | :--- | :--- |
| **Repo Files** | `index.html`, `account-deletion.html`, `assets/` (`diskominfo_kota.png`, `ic_profile.png`) | `index.html`, `account-deletion.html` | `index.html` only |
| **Account Deletion Strategy** | Dedicated app-specific `./account-deletion.html` in same repo | Dedicated app-specific `./account-deletion.html` in same repo | External link to shared generic Indonesian page (`diskominfobdgjabar.github.io/account-deletion-policy/`) |
| **UI & Styling Stack** | Bootstrap 5.3.8 CDN + Google Sans font + 2-column cards + Quick Summary panel + official Diskominfo logo | Zero external CDN dependencies; pure semantic HTML + self-contained CSS single-column card | Bootstrap 5.3.2 CDN + custom CSS single-column card |
| **Language** | Formal English (both pages) | Formal English (both pages) | English Privacy Policy + Indonesian external deletion page (mismatch) |
| **Contact & SLA** | `android@diskominfo.bandung.go.id`; 14 business days | `android@diskominfo.bandung.go.id`; 14 business days | `android@diskominfo.bandung.go.id`; 14 business days |
| **Compliance Strength** | **Highest** (dedicated URL, matching branding, Play Store button, Quick Summary) | **High** (dedicated URL, zero CDN failure risk, clean semantic HTML) | **Moderate** (shared generic deletion URL carries higher reviewer rejection risk) |

---

## 4. Candidate Architectures & Trade-Off Matrix

*Pólya Heuristic: The Inventor's Paradox (p. 121) — Evaluate whether a cleaner, self-contained pattern provides higher reliability and maintainability than ad-hoc cloning.*

| Dimension | Option A: Zero-Dependency Minimal (Si Epon Pattern) | Option B: Branded Self-Contained Official (Hybrid Halo Bandung + Zero-CDN Reliability) | Option C: Shared Deletion Page (BWM Pattern) |
| :--- | :--- | :--- | :--- |
| **Summary** | `index.html` + `account-deletion.html` using pure custom CSS, single-column layout, no images or external CDNs. | `index.html` + `account-deletion.html` + local `assets/` (Diskominfo Kota Bandung emblem & favicon) with Halo Bandung's polished hero, Quick Summary sidebar, Google Play CTA, and card hierarchy—implemented in clean, self-contained CSS (or optional Bootstrap CDN) with **Zahdu-accurate** Data Safety & Permission disclosures. | `index.html` only, linking Data Safety deletion URL to shared `account-deletion-policy/` repo. |
| **Google Play Compliance Fidelity** | High — dedicated Zahdu URLs, clear English disclosures. | **Highest** — dedicated Zahdu URLs, official Diskominfo Kota Bandung visual identity, explicit Play Store link (`id.codelite.zahdu`), and exact parity with Zahdu's Data Safety declaration. | Medium-Low — generic shared page does not name `Zahdu` specifically and switches language to Indonesian. |
| **External Dependency & Resilience** | Zero external CDN risk (`HTTP 200` guaranteed even offline/restricted). | Minimal/Zero runtime fragility if CSS is self-contained (avoids CDN outage while keeping Halo Bandung's visual polish). | Depends on external repo + Bootstrap CDN. |
| **Complexity & Effort** | Low (~2 static HTML files). | Low-Moderate (~2 static HTML files + 1–2 small PNG/SVG brand assets). | Low, but higher rejection risk on review. |
| **Reversibility (Two-Way Door?)** | Easy to upgrade styling later. | Easy to maintain and reuse as Diskominfo's clean baseline template for future apps. | Requires re-submitting Play Console URLs if rejected. |
| **Recommendation** | Strong lightweight fallback | **[RECOMMENDED]** | Not Recommended |

---

## 5. Technical Feasibility Spikes & Open Risks

*Pólya Heuristic: Auxiliary Problem (p. 50). Identify open factual unknowns and verification checks required before finalizing policy copy in `/to-spec`.*

> [!WARNING] [ASSUMPTION-001]: **Zahdu App Data Collection & Third-Party SDK Reality** — Google Play's public Data Safety page declares **Approximate location (App functionality)** and **No data shared with third parties**, while APK permissions include **Camera** (`take pictures and videos`) and **Google service configuration**. It is currently unverified whether Zahdu actually uses Firebase Analytics/Crashlytics, Google Maps/Mapbox, or only Diskominfo/SIMPELMAN backend APIs, and how Camera photos (e.g., grave plot documentation / QR scan) are processed. Policy text must be confirmed with the developer so it neither under-discloses nor over-discloses SDKs (e.g., excluding deprecated Fabric).

> [!WARNING] [ASSUMPTION-002]: **Account Creation & In-App Deletion Mechanism** — Google Play's enforcement email states *"You have declared that your app does allow users to create an account"*. It is currently unverified whether Zahdu accounts are self-registered by citizens/heirs or provisioned by UPTD/Diskominfo admins, and whether an in-app deletion button/flow exists in v1.1.2. Even after fixing the web deletion link, Google Play's policy expects an in-app path if in-app account creation is enabled.

> [!WARNING] [ASSUMPTION-003]: **Primary Contact Email & Branding Assets** — The Play Store listing displays `support@codelite.id` alongside `android@diskominfo.bandung.go.id`, whereas all three approved Diskominfo reference policies standardize exclusively on `android@diskominfo.bandung.go.id`. We assume `android@diskominfo.bandung.go.id` is the official privacy and account-deletion contact email for Zahdu, and that the Diskominfo Kota Bandung emblem from `privacy-policy-halobandung/assets/diskominfo_kota.png` may be reused if Option B is chosen.

> [!WARNING] [ASSUMPTION-004]: **Target GitHub Pages URL & Repository Publishing** — GitHub API check returned `404` for `diskominfobdgjabar/privacy-policy-zahdu`. We assume the final public URLs will be `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` (Privacy Policy) and `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/account-deletion.html` (Account Deletion Request), which the user will push and enable via GitHub Pages before updating Google Play Console.

### Verification Checks Completed During Discovery

- **Broken Deletion Link Check:** Verified `https://diskominfo.bandung.go.id/hubungi-kami` returns `HTTP 404 Not Found`.
- **Current Privacy URL Check:** Verified `https://gesit-landing.web.app/privacy/` returns `HTTP 200` serving `<title>Gesit Banget</title>` (wrong application).
- **Reference Sites Check:** Verified `privacy-policy-halobandung`, `privacy-policy-bwmmonitoring`, and `privacy-policy-siepon` (including their `account-deletion.html` pages) all return `HTTP 200`.
- **Play Store Metadata Check:** Verified `play.google.com/store/apps/details?id=id.codelite.zahdu` and `datasafety?id=id.codelite.zahdu` metadata directly.

---

## 6. Strategic Recommendation & Handoff to Specification

- **Selected Architectural Path:** **Option B (Branded Self-Contained Official — Hybrid Halo Bandung + Zero-CDN Reliability) — CONFIRMED BY USER.** Provide two dedicated, clean, mobile-responsive public pages (`index.html` and `account-deletion.html`) hosted at `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/`, with official Diskominfo Kota Bandung branding (local `assets/`), Quick Summary sidebar, Google Play CTA, and formal English disclosures aligned strictly with Zahdu's real Play Store Data Safety & permissions (Approximate Location, Camera, Network Access, SIMPELMAN context, Encryption in Transit, 14-business-day deletion SLA), plus a clear Play Console update checklist for before **January 9, 2027**.
- **High-Impact Decisions (ADR Candidate):** None required under Triple-Gate rules (static 2-page HTML site is a reversible, low-ceremony two-way door).
- **Domain Vocabulary Candidates (`CONTEXT.md`):**
  - `Zahdu` (`id.codelite.zahdu`): Bandung City cemetery plot control and burial overlap prioritization mobile application.
  - `SIMPELMAN`: *Sistem Informasi Pelayanan Pemakaman* (Funeral/Cemetery Service Information System) integrated with Zahdu under UPTD Pengelolaan Pemakaman.
  - `Account Deletion URL`: Public HTTPS web page required by Google Play Data Safety form for apps supporting account creation (`_Avoid_: Contact Us page, generic hub link`).

### 6.1 Downstream Readiness Checklist (for `/to-prd` or `/to-spec`)

- [x] **The Unknown:** Target deliverables (`index.html`, `account-deletion.html`, and Play Console update targets) are clearly defined.
- [x] **The Data:** Live Play Store listing, Data Safety declaration, broken URLs, and 3 approved reference templates are verified.
- [x] **The Condition:** Google Play Privacy Policy & Account Deletion policy criteria and January 9, 2027 deadline are documented.
- [x] **Architecture Scope:** Static GitHub Pages structure proportional to project scale is outlined (Option A vs B vs C).
- [ ] **Open Assumptions:** `[ASSUMPTION-001]` through `[ASSUMPTION-004]` require user confirmation during `/to-clarify` or `/to-spec` before drafting final HTML copy.

### 6.2 Forking Handoff Actions (`/to-prd` or `/to-spec`)

Choose the downstream path matching your workflow:

- **Path A (Optional Product Requirements — User Stories & SMART AC):**

  ```text
  /to-prd @docs/discovery/zahdu-privacy-account-deletion-discovery.md Formulate Product Requirements Document (PRD) detailing user stories and acceptance criteria based on this Discovery Draft.
  ```

- **Path B (Direct Technical Specification — Fast-Track Blueprint, Recommended for this Static Site):**

  ```text
  /to-spec @docs/discovery/zahdu-privacy-account-deletion-discovery.md Formulate formal technical specification, content matrix, and page structure directly from this Discovery Draft.
  ```
