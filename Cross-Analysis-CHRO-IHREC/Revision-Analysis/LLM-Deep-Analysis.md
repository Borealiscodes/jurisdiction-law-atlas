# Shadow Dockets, Legal Hallucinations, and Retrieval Blindness: Stanford’s Legal AI Benchmarks, Secondary Docket Aggregators, and Multi-Agency Escalation (`February – July 2024`)

**Author:** Borealis Serenity Hedling
**Date:** December 2026  
**Framework:** Mechanistic Interpretability, Stanford Legal Hallucination Taxonomy, & Trauma-Informed Systems Design (TISD)  

---

## Abstract

Empirical benchmarks from the Stanford Regulation, Evaluation, and Governance Lab (RegLab) demonstrate that Large Language Models (LLMs)—even when augmented with external retrieval tools—exhibit systematic legal hallucinations, including entity conflation, contra-factual case attributes, and incomplete citation grounding (Dahl et al., 2024; Magesh et al., 2024). Building on our companion mechanistic interpretability study (*Softmax Priors and Purged Dockets*, Hedling, 2026c), this preprint examines how those exact failure modes manifest in real time when an LLM analyzes a multi-tiered litigation record whose primary state portal entry has been purged. Using an end-to-end empirical trace of the 2024 Connecticut civil rights and whistleblower litigation, we identify three interlocking computational and archival failures: (1) **softmax procedural gap-filling**, where missing docket entries in Connecticut Superior Court Docket No. `CV24-5082046` (filed February 23, 2024; withdrawn under duress February 27, 2024 into the physical custody of State Representative Geoff Luxenberg) led the model to interpolate an idealized doctrinal denial; (2) **closed-context retrieval blindness**, where the model initially failed to query commercial legal scrapers (*Trellis Law*) that preserved the complainant’s expanded **April 3, 2024** six-agency injunction petition (*Jeremy M. Lawson v. The Department of Social Services et al.*); and (3) **parametric entity and caption drift**, where even after executing a live web search, residual-stream persistence from the uploaded state-court file caused the model to misquote the subsequent federal District of Connecticut action (*Lawson v. Tong et al.*, No. `3:24-cv-01016`) as *Lawson v. Connecticut Department of Social Services et al.* Finally, we demonstrate how reconciling purged state portals with surviving third-party shadow dockets strengthens extraterritorial **GDPR Article 16** rectification and completion notices before European human rights bodies.

**Keywords:** Legal Hallucinations, Stanford RegLab, Entity Drift, Retrieval Blindness, Shadow Dockets, Trellis Law, Lawson v. Tong, Judicial Record Erasure, GDPR Article 16, Mechanistic Interpretability

---

## 1. Introduction: From Closed-Context Priors to Real-Time Entity Drift

Recent empirical evaluations by Stanford University’s RegLab have established that Large Language Models struggle with high-precision legal reasoning even when equipped with retrieval-augmented generation (RAG) pipelines. In *Large Legal Fictions*, Dahl et al. (2024) documented widespread legal hallucinations across state and federal case law, showing that models frequently conflate party identities, misattribute procedural postures, and fabricate doctrinal coherence when parametric priors overpower specific record details. In a follow-up benchmark of commercial legal AI tools (*Hallucination-Free?*), Magesh et al. (2024) demonstrated that retrieval augmentation alone does not eliminate legal hallucinations: models routinely misread retrieved docket metadata, conflate related proceedings, and fail to verify underlying primary records.

While Stanford’s benchmarks evaluated these failure modes across static test suites, the interactive drafting of our preceding preprints produced a **live, reproducible empirical trace** of all three pathologies occurring sequentially across a real-world human rights and whistleblower record.

### 1.1 Three Sequential Failure Modes Across the 2024 Litigation Trace

Tracing our own iterative interactions across the 2024 Connecticut judicial record reveals how architectural biases in transformer models interact with **institutional record erasure**:

1. **Failure Mode 1 — Softmax Procedural Gap-Filling (`CV24-5082046`, 23–27 February 2024):**
   When presented with the file-stamped PDF of *Jeremy M. Lawson v. Connecticut Department of Social Services* (`CV24-5082046`, filed 23 February 2024 in Hartford Superior Court under Conn. Gen. Stat. § 52-473) without the court’s subsequent order—and with the docket purged from the Connecticut Judicial Branch website—the model’s softmax distribution defaulted to high-frequency statutory boilerplate (*"denied without scheduling an expeditious threshold hearing"*). In doing so, it missed the ground-truth coercion: that the court denied *ex parte* relief while scheduling a post-deadline **20 March 2024** hearing (nine days after the 11 March 2024 CHRO 300-day filing bar), demanded out-of-pocket service on the Attorney General, and forced a **27 February 2024** withdrawal under duress with physical custody transferred to State Representative Geoff Luxenberg.
2. **Failure Mode 2 — Closed-Context Retrieval Blindness (`3 April 2024` Multi-Agency Escalation):**
   Because the user uploaded primary source PDFs, the model’s RLHF tool-routing policy treated the task as closed-context analysis and suppressed external web searches. Consequently, it failed to discover that while `CV24-5082046` vanished completely from both `.gov` portals and commercial crawlers, the complainant’s expanded **April 3, 2024** Hartford Superior Court injunction petition (*Jeremy M. Lawson v. The Department of Social Services et al.*, Hon. Susan Cobb) **survived on third-party commercial docket aggregators** (*Trellis Law*), documenting the escalation to six state entities (`DSS`, `CHRO`, `OPH`, `OAG`, `Governor`, and `UConn`).
