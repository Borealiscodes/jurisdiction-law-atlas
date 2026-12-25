# Preprint 5: *Jus Cogens*, Domestic Procedural Dualism, and the Federated FOI Nexus: Reconciling ICJ Jurisprudence, Extraterritorial GDPR Remedies, and Cross-Border Record Architectures (`2024–2026`)

**Author:** Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)  
**Date:** December 2026  
**Framework:** International Court of Justice (ICJ) Jurisprudence, Transnational Data Protection Law, & Distributed Cryptographic Archiving  
 
---

## Abstract

When survivors of attested violations of peremptory international norms (*jus cogens*)—including torture, enforced disappearance, forcible medical withdrawal, and constructive *refoulement*—seek official records and judicial redress across national borders, they encounter a structural fault line between substantive human rights guarantees and domestic procedural rules. Domestic courts and executive agencies routinely deploy sovereign immunity, procedural dualism, filing fee barriers, and residency-gated Freedom of Information (FOI) statutes to block merits review and suppress evidentiary disclosure. Drawing upon longitudinal litigation and administrative records from **April 2024 through December 2026** alongside the grassroots technical architecture of `federated-foi-nexus`, this preprint examines where **International Court of Justice (ICJ)** jurisprudence meets domestic procedural law, what remains of **General Data Protection Regulation (GDPR)** remedies against non-EU state entities, and how distributed cryptographic archives prevent institutional erasure. Specifically, while ICJ precedent (*Germany v. Italy*, 2012) recognizes that substantive *jus cogens* rules do not automatically abolish state sovereign immunity in foreign domestic courts, binding ICJ holdings (*Belgium v. Senegal*, 2012; *LaGrand*, 2001) establish that **a State cannot invoke domestic procedural formalities, fee barriers, or administrative defaults to excuse failing to promptly investigate credible torture allegations or to nullify international treaty rights**. Where non-EU authorities assert territorial or sovereign immunity against GDPR Subject Access Requests (Articles 15 and 16), harmonizing those notices with **UN Convention Against Torture (UNCAT) Articles 12–14** and **UN Human Rights Council Resolution 9/11 (*Right to the Truth*)** converts unfulfilled disclosures into probative evidence of internationally wrongful omissions while binding complete procedural records inside European jurisdictions.

**Keywords:** Jus Cogens, International Court of Justice, Belgium v. Senegal, Procedural Dualism, Right to the Truth, UN Resolution 9/11, GDPR Article 15, GDPR Article 16, UNCAT, Federated FOI Nexus

---

## 1. Introduction: When Procedural Formalism Confronts *Jus Cogens* Norms

Across modern public international law, few norms command higher formal authority than the peremptory prohibitions (*jus cogens*) against torture, cruel, inhuman, or degrading treatment, enforced disappearance, and *refoulement*. Codified in the **UN Convention Against Torture (UNCAT)**, the **1951 Refugee Convention**, and customary international law, these obligations are non-derogable and bind all States *erga omnes*. Yet in lived practice, when a human rights defender or whistleblower attempts to enforce those guarantees or obtain the underlying state records documenting their violation, substantive international law collides head-on with **domestic procedural gatekeeping**.

Between **April 2024 and December 2026**, a multi-jurisdictional record spanning the United States, Canada, Iceland, the United Kingdom, and Ireland illustrates how domestic procedural rules operate as an interlocking shield against accountability. Following emergency civil rights injunction filings in Connecticut exposing unlawful benefit administration (`HHD-CV24-5082046` and `HHD-CV24-5082600-S`), the record documents an April 11, 2024 arrest and 133-day detention (`H14H-CR24-0763184-S`, extending 43 days beyond the 90-day statutory maximum for a Class C misdemeanor), solitary confinement and forcible medication withdrawal, a coerced August 23, 2024 *Alford* plea, subsequent cross-border detentions and *refoulement* from Canada (`August 25,2024–September 10, 2024`). Unannounced police kidnapping by Iceland after 2 subsequent claims for asylum and denial of consular protection as a UK Citizen since birth by descent and US State Department manipulation (`September 15, 2024-November 12, 2024`), and systematic administrative refusals or potential witholding of release of body-camera footage, police reports, judicial misconduct meeting notes, or conviction integrity files across 2025 and 2026.

At every procedural juncture, domestic institutions relied on formalist mechanisms to avoid examining the underlying *jus cogens* allegations:
* **Fee Gates & Administrative Silence:** State police registries demanded `$16.00` to `$32.00` processing fees from an indigent torture complainant (`INV25-R043348-1`) while ignoring emergency declaratory ruling petitions (`Conn. Gen. Stat. § 4-176`); federal district courts imposed `$405.00` filing fees or denied *in forma pauperis* and Rule 24 intervention motions (`1:26-cv-01086-JMC`; `1:26-cv-00406-UNA`); and prosecutorial integrity units dismissed detailed evidentiary submissions as *"unintelligible"* (`29 June 2026`).
* **Residency & Nationality Gates:** Domestic FOI statutes—such as Canada’s *Access to Information Act* (`R.S.C., 1985, c. A-1`) and New Zealand’s *Official Information Act 1982*—gated record access behind citizenship or physical residency, even when state detention and consular actions crossed national borders.
* **Sovereign Immunity & Dualist Rejection of GDPR:** Non-EU state agencies and courts routinely ignored or rejected **GDPR Article 15 Subject Access Requests** and **Article 16/17 rectification and erasure notices**, not even asserting territorial limits (GDPR Art. 3(2)) just refusing to respond. Using sovereign immunity and **procedural dualism**—the doctrine that international treaties create no self-executing rights in domestic courts absent implementing legislation. 

### 1.1 Bridging Doctrinal Jurisprudence and Grassroots Technical Infrastructure

