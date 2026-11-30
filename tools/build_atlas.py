#!/usr/bin/env python3
"""
tools/build_atlas.py
Zero-dependency Python 3.11+ stdlib compiler for `jurisdiction-law-atlas`.
Compiles `data/jurisdictions.json` into a standalone offline HTML5 <canvas>
stippled dot-matrix world map (`dist/atlas.html`) and SHA-256 canon manifest
(`dist/hrd_mcp_canon_manifest.json`) with zero external network requests.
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
<title>{title} — Living Canvas Legal Visualization</title>
<style>
  :root {{
    --bg: #070b19;
    --panel: #0e162e;
    --border: #1e2d52;
    --text: #f8fafc;
    --muted: #94a3b8;
    --cyan: #38bdf8;
    --amber: #facc15;
    --crimson: #f43f5e;
    --warn-bg: #2a1205;
    --warn-border: #f59e0b;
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
    padding: 10px 18px;
    font-size: 0.88rem;
  }}
  header {{
    padding: 14px 18px;
    border-bottom: 1px solid var(--border);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
  }}
  h1 {{ margin: 0; font-size: 1.2rem; letter-spacing: 0.01em; }}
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
    padding: 10px 18px;
    background: var(--panel);
    border-bottom: 1px solid var(--border);
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
  }}
  select, input, button {{
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    padding: 6px 10px;
    border-radius: 4px;
    font-size: 0.88rem;
  }}
  button {{ cursor: pointer; }}
  button:hover {{ border-color: var(--cyan); }}
  .layout {{
    display: grid;
    grid-template-columns: 1.25fr 1fr;
    min-height: calc(100vh - 165px);
  }}
  @media (max-width: 920px) {{
    .layout {{ grid-template-columns: 1fr; }}
  }}
  .map-pane {{
    padding: 14px;
    border-right: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    gap: 12px;
  }}
  canvas {{
    width: 100%;
    height: auto;
    background: #050814;
    border: 1px solid var(--border);
    border-radius: 6px;
    cursor: pointer;
    display: block;
  }}
  .legend {{
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
    font-size: 0.8rem;
    color: var(--muted);
    padding: 4px 2px;
  }}
  .dot-swatch {{
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    margin-right: 5px;
    vertical-align: middle;
  }}
  .detail-pane {{
    padding: 14px 18px;
    overflow-y: auto;
    max-height: 84vh;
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
    font-size: 0.74rem;
    padding: 2px 7px;
    border-radius: 999px;
    background: #0284c7;
    color: #fff;
    margin-right: 6px;
  }}
  .tag.domain {{ background: #334155; }}
  .gap-box {{
    border-left: 3px solid var(--crimson);
    padding-left: 10px;
    margin: 8px 0;
    color: #fecdd3;
    font-size: 0.88rem;
  }}
  .sha {{
    font-family: monospace;
    font-size: 0.72rem;
    color: var(--muted);
    word-break: break-all;
    margin-top: 6px;
  }}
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
      <div style="color: var(--muted); font-size: 0.84rem;">
        Living HTML5 Canvas Dot-Matrix Visualization · Auditing Jus Cogens Drift Inside Nominal Democracies
      </div>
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
    <button id="toggleAnimBtn" type="button">Pause Pulse</button>
  </div>
  <div class="layout">
    <div class="map-pane">
      <canvas id="atlasCanvas" width="900" height="440" aria-label="Interactive Dot-Matrix World Map"></canvas>
      <div class="legend">
        <span><i class="dot-swatch" style="background:#38bdf8;"></i>Nominal Democratic Backdrop (Dot Matrix)</span>
        <span><i class="dot-swatch" style="background:#facc15;"></i>Originating Cross-Border Hinge (CA-FED)</span>
        <span><i class="dot-swatch" style="background:#f43f5e;"></i>Documented Forum Capture / Jus Cogens Drift Node</span>
      </div>
      <div class="card">
        <strong>Cross-Border Nexus Handoff Edges (Iteration 1)</strong>
        <ul id="edgeList" style="margin: 8px 0 0 18px; padding: 0; font-size: 0.88rem;"></ul>
      </div>
    </div>
    <div class="detail-pane" id="detailPane"></div>
  </div>

<script>
const ATLAS = {payload_json};

const canvas = document.getElementById("atlasCanvas");
const ctx = canvas.getContext("2d");
const jSelect = document.getElementById("jurisdictionSelect");
const lSelect = document.getElementById("layerSelect");
const sInput = document.getElementById("searchInput");
const toggleAnimBtn = document.getElementById("toggleAnimBtn");
const detailPane = document.getElementById("detailPane");
const edgeList = document.getElementById("edgeList");

let animating = true;
let phase = 0;

// Schematic continental polygons for deterministic offline dot-matrix rendering
const CONTINENTS = [
  { color: "#2563eb", poly: [[85,72],[315,62],[340,142],[288,198],[218,214],[172,168],[102,132]] },   // North America
  { color: "#3b82f6", poly: [[255,236],[338,246],[354,356],[296,404],[264,332]] },                 // South America
  { color: "#38bdf8", poly: [[428,82],[568,72],[588,156],[442,166]] },                             // Europe
  { color: "#f43f5e", poly: [[444,182],[558,182],[578,326],[494,362],[438,278]] },                 // Africa
  { color: "#e11d48", poly: [[588,82],[805,94],[825,222],[636,230],[592,162]] },                   // Asia
  { color: "#38bdf8", poly: [[715,286],[820,286],[830,362],[718,368]] }                            // Australia
];

function pointInPoly(x, y, poly) {
  let inside = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const xi = poly[i][0], yi = poly[i][1];
    const xj = poly[j][0], yj = poly[j][1];
    const intersect = ((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / ((yj - yi) || 1e-6) + xi);
    if (intersect) inside = !inside;
  }
  return inside;
}

const DOT_GRID = [];
for (let y = 36; y < 415; y += 9) {

for (let x = 50; x < 855; x += 9) {
for (const c of CONTINENTS) {
if (pointInPoly(x, y, c.poly)) {
DOT_GRID.push({ x, y, color: c.color });
break;
}
}
}
}
function drawCanvas() {
ctx.fillStyle = "#050814";
ctx.fillRect(0, 0, canvas.width, canvas.height);
// Subtle coordinate graticule
ctx.strokeStyle = "rgba(56, 189, 248, 0.06)";
ctx.lineWidth = 1;
for (let gx = 90; gx < 900; gx += 90) {
ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, 440); ctx.stroke();
}
for (let gy = 88; gy < 440; gy += 88) {
ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(900, gy); ctx.stroke();
}
// Render stippled dot-matrix continents
for (const d of DOT_GRID) {
ctx.fillStyle = d.color;
ctx.globalAlpha = 0.72;
ctx.beginPath();
ctx.arc(d.x, d.y, 2.3, 0, Math.PI * 2);
ctx.fill();
}
ctx.globalAlpha = 1.0;
const nodeById = Object.fromEntries((n => [, n]));
const selectedJ = jSelect.value;
// Render animated cross-border handoff trajectories
for (const e of ATLAS.edges) {
const src = nodeById[e.from];
const dst = nodeById[];
if (!src || !dst) continue;
const mx = (src.coords.x + dst.coords.x) * 0.5;
const my = Math.min(src.coords.y, dst.coords.y) - 34;
();
ctx.strokeStyle = "#facc15";
ctx.lineWidth = 2.2;
ctx.setLineDash([6, 5]);
ctx.lineDashOffset = -phase * 0.6;
ctx.beginPath();
ctx.moveTo(src.coords.x, src.coords.y);
ctx.quadraticCurveTo(mx, my, dst.coords.x, dst.coords.y);
ctx.stroke();
ctx.restore();
}
// Render pulsing beacons on tracked jurisdictions
const pulse = (Math.sin(phase * 0.08) + 1) * 0.5;
for (const n of ATLAS.nodes) {
const isHinge = === "CA-FED";
const isSelected = selectedJ === ;
const baseColor = isHinge ? "#facc15" : "#f43f5e";
const rOuter = (isSelected ? 18 : 13) + pulse * 6;
ctx.strokeStyle = baseColor;
ctx.globalAlpha = 0.35 * (1 - pulse * 0.5);
ctx.lineWidth = 2;
ctx.beginPath();
ctx.arc(n.coords.x, n.coords.y, rOuter, 0, Math.PI * 2);
ctx.stroke();
ctx.globalAlpha = 1.0;
ctx.fillStyle = baseColor;
ctx.beginPath();
ctx.arc(n.coords.x, n.coords.y, isHinge ? 6.5 : 5.5, 0, Math.PI * 2);
ctx.fill();
ctx.strokeStyle = "#050814";
ctx.lineWidth = 1.5;
ctx.stroke();
// Label pill
ctx.font = "bold 11px monospace";
const labelW = ctx.measureText().width + 10;
ctx.fillStyle = "rgba(7, 11, 25, 0.88)";
ctx.fillRect(n.coords.x + 9, n.coords.y - 9, labelW, 18);
ctx.strokeStyle = isSelected ? "#38bdf8" : "rgba(148, 163, 184, 0.45)";
ctx.lineWidth = 1;
ctx.strokeRect(n.coords.x + 9, n.coords.y - 9, labelW, 18);
ctx.fillStyle = "#f8fafc";
ctx.fillText(, n.coords.x + 14, n.coords.y + 4);
}
if (animating) {
phase += 1;
requestAnimationFrame(drawCanvas);
}
}
function init() {
const allOpt = document.createElement("option");
allOpt.value = "ALL";
allOpt.textContent = "All Iteration 1 Jurisdictions (" + ATLAS.nodes.length + ")";
jSelect.appendChild(allOpt);
ATLAS.nodes.forEach(n => {
const opt = document.createElement("option");
opt.value = ;
opt.textContent = + " — " + ;
jSelect.appendChild(opt);
});
ATLAS.edges.forEach(e => {
const li = document.createElement("li");
li.innerHTML = "" + + " (" + e.from + " → " + + "): " + e.label;
edgeList.appendChild(li);
});
canvas.addEventListener("click", ev => {
const rect = canvas.getBoundingClientRect();
const scaleX = canvas.width / rect.width;
const scaleY = canvas.height / rect.height;
const cx = (ev.clientX - rect.left) * scaleX;
const cy = (ev.clientY - ) * scaleY;
let hit = null;
for (const n of ATLAS.nodes) {
const dist = Math.hypot(cx - n.coords.x, cy - n.coords.y);
if (dist <= 20) { hit = n; break; }
}
jSelect.value = hit ? : "ALL";
renderDetails();
if (!animating) drawCanvas();
});
toggleAnimBtn.addEventListener("click", () => {
animating = !animating;
toggleAnimBtn.textContent = animating ? "Pause Pulse" : "Resume Pulse";
if (animating) drawCanvas();
});
jSelect.addEventListener("change", () => { renderDetails(); if (!animating) drawCanvas(); });
lSelect.addEventListener("change", renderDetails);
sInput.addEventListener("input", renderDetails);
renderDetails();
drawCanvas();
}
function renderDetails() {
const selectedJ = jSelect.value;
const selectedL = lSelect.value;
const q = sInput.value.trim().toLowerCase();
detailPane.innerHTML = "";
const nodes = ATLAS.nodes.filter(n => selectedJ === "ALL" || === selectedJ);
nodes.forEach(n => {
const matchingStatutes = n.statutes.filter(st => {
const layerOk = selectedL === "ALL" || st.layer === selectedL;
const textBlob = (st.code + " " + st.summary + " " + st.domain).toLowerCase();
const queryOk = !q || textBlob.includes(q);
return layerOk && queryOk;
});
if (matchingStatutes.length === 0 && q) return;
const section = document.createElement("div");
section.className = "card";
let htmlStr = "" + + " (" + + ")";
htmlStr += "" + n.role + "";
htmlStr += "Documented Institutional & Forum Gaps:";
n.documented_gaps.forEach(g => {
htmlStr += "" + g + "";
});
htmlStr += "Indexed Statutory & Treaty Provisions (" + matchingStatutes.length + "):";
matchingStatutes.forEach(st => {
htmlStr += "";
htmlStr += "" + st.layer + "" + st.domain + "";
htmlStr += "" + st.code + "";
htmlStr += "" + st.summary + "";
htmlStr += "SHA-256: " + st.sha256 + "";
htmlStr += "";
});
section.innerHTML = htmlStr;
detailPane.appendChild(section);
});
}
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
description="Build offline HTML5 Canvas Jurisdiction Law Atlas and SHA-256 MCP manifest."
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