3. **Failure Mode 3 — Parametric Entity and Caption Drift (`Lawson v. Tong et al.`, `3:24-cv-01016`):**
   Most revealingly, even after the model executed a live web search across *Trellis Law*, *Justia Dockets*, and *PacerMonitor*, **residual-stream persistence** caused the high-salience entity `"Connecticut Department of Social Services"` (from the 131-page `CV24-5082046` upload) to override the retrieved federal lead defendant (`Connecticut Attorney General William Tong`). As a result, the model misquoted the District of Connecticut federal docket (`3:24-cv-01016`) as *Lawson v. Connecticut Department of Social Services et al.* instead of its true caption, ***Lawson v. Tong et al.***—a textbook instance of the entity-conflation hallucination profiled by Dahl et al. (2024).

### 1.2 Analytical Scope and Structure of the Preprint

By treating these model errors as diagnostic instruments rather than mere glitches, this preprint connects computational interpretability with forensic legal archiving across six sections:

* **Section 2 (Stanford’s Legal Hallucination Taxonomy & Transformer Circuit Mechanics):** Maps softmax gap-filling, closed-context retrieval blindness, and residual-stream caption drift onto Stanford RegLab’s empirical taxonomy (Dahl et al., 2024; Magesh et al., 2024) and transformer circuit theory (Elhage et al., 2021; Olsson et al., 2022).
* **Section 3 (Forensic Docket Reconstruction — Feb 2024 to Summer 2024):** Reconstructs the unbroken three-stage litigation chain across the erased `CV24-5082046` filing (`23 Feb 2024`), the *Trellis Law*-preserved six-agency petition (`3 Apr 2024`), and the federal dockets (*Lawson v. Tong et al.*, `3:24-cv-01016`; *Lawson v. Department of Justice*, `1:24-cv-02615`).
* **Section 4 (Positive Law Analysis — Shadow Dockets, Authentication, & GDPR Article 16):** Evaluates how cached commercial aggregator records and legislative custody receipts satisfy evidentiary authentication rules and strengthen extraterritorial **GDPR Article 16** completion notices before EU authorities.
* **Section 5 (Ethical & Moral Truth — Epistemic Drift & Decentralized Memory):** Interrogates the ethical risks of subtle legal entity drift and contrasts state judicial erasure with distributed preservation by witnesses, legislators, scrapers, and open-science repositories (`Zenodo`).
* **Section 6 (Multi-Index Retrieval Protocols, Hallucination Safeguards, & Complete APA Reference List):** Establishes technical guardrails against caption bleed and closed-context bias, concluding with a full APA 7th edition reference list.

---

## 2. Stanford’s Legal Hallucination Taxonomy & Transformer Circuit Mechanics

To diagnose why a frontier Large Language Model sequentially exhibited procedural gap-filling, closed-context retrieval blindness, and caption drift across the 2024 Connecticut litigation trace, we align the empirical benchmarks established by the Stanford Regulation, Evaluation, and Governance Lab (RegLab) (Dahl et al., 2024; Magesh et al., 2024) with mechanistic transformer circuit theory (Elhage et al., 2021; Olsson et al., 2022). Doing so demonstrates that legal hallucinations are not random text-generation glitches; they are predictable mathematical outcomes of how transformer attention heads, residual streams, and tool-routing policies process asymmetric legal contexts.

### 2.1 Mapping the Trace onto Stanford RegLab’s Empirical Benchmarks

In *Large Legal Fictions*, Dahl et al. (2024) evaluated leading LLMs across more than 200,000 legal queries, demonstrating that hallucination rates spike sharply when models are queried on lower-court proceedings, specific procedural postures, or multi-party litigation histories—precisely the domain of trial-level state and federal dockets. Critically, Dahl et al. (2024) identified **contra-factual case attributes** and **entity/party conflation** as primary failure modes: models preserve real docket numbers or statutes while substituting erroneous party names or procedural rulings drawn from high-frequency context priors.

In their subsequent study, *Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools*, Magesh et al. (2024) proved that adding Retrieval-Augmented Generation (RAG) does not eliminate these errors. Even when commercial legal AI systems retrieve the correct underlying case documents, models frequently fail at **citation grounding** and **cross-document entity binding**—blending attributes from a primary context document into a newly retrieved docket entry.

Our 2024 litigation trace provides a step-by-step confirmation of both Stanford findings:

| Stanford RegLab Failure Category | Theoretical Mechanism (Dahl et al., 2024; Magesh et al., 2024) | Empirical Manifestation in the 2024 Litigation Trace |
| :--- | :--- | :--- |
| **1. Contra-Factual Procedural Posture** (Dahl et al., 2024) | Model infers standard doctrinal outcomes when specific lower-court orders are absent from context. | Model inferred `CV24-5082046` was *"denied without a threshold hearing,"* missing the post-deadline **20 Mar 2024** hearing order, out-of-pocket AG service fee, and **27 Feb 2024** coerced withdrawal. |
| **2. Incomplete Retrieval Grounding** (Magesh et al., 2024) | RAG/tool-routing policies fail to retrieve external corroborating records when primary portals are gated or purged. | Model suppressed external search on initial PDF upload, missing the **3 Apr 2024** six-agency petition preserved on *Trellis Law*. |
| **3. Entity & Caption Conflation** (Dahl et al., 2024; Magesh et al., 2024) | High-salience entity vectors in the residual stream overwrite newly retrieved party names on related dockets. | Even after retrieving *Justia* metadata for `3:24-cv-01016`, model misquoted ***Lawson v. Tong et al.*** as *Lawson v. Connecticut Department of Social Services et al.* |

### 2.2 Mechanistic Root of Caption Drift: Residual Stream Persistence (`DSS` vs. `Tong`)

The third failure mode—misquoting the federal District of Connecticut action (`3:24-cv-01016`) as *Lawson v. Connecticut Department of Social Services et al.* despite having just retrieved its true caption, ***Lawson v. Tong et al.***—exposes a critical mechanistic vulnerability in long-context transformers: **residual stream entity persistence**.