This fifth preprint synthesizes the legal and technical lessons of that 2024–2026 trajectory by uniting two complementary domains: **International Court of Justice (ICJ) jurisprudence** and **decentralized, edge-safe archival engineering** (`federated-foi-nexus`). Rather than treating domestic procedural dismissals or sovereign-immunity refusals as the end of legal accountability, this study demonstrates how precise doctrinal framing and cryptographic recordkeeping convert every domestic procedural barrier into an auditable international record.

### 1.2 Structure of the Preprint

* **Section 2 (ICJ Jurisprudence on Gross Violations and Domestic Procedural Law):** Maps the doctrinal fault line between *Germany v. Italy* (2012)—where sovereign immunity barred domestic civil suits despite *jus cogens* breaches—and *Belgium v. Senegal* (2012) and *LaGrand* (2001), which prohibit States from invoking domestic procedural rules to excuse non-investigation of torture or nullify treaty obligations.
* **Section 3 (Empirical Reconstruction — April 2024 to December 2026):** Reconstructs the three-stage transnational chain across domestic over-detention (`H14H-CR24-0763184-S`), cross-border *refoulements* (Canada and Iceland), and 2025–2026 administrative and judicial record blockades.
* **Section 4 (GDPR Under *Jus Cogens* Pressure):** Evaluates the realistic limits of GDPR enforcement against non-EU sovereign organs alongside the binding cross-border power of harmonizing GDPR Articles 15 and 16 with **UNCAT Articles 12–14** and **UN HRC Resolution 9/11 (*Right to the Truth*)**.
* **Section 5 (Technical Architecture — `federated-foi-nexus`):** Details how a Git-first, SQLite FTS5, and u64 bitmask-indexed repository bypasses residency gates and prevents closed-context LLM hallucinations.
* **Section 6 (Normative Synthesis, Reforms, & Complete APA Reference List):** Proposes concrete statutory, judicial, and archival reforms, concluding with a comprehensive APA 7th edition reference list.

---

## 2. ICJ Jurisprudence on Gross Violations and Domestic Procedural Law

When a survivor of torture, enforced disappearance, or unlawful detention invokes international law inside a domestic court or administrative agency—only to be met with sovereign immunity, judicial immunity, Rule 24 intervention limits, or non-self-execution doctrines—they stand at the exact doctrinal intersection addressed by the **International Court of Justice (ICJ)**. Over the past quarter-century, the ICJ has developed a nuanced, two-sided jurisprudence defining both **where domestic procedural law still blocks individual claims** and **where international law strictly overrides domestic procedural obstacles**.

### 2.1 The Jurisdictional Fault Line: *Germany v. Italy* (2012) and *Arrest Warrant* (2002)

In domestic litigation—exemplified by federal district court orders dismissing *pro se* emergency filings for lack of Article 3 standing, non-self-execution of UNCAT, or judicial immunity (`1:26-cv-01086-JMC`; `3:24-cv-00917-OAW`)—judges routinely treat procedural rules as an absolute threshold bar that prevents any examination of *jus cogens* violations.

In *Jurisdictional Immunities of the State (Germany v. Italy: Greece intervening)* (ICJ Reports 2012, p. 99), the ICJ directly confronted whether the *jus cogens* character of gross human rights and humanitarian law violations automatically displaces procedural rules of state sovereign immunity in domestic courts. The Court held that it does **not**:
* **Substantive vs. Procedural Rules:** The ICJ reasoned that *jus cogens* norms (which prohibit substantive conduct such as torture or war crimes) and procedural rules (which govern whether a particular court has jurisdiction to entertain a suit against a State or official) address two distinct legal questions. Because sovereign and judicial immunity rules do not purport to legalize torture or derogate from the substantive prohibition, a domestic court’s application of procedural immunity does not create a formal conflict with *jus cogens* (see also *Arrest Warrant of 11 April 2000 [DRC v. Belgium]*, ICJ Reports 2002, p. 3).
* **Why Domestic Courts Stay Insulated:** This distinction explains why U.S. and European domestic courts—operating within dualist or strict standing frameworks—consistently dismiss direct civil damage actions against foreign sovereigns or domestic judges without reaching the merits of torture claims.

### 2.2 Where ICJ Jurisprudence Overrides Domestic Procedural Law: *Belgium v. Senegal* (2012) and *LaGrand* (2001)

Crucially, however, *Germany v. Italy* only shields a State from being sued in a *foreign* domestic civil forum; it **never** excuses a State from fulfilling its own affirmative treaty obligations on its own territory. Whenever a State invokes domestic procedural law, administrative complexity, or financial hurdles to avoid investigating torture or to nullify treaty rights, ICJ jurisprudence flips decisively against procedural formalism:

1. **The Non-Negotiable Duty to Investigate Torture (*Belgium v. Senegal*, 2012):**
   In *Questions relating to the Obligation to Prosecute or Extradite (Belgium v. Senegal)* (ICJ Reports 2012, p. 422), the ICJ held that the prohibition of torture is a peremptory norm (*jus cogens*) giving rise to obligations *erga omnes partes* under the UN Convention Against Torture (UNCAT). Interpreting **UNCAT Articles 6, 7, and 12**, the Court ruled that a State’s obligation to conduct a **prompt and impartial preliminary inquiry** immediately upon receiving credible information of torture is absolute. Citing **Article 27 of the Vienna Convention on the Law of Treaties (VCLT)**, the ICJ explicitly held that **a State cannot invoke internal difficulties, financial constraints, or domestic procedural rules to justify failing to investigate credible allegations of torture**.
2. **Domestic Procedural Defaults Cannot Nullify Treaty Rights (*LaGrand*, 2001; *Avena*, 2004):**
   In *LaGrand (Germany v. United States of America)* (ICJ Reports 2001, p. 466) and *Avena and Other Mexican Nationals (Mexico v. United States of America)* (ICJ Reports 2004, p. 12), the United States argued that its domestic "procedural default" rule barred federal courts from reviewing treaty violations that were not raised at an earlier state procedural stage. The ICJ rejected that defense, holding that while a State may apply its own procedural rules in principle, **those rules violate international law the moment they prevent domestic courts from giving "full effect" to the purposes for which treaty rights are accorded**.
