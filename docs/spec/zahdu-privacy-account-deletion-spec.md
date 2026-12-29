---
title: "ZAHDU Public Privacy Policy & Account Deletion Compliance Website"
version: "1.1.0"
date_created: "2026-12-29"
last_updated: "2026-12-29"
status: "Approved"
discovery_ref: "docs/discovery/zahdu-privacy-account-deletion-discovery.md"
decisions_ref: "docs/audit/zahdu-privacy-account-deletion-spec-decisions.md"
tags: ["polya", "spec", "static-web", "google-play-compliance", "zahdu"]
---
<!-- markdownlint-disable -->

# Technical Specification: ZAHDU Privacy Policy & Account Deletion Compliance Website

## 1. Pólya Phase 1: Understanding the Problem

### 1.1 The Unknown (Goal & Desired State)

We are designing and specifying a two-page, branded, self-contained static public website hosted on GitHub Pages for the Android application **Zahdu** (`id.codelite.zahdu`), published by **Diskominfo Kota Bandung**:

1. **Public Privacy Policy Page (`index.html`):** Hosted at `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/`, replacing the currently mismatched Google Play Privacy Policy URL (`https://gesit-landing.web.app/privacy/`).
2. **Dedicated Public Account Deletion Request Page (`account-deletion.html`):** Hosted at `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/account-deletion.html`, replacing the currently broken Google Play Data Safety deletion link (`https://diskominfo.bandung.go.id/hubungi-kami`, verified `HTTP 404`) before the **January 9, 2027** enforcement deadline.
3. **Shared Design Token Stylesheet & Local Brand Asset (`assets/styles.css`, `assets/diskominfo_kota.png`):** Delivering official Diskominfo Kota Bandung visual polish (modeled on the approved Halo Bandung layout) with **zero external CDN dependencies** and mathematically verified **WCAG 2.1 AA** accessibility.

Completion is defined when:

- Both pages pass automated HTML structure, content-parity, zero-broken-link, zero-CDN, and payload-budget ($\le 200\text{ KB}$) checks.
- Both pages render cleanly across mobile (`375px`) and desktop (`1280px+`) viewports with zero console errors or horizontal overflow.
- A deterministic deployment and Google Play Console remediation checklist is ready for publication prior to **January 9, 2027**.

**Explicit Non-Goals (Out of Scope):**

- **No Backend / Form-Submission Server:** Deletion requests are submitted via `mailto:` (with pre-populated subject/body and visible plain-text email/subject fallback), consistent with all approved Diskominfo Kota Bandung compliance repos. No REST API, database, or server-side ticket processor is built here.
- **No Android APK Modification:** Modifying the `id.codelite.zahdu` mobile app binary (e.g., adding an in-app account deletion screen) is outside this web repository's scope and tracked separately as an Android engineering advisory.
- **No JS Build Pipeline or External CDNs:** No Node/Webpack/Vite build chain, no Bootstrap CDN, no mandatory Google Fonts CDN, and no third-party analytics, cookies, or tracking scripts.
- **No Automated Play Console Mutation:** Updating URLs inside Google Play Console App Content is executed manually by the Diskominfo Kota Bandung Play Console administrator using the verification runbook provided in this specification.

### 1.2 The Data (Inputs, State & Source-Grounded Context)

All facts below are source-grounded from workspace inspection and live HTTP verification conducted during Phase 0 (`docs/discovery/zahdu-privacy-account-deletion-discovery.md`):

- **Workspace Baseline:**
  - `index.html` `[VERIFIED: index.html:1]`: Currently empty (`0 bytes`).
  - `AGENTS.md` `[VERIFIED: AGENTS.md:4]`: Defines project purpose for Google Play package `id.codelite.zahdu` — Indonesian cemetery-management application for managing burial plots and supporting prioritization based on heirs' visitation history.
  - `docs/discovery/zahdu-privacy-account-deletion-discovery.md` `[VERIFIED: docs/discovery/zahdu-privacy-account-deletion-discovery.md:1-155]`: Approved Phase 0 Discovery Draft selecting **Option B (Branded Self-Contained Official — Hybrid Halo Bandung + Zero-CDN Reliability)**.
- **Live Google Play Store Metadata (`id.codelite.zahdu`, v1.1.2, updated Jul 29, 2024, 5,000+ downloads):** `[VERIFIED: play.google.com/store/apps/details?id=id.codelite.zahdu]`
  - **App Name:** `Zahdu`
  - **Package ID:** `id.codelite.zahdu`
  - **Developer Display Name:** `Diskominfo Kota Bandung` (`Dinas Komunikasi dan Informatika Kota Bandung (Diskominfo Bandung)`)
  - **Category / Rating:** `Tools` / `Rated for 3+`
  - **App Description:** Tool to control burial plots (*petak makam*) and prioritize overlapping/reuse (*tumpang makam*) based on heirs' visitation history (prioritizing plots unvisited for 2 years and 6 months), integrating with **SIMPELMAN** (*Sistem Informasi Pelayanan Pemakaman*) under **UPTD Pengelolaan Pemakaman**.
  - **Declared Permissions:** `Camera` (`take pictures and videos`), `view network connections`, `full network access`, `read Google service configuration`.
  - **Contact Metadata on Play Store:** Official developer org email `android@diskominfo.bandung.go.id`; legacy vendor listing email `support@codelite.id`; office address `Jl. Wastukancana No.2, Babakan Ciamis, Kecamatan Sumur Bandung, Kota Bandung, Jawa Barat 40117, Indonesia`.
- **Live Google Play Data Safety Declaration:** `[VERIFIED: play.google.com/store/apps/datasafety?id=id.codelite.zahdu]`
  - **Data Shared:** `No data shared with third parties`
  - **Data Collected:** `Location` → `Approximate location` (`App functionality`)
  - **Security Practices:** `Data is encrypted in transit`; `You can request that data be deleted`
- **Active Policy Defects:**
  - Google Play Console Policy Notice `[VERIFIED: user screenshot]`: `Invalid account deletion link on your Data safety form` — declared URL `https://diskominfo.bandung.go.id/hubungi-kami` verified returning `HTTP 404 Not Found`. Deadline: **January 9, 2027**.
  - Play Store Privacy Policy URL `[VERIFIED: play.google.com/store/apps/datasafety?id=id.codelite.zahdu]`: Currently `https://gesit-landing.web.app/privacy/`, verified rendering `<title>Gesit Banget</title>` (unrelated application).