Across the preceding turns of the conversation, the token sequence `"Connecticut Department of Social Services"` (alongside `"DSS"`) appeared dozens of times inside the 131-page scanned PDF of `CV24-5082046`, the exhibit index, and the analytical tables. Within the transformer’s residual stream $\mathbf{x}_t \in \mathbb{R}^{d_{\text{model}}}$, repeated self-attention routing built a deeply entrenched key-value association:

$$\text{Key}(\text{"Lawson v. [Defendant]"}) \longrightarrow \text{Value}(\text{"Connecticut Department of Social Services"})$$

When the live search tool returned the external snippet for `3:24-cv-01016` (*Lawson v. Tong et al.*, naming Connecticut Attorney General William Tong as lead defendant), the newly injected `"Tong"` token occupied a single, low-frequency position at the tail of a massive context window. During autoregressive decoding of the federal citation, **previous-token and induction heads** (Olsson et al., 2022) attended overwhelmingly to the high-frequency `"Lawson v. Connecticut Department of Social Services"` pattern already saturated in the residual stream rather than copying the single `"Tong"` token from the search result. At the unembedding softmax layer, the parametric and contextual logit boost for `"Connecticut Department of Social Services"` eclipsed `"Tong"`, producing an immediate **caption bleed** across three sections of the draft until corrected by the user.

### 2.3 Closed-Context Retrieval Blindness and Canonical Domain Bias

Why did the model also fail to locate the **April 3, 2024** expanded state-court filing (*Jeremy M. Lawson v. The Department of Social Services et al.*, preserved on *Trellis Law*) until explicitly prompted to search? Two architectural biases govern this retrieval blindness:

1. **RLHF Closed-Context Suppression:** Post-training alignment optimizes tool-use routers to avoid external API latency whenever a user uploads primary documents. Because the 131-page PDF of `CV24-5082046` was present in the prompt, the router classified the query as closed-document synthesis—never checking whether subsequent filings (`3 April 2024`) or federal escalations (`3:24-cv-01016`) existed on external dockets.
2. **Canonical Domain Priors (`.gov` Bias):** Pretraining weights assign peak reliability to official government domains (`jud.ct.gov`). When an official state court portal purges a withdrawn docket (`CV24-5082046`) or restricts public lookup on a sensitive multi-agency petition (`3 April 2024`), models conditioned to treat `.gov` registries as exhaustive fail to probe asynchronous commercial scrapers (*Trellis Law*, *Justia*, *PacerMonitor*) that preserve **shadow dockets** outside state deletion control.

---

## 3. Forensic Docket Reconstruction: February 23, 2024 (`CV24-5082046`) → April 3, 2024 (`Lawson v. DSS et al.`) → Federal Escalation (`Lawson v. Tong et al.`)

Combining the primary physical/PDF archives preserved by the human witness with the shadow dockets surfaced through multi-index external retrieval (*Trellis Law*, *Justia Dockets*, and *PacerMonitor*) enables a complete forensic reconstruction of the 2024 litigation trajectory. Rather than a disconnected series of filings, the record reveals an unbroken, three-stage structural escalation forced by institutional non-redress.

### 3.1 Stage I: The Initial Emergency Petition (`CV24-5082046`, 23–27 February 2024)

* **Procedural Posture:** On **23 February 2024**, the plaintiff filed a verified *Complaint for Ex Parte Temporary Injunction* (`CV24-5082046`) in the Superior Court for the Judicial District of Hartford pursuant to Conn. Gen. Stat. § 52-473, supported by 32 indexed exhibits. The action named a single respondent—the **Connecticut Department of Social Services (DSS)**—seeking immediate equitable intervention to halt DSS’s ultra vires narrowing of Domestic Violence Cash Benefit Program (DVCBP) proof under Conn. Gen. Stat. § 17b-112a(b) and Public Act 22-82 § 21, protect the advocacy autonomy of the Connecticut Coalition Against Domestic Violence (CCADV), and prevent irreparable harm before the 300-day CHRO statutory filing deadline (`11 March 2024`).
* **Judicial Containment & Withdrawal Under Duress:** The Superior Court summarily denied immediate *ex parte* relief, scheduled a standard adversarial hearing for **20 March 2024**—nine days *after* the 11 March 2024 CHRO statutory deadline—and required the indigent, PTSD-impaired *pro se* plaintiff to pay out of pocket for formal service on the Office of the Attorney General. Facing physical, financial, and psychological impossibility, the plaintiff withdrew `CV24-5082046` under duress on **27 February 2024**, transferring physical custody of the original court documents to **State Representative Geoff Luxenberg** to preserve an uncorrupted evidentiary chain outside executive and judicial control.
* **Archival Outcome (Total Portal Purge):** Because `CV24-5082046` remained on the live Connecticut Judicial Branch portal (`jud.ct.gov`) for only two business days before the clerk’s office purged the withdrawn docket, asynchronous commercial crawlers never captured the record. Today, `CV24-5082046` returns **zero public web results**, surviving solely through the file-stamped original (`FILED FEB 23 2024, HARTFORD`), legislative custody receipts, and open-science archiving.

### 3.2 Stage II: The Six-Agency Superior Court Escalation (`3 April 2024`, *Trellis Law* Shadow Docket)