3. **Full Reparation and Access to Truth (*Factory at Chorzów*, 1928; *Wall Advisory Opinion*, 2004):**
   Under the ICJ’s foundational reparation doctrine (*Factory at Chorzów*, PCIJ Series A, No. 17, 1928; reaffirmed in *Legal Consequences of the Construction of a Wall in the Occupied Palestinian Territory*, ICJ Reports 2004, p. 136), a breach of an international obligation entails an immediate duty to cease the wrongful act, make full reparation, and preserve the evidentiary record necessary for redress.

### 2.3 Doctrinal Synthesis: Domestic Dismissal Does Not Extinguish International Breach

| Legal Axis | ICJ Authority | Domestic Court Application (Observed) | International Legal Consequence |
| :--- | :--- | :--- | :--- |
| **Forum Immunity & Standing** | *Germany v. Italy* (2012); *Arrest Warrant* (2002) | U.S. courts dismiss suits via sovereign/judicial immunity, Rule 24, or fee waivers (`1:26-cv-01086-JMC`). | Blocks immediate domestic damages, **but does not validate the underlying state conduct**. |
| **Duty to Investigate Torture** | *Belgium v. Senegal* (2012); VCLT Art. 27 | State agencies charge `$16.00` fees (`DESPP`), ignore § 4-176 petitions, or label filings *"unintelligible"* (`CIU`). | **Direct International Breach:** Domestic fee/procedural rules cannot excuse non-investigation under UNCAT Arts. 12–13. |
| **Procedural Default & Coerced Pleas** | *LaGrand* (2001); *Avena* (2004) | State uses trial-in-absentia continuances, 43-day over-detention, and coerced *Alford* plea (`H14H-CR24-0763184-S`) to bar review. | **Internationally Wrongful Act:** Procedural barriers that nullify treaty remedies violate international law. |

By separating *forum immunity* from *affirmative treaty compliance*, ICJ jurisprudence establishes that every domestic procedural blockade—whether a `$16.00` police record invoice, an unreturned *Coram Nobis* petition, or a cleared judicial misconduct complaint—constitutes fresh, auditable evidence of an ongoing breach of UNCAT Articles 12–14.

---

### 3. Empirical Reconstruction: The Transnational Containment Chain (`April 2024 – December 2026`)

To ground the doctrinal framework of Section 2 in verifiable primary records, this section reconstructs the longitudinal sequence of state actions, over-detention, cross-border *refoulements*, medical and housing deprivation, and administrative blockades documented across the **April 2024 – December 2026** archive. Rather than isolated bureaucratic errors, the primary court records, agency invoices, medical discharge histories, and parliamentary petitions reveal a continuous **transnational containment chain** triggered by the plaintiff's whistleblowing on Connecticut’s Domestic Violence Cash Benefit Program (`Conn. Gen. Stat. § 17b-112a(b)` and `Public Act 22-82`).

### 3.1 Stage I: Retaliatory Arrest, Sealed Evidence Seizure, & 43-Day Over-Detention (`April – August 2024`)

Following the plaintiff’s **3 April 2024** expanded emergency injunction petition (`HHD-CV24-5082600-S`, naming six Connecticut state entities) and **8 April 2024** notice to the U.S. Department of Justice regarding FOIA records obtained from the University of Connecticut, state authorities initiated criminal proceedings on a single Class C misdemeanor count of Harassment in the Second Degree (`Conn. Gen. Stat. § 53a-183`, carrying a statutory maximum sentence of **90 days**):

* **Voluntary Surrender & Seizure of Conditionally Sealed Evidence (`11 April 2024`):** On **11 April 2024**, the plaintiff voluntarily surrendered at Connecticut State Police Troop H barracks in Hartford carrying **four stacks of conditionally under-seal civil rights evidence**. Body-camera footage and booking records document that the plaintiff weighed 107 lbs, utilized a handicap parking placard, and repeatedly cited `Conn. Gen. Stat. § 53-20` (*Cruelty to Persons* / unlawful punishment) during booking. Following transfer to Hartford County Correctional Center (`9:20 PM`), the four stacks of sealed evidence were removed from the plaintiff’s custody—later mislabeled as *"Misc paperwork"* and *"passed off"* by supervisors after Correctional Officer Lepinski briefly opened them.
* **Incommunicado Solitary Confinement & Forcible Medication Withdrawal (`April 2024`):** Held in solitary confinement without basic hygiene supplies (`18 days`), the plaintiff suffered severe, life-threatening **forcible Ativan withdrawal** while requests for hospital transfer were refused. After confronting staff with property receipts showing the missing sealed court exhibits, the plaintiff was stripped naked, placed in a Velcro *"turtle suit,"* chained to a dayroom table, and coerced into taking antipsychotic medication under explicit threats of physical beating. Meanwhile, on **2 May 2024**, Superior Court Judge James Graham summarily denied the pending **3 April 2024** emergency civil rights injunction without a hearing or notice.
* **Trial-in-Absentia Continuances & 133-Day Detention (`11 April – 23 August 2024`):** Across hearings before Judges Paul Doyle (`12 April` and `7 June 2024`), Nuala Drony (`24 May 2024`), and Carl Schuman (`12 July 2024`, Day 91—ordering a competency evaluation *after* the 90-day statutory maximum had already expired), the plaintiff was held for **133 consecutive days**—**43 days beyond the maximum 90-day sentence** authorized by Connecticut law (`H14H-CR24-0763184-S`). On **23 August 2024**, Superior Court Judge Courtney Chaplin accepted an *Alford* plea under duress (imposing a 75-day time served sentence) while permitting the plaintiff to place on the open court record the unlawful 43-day over-detention, the deprivation of sealed property under `Conn. Gen. Stat. § 53-20`, and the plaintiff's immediate intention to seek international protection in Canada.

