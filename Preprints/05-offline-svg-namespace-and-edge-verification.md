---
title: "Preprint 05: Iteration 1 Edge Build Forensics — Bounded Sparse-Checkout Hygiene, Mobile Transport Indentation, and W3C SVG Namespace False Positives in Air-Gapped Testing"
file: "05-offline-svg-namespace-and-edge-verification.md"
parent_repository: "Borealiscodes/jurisdiction-law-atlas"
companion_repositories:
  - "Borealiscodes/memnet-specimen"
  - "Borealiscodes/hrd-epistemic-mcp"
author: "Borealis Serenity Hedling"
ai_disclosure: "Drafted by a commercial LLM acting strictly as an external structural and systems-engineering scaffold under human direction; not legal advice or a judicial determination."
date: "2026-11-30"
genre: "Edge Systems Engineering, Air-Gapped Verification & Reproducible Testing"
license: "Creative Commons Attribution 4.0 International (CC BY 4.0)"
---

# Preprint 05: Iteration 1 Edge Build Forensics — Bounded Sparse-Checkout Hygiene, Mobile Transport Indentation, and W3C SVG Namespace False Positives in Air-Gapped Testing

> **⚠️ Methodological, AI-Scaffolding & Non-Legal-Advice Disclaimer:**  
> This preprint accompanies **Iteration 1** of `Borealiscodes/jurisdiction-law-atlas` and was drafted with a commercial LLM acting strictly as an external structural and systems-engineering scaffold under the author's direction. It documents the edge-device build, verification trace, and air-gapped testing invariants on an ARM64 Android workstation (`Termux`); it is **not** formal legal advice or a judicial ruling.

---

## Abstract

Deploying Iteration 1 of `jurisdiction-law-atlas` onto a constrained ARM64 Android edge workstation (`Termux` / `Git 2.54.0` / `Python 3.13` under `Ed25519` SSH authentication) validated our bounded edge-audit protocol (`--depth 1 --filter=blob:limit=1m` + `git sparse-checkout` excluding `Canada-Nexus/` primary PDFs) while exposing two instructive engineering edge cases: **(1) Mobile Transport Indentation Loss**, where pasting Python source files via mobile browser interfaces stripped leading whitespace in trailing function blocks (`def build_all`, `def main`); and **(2) W3C SVG DOM Namespace False Positives (`http://w3.org`)**, where an overly naive substring assertion (`assertNotIn("http://", rendered)`) flagged the mandatory offline W3C SVG namespace URI as if it were an external network request. This preprint records the exact build receipt (`manifest_sha256: 9026e459c3152bcd...`, `record_count: 12`), distinguishes static XML namespace identifiers from active network egress, and hardens `tests/test_atlas.py` to test genuine network-isolation invariants.

---

## 1. Edge Storage Hygiene Verification (`Termux` / `NDH-Meta-Systems` SOP)

Following the operational debrief in `Borealiscodes/memnet-specimen` (`EDGE_STORAGE_AUDIT_DEBRIEF.md`), Iteration 1 was cloned onto the ARM64 Android tablet using three layered constraints:
1. **Shallow & Blob-Size Bounded Fetch:** `git clone --depth 1 --filter=blob:limit=1m --no-checkout git@github.com:Borealiscodes/jurisdiction-law-atlas.git` prevented historical binary blobs from entering `/data/data/com.termux`.
2. **Directory-Level Sparse Exclusion:** Configuring `git sparse-checkout set --no-cone '/*' '!/Canada-Nexus/'` ensured that the primary corroborating legal PDFs staged in `Canada-Nexus/` remained safely in remote GitHub storage without consuming local tablet disk space.
3. **Deterministic Compilation & Cryptographic Sealing:** Executing `tools/build_atlas.py` compiled `data/jurisdictions.json` (`4` nexus nodes, `12` statutory/treaty provisions, `3` cross-border edges) into `dist/atlas.html` and `dist/hrd_mcp_canon_manifest.json` with deterministic root digest `9026e459c3152bcd...`.

---

## 2. Failure Forensics: Why `test_atlas.py` Failed on `http://w3.org`

During `python3 -m unittest tests/test_atlas.py -v`, all structural and cryptographic assertions passed:
* Deterministic `SHA-256` root hash matched identically across repeated builds (`res_a["manifest_sha256"] == res_b["manifest_sha256"]`).
* All 12 statutory provisions across `US-CT`, `CA-FED`, `US-DC`, and `UK-GB` compiled cleanly.
* All 3 cross-border edges (`2024-08-24`, `2024-08-25`, `2024-09-10`) resolved to valid nodes.
* The upfront `NOT LEGAL ADVICE` disclaimer rendered at the top of `dist/atlas.html`.

However, line 51 of `tests/test_atlas.py` raised an `AssertionError`:

```text
AssertionError: 'http://' unexpectedly found in '<!DOCTYPE html>...'
```

### Root Cause: XML Namespace URI vs. Network Egress
In browser DOM scripting, dynamically creating inline `<svg>`, `<circle>`, `<line>`, and `<text>` elements offline requires calling `document.createElementNS(namespaceURI, qualifiedName)` with the official W3C SVG namespace identifier:

```javascript
document.createElementNS("http://w3.org", "circle");
```

Although this string begins with `http://`, **browsers never dereference XML namespace URIs over the network**—it is a static string constant required by the DOM specification to distinguish SVG graphics elements from HTML elements. A naive substring check (`assertNotIn("http://", rendered)`) conflated a static W3C namespace constant with external network requests (`<script src=...>`, `<link href=...>`, `fetch(...)`, `XMLHttpRequest`).

---

## 3. Hardened Air-Gap Test Invariant

To verify true air-gapped isolation without false-positiving on W3C XML namespaces, `tests/test_atlas.py` is updated to strip the static SVG namespace URI (`http://w3.org`) before asserting zero `http://` or `https://` URLs, and explicitly checks that zero external asset loaders (`<script src`, `<link rel="stylesheet"`, `fetch(`, `XMLHttpRequest`) appear anywhere in `dist/atlas.html`.

---

## 4. Operational Lifecycle (`Clone -> Seal -> Push -> Purge`)

1. **Patch & Verify:** Update `tests/test_atlas.py` and confirm `Ran 1 test ... OK`.
2. **Inspect Locally on Loopback:** Serve `dist/` strictly on `127.0.0.1:8080` (`--bind 127.0.0.1`) and verify interactive filtering across `US-CT`, `CA-FED`, `US-DC`, and `UK-GB`.
3. **Commit & Purge:** Push the patched `tools/build_atlas.py`, `tests/test_atlas.py`, `Preprints/05-offline-svg-namespace-and-edge-verification.md`, and `dist/` outputs to `main`, then purge `~/jurisdiction-law-atlas` to leave zero residual storage footprint on the ARM64 tablet.
