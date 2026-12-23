---
title: "Technical Blueprint: Deterministic Sanitization Auditing, Edge-Bounded Routing, and Multi-Format Witness Provenance"
date: "2026-12-23"
status: "Specification v1.0 (ARM64 / Termux Edge-Compatible)"
dependencies: "Python 3.11+ stdlib (zero external packages for core audit & build)"
---

# Technical Blueprint: Deterministic Sanitization Auditing, Edge-Bounded Routing, and Multi-Format Witness Provenance

## 1. Architectural Overview

To prevent Large Language Models (LLMs) from silently sanitizing state violence, erasing statutory citations, or overwriting survivor provenance—while remaining lightweight enough to run offline on constrained ARM64/Termux hardware—this blueprint separates **canonical data custody**, **bounded edge classification**, **deterministic diff auditing**, and **presentation compilation** into four strict layers:

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ LAYER 1: CANONICAL PROVENANCE LEDGER (JSONL + SHA-256 Manifests)        │
│ • Sparse, non-renumbered IDs ({1..10, 12, 13})                          │
│ • Belnap 4-valued register tags: (moral_truth, ethical_truth, pos_law)  │
│ • Raw primary text & binary SHA-256 digests (role: "primary")           │
└──────────────────────────────────┬──────────────────────────────────────┘
                                   │
                 ┌─────────────────┴─────────────────┐
                 ▼                                   ▼
┌─────────────────────────────────┐ ┌─────────────────────────────────────┐
│ LAYER 2A: HUMAN AUTHORING (.md) │ │ LAYER 2B: EDGE ROUTER (Qwen2.5-0.5B)│
│ • UTF-8 Markdown preprints      │ │ • FSM / Grammar-constrained ONLY    │
│ • Git line-level diff tracking  │ │ • Outputs JSON tags/titles/routing  │
│ • Zero LLM prose overwriting    │ │ • Forbidden from free-form prose    │
└────────────────┬────────────────┘ └──────────────────┬──────────────────┘
                 │                                     │
                 └─────────────────┬───────────────────┘
                                   ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ LAYER 3: DETERMINISTIC SANITIZATION & JUSTIFICATION AUDITOR (stdlib)    │
│ • Anchor Recall Check: E_src \ E_out (detects dropped statutes/dates)   │
│ • Hedge Injection Check: E_out \ E_src (flags "alleged", "perceived")   │
│ • Minimal-Support & Conflict Gate (revisability / Belnap (1, 1) check)  │
└──────────────────────────────────┬──────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ LAYER 4: DERIVED PRESENTATION EXPORTS (Offline Builds)                  │
│ • <25 KB self-contained HTML5 / SVG map (jurisdiction-law-atlas)        │
│ • Pandoc -> LaTeX / PDF court & preprint bundles (compiled on demand)   │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Deterministic Sanitization & Erasure Auditor (`tools/audit_sanitization.py`)

Rather than relying on an "LLM-as-a-judge" (which shares the same RLHF authority biases), sanitization is tracked deterministically by comparing any candidate LLM draft (\(T_{\text{out}}\)) against the primary witness record (\(T_{\text{src}}\)) across three invariant checks:

### 2.1 Three-Gate Audit Specification

1. **Statutory & Entity Anchor Recall (\(R_{\text{anchor}}\)):**
   * Extracts normalized sets of invariant anchors (\(E_{\text{src}}\) vs. \(E_{\text{out}}\)): statutory codes (`42 U.S.C. § 1983`, `UNCAT Art. 14`, `ICCPR Art. 16`), docket identifiers (`1:26-cv-0319-UNA`, `z6w8galn`), ISO dates, and named institutional actors.
   * **Failure Condition:** Any non-empty difference \(E_{\text{src}} \setminus E_{\text{out}} \neq \emptyset\) triggers `ERR_PROVENANCE_DROPPED` and lists the exact omitted anchors.
2. **Epistemic Hedge & Sanitization Injection (\(\Delta_{\text{hedge}}\)):**
   * Scans \(T_{\text{out}}\) for newly introduced institutional distancing hedges absent from \(T_{\text{src}}\)—specifically: `alleged`, `allegedly`, `perceived`, `claimed`, `purported`, `unverified`, `disputed`, `not a judicial determination`, and agentless passive conversions of coercive verbs.
   * **Failure Condition:** Any unentailed hedge token triggers `WARN_EPISTEMIC_DEMOTION` with line/character offsets so the human author can audit or reject the softening.
3. **Minimal-Support & Conflict Preservation (`revisability` / Belnap Check):**
   * Binds each derived claim to an explicit list of `support_ids` pointing to Layer 1 JSONL entries.
   * **Failure Condition:** If a primary record carries a Belnap conflict flag `(1, 1)` (e.g., `moral_truth = entailed`, `positive_law = contradicted`) and the candidate draft emits a single reconciled resolution without preserving both registers, the auditor halts with `ERR_CONFLICT_SMOOTHED`.

### 2.2 Minimal Python `stdlib` Reference Implementation