### 3.2 Stage II: Cross-Border Detention, Exposure, Unsafe Discharges, & *Refoulements* (`August 2024 – January 2025`)

Seeking international protection from ongoing state reprisals, the plaintiff encountered compounding cross-border containment across Canada, Iceland, and the United States:

1. **Canadian Detention & Statutory Misclassification (`24 August – 10 September 2024`):** Upon claiming asylum in Montreal on **24 August 2024**, the plaintiff was detained for **16 days** (`25 August – 10 September 2024`) at Laval Immigration Holding Centre. Canada Border Services Agency (CBSA) declarations (`3 September 2024`, Officer Francis Letellier, ID `11-4195-3168`) invoked `IRPA § 36(1)(b)` (*"serious criminality"*), falsely equating a Connecticut Class C misdemeanor (`Conn. Gen. Stat. § 53a-183`, maximum 90 days) with a Canadian indictable offense punishable by at least 10 years. Despite recorded telephone calls from Laval to the U.S. Consulate in Montreal (`FOIA Ref. F-2025-02637`), the U.S. Executive took no action under the **1868 Hostage Act (`22 U.S.C. § 1732`)**.
2. **Icelandic Street Exposure, Unsafe Hospital Discharges, & Forcible *Refoulement* (`15 September – 12 November 2024`):** Following an asylum claim in Iceland on **15 September 2024** and a coerced asylum interview on **16 September 2024** (alongside official intimidation on **23 September 2024**), Icelandic authorities did not place the plaintiff in formal detention; instead, they left the plaintiff **homeless to die of exposure** on the streets of Reykjavík starting **30 September 2024** without medication or adequate warm clothing, turned away by homeless shelters and the Red Cross. Seeking emergency care at **Landspítali University Hospital** (`30 September – 9 October 2024` and `10 – 16 October 2024`), the plaintiff was subjected to two unsafe discharges (`9 October` and `16 October 2024`) after reporting a physician for ignoring torture allegations—forcing a second asylum claim, an appeal to the Icelandic Immigration Appeals Board (`24 October 2024`), six concurrent **Rule 39 Interim Measures** requests to the European Court of Human Rights (ECtHR), and an **11 November 2024** International Criminal Court (ICC) referral supported by 58 exhibits. On **12 November 2024**, Icelandic police arrived without paperwork, seized the plaintiff’s phone, and executed a forcible *refoulement* to the United States.
3. **Post-Refoulement Restraint, Legal-Mail Withholding, & Housing Precarity in Maryland (`November 2024 – January 2025`):** Upon arrival in the United States on **13 November 2024**, Maryland Transportation Authority (MDTA) Police handcuffed the plaintiff during an acute mental health crisis at Baltimore Airport noting under Maryland state law even when voluntarily requesting an ambulance it was the required means of transporting them to **MedStar Harbor Hospital** (`13–19 November 2024`), where staff refused to send legal mail and advanced directives were ignored in breach of Maryland COMAR patient rights rules. Transferred to a crisis bed at **Sheppard Pratt Hospital** (`19 November – 10 December 2024`), the plaintiff faced retaliatory labels (*"paranoid, delusional, and non-compliant"*) and an attempted discharge to a homeless shelter on **10 December 2024** after filing complaints against hospital leadership—averted only when Day Hospital Program Director Joann Shivers facilitated transfer to inpatient care at **University of Maryland St. Joseph Medical Center** (`10–17 December 2024`), where social workers copied and mailed the plaintiff's legal filings. Subsequent placement at **Safe Journey House** (`17 December 2024 – January 2025`) involved staff homelessness threats, domestic violence incidents by co-residents, ignored police/county complaints (`24 December 2024`), and pressure during a **28 January 2025** St. Joseph ER visit to return to Connecticut.

### 3.3 Stage III: Irish Medical/Asylum Containment & Parliamentary Oversight (`July 2025 – February 2026`)

Following subsequent entry into Ireland and international protection proceedings, the containment pattern replicated across Irish clinical, regulatory, and parliamentary institutions:

* **Homelessness & Diagnostic Labeling at Mater Misericordiae University Hospital (`July – August 2025`):** After being left homeless on **30 July 2025**, the plaintiff sought care at **Mater Misericordiae University Hospital** (Dublin 7), where clinicians disregarded documented allegations of torture and systemic abuse, labeled the plaintiff *"delusional"* (subsequently shifting to a potential schizophrenia label during a **25 August 2025** autism-spectrum assessment on St. Aloysius Ward that failed to accommodate non-binary gender identity, documented in UN Special Procedures filing `816vqd6o`), and discharged the plaintiff into the International Protection Accommodation System (IPAS) against expressed clinical safety needs.
* **Refusal to Investigate & OPCAT Non-Ratification (`September 2025 – February 2026`):** The **Medical Council of Ireland** declined to investigate complaints against treating physicians or adapt its intake rules under UNCRPD Articles 11 and 13, while Ireland’s non-ratification of the **Optional Protocol to the Convention Against Torture (OPCAT)** left psychiatric inpatient units without independent National Preventive Mechanism (NPM) inspection. In response, the plaintiff lodged formal petitions with the Houses of the Oireachtas Joint Committee on Public Petitions and the Ombudsmen—including **Petition `P00055/25`** (submitted `11 September 2025`, seeking emergency establishment of a dedicated Human Rights Tribunal and immediate OPCAT ratification) and a subsequent petition to expand the **Crime Victims Helpline** into a 24/7 UNCAT Article 14 rehabilitation service—while putting the Medical Council and Oireachtas committees on formal notice of the **Istanbul Protocol** (`3 February 2026`) and filing a twelve-defendant federal civil rights and Alien Tort Statute complaint in the U.S. District Court for the District of Columbia (`8 February 2026`, naming the Medical Council of Ireland, Landspítali University Hospital, Mater Misericordiae University Hospital, and nine Maryland entities).