- **Approved Diskominfo Reference Assets & Precedents:**
  - `privacy-policy-halobandung` (`index.html`, `account-deletion.html`, `assets/diskominfo_kota.png` — verified `131,854 bytes`, `assets/ic_profile.png` — verified `1,038,936 bytes`, excluded due to excessive size).
  - `privacy-policy-siepon` (`index.html`, `account-deletion.html` — zero-CDN semantic HTML precedent).
  - Official contact standard across all 3 approved Diskominfo apps: `android@diskominfo.bandung.go.id`, processing SLA `no later than 14 business days`.

### 1.3 The Condition (Requirements, Constraints & Invariants)

Every functional requirement (`REQ-XXX`) and operational constraint (`CON-XXX`) below anchors downstream planning (`docs/plan/`) and verification:

- **REQ-001 `[Discovery Ref: Section 2 & 6]` — Public Privacy Policy Page (`index.html`):**
  The repository MUST provide a publicly accessible, formal English Privacy Policy page at `index.html` explicitly titled `Privacy Policy for Zahdu`, identifying **Diskominfo Kota Bandung** (`Dinas Komunikasi dan Informatika Kota Bandung`) as the provider, presenting a Hero header with official emblem, a Quick Summary panel, direct CTAs (`Account Deletion Request`, `View on Google Play`, `Contact by Email`), and all required compliance sections listed in Section 4.1.
- **REQ-002 `[Discovery Ref: Section 1 & 6]` — Dedicated Public Account Deletion Page (`account-deletion.html`):**
  The repository MUST provide a dedicated, standalone public Account Deletion Request page at `account-deletion.html` explicitly titled `Account Deletion Request for Zahdu`, satisfying Google Play's **User Data — Account Deletion Requirement** inclusively for all Zahdu account holders (whether self-registered or provisioned by UPTD Pengelolaan Pemakaman / Diskominfo Kota Bandung administrators) by detailing: (a) clear step-by-step instructions to request account and associated data deletion via email (`android@diskominfo.bandung.go.id`), (b) required account identification details, (c) explicit categories of **What Will Be Deleted**, (d) explicit categories of **What May Be Retained** and lawful/security retention grounds, (e) processing timeframe (**no later than 14 business days** after identity verification), and (f) direct back-navigation to `./index.html` and the Google Play listing.
- **REQ-003 `[Discovery Ref: Section 1.1 & 5]` — Zahdu Data Safety & Permissions Parity:**
  Policy disclosures in `index.html` MUST accurately align with Zahdu's live Google Play Data Safety declaration and declared Android permissions (`[VERIFIED: docs/audit/zahdu-privacy-account-deletion-spec-decisions.md]`):
  1. Explicitly describe **Zahdu's civic purpose** (grave plot control, visitation-based overlap prioritization, and integration with **Sistem Informasi Pelayanan Pemakaman (SIMPELMAN)** / UPTD Pengelolaan Pemakaman).
  2. Explicitly disclose collection of **Approximate location** for **App functionality** (clarifying that precise continuous background GPS tracking is not performed unless explicitly declared).
  3. Explicitly disclose **Camera permission** (`take pictures and videos`) used strictly when initiated by the user for in-app operational functionality (grave-plot documentation or in-app scanning).
  4. Explicitly disclose **Network & Transient Operational Diagnostics** (`view network connections`, `full network access`, `read Google service configuration`), framing diagnostic/error logs strictly as transient operational & security logs necessary to deliver and secure the Service (never sold, never used for advertising/profiling), and confirming that **data is encrypted in transit** over secure connections (HTTPS/TLS).
  5. Explicitly align with **"No data shared with third parties"** — listing only verified runtime infrastructure (**Google Play Services** and official **SIMPELMAN / Diskominfo Kota Bandung** backend) and stating that personal data is not sold or shared with third-party advertisers or external organizations, except as strictly required to operate official municipal services or comply with applicable law.
  6. Strictly **exclude** inaccurate, unverified, or obsolete SDK references copied from unrelated apps (specifically zero references to **Firebase Analytics**, **Firebase Crashlytics**, sunset **Fabric**, **Mapbox**, `Halo Bandung`, `Si Epon`, `BWM`, or `Gesit`).
- **REQ-004 `[Discovery Ref: Section 3.2 & 4]` — Bidirectional Navigation & Resilient Mailto Fallback:**
  Every page MUST provide working relative cross-links (`./account-deletion.html` $\leftrightarrow$ `./index.html`), a direct Play Store link (`https://play.google.com/store/apps/details?id=id.codelite.zahdu`), and pre-populated `mailto:` action links (`mailto:android@diskominfo.bandung.go.id?subject=...`). Because some mobile/desktop users lack a configured default email client, both pages MUST also display the raw email address (`android@diskominfo.bandung.go.id`) and exact recommended email subject line visibly in readable plain text.
- **REQ-005 `[Discovery Ref: Section 4 & 6]` — Branded Self-Contained Design System (`assets/styles.css` & `assets/diskominfo_kota.png`):**
  Both pages MUST share a single, self-contained stylesheet (`./assets/styles.css`) utilizing CSS Custom Properties (design tokens) delivering the Halo Bandung–inspired card-and-hero visual hierarchy, official Diskominfo Kota Bandung emblem (`./assets/diskominfo_kota.png`), and clean mobile-first responsive layout without any external CSS/JS/font CDN dependencies.
- **REQ-006 `[Discovery Ref: Section 1.1 & 2]` — Deployment & Google Play Console Verification Checklist:**
  The repository MUST include standard static metadata (`<html lang="en">`, `<meta charset="utf-8">`, `<meta name="viewport">`, `<meta name="description">`, Open Graph title/description, favicon link reusing `./assets/diskominfo_kota.png`, effective date `2026-12-29`) and a concise operator deployment checklist documenting: (a) exact GitHub Pages URLs (`https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` and `/account-deletion.html`) and Google Play Console fields to update prior to **January 9, 2027**, (b) a reminder to audit/update the legacy Play Store listing support email (`support@codelite.id`) toward `android@diskominfo.bandung.go.id` for full governance consistency, and (c) an advisory note for the Android team to verify in-app account deletion compliance in a future APK update.
