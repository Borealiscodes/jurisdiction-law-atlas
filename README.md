## ⚠️ Important Scope, Visualization-Only & Non-Legal-Advice Disclaimer

**Read This First:**
1. **Visualization & Archival Organization Tool Only:** This repository (`jurisdiction-law-atlas`) is an **offline, comparative legal visualization and indexing tool** designed to organize public constitutional provisions, international human rights treaties, statutory non-refoulement rules, and criminal/civil neglect statutes across jurisdictions.
2. **Active Personal Research Use & Limited Jurisdictional Scope:** This tool is currently maintained and used personally by the author to organize statutory texts relevant to active comparative human rights research. Consequently, **available jurisdictions and statutory entries are currently limited to the specific jurisdictions and legal issues under examination** rather than representing an exhaustive global legal database.
3. **Not Legal Advice or Adjudication:** Nothing in this software, its map interface, or its JSON datasets constitutes legal advice, formal legal representation, or a judicial determination of rights or liability. Users facing urgent protection, medical, or asylum proceedings must verify all statutory text against official government gazettes and consult qualified legal counsel where available.
4. **Human-in-the-Loop (HITL) Epistemic Guardrail:** Consistent with [`Borealiscodes/hrd-epistemic-mcp`](https://github.com), every statutory record is sealed with a `SHA-256` digest so external AI tools can look up exact citations deterministically—halting on `[UNESTABLISHED]` rather than hallucinating legal provisions.


---

# 🗺️ Jurisdiction Law Atlas (`jurisdiction-law-atlas`)

**Offline Interactive World Map & SHA-256 Statutory Index for Constitutional Law, Non-Refoulement, International Treaties, and Vulnerable Adult Neglect Statutes**

**Companion Repository:** [`Borealiscodes/hrd-epistemic-mcp`](https://github.com) (Zero-Dependency Epistemic Tripwire & Consent-Scoped Event DAG)  
**Dependencies:** **Zero** (Python 3.11+ `stdlib` compiler → single self-contained offline HTML/SVG bundle)  
**Runtime Footprint:** `< 150 KB` total (air-gapped compatible on ARM64 Termux tablets and desktop browsers with zero map tile servers or cloud tracking)

---

## 🧭 1. Purpose & Problem Statement

When Human Rights Defenders (HRDs), researchers, and survivors document cross-border rights violations—spanning **constructive refoulement**, **procedural exclusion from courts**, **punitive psychiatry**, and **medical or statutory neglect of vulnerable adults**—relevant legal duties are fragmented across four distinct layers:

1. **International Treaty Obligations:** Peremptory norms (*jus cogens*), *UN Convention Against Torture* (UN CAT Articles 3, 13, 14 & General Comment No. 3), *UN Convention on the Rights of Persons with Disabilities* (CRPD Articles 11, 13, 16(4)), *ICCPR*, and the *Istanbul Protocol*.
2. **Constitutional & Regional Human Rights Frameworks:** Domestic constitutional guarantees of access to courts, bodily integrity, and equality, alongside regional instruments (*European Convention on Human Rights* Articles 3 & 13, *EU Recast Asylum Procedures Directive*, *American Convention on Human Rights*).
3. **Domestic Non-Refoulement & Protection Statutes:** National asylum, safe-third-country, and humanitarian protection statutes governing non-return and procedural accommodations (e.g., Ireland *International Protection Act 2015*, Canada *Immigration and Refugee Protection Act* § 102(2)).
4. **Criminal & Civil Neglect / Official Misconduct Statutes:** Domestic criminal and civil provisions governing unlawful detention, deprivation of essential medical care, coercion, and abuse of vulnerable adults or persons with disabilities (e.g., 42 U.S.C. §§ 1983, 1985, 1986; state and national duty-of-care statutes).

**`jurisdiction-law-atlas`** organizes these primary legal texts onto a single, searchable, offline vector world map so researchers can compare statutory duties side-by-side without relying on cloud APIs or unverified LLM summaries.

---

## 🛠️ 2. Architecture & Offline Guarantees

To protect investigator privacy and prevent network surveillance or link rot, the atlas is built as a **zero-egress static compiler**:

```text
jurisdiction-law-atlas/
├── README.md                      # Scope, Visualization-Only Disclaimer & HRD-MCP Integration
├── LICENSE                        # MIT License (code) / CC BY 4.0 (curated statutory index)
├── data/
│   └── jurisdictions.json         # Structured, SHA-256 hash-pinned statutory & treaty registry
├── tools/
│   ├── build_atlas.py             # Python 3.11+ stdlib compiler -> single-file offline HTML/SVG map
│   └── export_mcp_manifest.py     # Exports SHA-256 digests into hrd-epistemic-mcp canon format
└── dist/
    └── atlas.html                 # Self-contained interactive world map (zero external requests)
```

### Key Technical Invariants
* **Zero External Map Tiles:** Renders an embedded vector SVG world map with interactive pan/zoom and clickable jurisdiction pins—making **zero network requests** when opened in a browser (`file:///.../dist/atlas.html`).
* **Multi-Axis Filtering:** Filter jurisdictions and statutes simultaneously by:
  * **Legal Layer:** `International Treaty` | `Constitutional` | `Non-Refoulement Statute` | `Criminal & Neglect Statute`
  * **Harm / Duty Domain:** `Non-Refoulement & Safe Third Country` | `Vulnerable Adult & Medical Neglect` | `Access to Courts & Disability Accommodation` | `Redress & Rehabilitation (CAT Art. 14)`
* **Cryptographic Citation Pinning (`hrd-epistemic-mcp` Bridge):** Every entry in `data/jurisdictions.json` computes a deterministic `SHA-256` hash over `(jurisdiction_id, instrument_title, article_or_section, statutory_text)`. Running `tools/export_mcp_manifest.py` registers those hashes directly into `hrd-epistemic-mcp` so any LLM-assisted drafting workflow rejects fabricated or misquoted statutes (`REFUSE:UNESTABLISHED`).

---

## 🚀 3. Quickstart (Offline Build)

```bash
# 1. Compile data/jurisdictions.json into the standalone offline HTML/SVG map
python3 tools/build_atlas.py \
  --input data/jurisdictions.json \
  --output dist/atlas.html

# 2. Export SHA-256 citation manifest for hrd-epistemic-mcp verification
python3 tools/export_mcp_manifest.py \
  --input data/jurisdictions.json \
  --output dist/hrd_mcp_canon_manifest.json
```

---

## ⚖️ 4. Licenses & Attribution

* **Compiler & Map UI (`tools/*.py`, `dist/atlas.html`):** MIT License
* **Curated Statutory & Treaty Index (`data/jurisdictions.json`):** Creative Commons Attribution 4.0 International (CC BY 4.0)
* **Epistemic Verification Spine:** Designed to pair with [`Borealiscodes/hrd-epistemic-mcp`](https://github.com)