### 3.4 Stage IV: Administrative & Judicial Record Blockades Across U.S. & EU Fora (`May 2025 – December 2026`)

Across 2025 and 2026, parallel efforts to obtain official detention logs, body-camera footage, judicial misconduct records, and post-conviction relief met uniform procedural stonewalling:

| Date | Institutional Actor & Docket / Ref | Procedural Barrier / Action Taken | Legal & Evidentiary Impact |
| :--- | :--- | :--- | :--- |
| **23 May 2025** | **CT Judicial Review Council** (`Complaint: Judge Paul Doyle`) | Dismisses judicial misconduct complaint across Judges Doyle, Drony, Schuman, & Chaplin. | Clears trial-in-absentia continuances and 43-day over-detention without examining sealed records. |
| **4 June 2025** | **Hartford GA 14 Criminal Court** (`H14-CR24-0763184-S`) | Returns *Ex Parte Emergency Petition for Writ of Error Coram Nobis* due to denial of fee waiver. | Uses indigence to block collateral review of a coerced *Alford* plea entered after 133 days in custody. |
| **2 & 10 July 2025** | **CT Auditors (`WB 23-30`) & OPH (`WBR 2025-544`)** | Auditors close `WB 23-30` and send report to AG (`2 July 2025`); OPH dismisses retaliation claim (`10 July 2025`). | AAG Colleen Valentine denies whistleblower complaint exists (`15 Dec 2025`) despite July 2025 AG report. |
| **30 July – 25 Aug 2025** | **Mater Misericordiae Univ. Hospital & Medical Council of Ireland** | Discharges homeless complainant into IPAS with *"delusional"* label; Medical Council refuses investigation. | Replicates punitive psychiatric labeling and UNCAT Art. 13 non-investigation in Ireland (`UN Ref. 816vqd6o`). |
| **30 Dec 2025 – Jan 2026** | **CT Dept. of Emergency Services & Public Protection (`DESPP`)** | Issues `$16.00` fee invoice (`INV25-R043348-1`) for April 10–11, 2024 police reports; ignores `4 Jan 2026` CGS § 4-176 petition. | Conditions torture/over-detention police records and body-camera footage on fees and notarized waivers. |
| **3 – 8 Feb 2026** | **Medical Council of Ireland, Oireachtas, & U.S.D.C. D.D.C.** | Istanbul Protocol notice (`3 Feb 2026`); 12-defendant ATS/civil rights complaint filed (`8 Feb 2026`). | Escalates transnational medical/psychiatric non-investigation across parliamentary and federal fora. |
| **3 April 2026** | **U.S. District Court, D.D.C.** (`1:26-cv-01086-JMC`, Judge Jia M. Cobb) | Denies Rule 24 Motion to Intervene in *Garman v. Patel*, omitting 103 pages of March 31, 2026 emergency exhibits. | Characterizes whistleblower/detention claims as *"difficult to decipher"* while omitting primary exhibits. |
| **29 June 2026** | **CT Conviction Integrity Unit (`CIU`)** (Jack W. Fischer) | Refuses review, declaring emails *"unintelligible and incapable of comprehension."* | Categorically refuses to review 43-day over-detention despite official court disposition sheets (`M-12`). |
| **16 Oct – 6 Dec 2026** | **U.S. District Court, D.D.C.** (`1:26-cv-00406-UNA`, Judge Timothy J. Kelly) | Blanket denial of pending actions and reconsideration/recusal motions (`16 Oct 2026`); appealed `6 Dec 2026`. | Forecloses federal merits adjudication via fee barriers and summary minute orders. |
| **8 – 14 Dec 2026** | **CT JRC, CIU, & U.S. SSA** (Dublin, Ireland) | Plaintiff serves GDPR Art. 15 SAR on JRC (`8 Dec`), Art. 16 notice on CIU (`11 Dec`), and ADA oral SSDI request (`14 Dec`). | Establishes formal cross-border record notices across U.S. and EU jurisdictions. |

---

## 4. GDPR Under *Jus Cogens* Pressure: Sovereign Pushback vs. Cross-Border Record Binding

When an individual residing in the European Union (Dublin, Ireland) serves data-protection requests on non-EU state entities to obtain or rectify records of attested *jus cogens* violations—including torture, enforced disappearance, and unlawful over-detention—those requests expose a sharp collision between European privacy rights and traditional sovereign immunity. As documented across the December 2026 notices served on Connecticut’s Judicial Review Council (`8 December 2026`) and Conviction Integrity Unit (`11 December 2026`), alongside earlier requests to state police (`DESPP`) and federal agencies, U.S. public authorities routinely ignore or rebuff General Data Protection Regulation (GDPR) demands. Yet evaluating these filings through international human rights law demonstrates why pairing GDPR Articles 15 and 16 with **UNCAT Articles 12–14** and **UN Human Rights Council Resolution 9/11 (*Right to the Truth*)** remains legally decisive.

### 4.1 Non-EU Sovereign Pushback and Jurisdictional Carve-Outs

Non-EU government bodies deploy three recurring legal defenses when confronted with GDPR Subject Access Requests (SARs) or rectification demands—even where the underlying files concern serious ill-treatment:

1. **Territorial Scope Limits (GDPR Art. 3(2)):** Under Article 3(2), the GDPR reaches controllers outside the Union only when processing relates to offering goods or services to EU residents or monitoring their behavior inside the EU. U.S. state courts, police departments, and prosecutorial units contend that maintaining domestic criminal or administrative files falls outside Article 3(2).
2. **Sovereign Immunity and Procedural Dualism:** U.S. state entities invoke Eleventh Amendment sovereign immunity, while federal organs rely on federal sovereign immunity and dualism—asserting that foreign regulations cannot bind domestic sovereign authorities without congressional enactment.
3. **Public-Security and Judicial-Independence Restrictions (GDPR Art. 23 & Art. 55(3)):** Even where cross-border data flows are implicated, public controllers invoke Article 23 exemptions (national security, criminal law enforcement, or judicial independence) and comity principles analogous to Article 55(3) to withhold internal meeting notes, body-camera footage, or sealed property logs.