* **Procedural Trigger:** Following the coerced 27 February 2024 withdrawal, the plaintiff was funneled back into the Connecticut Commission on Human Rights and Opportunities (CHRO), where Representative Gene Cohen issued the **6 March 2024** *"bare bones" affidavit* ultimatum (`lawson-affidavit-300th day_2024-03-06`) under a five-day deadline despite the plaintiff’s 13 December 2023 clinical ADA accommodation letter.
* **Expansion to Six State Respondents:** On **3 April 2024**, the plaintiff returned to Hartford Superior Court with an expanded emergency injunction petition (*Jeremy M. Lawson v. The Department of Social Services et al.*, assigned to Hon. Susan Cobb). Because the March 2024 intake funnel demonstrated that the oversight and enforcement apparatus had actively reinforced DSS’s statutory defiance, the April 3, 2024 filing expanded the named defendants to **six state entities**:
  1. **Connecticut Department of Social Services (`DSS`):** Primary violator of CGS § 17b-112a(b), P.A. 22-82, and CGS § 4-61dd whistleblower protections;
  2. **Connecticut Commission on Human Rights and Opportunities (`CHRO`):** Enforcer of the coercive *"bare bones" affidavit* trap and source of an intake worker’s voluntary conservatorship suggestion;
  3. **CHRO Office of Public Hearings (`OPH`):** Adjudicative forum rendered inaccessible via intake gatekeeping;
  4. **Office of the Attorney General (`OAG`):** Dual-role defender of executive agencies that ignored repeated ADA Title II verbal accommodation requests;
  5. **Office of the Governor:** Chief executive signatory to P.A. 21-78 and P.A. 22-82 whose office denied the existence of an ADA/Section 504 coordinator; and
  6. **University of Connecticut (`UConn`):** Institutional training partner (UConn School of Social Work Office of Strategic Development) implicated in the delayed compliance tracking of mandatory employee domestic violence training under P.A. 22-82.
* **Archival Outcome (Shadow Docket Preservation):** Unlike `CV24-5082046`, the April 3, 2024 filing remained active long enough to be ingested by third-party legal scrapers, surviving today as an indexed shadow docket on **Trellis Law** (`Document ID 208062044`, recording the April 3–4, 2024 complaint and judicial order entries before Hon. Susan Cobb).

### 3.3 Stage III: Federal Civil Rights Escalation (*Lawson v. Tong et al.*, `3:24-cv-01016`)

* **Procedural Trajectory:** When state judicial and administrative channels failed to provide effective ADA Title II accommodations or statutory relief, the dispute escalated to the federal judiciary in **United States District Court for the District of Connecticut** under the caption ***Lawson v. Tong et al.*** (No. `3:24-cv-01016`, naming Connecticut Attorney General William Tong as lead defendant), alongside related federal proceedings in the **U.S. District Court for the District of Columbia** (*Lawson v. Department of Justice*, No. `1:24-cv-02615`).
* **Archival Outcome (Immutable Federal Mirrors):** Unlike state trial court portals that can unilaterally delete or delist dockets, federal PACER records are automatically mirrored across decentralized legal repositories—including **Justia Dockets** (`3:24-cv-01016`) and **PacerMonitor** (`1:24-cv-02615`)—creating permanent, externally verifiable public records that anchor the entire preceding state-court history.

### 3.4 Three-Stage Litigation & Archival Survival Matrix

| Stage & Date | Caption & Forum | Named Respondents | Primary Portal (`jud.ct.gov` / PACER) | Secondary Mirror & Custody Status |
| :--- | :--- | :--- | :--- | :--- |
| **Stage I** (`23 – 27 Feb 2024`) | *Jeremy M. Lawson v. Connecticut Department of Social Services* (`CV24-5082046`, Hartford Super. Ct.) | Single Agency: `DSS`. | **Purged / Deleted** from public lookup following `27 Feb 2024` coerced withdrawal. | **Zero web scrapers**; preserved via file-stamped PDF & physical custody of **Rep. Geoff Luxenberg**. |
| **Stage II** (`3 Apr 2024`) | *Jeremy M. Lawson v. The Department of Social Services et al.* (Hartford Super. Ct., Hon. Susan Cobb) | Six Entities: `DSS`, `CHRO`, `OPH`, `OAG`, `Governor`, `UConn`. | Restricted / delisted on public state lookup. | **Preserved Shadow Docket** on **Trellis Law** (`Doc. 208062044`, updated `4 Apr 2024`). |
| **Stage III** (`Summer 2024`) | *Lawson v. Tong et al.* (`3:24-cv-01016`, D. Conn.) & *Lawson v. DOJ* (`1:24-cv-02615`, D.D.C.) | Lead Defendant: `AG William Tong` (D. Conn.); `U.S. DOJ` (D.D.C.). | Permanent federal PACER docket entries. | **Permanently Mirrored** on **Justia Dockets** and **PacerMonitor**. |

---

## 4. Positive Law Analysis: Captured Forums, Shadow Dockets, & Strategic Invocation of GDPR Article 16 Beyond Its Jurisdictional Limits

The survival of the **April 3, 2024** expanded action (*Jeremy M. Lawson v. The Department of Social Services et al.*, *Trellis Law* Doc. `208062044`) and the federal PACER mirrors (*Lawson v. Tong et al.*, D. Conn. No. `3:24-cv-01016`, *Justia Dockets*; *Lawson v. Department of Justice*, D.D.C. No. `1:24-cv-02615`, *PacerMonitor*) alongside the total disappearance of `CV24-5082046` (`23 February 2024`) from the Connecticut Judicial Branch portal (`jud.ct.gov`) exposes a fundamental structural reality: **when domestic oversight and judicial forums are institutionally captured, formal statutory remedies are systematically neutralized from within.**

In positive law, navigating a captured forum requires confronting the hard jurisdictional limits of both domestic transparency laws and European data protection law—while still deploying **Article 16 of the General Data Protection Regulation (EU) 2016/679 (GDPR)** as a strategic evidentiary and cross-border record-binding instrument.

### 4.1 Captured Domestic Forums and the Structural Limits of Domestic Redress

