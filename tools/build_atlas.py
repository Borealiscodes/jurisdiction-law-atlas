#!/usr/bin/env python3
"""
tools/build_atlas.py
Zero-dependency Python 3.11+ stdlib compiler for `jurisdiction-law-atlas`.
Reads `data/jurisdictions.json`, computes deterministic SHA-256 citation digests,
exports an `hrd-epistemic-mcp` compatible canon manifest, and builds a self-contained
offline interactive SVG world map (`dist/atlas.html`) with zero external requests.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
from pathlib import Path


def compute_statute_sha256(jurisdiction_id: str, statute: dict) -> str:
    canonical = json.dumps(
        {
            "jurisdiction_id": jurisdiction_id,
            "code": statute.get("code", ""),
            "layer": statute.get("layer", ""),
            "domain": statute.get("domain", ""),
            "summary": statute.get("summary", ""),
        },
        sort_keys=True,
        ensure_ascii=False,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def enrich_and_seal(data: dict) -> tuple[dict, dict]:
    sealed = json.loads(json.dumps(data))
    mcp_records: list[dict] = []

    for node in sealed.get("nodes", []):
        jid = node.get("id", "UNKNOWN")
        for stat in node.get("statutes", []):
            digest = compute_statute_sha256(jid, stat)
            stat["sha256"] = digest
            mcp_records.append(
                {
                    "record_id": f"{jid}:{stat.get('code', '')}",
                    "jurisdiction_id": jid,
                    "jurisdiction_name": node.get("name", ""),
                    "code": stat.get("code", ""),
                    "layer": stat.get("layer", ""),
                    "domain": stat.get("domain", ""),
                    "sha256": digest,
                    "provenance": "VERIFIED_STATUTORY_INDEX",
                }
            )

    manifest_body = json.dumps(mcp_records, sort_keys=True, ensure_ascii=False)
    manifest_root_hash = hashlib.sha256(manifest_body.encode("utf-8")).hexdigest()

    mcp_manifest = {
        "schema": "hrd-epistemic-mcp.canon.v1",
        "iteration": sealed.get("iteration", ""),
        "record_count": len(mcp_records),
        "manifest_sha256": manifest_root_hash,
        "records": mcp_records,
    }
    sealed["manifest_sha256"] = manifest_root_hash
    return sealed, mcp_manifest


def render_html(sealed: dict) -> str:
    payload_json = json.dumps(sealed, ensure_ascii=False).replace("</", "<\\/")
    title = html.escape(sealed.get("iteration", "Jurisdiction Law Atlas"))
    scope_notice = html.escape(sealed.get("scope_notice", ""))
    root_hash = html.escape(sealed.get("manifest_sha256", ""))

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Offline Legal Visualization</title>
<style>
  :root {{
    --bg: #0f172a;
    --panel: #1e293b;
    --border: #334155;
    --text: #f8fafc;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --warn-bg: #451a03;
    --warn-border: #d97706;
    --gap: #f87171;
    --ok: #34d399;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: system-ui, -apple-system, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.5;
  }}
  .banner {{
    background: var(--warn-bg);
    border-bottom: 2px solid var(--warn-border);
    padding: 12px 20px;
    font-size: 0.9rem;
  }}
  header {{
    padding: 16px 20px;
    border-bottom: 1px solid var(--border);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
  }}
  h1 {{ margin: 0; font-size: 1.25rem; }}
  .hash-badge {{
    font-family: monospace;
    font-size: 0.78rem;
    background: var(--panel);
    border: 1px solid var(--border);
    padding: 4px 8px;
    border-radius: 4px;
    color: var(--ok);
  }}
  .controls {{
    padding: 12px 20px;
    background: var(--panel);
    border-bottom: 1px solid var(--border);
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
  }}
  select, input {{
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    padding: 6px 10px;
    border-radius: 4px;
    font-size: 0.9rem;
  }}
  .layout {{
    display: grid;
    grid-template-columns: 1.2fr 1fr;
    min-height: calc(100vh - 170px);
  }}
  @media (max-width: 900px) {{
    .layout {{ grid-template-columns: 1fr; }}
  }}
  .map-pane {{
    padding: 16px;
    border-right: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    gap: 12px;
  }}
  svg {{
    width: 100%;
    height: auto;
    background: #090d16;
    border: 1px solid var(--border);
    border-radius: 6px;
  }}
  .detail-pane {{
    padding: 16px 20px;
    overflow-y: auto;
    max-height: 82vh;
  }}
  .card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 12px 14px;
    margin-bottom: 12px;
  }}
  .tag {{
    display: inline-block;
    font-size: 0.75rem;
    padding: 2px 7px;
    border-radius: 999px;
    background: #0284c7;
    color: #fff;
    margin-right: 6px;
  }}
  .tag.domain {{ background: #475569; }}
  .gap-box {{
    border-left: 3px solid var(--gap);
    padding-left: 10px;
    margin: 8px 0;
    color: #fecaca;
    font-size: 0.9rem;
  }}
  .sha {{
    font-family: monospace;
    font-size: 0.72rem;
    color: var(--muted);
    word-break: break-all;
    margin-top: 6px;
  }}
  .node-pin {{ cursor: pointer; }}
  .node-pin:hover circle {{ stroke: #fff; stroke-width: 2.5; }}
</style>
</head>
<body>
  <div class="banner">
    <strong>⚠️ VISUALIZATION &amp; ARCHIVAL ORGANIZATION TOOL ONLY — NOT LEGAL ADVICE:</strong>
    {scope_notice}
  </div>
  <header>
    <div>
      <h1>🗺️ Jurisdiction Law Atlas — {title}</h1>
      <div style="color: var(--muted); font-size: 0.85rem;">Air-gapped offline statutory &amp; treaty index (Zero external requests)</div>
    </div>
    <div class="hash-badge">Manifest SHA-256: {root_hash[:16]}...</div>
  </header>
  <div class="controls">
    <label>Jurisdiction:
      <select id="jurisdictionSelect"></select>
    </label>
    <label>Legal Layer:
      <select id="layerSelect">
        <option value="ALL">All Legal Layers</option>
        <option value="International Treaty">International Treaty</option>
        <option value="Constitutional & Civil Rights Statute">Constitutional &amp; Civil Rights Statute</option>
        <option value="Non-Refoulement Statute">Non-Refoulement Statute</option>
        <option value="Domestic Protection Statute">Domestic Protection Statute</option>
        <option value="Criminal & Neglect Statute">Criminal &amp; Neglect Statute</option>
      </select>
    </label>
    <label>Search:
      <input id="searchInput" type="text" placeholder="Filter statute, section, or gap...">
    </label>
  </div>
  <div class="layout">
    <div class="map-pane">
      <svg id="worldSvg" viewBox="0 0 900 420" role="img" aria-label="Interactive Jurisdiction Map">
        <rect x="0" y="0" width="900" height="420" fill="#090d16"/>
        <!-- Simplified schematic continental silhouettes (zero external tiles) -->
        <path d="M90,75 L310,65 L335,140 L285,195 L220,210 L175,165 L105,130 Z" fill="#1e293b" stroke="#334155"/>
        <path d="M255,235 L335,245 L350,350 L295,395 L265,330 Z" fill="#1e293b" stroke="#334155"/>
        <path d="M430,85 L565,75 L585,155 L445,165 Z" fill="#1e293b" stroke="#334155"/>
        <path d="M445,180 L555,180 L575,320 L495,355 L440,275 Z" fill="#1e293b" stroke="#334155"/>
        <path d="M585,85 L790,95 L815,215 L635,225 L590,160 Z" fill="#1e293b" stroke="#334155"/>
        <path d="M715,285 L815,285 L825,355 L720,360 Z" fill="#1e293b" stroke="#334155"/>
        <g id="edgesLayer"></g>
        <g id="nodesLayer"></g>
      </svg>
      <div class="card">
        <strong>Cross-Border Nexus Handoff Edges (Iteration 1)</strong>
        <ul id="edgeList" style="margin: 8px 0 0 18px; padding: 0; font-size: 0.9rem;"></ul>
      </div>
    </div>
    <div class="detail-pane" id="detailPane"></div>
  </div>

<script>
const ATLAS = {payload_json};

const jSelect = document.getElementById("jurisdictionSelect");
const lSelect = document.getElementById("layerSelect");
const sInput = document.getElementById("searchInput");
const detailPane = document.getElementById("detailPane");
const nodesLayer = document.getElementById("nodesLayer");
const edgesLayer = document.getElementById("edgesLayer");
const edgeList = document.getElementById("edgeList");

function init() {{
  const allOpt = document.createElement("option");
  allOpt.value = "ALL";
  allOpt.textContent = "All Iteration 1 Jurisdictions (" + ATLAS.nodes.length + ")";
  jSelect.appendChild(allOpt);

  ATLAS.nodes.forEach(n => {{
    const opt = document.createElement("option");
    opt.value = n.id;
    opt.textContent = n.id + " — " + n.name;
    jSelect.appendChild(opt);
  }});

  const nodeById = Object.fromEntries(ATLAS.nodes.map(n => [n.id, n]));
  ATLAS.edges.forEach(e => {{
    const src = nodeById[e.from];
    const dst = nodeById[e.to];
    if (src && dst) {{
      const line = document.createElementNS("http://w3.org", "line");
      line.setAttribute("x1", src.coords.x);
      line.setAttribute("y1", src.coords.y);
      line.setAttribute("x2", dst.coords.x);
      line.setAttribute("y2", dst.coords.y);
      line.setAttribute("stroke", "#f59e0b");
      line.setAttribute("stroke-width", "2");
      line.setAttribute("stroke-dasharray", "5,4");
      edgesLayer.appendChild(line);
    }}
    const li = document.createElement("li");
    li.innerHTML = "<strong>" + e.date + " (" + e.from + " → " + e.to + "):</strong> " + e.label;
    edgeList.appendChild(li);
  }});

  ATLAS.nodes.forEach(n => {{
    const g = document.createElementNS("http://w3.org", "g");
    g.setAttribute("class", "node-pin");
g.addEventListener("click", () => {{
jSelect.value = n.id;
renderDetails();
}});
const circle = document.createElementNS("w3.org", "circle");
circle.setAttribute("cx", n.coords.x);
circle.setAttribute("cy", n.coords.y);
circle.setAttribute("r", n.id === "CA-FED" ? "9" : "7");
circle.setAttribute("fill", n.id === "CA-FED" ? "#f59e0b" : "#38bdf8");
const label = document.createElementNS("w3.org", "text");
label.setAttribute("x", n.coords.x + 11);
label.setAttribute("y", n.coords.y + 4);
label.setAttribute("fill", "#f8fafc");
label.setAttribute("font-size", "12");
label.setAttribute("font-weight", "bold");
label.textContent = n.id;
g.appendChild(circle);
g.appendChild(label);
nodesLayer.appendChild(g);
}});
jSelect.addEventListener("change", renderDetails);
lSelect.addEventListener("change", renderDetails);
sInput.addEventListener("input", renderDetails);
renderDetails();
}}
function renderDetails() {{
const selectedJ = jSelect.value;
const selectedL = lSelect.value;
const q = sInput.value.trim().toLowerCase();
detailPane.innerHTML = "";
const nodes = ATLAS.nodes.filter(n => selectedJ === "ALL" || n.id === selectedJ);
nodes.forEach(n => {{
const matchingStatutes = n.statutes.filter(st => {{
const layerOk = selectedL === "ALL" || st.layer === selectedL;
const textBlob = (st.code + " " + st.summary + " " + st.domain).toLowerCase();
const queryOk = !q || textBlob.includes(q);
return layerOk && queryOk;
}});
if (matchingStatutes.length === 0 && q) return;
const section = document.createElement("div");
section.className = "card";
let htmlStr = "" + n.name + " (" + n.id + ")";
htmlStr += "" + n.role + "";
htmlStr += "Documented Institutional & Forum Gaps:";
n.documented_gaps.forEach(g => {{
htmlStr += "" + g + "";
}});
htmlStr += "Indexed Statutory & Treaty Provisions (" + matchingStatutes.length + "):";
matchingStatutes.forEach(st => {{
htmlStr += "";
htmlStr += "" + st.layer + "" + st.domain + "";
htmlStr += "" + st.code + "";
htmlStr += "" + st.summary + "";
htmlStr += "SHA-256: " + st.sha256 + "";
htmlStr += "";
}});
section.innerHTML = htmlStr;
detailPane.appendChild(section);
}});
}}
init();

"""
def build_all(input_path: Path, html_out: Path, manifest_out: Path) -> dict:
raw_data = json.loads(input_path.read_text(encoding="utf-8"))
sealed, mcp_manifest = enrich_and_seal(raw_data)
html_out.parent.mkdir(parents=True, exist_ok=True)
html_out.write_text(render_html(sealed), encoding="utf-8")
manifest_out.parent.mkdir(parents=True, exist_ok=True)
manifest_out.write_text(
json.dumps(mcp_manifest, indent=2, ensure_ascii=False) + "\n",
encoding="utf-8",
)
return mcp_manifest
def main() -> None:
parser = argparse.ArgumentParser(
description="Build offline SVG Jurisdiction Law Atlas and SHA-256 MCP manifest."
)
parser.add_argument(
"--input", type=Path, default=Path("data/jurisdictions.json")
)
parser.add_argument(
"--output", type=Path, default=Path("dist/atlas.html")
)
parser.add_argument(
"--manifest",
type=Path,
default=Path("dist/hrd_mcp_canon_manifest.json"),
)
args = parser.parse_args()
manifest = build_all(args.input, args.output, args.manifest)
print(
json.dumps(
{
"status": "OK",
"iteration": manifest.get("iteration"),
"record_count": manifest.get("record_count"),
"manifest_sha256": manifest.get("manifest_sha256"),
"html_output": str(args.output),
"manifest_output": str(args.manifest),
},
indent=2,
)
)
if name == "main":
main()