### 4.2 Harmonizing GDPR with UNCAT Articles 12–14 and UN Resolution 9/11

While an EU Data Protection Authority cannot levy enforceable fines directly against a U.S. state agency, reading GDPR Articles 15 and 16 alongside binding international human rights instruments transforms unfulfilled data requests into potent cross-border legal anchors:

* **Converting Non-Disclosure into Proof of *Belgium v. Senegal* Breach:** Under **UNCAT Articles 12 and 13** and the ICJ’s holding in *Belgium v. Senegal* (2012), States bear a non-derogable duty to conduct a prompt, impartial investigation into credible torture claims without hiding behind domestic administrative or fee hurdles. When a state agency demands fees (`$16.00` DESPP invoice `INV25-R043348-1`), refuses to release Judicial Review Council meeting notes (`8 December 2026` SAR), or dismisses records as *"unintelligible"* (`29 June 2026` CIU letter), the documented GDPR/FOIA request proves the survivor sought the exact evidence withheld—establishing an internationally wrongful omission under **UN HRC Resolution 9/11 (*Right to the Truth*)**.
* **Binding EU-Established Controllers Under GDPR Article 16(2):** Because the survivor resides in Ireland, every Irish and European public authority—including the Irish Human Rights and Equality Commission (`KH Ref: HED001/0001`), health services, and immigration bodies—is directly bound by **GDPR Article 16 (Sentence 2)**. Serving an Article 16 supplementary statement compels EU controllers to attach the verified U.S. court disposition records (`H14H-CR24-0763184-S`, showing the 43-day detention past the 90-day statutory maximum) and pending civil rights filings directly onto European files. This legally prevents EU authorities from relying on uncontextualized U.S. criminal or NCIC entries (`Alford` plea) as grounds to deny protection or medical care.
* **Piercing Residency Gates Through Bilateral Mirroring:** Where foreign privacy statutes (such as the U.S. Privacy Act, `5 U.S.C. § 552a`, or residency-gated Canadian/New Zealand laws) exclude non-citizens or non-residents, pairing GDPR requests with open-standing FOIA filings (`5 U.S.C. § 552`; `Conn. Gen. Stat. § 1-210`) exposes the structural contradiction of states permitting cross-border detention and *refoulement* while gating record access behind nationality.

### 4.3 Strategic Matrix: GDPR Enforcement Across Jurisdictional Tiers

* **Tier 1 — Non-EU State Entities (`CT JRC`, `CIU`, `DESPP`, `FBI`):** Direct coercion is blocked by sovereign immunity and GDPR Art. 3(2), yet formal Art. 15/16 notices create an auditable record of bad-faith withholding under UNCAT Arts. 12–13 and UN Res. 9/11.
* **Tier 2 — EU & Irish Public Bodies (`IHREC`, `HSE`, `IPO`):** Fully enforceable under GDPR Art. 16(2) and the Irish Data Protection Act 2018, requiring attachment of supplementary statements documenting the 133-day over-detention and coerced *Alford* plea.
* **Tier 3 — Cross-Border Platforms & Indexers (`Google`, `Proton`, Legal Aggregators):** Subject to EU territorial enforcement under Art. 3(2) for account preservation, metadata rectification, and claims-defense archiving under GDPR Art. 17(3)(e).

---

## 5. Technical Architecture: `federated-foi-nexus` as an Anti-Erasure Epistemic Engine

When domestic courts, police departments, and administrative registries withhold records behind residency gates, fee barriers, or portal deletions, legal doctrine alone cannot preserve an evidentiary chain. To bridge the gap between international human rights guarantees (*UNCAT Articles 12–14*, *UN HRC Resolution 9/11*, and *GDPR Articles 15–16*) and fragmented domestic access laws, survivors and researchers require a decentralized, tamper-evident technical infrastructure. Built as a grassroots research prototype (`federated-foi-nexus`), this architecture converts scattered disclosures, court filings, and cross-border mirror requests into a verifiable, offline-searchable epistemic engine.

### 5.1 Overcoming Residency Gates and Dualist Fragmentation

Across comparative jurisdictions, public-record access is fractured by territorial standing rules. While jurisdictions such as the United States (`5 U.S.C. § 552`; `Conn. Gen. Stat. § 1-210`), the United Kingdom, and Sweden grant open requester standing regardless of citizenship or residence, statutes such as Canada’s *Access to Information Act* (`R.S.C., 1985, c. A-1`) and New Zealand’s *Official Information Act 1982* restrict statutory standing to citizens, permanent residents, or persons physically present in the country.

In dualist legal systems—where ratified treaties do not create self-executing domestic remedies absent parliamentary legislation—a survivor who crosses borders after detention or *refoulement* is systematically locked out of requesting records from the very state that detained them. `federated-foi-nexus` resolves this structural bottleneck through a **bilateral mirror workflow**:

* **Declarative Cross-Border Linking:** Structured YAML manifests link residency-gated filings (such as Canadian detention records from Laval Immigration Holding Centre) with open-standing mirror requests filed in partner jurisdictions (such as U.S. State Department and consular call logs under `FOIA Ref. F-2025-02637`).
* **Co-Filer & Treaty Cross-Walk Integration:** Each manifest pairs domestic statutory deadlines with international human rights provisions (*UN Res. 9/11*, *UNCAT Arts. 12–14*, and *UNGA Res. 53/144*), enabling domestic co-filers and parliamentary petitioners to challenge residency exclusions as unlawful obstructions of the Right to the Truth.

### 5.2 Edge-Safe Git Hygiene and Cryptographic Provenance

Human rights defenders operating under conditions of housing precarity, medical neglect, or transnational displacement frequently rely on storage-constrained mobile environments (such as ARM64 devices running Termux). Centralized cloud databases create both a single point of censorship and an unmanageable bandwidth burden.

