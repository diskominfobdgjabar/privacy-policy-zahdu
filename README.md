# ZAHDU Privacy Policy & Account Deletion Compliance Website

Public static compliance site for **Zahdu** (`id.codelite.zahdu`), published by **Dinas Komunikasi dan Informatika Kota Bandung (Diskominfo Kota Bandung)**.

- **Privacy Policy URL (Target):** `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/`
- **Account Deletion URL (Target):** `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/account-deletion.html`
- **Google Play Listing:** <https://play.google.com/store/apps/details?id=id.codelite.zahdu>
- **Official Privacy & Deletion Contact:** `android@diskominfo.bandung.go.id`

---

## Repository Structure

```text
privacy-policy-zahdu/
├── index.html                        # Public Privacy Policy (12 compliance sections + Quick Summary)
├── account-deletion.html             # Dedicated Public Account Deletion Request Page
├── assets/
│   ├── styles.css                    # Self-contained WCAG 2.1 AA design tokens & responsive layout
│   └── diskominfo_kota.png           # Official Diskominfo Kota Bandung emblem (1021x846, 131 KB)
├── scripts/
│   ├── verify_site.py                # Static & live compliance verifier (Python stdlib only)
│   └── test_verify_site.py           # Negative mutation self-test suite
├── _config.yml                       # Jekyll exclude list (publishes only HTML pages & assets/)
├── .gitignore                        # Keeps local AI tooling, caches, and _preview/ out of Git
├── CONTEXT.md                        # Canonical domain glossary
└── docs/                             # Discovery, Approved Spec (v1.1.0), Audits, and Plan (v1.1.0)
```

---

## Local Verification Commands

All checks use pure Python 3 standard library (zero pip dependencies):

```bash
# Static compliance check (both pages)
python scripts/verify_site.py

# Full verification suite (static check + negative mutation self-tests)
python scripts/verify_site.py && python -m unittest discover -s scripts -p "test_*.py" -v

# Live deployment check (run after GitHub Pages is enabled)
python scripts/verify_site.py --live https://diskominfobdgjabar.github.io/privacy-policy-zahdu/
```

---

## Google Play Console Remediation Runbook (Before January 9, 2027)

Target dates include a 4-day review buffer prior to the **January 9, 2027** enforcement deadline.

| Step | Action | Owner | Target Date | Done When |
| :---: | :--- | :--- | :---: | :--- |
| 1 | Create public repository `diskominfobdgjabar/privacy-policy-zahdu` on GitHub. | Diskominfo GitHub admin | 2026-12-31 | Repo exists and is public |
| 2 | Review working tree, configure remote, stage selectively, commit, and push `main` (commands below). | Developer | 2026-12-31 | `main` visible on GitHub |
| 3 | GitHub **Settings → Pages → Source:** *Deploy from a branch*, branch `main`, folder `/ (root)`. | Diskominfo GitHub admin | 2026-12-31 | Pages reports the live URL |
| 4 | Run `python scripts/verify_site.py --live https://diskominfobdgjabar.github.io/privacy-policy-zahdu/`. | Developer | 2027-01-02 | Exit `0`; both pages `HTTP 200` |
| 5 | Play Console → **Policy and programs → App content → Privacy policy**: set `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/` (replaces `https://gesit-landing.web.app/privacy/`). | Play Console admin | 2027-01-03 | Field saved |
| 6 | Play Console → **App content → Data safety → Data deletion**: set the account deletion URL to `https://diskominfobdgjabar.github.io/privacy-policy-zahdu/account-deletion.html` (replaces broken `https://diskominfo.bandung.go.id/hubungi-kami`). Keep Data Safety answers unchanged: **Approximate location (App functionality)**, **No data shared with third parties**, **Data is encrypted in transit**, **You can request that data be deleted**. | Play Console admin | 2027-01-03 | Form saved without validation errors |
| 7 | Play Console → **Store presence → Store settings → Store listing contact details**: review legacy listing email `support@codelite.id` and align with `android@diskominfo.bandung.go.id` if appropriate. | Play Console admin | 2027-01-03 | Decision recorded |
| 8 | Submit changes (**Publishing overview → Send for review**) and respond to the policy notice if prompted. | Play Console admin | **2027-01-05 (latest)** | Status shows *In review* or *Approved* |
| 9 | Notify the Zahdu Android engineering team to verify whether an in-app account deletion path exists if the app allows in-app account creation, and schedule one in a future APK release if missing. | Developer | 2027-01-05 | Advisory sent |

### Step 2 Git Publish Commands (Selective Staging — No `git add -A`)

```bash
git remote add origin https://github.com/diskominfobdgjabar/privacy-policy-zahdu.git
git add index.html account-deletion.html assets/diskominfo_kota.png assets/styles.css scripts/verify_site.py scripts/test_verify_site.py docs/ CONTEXT.md README.md _config.yml .gitignore
git commit -m "feat(compliance): add ZAHDU privacy policy, account deletion page, and verifier"
git push -u origin main
```

---

## Contingency Plan B (If New Repo Is Delayed Past 2027-01-03)

Because all internal paths use strictly relative `./` URLs, copy these **four site files** into a `zahdu/` subfolder inside any existing Diskominfo GitHub Pages repository with zero HTML/CSS edits:

1. `index.html`
2. `account-deletion.html`
3. `assets/styles.css`
4. `assets/diskominfo_kota.png`

Then enter the resulting subfolder URLs in Steps 5–6 above and verify with `python scripts/verify_site.py --live <subfolder_url>`.

---

## Maintenance Note (Future Zahdu APK Updates)

If a future release of `id.codelite.zahdu` introduces any new third-party SDK (e.g., Firebase Analytics or Crashlytics) or collects additional data types, update **all three** together to preserve Data Safety Parity:

1. `index.html` (`#information-collection` and `#data-sharing`)
2. `scripts/verify_site.py` (required/forbidden disclosure rules)
3. Google Play Console → **App content → Data safety**