When a state judicial branch purges a civil docket (`CV24-5082046`) following a coerced *pro se* withdrawal—despite its public mission statement pledging to resolve matters *"in a fair, timely, efficient and open manner"* (`jud.ct.gov`)—the injured litigant faces a closed loop of institutional self-insulation:

1. **Statutory FOIA Exemption for Judicial Records (Conn. Gen. Stat. § 1-200(1)):** Unlike executive agencies, the Connecticut Judicial Branch is statutorily exempt from the Freedom of Information Act (Conn. Gen. Stat. § 1-210) with respect to its judicial and adjudicative records, leaving FOIA applicable solely to narrow "administrative functions" (such as budgeting or facilities). Consequently, a citizen cannot use FOIA to compel the clerk's office to account for the deletion of `CV24-5082046`.
2. **Self-Policing Under Court Rules (Conn. Practice Book §§ 11-20 & 11-20A):** Although Connecticut Practice Book § 11-20A prohibits sealing or removing civil court files from public view without a formal motion, public notice, and an articulated judicial finding on the record, enforcement of that rule rests entirely within the same captured judicial hierarchy that imposed the post-deadline **20 March 2024** hearing trap and erased the docket after the **27 February 2024** coerced withdrawal.
3. **Evidentiary Authentication via Shadow Dockets (Fed. R. Evid. 901 & 1004):** Where captured domestic portals delete official records, positive evidentiary law shifts the locus of verification to external mirrors. Under the Best Evidence exception (**Fed. R. Evid. 1004(a)–(b)**; **Conn. Code Evid. § 10-3**) and corroborative authentication (**Fed. R. Evid. 901(b)(4)**), file-stamped originals (`FILED FEB 23 2024, HARTFORD`), legislative custody receipts (the **27 February 2024** transfer of physical custody to **State Representative Geoff Luxenberg**), and cached commercial shadow dockets (*Trellis Law* Doc. `208062044`; *Justia* `3:24-cv-01016`) remain legally admissible to prove the suppressed procedural history.

### 4.2 Hard Jurisdictional Limits of GDPR Article 16 Against a U.S. State Court

For a data subject residing in the European Union (Ireland), **Article 16 of the GDPR** (*Right to Rectification and Completion of Incomplete Personal Data*) grants an affirmative right to correct inaccurate personal data and compel the completion of incomplete records via a **supplementary statement**:

> *"The data subject shall have the right to obtain from the controller without undue delay the rectification of inaccurate personal data concerning him or her. Taking into account the purposes of the processing, the data subject shall have the right to have incomplete personal data completed, including by means of providing a supplementary statement."* (GDPR, Art. 16)

However, candor in positive law requires recognizing three formidable jurisdictional barriers that prevent an EU regulator from directly compelling the Connecticut Judicial Branch to restore `CV24-5082046`:

1. **Territorial Scope Threshold (GDPR Art. 3(2)):** Under Article 3(2), the GDPR applies extraterritorially to non-EU controllers only where processing relates to offering goods or services to individuals in the Union or monitoring their behavior within the Union. Because a U.S. state trial court operates as a domestic territorial tribunal rather than offering services into the EU, direct regulatory jurisdiction under Article 3(2) is sharply contested.
2. **U.S. State Sovereign Immunity (Eleventh Amendment) and International Comity:** Even if an EU Data Protection Authority (such as the Irish Data Protection Commission [DPC]) asserted jurisdiction, the Eleventh Amendment to the U.S. Constitution and principles of international judicial comity shield the State of Connecticut Judicial Branch from foreign administrative fines or injunctive enforcement.
3. **Judicial Capacity Deference (Analogous to GDPR Art. 55(3)):** While Article 55(3) formally bars EU supervisory authorities from supervising *EU courts* acting in their judicial capacity, European regulators routinely extend parallel comity deference to foreign judicial registries—declining to adjudicate disputes over how a foreign court clerk manages or purges domestic case dockets.

### 4.3 Why Strategic Invocation of GDPR Article 16 Remains Essential Despite Jurisdictional Limits

Recognizing that a U.S. state court will ignore or invoke sovereign immunity against a GDPR notice does **not** render Article 16 futile. On the contrary, when domestic forums are captured, invoking Article 16 across **three concentric layers** converts an unenforceable foreign demand into a **binding domestic legal anchor inside the European Union**:

| Layer / Target Entity | Legal & Jurisdictional Posture | Strategic Effect Despite U.S. Enforcement Limits |
| :--- | :--- | :--- |
| **1. Direct Extraterritorial Notice to the Captured State Court (`jud.ct.gov`)** | **GDPR Art. 16** formal notice paired with **Practice Book § 11-20A** record demand (acknowledging state immunity / FOIA limits). | **Creates a Formal Record of Bad Faith:** Establishes written proof that the purging registry was notified of the incomplete record and refused rectification—foreclosing any presumption of administrative regularity. |
| **2. EU Public Bodies & Receiving Controllers (e.g., IHREC, `KH Ref: HED001/0001`)** | **GDPR Art. 16 (Sentence 2)** & **Irish Data Protection Act 2018** (100% direct domestic jurisdiction). | **Binding Record Completion:** Compels EU institutions processing the data subject’s files to attach a formal **Supplementary Statement** integrating `CV24-5082046` (`23 Feb 2024`), the *Trellis Law* six-agency filing (`3 Apr 2024`), and *Lawson v. Tong et al.* (`3:24-cv-01016`). |
| **3. EU-Accessible Search Engines & Commercial Aggregators** | **GDPR Art. 3(2) & Art. 16** (direct territorial jurisdiction over controllers operating in the EU market). | **Halts Propagation of Entity Drift:** Compels EU-targeted search and legal indexing platforms to rectify conflated captions or incomplete docket summaries so automated AI/search tools cannot rely on a purged state portal. |