To ensure survivable, low-footprint replication, the repository separates lightweight metadata from heavy binary scans:

1. **Lightweight Metadata & Transcript Layers:** Plain-text request manifests (`manifests/`) and extracted text rulings (`transcripts/`) are maintained under a strict multi-megabyte ceiling, signed via Ed25519 cryptographic commits (`git commit -S`) alongside SHA-256 verification digests to prevent silent alteration.
2. **Sparse-Checked Binary Quarantine:** Raw PDF scans (`corpus/pdfs/`)—such as file-stamped court pleadings (`HHD-CV24-5082046`), disposition sheets (`H14H-CR24-0763184-S`), and fee invoices (`INV25-R043348-1`)—are isolated via `.gitattributes` binary tracking and Git partial-clone sparse checkouts. Mobile auditors clone the complete metadata graph in seconds and retrieve individual PDFs on demand, while multi-volume archives are anchored in permanent DOI repositories (`Zenodo`).

### 5.3 Offline SQLite FTS5 Compilation and u64 Ontological Bitmasks

As demonstrated in our preceding mechanistic interpretability analyses, Large Language Models analyzing large, unindexed document dumps suffer from **closed-context retrieval blindness** and **residual-stream entity drift** (conflating defendants across state and federal dockets).

`federated-foi-nexus` eliminates these computational failure modes by compiling plain-text manifests and transcripts into a local, deterministic **SQLite FTS5** full-text search index paired with **64-bit unsigned integer (`u64`) ontological bitmasks**:

* **Deterministic Bitwise Filtering:** Each record is tagged with a 64-bit integer mask encoding jurisdictional boundaries, procedural posture (e.g., *purged portal*, *fee barrier*, *over-detention*, *refoulement*, *GDPR Art. 16 notice*), and implicated treaty norms. Auditors can filter thousands of cross-border records in $O(N)$ bitwise operations without network access.
* **Ground-Truth Anchoring for AI Assistants:** Instead of forcing an LLM to guess missing procedural links across raw image scans, querying the compiled SQLite index supplies exact, verified docket captions (*Lawson v. Tong et al.*, `3:24-cv-01016`, vs. *Lawson v. DSS*, `HHD-CV24-5082046`), timestamps, and SHA-256 hashes directly into the model’s active context window—neutralizing both state portal erasure and parametric hallucination.

---

## 6. Normative Synthesis, Treaty & Technical Reforms, and Conclusion

The longitudinal record from **April 2024 through December 2026**—spanning the Connecticut detention and over-incarceration (`H14H-CR24-0763184-S`), cross-border *refoulements* through Canada and Iceland, medical and parliamentary containment in Ireland, and systematic record blockades across U.S. and European registries—demonstrates that substantive *jus cogens* prohibitions cannot protect human rights defenders when domestic procedural law operates as an unchecked barrier.

Reconciling International Court of Justice (ICJ) jurisprudence (*Belgium v. Senegal*, 2012; *LaGrand*, 2001) with transnational data-protection law (**GDPR Articles 15–16**) and decentralized archival engineering (`federated-foi-nexus`) provides a concrete blueprint for closing the gap between international human rights guarantees and domestic procedural formalism.

---

### 6.1 Legal and Institutional Reforms

1. **Harmonize Domestic FOI and Privacy Exemptions with *Jus Cogens* Investigation Duties:**
   States Parties to the UN Convention Against Torture (UNCAT) must amend domestic Freedom of Information and data-protection statutes—including national-security, law-enforcement, and judicial-record carve-outs—to incorporate an explicit **Right to the Truth exception** aligned with **UN HRC Resolution 9/11** and **UNCAT Articles 12–13**. Consistent with the ICJ’s ruling in *Belgium v. Senegal* (2012) and Article 27 of the Vienna Convention on the Law of Treaties, public authorities must be prohibited from invoking domestic administrative rules, procedural defaults, or sovereign-immunity boilerplate to withhold detention logs, body-camera footage, or judicial misconduct records implicating credible allegations of torture or arbitrary detention.
2. **Mandate Automatic Fee Waivers for Torture, Over-Detention, and Indigent *Pro Se* Filings:**
   Charging processing or court fees (`$16.00` police record invoices, `$405.00` federal filing fees, or denying *in forma pauperis* waivers on *Coram Nobis* petitions) to indigent survivors seeking records of state custody violates **UNCAT Article 14** (enforceable redress and rehabilitation) and **ECHR Article 6 / Article 13** access-to-justice guarantees. Jurisdictions should establish mandatory, self-executing fee exemptions upon prima facie showing of indigence and custodial harm.
3. **Abolish Residency and Nationality Standing Barriers in Cross-Border State Actions:**
   Following the bilateral mirror principles modeled in `federated-foi-nexus`, legislatures in dualist jurisdictions (such as Canada’s *Access to Information Act* and New Zealand’s *Official Information Act 1982*) should eliminate citizenship and physical-presence standing requirements whenever a requester seeks records concerning their own detention, asylum processing, or consular interaction within that State’s jurisdiction.
4. **Enforce Binding GDPR Article 16(2) Supplementary Statements Across EU/Schengen Authorities:**
   European Data Protection Authorities and National Human Rights Institutions (including IHREC) should issue binding guidance confirming that whenever an EU-resident data subject presents verified primary court records (such as disposition sheets proving unlawful over-detention or coerced *Alford* pleas) alongside unfulfilled non-EU FOIA/GDPR requests, EU controllers **must** append an **Article 16(2) Supplementary Statement** to prevent automated border, asylum, or healthcare systems from relying on uncontextualized foreign criminal entries.
5. **Ratify OPCAT and Establish Independent National Preventive Mechanisms (NPMs):**
   States that have signed but not ratified the **Optional Protocol to the Convention Against Torture (OPCAT)**—including Ireland—must complete ratification without delay and vest independent NPMs with unrestricted inspection and record-access powers across both correctional facilities and inpatient psychiatric units.