- **CON-001 (Zero-CDN & Performance Payload Budget):**
  Zero runtime external HTTP requests for styles, scripts, fonts, or images (`0` CDN dependencies). Combined initial page payload (HTML + CSS + local emblem image) MUST NOT exceed **`200 KB`** per page (reusing the `~132 KB` `diskominfo_kota.png` emblem as both header logo and favicon; strictly rejecting Halo Bandung's `1.04 MB` `ic_profile.png`).
- **CON-002 (WCAG 2.1 AA Accessibility & Responsive Ergonomics):**
  All color pairs MUST satisfy upfront mathematical WCAG 2.1 AA thresholds ($\ge 7.0:1$ headings, $\ge 4.5:1$ body/muted/button labels, $\ge 3.0:1$ interactive borders and `:focus-visible` outlines). Every page MUST include semantic landmarks (`<main>`, `<header>`, `<section>`, `<aside>`, `<footer>`), a single `<h1>`, a keyboard skip-to-content link, `44px × 44px` minimum interactive touch targets, zero horizontal scroll across `320px–1440px+` viewports, and `prefers-reduced-motion: reduce` support.
- **CON-003 (Security & Privacy Hygiene):**
  Zero cookies set by the site, zero analytics/trackers, zero inline JavaScript or `onclick` handlers, `rel="noopener noreferrer"` on all `target="_blank"` anchors, explicit `width` and `height` attributes on all `<img>` tags (`CLS = 0`), and zero hardcoded credentials or PII.
- **CON-004 (GitHub Pages Project Subpath Invariant):**
  All internal URLs (`href` and `src`) MUST be relative (`./assets/styles.css`, `./assets/diskominfo_kota.png`, `./account-deletion.html`, `./index.html`) — never root-absolute (`/assets/...`) — so the site functions identically at `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` and on local HTTP previews.

### 1.4 Condition Sanity Check & Completeness Audit (Pólya, p. 7, 33)

- **Is the condition sufficient to determine the unknown?** **Yes.** Together, `REQ-001..006` and `CON-001..004` fully determine the HTML structure, policy copy clauses, design tokens, asset boundaries, and deployment URLs needed to satisfy Google Play's review criteria.
- **Is it insufficient?** **No.** All four prior assumptions (`[ASSUMPTION-001..004]`) and both open clarifications (`[CLARIFICATION-001..002]`) have been explicitly settled and logged in `docs/audit/zahdu-privacy-account-deletion-spec-decisions.md`, leaving zero unverified gaps.
- **Is it redundant or contradictory?** No internal contradictions remain. The external contradiction identified during Phase 0 (reference templates claiming Fabric/Mapbox & no location vs. Zahdu's live Data Safety declaring Approximate Location & no third-party data sharing) is explicitly resolved in `REQ-003`.
- **Did you use ALL the data?** **Yes.** Every verified Play Store field (app name, package ID, developer name, SIMPELMAN context, Approximate Location, Camera permission, network permissions, encryption in transit, account deletion requirement, official email, office address, January 9, 2027 deadline, and Diskominfo emblem) is mapped in Section 6.1.
- **Did you use the WHOLE condition?** **Yes.** Every Google Play Privacy Policy rule, Account Deletion requirement, WCAG 2.1 AA threshold, zero-CDN budget, and GitHub Pages subpath constraint is bound to an explicit Acceptance Criterion (`AC-001..008`).

### 1.5 Indirect Proof & Negative Invariant Analysis (Pólya, p. 162–171)

| Negative Hypothesis (Assume Violation) | Resulting Failure Mode | Defensive Barrier Enforced by Spec |
| :--- | :--- | :--- |
| **NH-01:** Internal assets use root-absolute paths (`/assets/styles.css`) when published to `diskominfobdgjabar.github.io/privacy-policy-zahdu/`. | Browser requests `diskominfobdgjabar.github.io/assets/styles.css` (`HTTP 404`), producing an unstyled broken page and missing Diskominfo logo. | `CON-004` mandates strictly relative `./` paths; automated verification test rejects any root-absolute `href="/"` or `src="/"` attribute. |
| **NH-02:** Google Play's automated compliance crawler fetches `account-deletion.html` with JavaScript disabled or external CDNs blocked. | Client-rendered or CDN-dependent layout breaks or renders blank, triggering automated policy rejection. | `CON-001` mandates pure server-less static HTML + local self-contained CSS (`0` external requests, `0` JS required). |
| **NH-03:** Copy-pasted text leaves references to `Halo Bandung`, `Si Epon`, `Fabric`, `Mapbox`, `gesit-landing`, or denies location collection. | Play Console manual reviewer flags Privacy Policy mismatch against Zahdu's Data Safety declaration (`Approximate location`, `No data shared with third parties`). | `REQ-003` + automated forbidden-string & required-disclosure regression suite assert 100% Zahdu parity. |
| **NH-04:** User opens `account-deletion.html` on a device without a default email handler configured for `mailto:` links. | Clicking "Submit a Deletion Request" silently fails, leaving the user unable to submit a deletion request. | `REQ-004` mandates visible plain-text display of `android@diskominfo.bandung.go.id` and the exact subject line (`Account Deletion Request - Zahdu`) inside the instructions card. |
| **NH-05:** Local logo file is missing, oversized (>1 MB), or lacks proportional intrinsic dimensions. | Broken image icon, slow 3G load, visual distortion, or Cumulative Layout Shift (`CLS > 0`). | `CON-001` & `CON-003` enforce local `assets/diskominfo_kota.png` (~132 KB, verified `1021×846` ratio `1.207:1`), proportional explicit `width="87" height="72"` with `object-fit: contain`, descriptive `alt`, and graceful CSS alignment if image fails. |

---

## 2. Ubiquitous Language & Domain Glossary (`CONTEXT.md`)

All copy, identifiers, and documentation across this repository strictly match the seeded root glossary at [CONTEXT.md](../../CONTEXT.md):

- **Zahdu:** The official Bandung City mobile application for cemetery burial-plot control and overlap prioritization based on heirs' visitation history, published under package `id.codelite.zahdu`.  
  _Avoid_: Gesit, Gesit Banget, Codelite Zahdu App
- **Diskominfo Kota Bandung:** Dinas Komunikasi dan Informatika Kota Bandung, the official municipal publisher and data controller responsible for Zahdu and its public compliance disclosures.  
  _Avoid_: Codelite, Third-Party Vendor
- **Sistem Informasi Pelayanan Pemakaman:** The municipal cemetery and funeral service information system (SIMPELMAN) operated under UPTD Pengelolaan Pemakaman that integrates with Zahdu.  
  _Avoid_: Cemetery Database, Grave Portal
- **Account Deletion Request Page:** The dedicated, publicly accessible web page explaining how Zahdu account holders can request permanent deletion of their account and associated personal data in accordance with Google Play policy.  
  _Avoid_: Contact Us Page, Hubungi Kami Link, Generic Help Desk
- **Data Safety Parity:** Strict factual alignment between public privacy disclosures and the application's declared data collection, sharing, security, and permission practices on Google Play.  
  _Avoid_: Generic Boilerplate Policy

---

## 3. Resolved Decisions & Closed Clarifications

All prior assumptions and clarifications have been formally settled via interactive Socratic grilling (`[VERIFIED: docs/audit/zahdu-privacy-account-deletion-spec-decisions.md]`). Zero open assumptions remain:

- **Resolved — `[ASSUMPTION-001]` & `[CLARIFICATION-001]` (SDKs, Transient Diagnostics & Camera Scope):** Confirmed **Option A**. Disclose only verified runtime infrastructure (**Google Play Services** and **SIMPELMAN / Diskominfo Kota Bandung** backend), frame technical/error logs strictly as **transient operational & security diagnostics** (zero third-party sharing or advertising/profiling), describe **Camera** access as user-initiated operational functionality (grave-plot documentation or in-app scanning), and strictly exclude Firebase Analytics/Crashlytics, Fabric, and Mapbox.
- **Resolved — `[ASSUMPTION-002]` & `[CLARIFICATION-002]` (Account Model & In-App Deletion Advisory):** Confirmed **Option A**. Word `account-deletion.html` inclusively for all Zahdu account holders (both self-registered and UPTD/admin-provisioned) and include an explicit Android team advisory in the Play Console runbook to verify in-app deletion compliance in a future APK release.
- **Resolved — `[ASSUMPTION-003]` (Official Contact Email & Emblem Asset):** Confirmed **Option A**. Standardize exclusively on `android@diskominfo.bandung.go.id` across both pages, reuse verified official `diskominfo_kota.png` (`131,854 bytes`, intrinsic `1021×846`) with proportional `width="87" height="72"`, and include a Play Console runbook check for legacy listing email `support@codelite.id`.
- **Resolved — `[ASSUMPTION-004]` (Canonical GitHub Pages URL):** Confirmed **Option A**. Canonical deployment target is `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` (and `/account-deletion.html`), with strictly relative `./` internal links guaranteeing full subpath portability.

---

## 4. Setting Up Equations & Expressive Notation (Pólya, p. 134–141)

### 4.1 Static Document Contracts & Content Matrix

Although this repository outputs static HTML/CSS (no runtime TypeScript compilation), we define formal structural contracts to eliminate ambiguous or missing compliance clauses:

```typescript
export interface PageMetadataContract {
  readonly lang: "en";
  readonly title: string;
  readonly description: string;
  readonly appName: "Zahdu";
  readonly packageId: "id.codelite.zahdu";
  readonly publisherName: "Diskominfo Kota Bandung";
  readonly publisherFullName: "Dinas Komunikasi dan Informatika Kota Bandung";
  readonly contactEmail: "android@diskominfo.bandung.go.id";
  readonly effectiveDateISO: "2026-12-29";
  readonly deletionSlaBusinessDays: 14;
}

export interface PolicySectionContract {
  readonly id: string;
  readonly heading: string;
  readonly gridSpan: "full" | "half";
  readonly requiredDisclosures: readonly string[];
}
```

#### Page 1: `index.html` — Privacy Policy Content Matrix (`REQ-001`, `REQ-003`, `REQ-004`)

| Order | Element / Section ID | Heading | Grid Span (Desktop) | Mandatory Content & Compliance Elements |
| :---: | :--- | :--- | :---: | :--- |
| 0 | Skip Link & `<header class="hero">` | `Privacy Policy for Zahdu` | 2-col (`8/4` split) | Official emblem (`./assets/diskominfo_kota.png`), eyebrow `Diskominfo Kota Bandung`, lead intro naming **Zahdu** (`id.codelite.zahdu`, cemetery plot control & SIMPELMAN integration), 3 CTA buttons (`Account Deletion Request` → `./account-deletion.html`, `View on Google Play` → Play Store URL, `Contact by Email` → `mailto:`), plus `<aside class="summary-panel">` (**Quick Summary**: account deletion availability + 14-business-day SLA + Data Safety snapshot: no third-party sharing, encrypted in transit). |
| 1 | `#account-deletion` | `Account Deletion Request` | Full (`12`) | Direct notice for Google Play compliance linking to `./account-deletion.html` and `mailto:android@diskominfo.bandung.go.id?subject=Account%20Deletion%20Request%20-%20Zahdu`. |
| 2 | `#information-collection` | `Information Collection and Use` | Full (`12`) | Accurate Zahdu disclosures: (a) Account & service information used to operate Zahdu and support integration with **SIMPELMAN** under UPTD Pengelolaan Pemakaman; (b) **Approximate location** collected solely for **App functionality** (clarifying no precise background GPS tracking); (c) **Camera permission** (`take pictures and videos`) used strictly when initiated by the user for in-app operational functionality; (d) **Network & technical diagnostics** (`view network connections`, `full network access`, `read Google service configuration`, IP/OS/error diagnostics) needed to deliver, secure, and maintain the Service. |
| 3 | `#data-sharing` | `Data Sharing and Third-Party Services` | Half (`6`) | Aligns explicitly with Play Store Data Safety (**"No data shared with third parties"** for advertising, marketing, or commercial profiling). Lists only verified Android runtime dependency (**Google Play Services** with official Google Privacy Policy link) and municipal service integration (**SIMPELMAN** / Diskominfo Kota Bandung infrastructure). Strictly zero Firebase Analytics/Crashlytics, Fabric, or Mapbox claims. |
| 4 | `#log-data-cookies` | `Log Data and Cookies` | Half (`6`) | Transient operational & security diagnostic logs strictly necessary to deliver, maintain, and troubleshoot the Service upon errors (never sold, never used for advertising or user profiling, and never shared with third parties). Explicit statement that the Service does not use advertising cookies. |
| 5 | `#disclosure` | `Disclosure of Information` | Half (`6`) | Narrow lawful disclosure grounds: legal process/subpoena, fraud/safety protection, lawful government authority request, or authorized municipal service operators bound by confidentiality. |
| 6 | `#opt-out-retention` | `Opt-Out Rights and Data Retention` | Half (`6`) | Uninstall opt-out procedure + retention policy (retained only as long as necessary for operational continuity, legal obligations, security, and dispute resolution; deleted or permanently de-identified upon verified deletion request). |
| 7 | `#deletion-procedure` | `Account Deletion Request Procedure` | Full (`12`) | Full itemized checklist of required verification fields (Full name; Application name `Zahdu`; Account identifier such as username/email/phone; Explicit deletion statement; Verification contact), visible email `android@diskominfo.bandung.go.id` + exact subject line, **14 business days** processing SLA post-verification, and permanent loss of account access warning. |
| 8 | `#security` | `Security and Encryption in Transit` | Half (`6`) | Explicit alignment with Data Safety: **data is encrypted in transit** over secure HTTPS/TLS connections, alongside physical, electronic, and procedural safeguards (with standard disclaimer that no electronic transmission is 100% immune). |
| 9 | `#childrens-privacy` | `Children's Privacy` | Half (`6`) | Standard under-13 policy: not directed to children under 13; prompt deletion upon parental/guardian notice. |
| 10 | `#external-links-changes` | `Links to Other Sites and Policy Changes` | Half (`6`) | External links disclaimer + periodic policy updates notice + explicit effective date (`This policy is effective as of 2026-12-29.`). |
| 11 | `#consent` | `Your Consent` | Half (`6`) | Clear user acknowledgment and consent clause for using Zahdu under this Privacy Policy. |
| 12 | `#contact-us` | `Contact Us` | Full (`12`) | Official email `android@diskominfo.bandung.go.id`, official office address (`Jl. Wastukancana No. 2, Babakan Ciamis, Kecamatan Sumur Bandung, Kota Bandung, Jawa Barat 40117, Indonesia`), and link to `https://diskominfo.bandung.go.id/`. |
| 13 | `<footer>` | Footer | Full (`12`) | `DISKOMINFO KOTA BANDUNG — Zahdu (id.codelite.zahdu)` + quick link to `./account-deletion.html`. |

#### Page 2: `account-deletion.html` — Account Deletion Request Content Matrix (`REQ-002`, `REQ-004`)

| Order | Element / Section ID | Heading | Grid Span (Desktop) | Mandatory Content & Compliance Elements |
| :---: | :--- | :--- | :---: | :--- |
| 0 | Skip Link & `<header class="hero">` | `Account Deletion Request for Zahdu` | Full (`12`) | Official emblem (`./assets/diskominfo_kota.png`, `width="87" height="72"`), eyebrow `Diskominfo Kota Bandung — Public Account Deletion Resource`, clear lead explicitly naming **Zahdu** (`id.codelite.zahdu`) and addressing all account holders inclusively (whether self-registered or provisioned by UPTD Pengelolaan Pemakaman / Diskominfo Kota Bandung), 3 CTAs: `Submit a Deletion Request` (`mailto:android@diskominfo.bandung.go.id?subject=Account%20Deletion%20Request%20-%20Zahdu`), `Review the Privacy Policy` (`./index.html`), and `View on Google Play` (Play Store URL). |
| 1 | `#how-to-request` | `How to Request Account Deletion` | Full (`12`) | Step-by-step instructions naming `android@diskominfo.bandung.go.id` and exact subject line `Account Deletion Request - Zahdu` visibly in plain text (for users without a default email client), plus bulleted list of required details (full name, app name `Zahdu`, registered account identifier, clear permanent deletion statement, verification contact). |
| 2 | `#processing-time` | `Processing Time` | Third (`4`) | Identity verification step + completion **in general no later than 14 business days** after successful verification. |
| 3 | `#what-is-deleted` | `What Will Be Deleted` | Third (`4`) | Account profile, credentials/identifiers, account-linked preferences, user activity history, and personal data submitted within Zahdu. |
| 4 | `#what-is-retained` | `What May Be Retained` | Third (`4`) | Limited data retained only where required or permitted by applicable Indonesian law, municipal cemetery recordkeeping obligations (SIMPELMAN / UPTD Pengelolaan Pemakaman), fraud prevention, security logs, or dispute resolution; plus anonymized/aggregated data no longer identifying an individual. |
| 5 | `#need-help` | `Need Help` | Full (`12`) | Contact `android@diskominfo.bandung.go.id`, official Diskominfo Kota Bandung address, and cross-link back to `./index.html`. |
| 6 | `<footer>` | Footer | Full (`12`) | `DISKOMINFO KOTA BANDUNG — Zahdu (id.codelite.zahdu)`. |

### 4.2 File Topology & Static Persistence Contract

Because this is a static GitHub Pages website, there is no database or migration schema. Persistence is the repository file tree served directly over HTTPS by GitHub Pages:

```text
privacy-policy-zahdu/
├── index.html                        # Public Privacy Policy (REQ-001, REQ-003)
├── account-deletion.html             # Dedicated Account Deletion Page (REQ-002)
├── assets/
│   ├── styles.css                    # Single source of truth for design tokens & layout (REQ-005)
│   └── diskominfo_kota.png           # Official Diskominfo Kota Bandung emblem (~132 KB)
├── scripts/
│   └── verify_site.py                # Automated static compliance & regression verifier (CON-001..004)
└── docs/
    ├── discovery/zahdu-privacy-account-deletion-discovery.md
    └── spec/zahdu-privacy-account-deletion-spec.md
```

- **Backward Compatibility & Zero-Downtime Cutover:** Publishing this repository to `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` is purely additive. Only after both URLs return verified `HTTP 200` on GitHub Pages does the Play Console administrator replace the old broken/mismatched links in Google Play Console.

### 4.3 Design Token System, WCAG 2.1 AA Matrix & 5 UI States Matrix

#### Verified Design Tokens (`assets/styles.css` — Single Source of Truth)

All color combinations below were mathematically verified against WCAG 2.1 AA formulas:

| Token | Hex Value | Paired Surface | Verified Contrast | WCAG Threshold | Status |
| :--- | :--- | :--- | :---: | :---: | :---: |
| `--color-canvas` | `#f6f7f4` | Page background | — | — | Base |
| `--color-surface` | `#ffffff` | Card surface | — | — | Base |
| `--color-surface-tint` | `#eef6f5` | Eyebrow / callout tint | — | — | Base |
| `--color-ink` | `#0f172a` | `#ffffff` / `#f6f7f4` | `17.85:1` / `16.60:1` | $\ge 7.0:1$ | **PASS** |
| `--color-body` | `#334155` | `#ffffff` / `#f6f7f4` | `10.35:1` / `9.63:1` | $\ge 4.5:1$ | **PASS** |
| `--color-muted` | `#475569` | `#ffffff` / `#f6f7f4` | `7.58:1` / `7.05:1` | $\ge 4.5:1$ | **PASS** |
| `--color-accent` | `#0f766e` | `#ffffff` (focus / UI border) | `5.47:1` | $\ge 3.0:1$ | **PASS** |
| `--color-on-accent` | `#ffffff` | `#0f766e` (primary button) | `5.47:1` | $\ge 4.5:1$ | **PASS** |
| `--color-on-accent` | `#ffffff` | `#115e59` (primary hover) | `7.58:1` | $\ge 4.5:1$ | **PASS** |
| `--color-accent-ink` | `#0d5953` | `#ffffff` / `#eef6f5` (links/eyebrow) | `8.17:1` / `7.44:1` | $\ge 4.5:1$ | **PASS** |
| `--color-border` | `#cbd5e1` | `#ffffff` (subtle card edge) | Decorative | — | Card Edge |
| `--color-border-interactive` | `#64748b` | `#ffffff` (secondary button border) | `4.76:1` | $\ge 3.0:1$ | **PASS** |

- **Typography & Spatial Rhythm (`CON-002`):**
  - Font Stack (Zero-CDN): `system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif` (weights `400`, `600`, `700`).
  - Scale: Body `1rem` (`16px`, line-height `1.7`, prose measure `<= 72ch`), `h1` `clamp(1.85rem, 3.5vw, 2.65rem)` (line-height `1.15`), `h2` `1.3rem` (line-height `1.25`).
  - Spacing Scale: `4px` base / `8px` rhythm (`0.25rem`, `0.5rem`, `0.75rem`, `1rem`, `1.5rem`, `2rem`, `3rem`).
  - Radii: `--radius-sm: 0.75rem`, `--radius-md: 1.25rem`, `--radius-full: 9999px`.
  - Responsive Breakpoints: Mobile `< 640px` (stacked full-width buttons, single column), Tablet `640px–991px`, Desktop `>= 992px` (12-column CSS Grid: hero `8/4`, policy cards `12` & `6/6`, deletion cards `4/4/4`).
  - Interactive States: Every link and button MUST define distinct `:hover`, `:active`, and `:focus-visible` (`outline: 3px solid var(--color-accent); outline-offset: 2px`) states with `min-height: 44px`.

#### 5 UI States Matrix (Adapted for Static Compliance Surface)

| UI State | Behavior Specification |
| :--- | :--- |
| **Loading** | Instant single-roundtrip HTML + local `./assets/styles.css`; zero JavaScript hydration or skeleton spinners needed; proportional explicit `width="87" height="72"` (matching verified `1021×846` emblem ratio) with `object-fit: contain` prevents distortion and layout shift (`CLS = 0`). |
| **Populated** | Complete semantic policy / account deletion document rendered with full card grid, Quick Summary, actionable CTAs, and keyboard skip link. |
| **Partial / Degraded** | If `./assets/diskominfo_kota.png` fails to load or CSS is disabled (e.g., text-only crawler / screen reader), semantic `<main>`, `<h1>`–`<h2>`, `<ul>`, and descriptive `alt="Diskominfo Kota Bandung emblem"` preserve 100% content legibility and link navigability. |
| **Empty** | Not applicable to static legal policy documents (zero dynamic empty collections); every required section is statically populated at build/authoring time and guarded by automated content tests. |
| **Error (Client Recovery)** | When a user's browser lacks a configured `mailto:` handler, clicking the email button cannot strand the user: the raw address (`android@diskominfo.bandung.go.id`) and exact subject line (`Account Deletion Request - Zahdu`) are rendered visibly in plain text inside an instructional callout for manual copy-paste. |

### 4.4 Observability & Automated Compliance Signals

Because the site runs statically on GitHub Pages without server logs or user telemetry (by design, preserving zero tracking / zero cookies):

- **Pre-Deploy Verification Signals (`scripts/verify_site.py`):** Deterministic exit-code `0` check validating: HTML well-formedness, single `<h1>` per page, semantic landmarks, relative-only internal paths, local asset existence & byte size ($\le 200\text{ KB}$ total per page), zero external stylesheet/script/font URLs, `rel="noopener noreferrer"` on all `target="_blank"` links, presence of all Zahdu required disclosures, and zero forbidden legacy strings.
- **Post-Deploy Live Readiness Signal:** Manual/scripted `HTTP 200` check on both `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` and `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/account-deletion.html` before submitting Google Play Console updates.

---

## 5. Clean Architecture Seams & Component Boundaries

> [!NOTE]
> **Architectural Pragmatism Check (Scope Proportionality):** Per `.agents/instructions/clean-code-clean-architecture.instructions.md` Section 6, this repository is a **static 2-page public compliance website**, NOT an enterprise backend service. Forcing artificial `domain/`, `usecases/`, `adapters/`, and `frameworks/` directories would be pedantry. Instead, we enforce strict **Separation of Concerns (SRP)** across four clean static boundaries:

```text
1. Semantic Document Structure (Content Layer)
   ├── index.html                   # Pure semantic HTML5 Privacy Policy disclosures
   └── account-deletion.html        # Pure semantic HTML5 Account Deletion procedure
2. Visual Presentation & Design Tokens (Presentation Layer)
   └── assets/styles.css            # Centralized CSS Custom Properties, Grid layout, WCAG states
3. Brand Media Assets (Static Asset Layer)
   └── assets/diskominfo_kota.png   # Local official Diskominfo Kota Bandung emblem (~132 KB)
4. Compliance Verification Harness (Quality Gate Layer)
   └── scripts/verify_site.py       # Pure-stdlib Python verifier enforcing REQ-001..006 & CON-001..004
```

- **Strict Boundary Rule:** HTML files MUST NOT contain duplicated `<style>` blocks or inline `style="..."` hacks; all visual tokens and layout rules reside solely in `assets/styles.css`. Verification code resides strictly in `scripts/` and never ships runtime dependencies into the HTML pages.

---

## 6. Acceptance Criteria (Given-When-Then)

- **AC-001 (Privacy Policy Completeness & Zahdu Identity — `REQ-001`, `REQ-003`):**  
  *Given* `index.html` is loaded in a browser or parsed by a compliance crawler,  
  *When* the DOM is inspected,  
  *Then* `<html lang="en">`, `<title>Privacy Policy for Zahdu</title>`, a single `<h1>` naming `Zahdu`, the publisher `Diskominfo Kota Bandung`, all 12 policy sections from Section 4.1, **Approximate location**, **Camera** permission, **SIMPELMAN** context, transient operational & security diagnostics, **Data encrypted in transit**, **No data shared with third parties**, effective date `2026-12-29`, and contact `android@diskominfo.bandung.go.id` are all present, and zero forbidden legacy strings (`Halo Bandung`, `Si Epon`, `BWM`, `Firebase`, `Fabric`, `Mapbox`, `gesit-landing`, `hubungi-kami`) appear anywhere in the document.

- **AC-002 (Account Deletion Page Google Play Compliance — `REQ-002`):**  
  *Given* `account-deletion.html` is loaded directly via URL without prior navigation,  
  *When* the DOM is inspected,  
  *Then* `<title>Account Deletion Request for Zahdu</title>`, a single `<h1>` naming `Zahdu`, publisher `Diskominfo Kota Bandung`, step-by-step deletion request instructions, required verification fields, **What Will Be Deleted**, **What May Be Retained**, processing timeframe (`14 business days`), visible plain-text email (`android@diskominfo.bandung.go.id`), and visible subject line (`Account Deletion Request - Zahdu`) are all present.

- **AC-003 (Bidirectional Relative Navigation & External Link Hygiene — `REQ-004`, `CON-003`, `CON-004`):**  
  *Given* both `index.html` and `account-deletion.html`,  
  *When* all `href` and `src` attributes are audited,  
  *Then* internal links strictly use relative paths (`./account-deletion.html`, `./index.html`, `./assets/styles.css`, `./assets/diskominfo_kota.png`), every referenced local file exists on disk, the Google Play link targets `https://play.google.com/store/apps/details?id=id.codelite.zahdu`, every `target="_blank"` link includes `rel="noopener noreferrer"`, and all `mailto:` links target `android@diskominfo.bandung.go.id` with properly URL-encoded subjects.

- **AC-004 (Zero-CDN Self-Contained Performance Budget — `REQ-005`, `CON-001`):**  
  *Given* `index.html`, `account-deletion.html`, `assets/styles.css`, and `assets/diskominfo_kota.png`,  
  *When* external asset references and file byte sizes are measured,  
  *Then* zero `<link rel="stylesheet">`, `<script>`, or `<img>` tags reference external `http(s)://` origins, zero `<script>` tags exist, and total byte weight (`html + styles.css + diskominfo_kota.png`) is $\le 204,800\text{ bytes}$ (`200 KB`) for each page.

- **AC-005 (WCAG 2.1 AA Accessibility & Keyboard Navigation — `CON-002`):**  
  *Given* either page rendered in a browser,  
  *When* audited for semantic accessibility and keyboard navigation,  
  *Then* a skip-to-content link is the first focusable element, semantic landmarks (`<header>`, `<main>`, `<section>`, `<footer>`) and heading order (`h1` → `h2` without skipping levels) are valid, every `<img>` has proportional explicit `width="87"` and `height="72"` with descriptive `alt`, all color tokens match Section 4.3 verified ratios, every interactive CTA has `min-height >= 44px`, and `:focus-visible` outlines are visibly styled.

- **AC-006 (Responsive Layout Across Mobile & Desktop Viewports — `CON-002`):**  
  *Given* both pages served over local HTTP and rendered in a real browser at `375×812` (mobile) and `1280×800` (desktop),  
  *When* layout metrics and browser console are inspected,  
  *Then* `document.documentElement.scrollWidth <= window.innerWidth` (zero horizontal overflow) at both viewports, zero broken images (`img.complete && img.naturalWidth > 0`), and zero console errors occur.

- **AC-007 (Degraded / No-Mailto-Client Resilience — `REQ-004`):**  
  *Given* a user without a configured email client opens `account-deletion.html` or `index.html`,  
  *When* viewing the deletion instructions section,  
  *Then* both the email address `android@diskominfo.bandung.go.id` and the exact subject string `Account Deletion Request - Zahdu` are rendered as selectable visible text (not hidden exclusively inside `mailto:` attributes).

- **AC-008 (Play Console Remediation Runbook Readiness — `REQ-006`):**  
  *Given* implementation is complete,  
  *When* the operator prepares to publish before **January 9, 2027**,  
  *Then* exact target URLs (`https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` for Privacy Policy and `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/account-deletion.html` for Data Safety Account Deletion), post-deploy `HTTP 200` verification steps, legacy listing email (`support@codelite.id`) audit reminder, and Android in-app deletion advisory are clearly documented.

### 6.1 Value Sourcing & Positive Input Coverage Table

| Required Output / Displayed Value | AC Ref | Named Source | Boundary / Edge Variation |
| :--- | :---: | :--- | :--- |
| `App Name ("Zahdu")` | `AC-001`, `AC-002` | Play Store Listing `[VERIFIED: play.google.com/store/apps/details?id=id.codelite.zahdu]` | Exact casing `Zahdu` (never `Halo Bandung` / `Gesit`) |
| `Package ID ("id.codelite.zahdu")` | `AC-001`, `AC-003` | `AGENTS.md` `[VERIFIED: AGENTS.md:4]` & Play Store Listing | Exact lowercase Android package identifier |
| `Developer Entity ("Diskominfo Kota Bandung")` | `AC-001`, `AC-002` | Play Store Listing & Approved Diskominfo Reference Sites `[VERIFIED]` | Consistent full name `Dinas Komunikasi dan Informatika Kota Bandung` in footer/contact |
| `Contact Email ("android@diskominfo.bandung.go.id")` | `AC-001`, `AC-002`, `AC-007` | Play Store Developer Profile & Approved Diskominfo Standard `[VERIFIED: docs/audit/zahdu-privacy-account-deletion-spec-decisions.md]` | Percent-encoded `mailto:` query + visible plain-text copy fallback |
| `Office Address ("Jl. Wastukancana No. 2...")` | `AC-001`, `AC-002` | Play Store Developer Contact `[VERIFIED: play.google.com/store/apps/datasafety?id=id.codelite.zahdu]` | Complete Indonesian municipal address with postal code `40117` |
| `Data Collected ("Approximate location")` | `AC-001` | Play Store Data Safety `[VERIFIED: play.google.com/store/apps/datasafety?id=id.codelite.zahdu]` | Explicitly scoped to `App functionality`; distinguishes from precise background GPS |
| `Data Shared ("No data shared with third parties")` | `AC-001` | Play Store Data Safety `[VERIFIED: play.google.com/store/apps/datasafety?id=id.codelite.zahdu]` | Zero contradiction with third-party SDK & transient operational logs paragraphs |
| `Permissions ("Camera", network, Google service config)` | `AC-001` | Play Store App Permissions v1.1.2 & Settled Decision `[VERIFIED: docs/audit/zahdu-privacy-account-deletion-spec-decisions.md]` | Scoped to user-initiated operational functionality (documentation/scanning); zero Firebase/Fabric/Mapbox |
| `Security Practice ("Data is encrypted in transit")` | `AC-001` | Play Store Data Safety `[VERIFIED: play.google.com/store/apps/datasafety?id=id.codelite.zahdu]` | Explicitly stated in Security section and Quick Summary |
| `Deletion SLA ("14 business days")` | `AC-001`, `AC-002` | Approved Diskominfo Reference Sites (`halobandung`, `siepon`, `bwmmonitoring`) `[VERIFIED]` | Post-identity-verification timeline with lawful retention exceptions |
| `Effective Date ("2026-12-29")` | `AC-001` | Project Spec Authoring Date (ISO-8601 `YYYY-MM-DD`) | Valid ISO date prior to `2027-01-09` Google Play deadline |
| `Google Play Store URL` | `AC-003` | Play Store Listing `[VERIFIED]` (`https://play.google.com/store/apps/details?id=id.codelite.zahdu`) | Valid HTTPS URL with `target="_blank" rel="noopener noreferrer"` |
| `Brand Emblem ("assets/diskominfo_kota.png")` | `AC-003`, `AC-004`, `AC-005` | Diskominfo Official Asset (`131,854 bytes`, intrinsic `1021×846`) `[VERIFIED: docs/audit/zahdu-privacy-account-deletion-spec-decisions.md]` | Verified local file, proportional `width="87" height="72"`, total page weight $\le 200\text{ KB}$ |
| `WCAG 2.1 AA Color Palette Tokens` | `AC-005` | Section 4.3 Verified Contrast Table (`assets/styles.css`) | Contrast $\ge 7.0:1$ headings, $\ge 4.5:1$ body/buttons, $\ge 3.0:1$ focus/borders |

---

## 7. Testing Strategy & Dimensional Bounds

- **Primary Testing Seam (Automated Static Compliance Suite — `scripts/verify_site.py`):**
  Runs against `index.html`, `account-deletion.html`, `assets/styles.css`, and `assets/diskominfo_kota.png` using Python standard library (`html.parser`, `pathlib`, `urllib.parse`, `re`) with zero external pip dependencies:
  1. Validates HTML document structure (`lang="en"`, `<title>`, `<meta name="description">`, single `<h1>`, heading hierarchy, semantic landmarks).
  2. Audits all `href`/`src` links for relative-path compliance (`CON-004`), local file existence, `rel="noopener noreferrer"` on external links, and valid `mailto:` syntax.
  3. Enforces zero external CDN assets (`CON-001`) and payload ceiling $\le 204,800\text{ bytes}$ per page.
  4. Asserts required Zahdu disclosures (`REQ-001..003`) and fails immediately on any forbidden legacy template leakage (`Halo Bandung`, `Si Epon`, `BWM`, `Fabric`, `Mapbox`, `gesit-landing`, `hubungi-kami`).
- **Secondary Testing Seam (Visual & Responsive Browser Check):**
  Serve workspace locally via `python -m http.server` and inspect both `index.html` and `account-deletion.html` at mobile (`375×812`) and desktop (`1280×800`) viewports, confirming zero horizontal overflow, clean image loading, touch target sizing ($\ge 44\text{px}$), and zero console errors.
- **Dimensional & Extreme Limiting Cases (Specialization):**
  - Narrowest supported mobile screen (`320px` width) — verify long email string `android@diskominfo.bandung.go.id` wraps cleanly (`overflow-wrap: anywhere`) without breaking viewport width.
  - Subpath simulation (serving files under `/privacy-policy-zahdu/` mount) — verify all relative `./` links and assets resolve with `HTTP 200`.
  - Reduced motion (`prefers-reduced-motion: reduce`) — verify CSS transitions disable cleanly.

---

## 8. Architectural Decision Records (ADRs)

- **None Required (Triple-Gate Evaluation):** Adopting a 2-page static HTML + self-contained CSS architecture on GitHub Pages is an easily reversible two-way door aligned with 35+ existing Diskominfo Kota Bandung repositories; no formal ADR under `docs/adr/` is warranted.