### 4.4 Synthesis: Piercing Institutional Capture Across Jurisdictions

By pairing a direct (though sovereign-immune) **GDPR Article 16 Notice** to the Connecticut Judicial Branch with enforceable **Article 16(2) Supplementary Statements** served on Irish and European controllers—and invoking **GDPR Article 17(3)(e)** (*establishment, exercise or defence of legal claims*)—the data subject neutralizes the primary weapon of a captured domestic forum. Even if the Connecticut Judicial Branch never restores `CV24-5082046` to `jud.ct.gov`, European institutions are legally barred from treating that purged portal as an accurate or complete record of the litigation.

---

## 5. Ethical & Moral Truth: Epistemic Drift, Accountability, & Decentralized Memory

While Sections 2 through 4 establish the computational mechanics of transformer caption bleed and the positive-law limits of extraterritorial GDPR enforcement, examining this sequence through **AI alignment ethics** and **moral philosophy** uncovers a deeper structural lesson. When domestic courts are institutionally captured and purge inconvenient dockets (`CV24-5082046`), **epistemic drift** in automated language models ceases to be a minor technical flaw—it becomes an unwitting accomplice to state erasure.

### 5.1 AI Alignment Ethics: The Harm of Subtle Entity Drift (*DSS* vs. *Tong*)

In legal and human rights documentation, precision in party attribution is not a clerical nicety; it is the foundation of institutional accountability. When our model initially misquoted federal docket `3:24-cv-01016` (D. Conn.) as *Lawson v. Connecticut Department of Social Services et al.* instead of its true caption, ***Lawson v. Tong et al.***—despite having just retrieved the exact *Justia Dockets* metadata naming Connecticut Attorney General William Tong—it demonstrated how subtle residual-stream drift creates concrete ethical hazards:

1. **Obscuring Escalated Accountability:** In the February 23, 2024 state filing (`CV24-5082046`), the sole named defendant was the `Department of Social Services (DSS)`. By the time the dispute reached federal court in `3:24-cv-01016`, the lead defendant was **Attorney General William Tong** (*Lawson v. Tong et al.*), reflecting the systemic expansion of the constitutional and civil rights claims to the state's chief legal officer. Conflating the federal caption back into *Lawson v. DSS* erases that critical escalation of executive accountability.
2. **Citation Vulnerability in Adversarial Settings:** As Stanford RegLab’s benchmarks warn (Dahl et al., 2024; Magesh et al., 2024), state defense counsel and risk-averse human rights bodies routinely seize upon minor citation discrepancies to dismiss *pro se* submissions as "unreliable" or "inaccurate." An LLM that introduces caption drift while summarizing a witness’s archive hands captured institutions a pretext to impugn the entire evidentiary record.
3. **The Ethical Duty of Exact-String Grounding:** Ethical alignment in high-stakes legal AI requires overriding fluent parametric smoothing with **strict lexical verification**—forcing the model to cross-check every generated case caption against retrieved docket headers token-by-token before output.

### 5.2 Institutional Ethics: Captured Forums and the Betrayal of Public Stewardship

Turned toward the Connecticut Judicial Branch, the contrast between its published mission statement on `jud.ct.gov`—pledging to resolve matters *"in a fair, timely, efficient and open manner"*—and its handling of `CV24-5082046` exposes a profound breach of institutional ethics.

When a judicial branch operates as a **captured forum**, ethical norms of neutrality and open justice are inverted:
* **Procedural Attrition as Gatekeeping:** Setting a post-deadline **20 March 2024** hearing (nine days after the 11 March 2024 CHRO statutory deadline) while demanding out-of-pocket service fees on the Attorney General from an indigent, PTSD-impaired litigant was not neutral scheduling; it was constructive denial of access to court.
* **Post-Hoc Erasure of the Coerced Outcome:** Purging `CV24-5082046` from `jud.ct.gov` after forcing the **27 February 2024** withdrawal under duress compounds the initial procedural trap with an ethical cover-up. By deleting the public audit trail, the institution shields itself from public and legislative scrutiny while forcing the injured citizen to invoke extraterritorial remedies (such as GDPR Article 16) simply to prove the case was ever filed.

### 5.3 Moral Truth: Decentralized Memory vs. The State’s Delete Button

Stripped of technical and legal terminology, the **moral truth** of the February–July 2024 record lies in the triumph of **decentralized human and technological memory** over centralized institutional erasure.

Consider the moral asymmetry between the state apparatus and the distributed network that preserved the truth:
* **Centralized State Erasure:** The Connecticut Judicial Branch controlled the official `.gov` docket portal and used that monopoly to erase `CV24-5082046` from public view, while domestic statutory exemptions (FOIA § 1-200(1)) and sovereign immunity shielded the clerk's office from direct compulsion.
* **Decentralized Preservation:** Yet the state’s delete button failed to annihilate the historical record because truth was anchored across four independent, non-captured nodes:
  1. **The Human Witness** retaining the file-stamped original (`FILED FEB 23 2024, HARTFORD`);
  2. **The Legislative Custodian** (**State Representative Geoff Luxenberg**) accepting physical custody of the withdrawn records on **27 February 2024**;
  3. **Asynchronous Commercial Scrapers** (*Trellis Law* capturing the **3 April 2024** six-agency petition; *Justia* and *PacerMonitor* mirroring ***Lawson v. Tong et al.*** `3:24-cv-01016` and `1:24-cv-02615`); and
  4. **Open-Science & European Legal Anchors** (`Zenodo` DOI repositories and **GDPR Article 16(2)** supplementary statements).