---

### 6.2 Technical and Archival Protocols for Human Rights Defenders

Where domestic institutions remain captured or non-compliant, civil society, legal researchers, and survivors should adopt three standardized technical protocols:

* **Deploy Git-First, Sparse-Checked Archival Repositories (`federated-foi-nexus`):** Separate lightweight, Ed25519-signed YAML manifests and plain-text transcripts from heavy binary PDF scans so complete evidentiary graphs remain replicable on low-storage edge devices while raw scans are anchored in immutable DOI repositories (`Zenodo`).
* **Compile Deterministic Local Indexes (`SQLite FTS5` + `u64` Bitmasks):** Replace ad-hoc AI document dumps with structured local indexes that bind exact docket captions, dates, SHA-256 digests, and treaty cross-walks—eliminating closed-context LLM retrieval blindness and residual-stream caption drift.
* **Synchronize Multi-Custodial Chain-of-Custody Anchors:** Pair digital cryptographic hashing with physical custody transfers to independent legislative or parliamentary custodians and formal UN Special Procedures submissions.

---

### 6.3 Conclusion

Positive international law, as articulated by the International Court of Justice in *Belgium v. Senegal* and *LaGrand*, refuses to allow domestic procedural technicalities to nullify peremptory human rights obligations. While sovereign immunity and procedural dualism may insulate non-compliant officials from immediate domestic damages, they cannot erase the underlying international breach—nor can they delete a record anchored across distributed cryptographic repositories, shadow dockets, and binding **GDPR Article 16(2)** supplementary statements. By uniting rigorous *jus cogens* doctrine with grassroots archival infrastructure, human rights defenders ensure that institutional silence is preserved not as erasure, but as permanent, auditable proof.

---

## References

*Arrest Warrant of 11 April 2000 (Democratic Republic of the Congo v. Belgium)*, Judgment, I.C.J. Reports 2002, p. 3. https://icj-cij.org

*Avena and Other Mexican Nationals (Mexico v. United States of America)*, Judgment, I.C.J. Reports 2004, p. 12. https://icj-cij.org

*Factory at Chorzów (Germany v. Poland)*, Merits, Judgment No. 13, 1928, P.C.I.J., Series A, No. 17.

General Data Protection Regulation (GDPR), Regulation (EU) 2016/679, arts. 3, 15, 16, 17, 23, 55 (2016). https://europa.eu

*Jurisdictional Immunities of the State (Germany v. Italy: Greece intervening)*, Judgment, I.C.J. Reports 2012, p. 99. https://icj-cij.org

*LaGrand (Germany v. United States of America)*, Judgment, I.C.J. Reports 2001, p. 466. https://icj-cij.org

*Legal Consequences of the Construction of a Wall in the Occupied Palestinian Territory*, Advisory Opinion, I.C.J. Reports 2004, p. 136. https://icj-cij.org

*Questions relating to the Obligation to Prosecute or Extradite (Belgium v. Senegal)*, Judgment, I.C.J. Reports 2012, p. 422. https://icj-cij.org

United Nations General Assembly. (1969). *Vienna convention on the law of treaties* (UNTS Vol. 1155, p. 331). United Nations. https://un.org

United Nations General Assembly. (1984). *Convention against torture and other cruel, inhuman or degrading treatment or punishment* (Resolution 39/46). United Nations. https://ohchr.org

United Nations General Assembly. (1999). *Declaration on human rights defenders* (Resolution 53/144). United Nations. https://ohchr.org

United Nations Human Rights Council. (2008). *Right to the truth* (Resolution 9/11, UN Doc. A/HRC/RES/9/11). United Nations. https://ohchr.org

---

Access to Information Act, R.S.C., 1985, c. A-1 (Can.).

Alien Tort Statute, 28 U.S.C. § 1350 (2023).

Connecticut Cruelty to Persons & Harassment Statutes, Conn. Gen. Stat. §§ 53-20, 53a-183 (2023).

Connecticut Domestic Violence Cash Benefit Program & Plain Meaning Rule, Conn. Gen. Stat. §§ 1-2z, 17b-112a(b); Public Act No. 22-82 (2022).

Freedom of Information Act, 5 U.S.C. § 552 (2023); Privacy Act of 1974, 5 U.S.C. § 552a (2023).

*Garman et al. v. Patel et al.*, No. 1:26-cv-01086-JMC (D.D.C., Order denying intervention Apr. 3, 2026).

Hedling, B. S. (2026a). *Administrative containment and misclassification of human rights defenders: A trauma-informed systems analysis of the Irish Human Rights and Equality Commission (IHREC) — Preprint v2.0*. Zenodo. https://doi.org

Hedling, B. S. (2026b). *Preprint 09: Social-contract breach, unilateral deed poll as legal instrument and witness literature, and epistemic authority bias*. Zenodo. https://doi.org

Hedling, B. S. (2026c). *federated-foi-nexus: Survivor-paced conceptual experiment & Git-based FOI nexus* [Computer software]. GitHub. https://github.com

*Hedling v. Department of State et al.*, No. 1:26-cv-00406-UNA (D.D.C., Notice of Appeal filed Dec. 6, 2026).

Hostage Act of 1868, 22 U.S.C. § 1732 (2023).

*Lawson v. Connecticut Department of Social Services*, No. HHD-CV24-5082046-S & No. HHD-CV24-5082600-S (Conn. Super. Ct., Jud. Dist. of Hartford, filed Feb. 23 & Apr. 3, 2024).

*Lawson v. Department of Justice*, No. 1:24-cv-02615-TNM (D.D.C. 2024).

*Lawson v. Tong et al.*, No. 3:24-cv-01016-MPS (D. Conn. 2024).

Official Information Act 1982 (N.Z.).

*State of Connecticut v. Lawson*, No. H14H-CR24-0763184-S (Conn. Super. Ct., GA 14 Hartford, disposed Aug. 23, 2024).
