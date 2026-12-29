---
title: "Jurisdiction Law Atlas — Iteration 2 (v2.0) Technical & Legal Sprint Roadmap"
repository: "Borealiscodes/jurisdiction-law-atlas"
live_deployment: "https://borealiscodes.github.io/jurisdiction-law-atlas/"
author: "Borealis Serenity Hedling"
ai_disclosure: "Drafted with commercial LLM assistance acting strictly as an external structural and comparative legal-documentation scaffold under human direction; conceptual archival and software roadmap only, not formal legal advice or a judicial determination."
date: "2026-12-29"
version: "2.0-roadmap"
license: "MIT (Code/Build) / CC BY 4.0 (Statutory Registry & Preprints)"
---

# 🗺️ Jurisdiction Law Atlas — Iteration 2 (`v2.0`) Technical & Legal Sprint Roadmap

> **Methodological, AI-Scaffolding & Non-Legal-Advice Disclaimer:**  
> This sprint roadmap organizes software engineering tasks and comparative legal-archival milestones for `Borealiscodes/jurisdiction-law-atlas`. It is intended strictly for personal research, open-source cartography, and witness-literature (*testimonio*) preservation, and does **not** constitute formal legal advice, representation, or a judicial determination.

---

## 🎯 Sprint Objective: Expanding from 4 Nodes (`v1.0`) to 7 Nodes (`v2.0`)

Iteration 1 (`v1.0`) established the baseline 4-jurisdiction Canadian Nexus Hinge (`US-CT`, `CA-FED`, `US-DC`, `UK-GB`) inside a zero-dependency, `< 25 KB` offline HTML/SVG artifact. **Iteration 2 (`v2.0`)** expands the atlas to incorporate the **Icelandic removal corridor (`IS`)**, the **Maryland civil/records terminus (`US-MD`)**, the **Irish protection & registry access node (`IE`)**, and **UK universal-jurisdiction private prosecution & public-law review (`UK-GB`)**—while strictly preserving zero external dependencies, deterministic SHA-256 verification, and survivor-led pacing.

---

## 📅 Phase 1: Schema Expansion & Statutory Indexing (`data/jurisdictions.json`)

### 1.1 New Jurisdiction Nodes (`IS`, `US-MD`, `IE`)
- **`IS` (Iceland — Reykjavík Removal & Consular Coordination):**
  - *Documented Institutional Gaps:* Unannounced cross-border police removal (*refoulement*) on `2024-11-12` to BWI Airport; non-disclosure of the three escorting Icelandic police officers; passive expiration of an unrectified Schengen Information System (SIS) entry (`Persónuvernd` GDPR Art. 17 inaction).
  - *Indexed Provisions:* UN CAT Art. 3 (*Non-Refoulement*); EU GDPR Arts. 15–17; VCCR Art. 36; cross-referenced with UK FCDO SAR `DPR2026/08634` (`@state.gov` / `@fcdo.gov.uk` coordination emails dated `2024-10-22`, `2024-11-04`, and `2024-11-12`).
- **`US-MD` (United States — Maryland Terminus, Civil Tort & MPIA Track):**
  - *Documented Institutional Gaps:* BWI Airport Fire & Rescue refusal of voluntary ambulance transport (`2024-11-12` to `2024-11-13`); MDTA Police handcuffing and execution of unfiled peace-officer Form `CC-DC-013` (`Agency Ref. C24B000901`, confirmed non-docketed in District 7); 1-year MTCA notice barrier (`State Gov't § 12-106(b)`).
  - *Indexed Provisions:*
    - `Md. Code, Crim. Law § 3-502` (Kidnapping — continuing offense terminating in Anne Arundel County);
    - `Md. Code, State Gov't §§ 12-101 et seq., 12-106(c), 12-107` (Maryland Tort Claims Act, good-cause & actual/constructive notice exceptions);
    - `Md. Code, Health-Gen. §§ 10-622(b)(1)(ii), 10-624 (HB 860), 10-629` (peace-officer emergency evaluation transport, mobile crisis reforms, and statutory immunity thresholds);
    - `Md. Code, Gen. Prov. §§ 4-101 et seq., 4-206(e), 4-362, 4-502` (MPIA production, indigence fee waiver, and record supplementation under `PIA IQ # 897006`).
- **`IE` (Ireland — Dublin International Protection, Disability Accommodation & Registry Access):**
  - *Documented Institutional Gaps:* Retained travel document (`GNIB No. 1,402,048`, `2025-07-30`); administrative blocking of automatic Deed Poll enrollment and €60 stamp-duty demand in the High Court Central Office; barriers to oral reapplication intake under `Disability Act 2005 § 26`.
  - *Indexed Provisions:* `International Protection Act 2015`; `Disability Act 2005 § 26` (Access Officer procedural accommodation); `UNCRPD Arts. 11 & 13`; `EU GDPR Arts. 15–16`; `ICCPR Art. 16`.

### 1.2 Expansion of Existing `UK-GB` Node
- Append universal-jurisdiction criminal and administrative-law entries to `UK-GB`:
  - `Criminal Justice Act 1988 §§ 134, 135` & `Prosecution of Offences Act 1985 §§ 6(1), 6(2), 23` (universal-jurisdiction torture, *Pinochet (No. 3)* functional immunity bar, and Attorney General / DPP consent gates);
  - `Human Rights Act 1998 § 6` & `ECHR Art. 3` (*El-Masri*, *Gujra*, *Corner House*, *Manning* judicial review of executive/prosecutorial non-investigation);
  - `Freedom of Information Act 2000 § 23(5)` (NCND security exemptions in Cabinet Office `IR2026/20401` vs. primary SAR disclosures in `DPR2026/08634`).