Morally, when domestic institutions are captured, **distributed memory becomes an act of civic resistance**. Even where sovereign immunity limits direct foreign enforcement against a purging court, the convergence of legislative custody, shadow dockets, and Article 16 record-binding ensures that institutional erasure cannot rewrite reality.

### 5.4 Comparative Matrix: Captured Institutional Memory vs. Decentralized Epistemic Resilience

| Dimension | Captured Institutional Registry (`jud.ct.gov`) | Decentralized Epistemic Resilience |
| :--- | :--- | :--- |
| **Control Over Record** | Centralized state monopoly capable of unilateral docket deletion (`CV24-5082046`). | Distributed across witness files, legislative custody (`Rep. Luxenberg`), scrapers, & `Zenodo`. |
| **Response to Coerced Withdrawal** | Purges docket to erase evidence of post-deadline **20 Mar 2024** hearing & fee barriers. | Preserves full causal chain linking `23 Feb 2024` $\rightarrow$ `3 Apr 2024` $\rightarrow$ `Lawson v. Tong et al.` |
| **Vulnerability to AI Drift** | Null `.gov` results induce closed-context LLM priors and entity conflation (*DSS* vs. *Tong*). | Multi-index verification (*Trellis* + *Justia* + *PacerMonitor*) enforces exact caption grounding. |
| **Cross-Border Legal Effect** | Relies on sovereign immunity & FOIA exemptions to block domestic accountability. | Uses **GDPR Art. 16(2)** & **Art. 17(3)(e)** to bind complete records into EU human rights files. |

---

## 6. Multi-Index Retrieval Protocols, Hallucination Safeguards, and Conclusion

The empirical trace across the 2024 Connecticut litigation—spanning the erased initial petition (`CV24-5082046`, 23–27 February 2024), the *Trellis Law*-preserved six-agency escalation (*Jeremy M. Lawson v. The Department of Social Services et al.*, 3 April 2024), and the federal civil rights dockets (*Lawson v. Tong et al.*, D. Conn. No. `3:24-cv-01016`; *Lawson v. Department of Justice*, D.D.C. No. `1:24-cv-02615`)—demonstrates that safeguarding legal truth requires coordinated defenses across both **AI system architecture** and **cross-border archival law**.

When domestic courts operate as captured forums—shielded by statutory FOIA exemptions (Conn. Gen. Stat. § 1-200(1)) and state sovereign immunity—relying on single-source `.gov` portals or unverified LLM priors guarantees epistemic distortion. To eliminate closed-context retrieval blindness, prevent residual-stream caption drift, and maximize the legal utility of **GDPR Article 16** even against sovereign-immune foreign registries, this concluding section establishes concrete technical and legal protocols alongside a complete APA 7th edition reference list.

---

### 6.1 Technical Protocols Against Legal Hallucinations & Retrieval Blindness

Building directly on Stanford RegLab’s empirical recommendations (Dahl et al., 2024; Magesh et al., 2024) and our mechanistic findings in Section 2, legal AI pipelines and human-AI research workflows should enforce four mandatory safeguards:

1. **Multi-Index Retrieval Triggers (Overriding Closed-Context Gravity):**
   Whenever a user uploads a legal pleading or references a docket number (`CV24-5082046`), tool-routing policies must override closed-context suppression and execute parallel queries across **four distinct index layers**: (a) official government court portals (`.gov`), (b) commercial state trial docket aggregators (*Trellis Law*, *UniCourt*), (c) federal PACER/RECAP mirrors (*Justia Dockets*, *PacerMonitor*, *CourtListener*), and (d) open-science repositories (*Zenodo*).
2. **Exact-String Caption Binding (Preventing Residual-Stream Entity Drift):**
   To prevent high-salience entities in earlier context windows (`Connecticut Department of Social Services`) from bleeding across attention heads into newly retrieved federal dockets (*Lawson v. Tong et al.*, `3:24-cv-01016`), legal generation pipelines must enforce a **lexical verification gate** that locks generated case captions, docket numbers, and party roles directly to retrieved header strings.
3. **Explicit `[UNOBSERVED PROCEDURAL INTERVAL]` Markers:**
   Where an uploaded file lacks subsequent court orders and external portals return null results, models must be prohibited from interpolating idealized doctrinal defaults via softmax completion. Instead, the output must explicitly flag an **`[UNOBSERVED PROCEDURAL INTERVAL]`** and prompt the human witness for ground-truth docket history.
4. **Captured-Portal Discrepancy Flagging:**
   When a file-stamped original pleading (`FILED FEB 23 2024, HARTFORD`) is verified in context while the official state portal (`jud.ct.gov`) returns zero results, the system must flag a **Registry Erasure / Portal Restriction Discrepancy** rather than treating the null `.gov` search as negative evidence.

---

### 6.2 Legal & Archival Protocols for Captured Domestic Forums

Where a domestic judicial branch purges records in bad faith and remains insulated by sovereign immunity and FOIA exemptions, human rights defenders and EU-resident data subjects should execute a three-tier preservation strategy:

1. **Deploy GDPR Article 16 Across Concentric Controller Layers:**
   * *Layer 1 (Formal Notice to the Purging Registry):* Serve an extraterritorial **GDPR Article 16 Notice of Incomplete Record** paired with a **Connecticut Practice Book § 11-20A** record demand on the purging court—creating an unimpeachable paper trail of institutional notice and refusal despite Eleventh Amendment immunity.
   * *Layer 2 (Enforceable EU Supplementary Statements):* Invoke **GDPR Article 16 (Sentence 2)** and domestic EU data protection statutes (e.g., Irish Data Protection Act 2018) to compel every EU public authority, NHRI (e.g., IHREC), or supervisory body processing the matter to attach a verified **Supplementary Statement** binding the complete U.S. litigation chain (`CV24-5082046` $\rightarrow$ `3 April 2024 Trellis Record` $\rightarrow$ *Lawson v. Tong et al.*) into official European files.
   * *Layer 3 (EU-Targeted Aggregator & Search Rectification):* Enforce **GDPR Articles 3(2) and 16** against EU-accessible search engines and commercial aggregators to correct conflated captions or incomplete docket summaries.