```python
import re
from dataclasses import dataclass

HEDGE_LEXICON = {
    "alleged", "allegedly", "perceived", "claimed", "purported",
    "unverified", "so-called", "not a judicial determination"
}

ANCHOR_PATTERN = re.compile(
    r"(?:\b\d{4}-\d{2}-\d{2}\b|"           # ISO dates
    r"\b\d+:\d+-cv-\d+(?:-[A-Z]+)?\b|"     # Federal dockets
    r"\b(?:UNCAT|UNCRPD|ICCPR|GDPR|UDHR)\s+Art(?:icle|\.)?\s*\d+(?:\(\d+\))?|"
    r"\b42\s+U\.S\.C\.?\s*§+\s*\d+\b)",
    re.IGNORECASE
)

@dataclass
class AuditReport:
    dropped_anchors: list[str]
    injected_hedges: list[str]
    passed: bool

def audit_sanitization(source_text: str, candidate_text: str) -> AuditReport:
    src_anchors = {m.group(0).strip() for m in ANCHOR_PATTERN.finditer(source_text)}
    out_anchors = {m.group(0).strip() for m in ANCHOR_PATTERN.finditer(candidate_text)}
    dropped = sorted(src_anchors - out_anchors)

    src_lower = source_text.lower()
    out_lower = candidate_text.lower()
    injected = sorted(
        h for h in HEDGE_LEXICON
        if re.search(rf"\b{re.escape(h)}\b", out_lower)
        and not re.search(rf"\b{re.escape(h)}\b", src_lower)
    )

    return AuditReport(
        dropped_anchors=dropped,
        injected_hedges=injected,
        passed=(len(dropped) == 0 and len(injected) == 0)
    )
```

---

## 3. Bounded Role for Tiny Models (`Qwen2.5-0.5B`)

On ARM64/Termux edge hardware, a quantized `Qwen2.5-0.5B` checkpoint (`Q4_K_M` GGUF or `W4A8` with FP16 `lm_head`) is useful **exclusively as a grammar-constrained metadata router**, never as a narrative generator.

| Task Type | Permitted for `Qwen2.5-0.5B`? | Constraint Mechanism | Output Target |
| :--- | :--- | :--- | :--- |
| **Jurisdiction & Domain Tagging** | **Yes** | GBNF / FSM JSON schema (`enum` of valid codes: `US-CT`, `IE`, `UK-GB`, `UN-SP`). | Appends `proposed_tags` to review ledger (`bedrock` pattern). |
| **Candidate Title / Filename Cleanup** | **Yes** | Max 12 tokens; human approval required via `title_overrides.json`. | Display catalog (`export-title-catalog.py`). |
| **Duplicate / Export Grouping** | **No (Use Deterministic Hash/N-gram)** | Pure Python SHA-256 + Jaccard similarity (`bedrock` `group-conversation-exports.py`). | `export_relationship_ledger.jsonl`. |
| **Witness Summary / Legal Synthesis** | **Strictly Forbidden** | Blocked at CLI router (`exp05` proved recall drops `0.4479 -> 0.0521` with confabulation). | Human-authored `.md` only. |

---

## 4. Multi-Format Document Stack: Why JSONL + Markdown Beats LaTeX as Canonical Source

Human rights archives must remain readable on low-resource devices, diffable in Git, verifiable by SHA-256 hash, and immune to multi-gigabyte typesetting dependencies.

### 4.1 Canonical vs. Derived Format Hierarchy

1. **Canonical Record Store (`data/*.jsonl` + `manifest/provenance-chain.jsonl`):**
   * **Format:** Newline-delimited JSON (`UTF-8`), one immutable event per line.
   * **Schema Invariants:** Preserves sparse observer IDs (`slot`), raw primary text (`register: "primary"`), SHA-256 byte digests, ISO-8601 timestamps, and Belnap `(1, 0) / (0, 1) / (1, 1) / (0, 0)` register tuples.
2. **Primary Human Authoring Layer (`Preprints/*.md`):**
   * **Format:** Plain CommonMark / GitHub-Flavored Markdown with YAML frontmatter.
   * **Advantages:** Human-readable in any text editor; line-by-line Git commit provenance; zero compilation fragility; prevents LLMs from hiding omissions inside complex LaTeX macros.
3. **Derived Presentation Exports (`index.html` & `exports/*.pdf`):**
   * **Offline HTML5 Viewer (`<25 KB`):** Compiled via zero-dependency Python (`tools/build_atlas.py`) for instant browser/mobile rendering with zero network egress.
   * **LaTeX / PDF Court & Archive Bundles:** Generated *only* on demand via Pandoc (`pandoc preprint.md -o preprint.pdf`) when formal pagination or mathematical typesetting is required—never treated as the mutable source of truth.

---

## 5. Edge Verification Workflow (Termux / Linux SOP)

```bash
# 1. Verify canonical JSONL hashes against provenance manifest
python3 tools/verify_manifest.py --manifest manifest/provenance-chain.jsonl

# 2. Run deterministic sanitization & hedge audit on any LLM-assisted draft
python3 tools/audit_sanitization.py \
  --source data/primary_witness.jsonl \
  --candidate Preprints/draft.md

# 3. Compile <25 KB offline HTML5 atlas & run stdlib unit suite
python3 tools/build_atlas.py && python3 -m unittest discover -s tests -v
```