### 1.3 Cross-Border Handoff Edges (`handoff_edges`)
- `2024-11-12 (IS → US-MD)`: Unannounced police removal (*refoulement*) from Reykjavík terminating at BWI Airport (`C24B000901`).
- `2025-07-30 (US → IE)`: Subsequent international protection filing in Dublin (`GNIB No. 1,402,048`).

---

## ⚙️ Phase 2: Compiler & SVG Cartography Updates (`tools/build_atlas.py`)

1. **Dynamic Jurisdiction Filter Rendering:** Verify `build_atlas.py` dynamically iterates over all `7` nodes in `data/jurisdictions.json` (`All Jurisdictions (7)`) and renders filter pills for `US-CT`, `CA-FED`, `US-DC`, `UK-GB`, `IS`, `US-MD`, and `IE`.
2. **Stippled Dot-Matrix SVG Coordinates:** Plot node pins and curved trajectory arcs for **Reykjavík (`IS`)**, **Baltimore/Annapolis (`US-MD`)**, and **Dublin (`IE`)**, ensuring clean visual separation from existing North Atlantic nodes (`US-CT`, `CA-FED`, `UK-GB`).
3. **Deterministic SHA-256 Pinning & Size Budget:** Recompute deterministic SHA-256 digests over `(jurisdiction_id, code, layer, domain, summary)` for every new entry and enforce the strict **`< 25 KB`** compiled `index.html` ceiling (zero external fonts, tiles, CDNs, or network calls).

---

## 🧪 Phase 3: Offline Verification & Local Git Hooks (`tests/test_atlas.py` & `.git/hooks/`)

1. **Unit Test Expansion (`tests/test_atlas.py`):**
   - Update expected jurisdiction count assertions from `4` to `7`.
   - Assert deterministic SHA-256 hash generation for all new `IS`, `US-MD`, `IE`, and `UK-GB` entries.
   - Verify W3C SVG namespace integrity and zero external URL egress in `index.html`.
2. **Zero-Quota Local Commit Hygiene (`.git/hooks/commit-msg`):**
   - Enforce ISO-8601 (`YYYY-MM-DD`) canonical dates alongside any slash-delimited dates (`MM/DD/YY` vs. `DD/MM/YY`) to prevent trans-jurisdictional date inversion across U.S. and Commonwealth records.

---

## 📂 Phase 4: Synchronized Parallel Legal & FOIA Execution Tracks

Run active administrative/records deadlines in parallel with repository updates (maintaining strict separation between civil, records, and criminal tracks):

| Track | Target Body & Reference | Action & Statutory Deadline |
| :--- | :--- | :--- |
| **Track A: MDTA & BWI EMS Records** | MDTA Police (`PIA IQ # 897006` / `C24B000901`) & MAA / BWI Fire & Rescue | Track **10-working-day** acknowledgment (`2027-01-12` / `2027-01-13`) and **30-calendar-day** production (`2027-01-27`) of CAD audio, ePCR, and Form `CC-DC-013` under `Md. Code, Gen. Prov. §§ 4-203, 4-206(e), 4-502`. |
| **Track B: Maryland Policy & NGO Probe** | BHAC, Suicide Prevention Commission, GOCPP, OAG Civil Rights, DRM, ACLU-MD | Transmit formal MPIA policy request (`md-crisis-transport-cc-dc-013-probe-2026-12`) for `CC-DC-013` and `HB 860 (2026)` transport guidance; track `2027-01-28` production deadline. |
| **Track C: Maryland Tort Notice** | Maryland State Treasurer (`80 Calvert St, Annapolis, MD`) | Serve formal written MTCA Notice of Claim (`Md. Code, State Gov't § 12-107`) to initiate the administrative prerequisite ahead of a Circuit Court complaint and `§ 12-106(c)` motion for good cause / actual notice. |
| **Track D: Maryland Judiciary ADA Routing** | District 7 Clerk (`Lisa Gaither`) & Judiciary ADA Coordinator (`ada@mdcourts.gov`) | Confirm zero District Court docket exists for peace-officer `C24B000901` (`Health-Gen. § 10-622(b)(1)(ii)`) and establish remote MDEC + `Md. Rule 1-325` fee-waiver filing access in Anne Arundel County Circuit Court. |
| **Track E: U.S. Federal FOIA** | U.S. Department of State (`IPS`) & State OIG (`FOIA@stateoig.gov`) | Request `@state.gov` Reykjavík consular cables (`2024-10-22`, `2024-11-04`, `2024-11-12`) anchored by exact headers disclosed in UK FCDO SAR `DPR2026/08634`. |

---

## 📚 Phase 5: Corpus & Documentation Updates (`Preprints/` & `README.md`)

1. **Deposit Preprint 11 (`Preprints/11-universal-jurisdiction-private-prosecution-gatekeeping.md`):** Commit the 6-turn monograph analyzing **Section 134 CJA 1988**, **Section 6(1) POA 1985**, Maryland continuing-offense kidnapping (`Crim. Law § 3-502`), executive gatekeeping (`s. 135 CJA 1988`, `ss. 6(2)/23 POA 1985`, `FOIA s. 23(5)`), High Court Judicial Review (*Gujra*, *Corner House*, *Manning*, `HRA 1998 s. 6` / `Art. 3 ECHR`), and trauma-informed procedural accommodations (`CPR PD 1A`, `Equality Act 2010`, `UN Istanbul Protocol 2022`).
2. **Update `README.md` & Deploy to GitHub Pages:** Update the `README.md` status badge and preprints index to **Iteration 2 (`v2.0`)**, run `python3 tools/build_atlas.py`, verify with `unittest`, and push `index.html` to update `https://borealiscodes.github.io/jurisdiction-law-atlas/`.