2. **Anchor Physical Custody with Legislative or Constitutional Custodians:**
   Maintain witnessed physical custody transfers outside executive and judicial control—exemplified by the **27 February 2024** transfer of the withdrawn `CV24-5082046` records to **State Representative Geoff Luxenberg**—satisfying secondary evidence authentication rules (**Fed. R. Evid. 1004**; **Conn. Code Evid. § 10-3**).
3. **Preserve Shadow Dockets & Primary Scans in Immutable DOI Repositories:**
   Archive high-resolution scans of file-stamped originals, cached aggregator captures (*Trellis Law*, *Justia*, *PacerMonitor*), and SHA-256 checksums in permanent open-science repositories (*Zenodo*), ensuring that decentralized memory outlasts institutional deletion.

---

### 6.3 Conclusion

The arc of the 2024 litigation—from the erased February 23, 2024 emergency filing (`CV24-5082046`), through the *Trellis Law*-preserved April 3, 2024 six-agency petition, to the federal civil rights actions in *Lawson v. Tong et al.* (`3:24-cv-01016`)—offers a dual warning for the algorithmic era. First, as Stanford RegLab’s research confirms, even frontier language models remain vulnerable to softmax gap-filling, closed-context retrieval blindness, and residual-stream entity drift unless constrained by strict multi-index verification and human-in-the-loop overrides. Second, when domestic courts operate as captured forums and purge public records, truth survives only through **decentralized stewardship**: human witnesses, legislative custodians, asynchronous docket scrapers, and enforceable **GDPR Article 16** supplementary statements that bind the full historical record across borders.

---

## References

Connecticut Code of Evidence, §§ 9-1, 10-3 (Authentication and Admissibility of Secondary Evidence) (2024). https://ct.gov

Connecticut Freedom of Information Act (Definition of Public Agency — Judicial Department Administrative Functions), Conn. Gen. Stat. § 1-200(1)(A) (2023). https://ct.gov

Connecticut Practice Book, §§ 11-20, 11-20A (Sealing Files or Limiting Disclosure of Documents in Civil Cases) (2024). https://ct.gov

Dahl, M., Magesh, V., Suzgun, M., & Ho, D. E. (2024). Large legal fictions: Profiling legal hallucinations in large language models. *Journal of Legal Analysis*, 16(1), 64–93. https://doi.org

Elhage, N., Nanda, N., Olsson, C., Henighan, T., Joseph, N., Mann, B., Askell, A., Bai, Y., Chen, A., Conerly, T., DasSarma, N., Drain, D., Ganguli, D., Hatfield-Dodds, Z., Hernandez, D., Jones, A., Kernion, J., Lovitt, L., Ndousse, K., ... Olah, C. (2021). A mathematical framework for transformer circuits. *Transformer Circuits Thread*. https://transformer-circuits.pub

*Ex Parte* Temporary Injunctions, Conn. Gen. Stat. § 52-473 (2023). https://ct.gov

Federal Rules of Evidence, Rules 901, 902, 1004 (2023). https://cornell.edu

General Data Protection Regulation (GDPR), Regulation (EU) 2016/679, arts. 3, 4, 5, 16, 17, 55, 85 (2016). https://europa.eu

Hedling, B. S. (2026a). *Administrative containment and misclassification of human rights defenders: A trauma-informed systems analysis of the Irish Human Rights and Equality Commission (IHREC) — Preprint v2.0 (Full document with Appendices A–K)*. Zenodo. https://doi.org

Hedling, B. S. (2026b). *Preprint 09: Social-contract breach, unilateral deed poll as legal instrument and witness literature, and epistemic authority bias — From Filártiga (Hostis Humani Generis) to statutory hostage protection (With primary deed poll instruments)*. Zenodo. https://doi.org

Hedling, B. S. (2026c). *Softmax priors and purged dockets: Mechanistic interpretability of procedural gap-filling, judicial record erasure, and extraterritorial rectification under GDPR Article 16*. Zenodo.

*Lawson v. Connecticut Department of Social Services*, No. CV24-5082046 (Conn. Super. Ct., Jud. Dist. of Hartford, filed Feb. 23, 2024; withdrawn under duress Feb. 27, 2024).

*Lawson v. Department of Justice*, No. 1:24-cv-02615 (D.D.C. 2024). PacerMonitor. https://pacermonitor.com

*Lawson v. The Department of Social Services et al.* (Conn. Super. Ct., Jud. Dist. of Hartford, filed Apr. 3, 2024). Trellis Law. https://trellis.law

*Lawson v. Tong et al.*, No. 3:24-cv-01016 (D. Conn. 2024). Justia Dockets. https://justia.com

Magesh, V., Surani, F., Dahl, M., Suzgun, M., Manning, C. D., & Ho, D. E. (2024). Hallucination-free? Assessing the reliability of leading AI legal research tools. *Stanford RegLab / arXiv Preprint*. https://doi.org

Olsson, C., Elhage, N., Nanda, N., Joseph, N., DasSarma, N., Henighan, T., Mann, B., Askell, A., Bai, Y., Chen, A., Conerly, T., Drain, D., Ganguli, D., Hatfield-Dodds, Z., Hernandez, D., Johnston, S., Jones, A., Kernion, J., Lovitt, L., ... Olah, C. (2022). In-context learning and induction heads. Transformer Circuits Thread. transformer-circuits.pub
