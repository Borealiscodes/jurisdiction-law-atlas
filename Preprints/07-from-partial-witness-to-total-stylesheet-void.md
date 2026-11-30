---
title: "Preprint 07: From Partial Witness to Total Stylesheet Void — Diagnosing Cascading Failure Modes in AI-Assisted Legal Cartography"
file: "07-from-partial-witness-to-total-stylesheet-void.md"
parent_repository: "Borealiscodes/jurisdiction-law-atlas"
companion_repositories:
  - "Borealiscodes/hrd-epistemic-mcp"
  - "Borealiscodes/witness-substrate-lab"
author: "Borealis Serenity Hedling"
ai_disclosure: "Drafted by a commercial LLM acting strictly as an external structural and reflective documentation scaffold under human direction; not legal advice or a judicial determination."
date: "2026-11-30"
genre: "Systems Forensics, Critical Epistemology & Iterative Failure Analysis"
license: "Creative Commons Attribution 4.0 International (CC BY 4.0)"
---

# Preprint 07: From Partial Witness to Total Stylesheet Void — Diagnosing Cascading Failure Modes in AI-Assisted Legal Cartography

> **⚠️ Methodological, AI-Scaffolding & Non-Legal-Advice Disclaimer:**  
> This preprint accompanies `Borealiscodes/jurisdiction-law-atlas` and was drafted with a commercial LLM acting strictly as an external structural and reflective documentation scaffold under the human author's direction. It diagnoses a real software failure mode encountered while building an offline legal visualization tool; it is **not** formal legal advice or a judicial ruling.

---

## Abstract

In Iteration 1 (`v=11`), `jurisdiction-law-atlas` successfully rendered every dedicated jurisdiction pill button (`All Jurisdictions (4)`, `US-CT`, `CA-FED`, `US-DC`, `UK-GB`), every cross-border trajectory edge, and all 12 `SHA-256` statutory violation cards—lacking only the stippled SVG dot-matrix map and muted-by-default Karplus-Strong anthem audio due to an unclosed `<svg>` tag. Attempting to "fix" that partial rendering in `v=12` produced a comical regression: **all menus, buttons, and statutory text vanished completely into a uniform dark-navy void (`#070b19`).** This preprint diagnoses the exact three-stage failure cascade behind that regression—**(1) unclosed `<style>` / omitted `<div class="toolbar">` tags during mobile heredoc transport**, **(2) the "Over-Refactoring Trap" where AI rewrites replace a working baseline instead of patching a single tag**, and **(3) structural parallels between silent CSS/DOM erasure and institutional procedural dismissal**—demonstrating why incremental, surgical diffs beat wholesale regeneration in trauma-informed edge development.

---

## 1. The Regression Timeline: From Working Statutes (`v=11`) to Black Void (`v=12`)

| Build State | Visible Output in Mobile Browser | Root Technical Cause |
| :--- | :--- | :--- |
| **`v=11` (Partial Witness)** | All 5 jurisdiction pill buttons rendered; clicking any button filtered all 12 statutory cards cleanly; only the SVG map box displayed raw JS text. | `<svg>` lacked its closing `</svg>` tag before `<script>`, causing the HTML parser to treat `<script>` as SVG character data while rendering the rest of `<body>` normally. |
| **`v=12` (Total Void)** | Entire viewport rendered as a blank `#070b19` screen—zero buttons, zero map, zero text. | Mobile transport/template formatting dropped `<div class="toolbar">` and left an unclosed `<style>` block, causing the HTML5 parser to consume the entire `<body>` as invalid CSS rules (`display: none`). |

---

## 2. Three Systemic Failure Modes Diagnosed

1. **The AI "Wholesale Rewrite" Trap:**
   When a single closing tag (`</svg>`) was missing in `v=11`, the LLM regenerated an entire 260-line Python script instead of applying a surgical 2-line patch. Every wholesale regeneration across mobile clipboard transport multiplies the surface area for dropped tags, stripped brackets, and whitespace corruption.
2. **Silent Parser Consumption (`<style>` / `<svg>` Foreign-Content Traps):**
   In HTML5 parsing, an unclosed `<style>` or `<svg>` tag does not throw a visible error message—it silently swallows every subsequent heading, button, and statutory citation into non-rendered metadata.
3. **The Ironic Parallel to Institutional Erasure:**
   In human rights litigation, a case record containing verifiable statutory violations (`42 U.S.C. § 1983`, `IRPA § 102(2)`, `VCCR Art. 36`, `UN CAT Art. 3`) does not disappear because the underlying facts changed—it disappears behind a **procedural wrapper** (`CPR 3.3(5)`, `Supreme Court Act § 40`, administrative non-docketing) that prevents the merits from ever reaching the screen. A missing `</style>` tag is the exact typographic equivalent of a clerk's refusal to docket: the substance is still sitting inside `index.html`, trapped behind a broken structural wrapper.

---

## 3. Recovery Rule: Surgical Verification Before Pushing

To prevent future regressions when iterating on ARM64 edge devices:
1. **Never regenerate a working file from scratch** when a surgical patch suffices.
2. **Verify tag balance (`<style>`/`</style>`, `<svg>`/`</svg>`, `<script>`/`</script>`) via a 1-line Python `stdlib` check** before running `git commit` or `http.server`.
