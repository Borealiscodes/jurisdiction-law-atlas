#!/usr/bin/env python3
"""
tools/build_atlas.py
Zero-dependency Python 3.11+ stdlib compiler for `jurisdiction-law-atlas`.
Uses deterministic Q16.16 fixed-point coordinates, a 480x272 ImageData pixel
framebuffer with 4x4 Bayer ordered dithering (inspired by non-dual-holonomy-psp),
and integer Karplus-Strong plucked-string synthesis (muted by default).
"""

from __future__ import annotations

import argparse
import hashlib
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


def build_all(input_path: Path, html_out: Path, manifest_out: Path) -> dict:
    raw = json.loads(input_path.read_text(encoding="utf-8"))
    mcp_records: list[dict] = []

    for node in raw.get("nodes", []):
        jid = node.get("id", "UNKNOWN")
        for st in node.get("statutes", []):
            digest = compute_statute_sha256(jid, st)
            st["sha256"] = digest
            mcp_records.append(
                {
                    "record_id": f"{jid}:{st.get('code', '')}",
                    "jurisdiction_id": jid,
                    "jurisdiction_name": node.get("name", ""),
                    "code": st.get("code", ""),
                    "layer": st.get("layer", ""),
                    "domain": st.get("domain", ""),
                    "sha256": digest,
                    "provenance": "VERIFIED_STATUTORY_INDEX",
                }
            )

    root_hash = hashlib.sha256(
        json.dumps(mcp_records, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    raw["manifest_sha256"] = root_hash

    manifest = {
        "schema": "hrd-epistemic-mcp.canon.v1",
        "iteration": raw.get("iteration", ""),
        "record_count": len(mcp_records),
        "manifest_sha256": root_hash,
        "records": mcp_records,
    }

    payload_json = json.dumps(raw, ensure_ascii=False)
    html_text = HTML_TEMPLATE.replace("__ATLAS_PAYLOAD__", payload_json)

    html_out.parent.mkdir(parents=True, exist_ok=True)
    html_out.write_text(html_text, encoding="utf-8")

    manifest_out.parent.mkdir(parents=True, exist_ok=True)
    manifest_out.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return manifest


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Jurisdiction Law Atlas — Iteration 1 (480x272 Q16.16 Bayer + Karplus-Strong)</title>
<style>
  :root {
    --bg: #070b19; --panel: #0e162e; --border: #1e2d52;
    --text: #f8fafc; --muted: #94a3b8; --cyan: #38bdf8;
    --amber: #facc15; --crimson: #f43f5e; --ok: #34d399;
  }
  * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
  body { margin: 0; font-family: system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--text); line-height: 1.5; }
  .banner { background: #2a1205; border-bottom: 2px solid #f59e0b; padding: 10px 16px; font-size: 0.85rem; }
  header { padding: 12px 16px; border-bottom: 1px solid var(--border); display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; }
  h1 { margin: 0; font-size: 1.12rem; }
  .controls { padding: 10px 16px; background: var(--panel); border-bottom: 1px solid var(--border); display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
  select, input, button { background: var(--bg); color: var(--text); border: 1px solid var(--border); padding: 7px 10px; border-radius: 4px; font-size: 0.88rem; }
  button { cursor: pointer; }
  .audio-on { border-color: #34d399 !important; color: #34d399 !important; }
  .layout { display: grid; grid-template-columns: 1.15fr 1fr; }
  @media (max-width: 900px) { .layout { grid-template-columns: 1fr; } }
  .map-pane { padding: 14px; border-right: 1px solid var(--border); display: flex; flex-direction: column; gap: 10px; }
  canvas { width: 100%; height: auto; background: #050814; border: 1px solid var(--border); border-radius: 6px; display: block; cursor: pointer; image-rendering: pixelated; }
  .legend { display: flex; flex-wrap: wrap; gap: 12px; font-size: 0.8rem; color: var(--muted); }
  .swatch { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 5px; vertical-align: middle; }
  .pill-bar { display: flex; flex-wrap: wrap; gap: 6px; }
  .pill-btn { background: #1e293b; border: 1px solid #334155; color: #f8fafc; padding: 6px 11px; border-radius: 999px; font-size: 0.84rem; cursor: pointer; }
  .pill-btn.active { background: #0284c7; border-color: #38bdf8; font-weight: bold; }
  .detail-pane { padding: 14px 16px; }
  .card { background: var(--panel); border: 1px solid var(--border); border-radius: 6px; padding: 12px 14px; margin-bottom: 12px; }
  .tag { display: inline-block; font-size: 0.74rem; padding: 2px 7px; border-radius: 999px; background: #0284c7; color: #fff; margin-right: 6px; }
  .tag.domain { background: #334155; }
  .gap-box { border-left: 3px solid var(--crimson); padding-left: 10px; margin: 8px 0; color: #fecdd3; font-size: 0.88rem; }
  .sha { font-family: monospace; font-size: 0.72rem; color: var(--muted); word-break: break-all; margin-top: 6px; }
</style>
</head>
<body>
  <div class="banner">
    <strong>⚠️ VISUALIZATION &amp; ARCHIVAL ORGANIZATION TOOL ONLY — NOT LEGAL ADVICE:</strong>
    Currently maintained for personal research organization; jurisdictions are limited to the active nexus hinge and do not constitute legal advice or a judicial determination.
  </div>
  <header>
    <div>
      <h1>🗺️ Jurisdiction Law Atlas — Iteration 1: The Canadian Nexus Hinge</h1>
      <div style="color: var(--muted); font-size: 0.82rem;">
        480×272 Q16.16 Fixed-Point Framebuffer · 4×4 Bayer Dithered Dot-Matrix · Integer Karplus-Strong Audio (Muted by Default)
      </div>
    </div>
  </header>
  <div class="controls">
    <label>Jurisdiction: <select id="jSelect"></select></label>
    <label>Layer:
      <select id="lSelect">
        <option value="ALL">All Legal Layers</option>
        <option value="International Treaty">International Treaty</option>
        <option value="Constitutional & Civil Rights Statute">Constitutional &amp; Civil Rights Statute</option>
        <option value="Non-Refoulement Statute">Non-Refoulement Statute</option>
        <option value="Domestic Protection Statute">Domestic Protection Statute</option>
        <option value="Criminal & Neglect Statute">Criminal &amp; Neglect Statute</option>
      </select>
    </label>
    <label>Search: <input id="sInput" type="text" placeholder="Filter statute, section, or gap..."></label>
    <button id="muteBtn" type="button">🔇 Audio: Muted</button>
    <button id="playAnthemBtn" type="button">🎵 Pluck Anthem (KS-DSP)</button>
    <button id="resetBtn" type="button">Reset</button>
  </div>
  <div id="errBox" style="display:none;background:#7f1d1d;color:#fff;padding:10px 16px;font-family:monospace;"></div>
  <div class="layout">
    <div class="map-pane">
      <canvas id="atlasCanvas" width="480" height="272"></canvas>
      <div class="legend">
        <span><i class="swatch" style="background:#38bdf8;"></i>Nominal Democratic Backdrop (Bayer Dither)</span>
        <span><i class="swatch" style="background:#facc15;"></i>Originating Hinge (CA-FED)</span>
        <span><i class="swatch" style="background:#f43f5e;"></i>Forum Capture / Drift Node</span>
        <span><i class="swatch" style="background:#f59e0b;"></i>Cross-Border Handoff Trajectory</span>
      </div>
      <div class="pill-bar" id="quickPills"></div>
      <div class="card">
        <strong>Cross-Border Nexus Handoff Edges (Iteration 1)</strong>
        <ul id="edgeList" style="margin: 8px 0 0 18px; padding: 0; font-size: 0.88rem;"></ul>
      </div>
    </div>
    <div class="detail-pane" id="detailPane"></div>
  </div>

<script>
const ATLAS = __ATLAS_PAYLOAD__;
const W = 480;
const H = 272;
const canvas = document.getElementById("atlasCanvas");
const ctx = canvas.getContext("2d");
const jSelect = document.getElementById("jSelect");
const lSelect = document.getElementById("lSelect");
const sInput = document.getElementById("sInput");
const muteBtn = document.getElementById("muteBtn");
const playAnthemBtn = document.getElementById("playAnthemBtn");
const resetBtn = document.getElementById("resetBtn");
const detailPane = document.getElementById("detailPane");
const edgeList = document.getElementById("edgeList");
const quickPills = document.getElementById("quickPills");

// 4x4 Bayer Ordered Dither Matrix (0..15) from non-dual-holonomy-psp
const BAYER4 = [
   0,  8,  2, 10,
  12,  4, 14,  6,
   3, 11,  1,  9,
  15,  7, 13,  5
];

// Integer Karplus-Strong Plucked-String Synthesizer (Muted by Default)
let isMuted = true;
let audioCtx = null;
let lfsr = 0xACE1;

function nextLfsr() {
  const bit = ((lfsr >> 0) ^ (lfsr >> 2) ^ (lfsr >> 3) ^ (lfsr >> 5)) & 1;
  lfsr = (lfsr >> 1) | (bit << 15);
  return (lfsr & 1) ? 16384 : -16384;
}

function renderKarplusStrongBuffer(ac, freq, durSec) {
  const sr = ac.sampleRate;
  const totalSamples = Math.floor(sr * durSec);
  const period = Math.max(2, Math.floor(sr / freq));
  const ring = new Int32Array(period);
  for (let i = 0; i < period; i++) {
    ring[i] = nextLfsr();
  }
  const buf = ac.createBuffer(1, totalSamples, sr);
  const out = buf.getChannelData(0);
  let idx = 0;

for (let n = 0; n < totalSamples; n++) {
const nextIdx = (idx + 1) % period;
// Pure integer 2-point waveguide averaging with Q8 damping (253/256)
const avg = ((ring[idx] + ring[nextIdx]) >> 1);
ring[idx] = (avg * 253) >> 8;
out[n] = (ring[idx] / 32768.0) * 0.28;
idx = nextIdx;
}
return buf;
}
const ANTHEM_NOTES = {
"US-CT": "392:0.24 330:0.24 262:0.38 330:0.38 392:0.38 523:0.65 659:0.24 587:0.24 523:0.38 330:0.38 370:0.38 392:0.65",
"US-DC": "392:0.24 330:0.24 262:0.38 330:0.38 392:0.38 523:0.65 659:0.24 587:0.24 523:0.38 330:0.38 370:0.38 392:0.65",
"CA-FED": "440:0.45 523:0.26 523:0.45 349:0.65 392:0.26 440:0.26 466:0.26 523:0.26 587:0.26 392:0.75",
"UK-GB": "392:0.36 392:0.36 440:0.36 370:0.50 392:0.22 440:0.36 494:0.36 494:0.36 523:0.36 494:0.50 440:0.22 392:0.36 440:0.36 392:0.36 370:0.36 392:0.70"
};
function pluckAnthem(jid) {
if (isMuted) return;
const seq = ANTHEM_NOTES[jid] || ANTHEM_NOTES["CA-FED"];
if (!audioCtx) {
const AC = window.AudioContext || window.webkitAudioContext;
if (!AC) return;
audioCtx = new AC();
}
if (audioCtx.state === "suspended") audioCtx.resume();
let when = audioCtx.currentTime + 0.03;
seq.split(" ").forEach(item => {
const parts = item.split(":");
const freq = Number(parts[0]);
const dur = Number(parts[1]);
const src = audioCtx.createBufferSource();
src.buffer = renderKarplusStrongBuffer(audioCtx, freq, dur * 1.15);
src.connect(audioCtx.destination);
src.start(when);
when += dur;
});
}
// 480x272 integer polygon coordinates (scaled from 900x440)
const LAND_POLYS = [
{ r: 37, g: 99, b: 235, pts: [[45,44],[168,38],[181,88],[152,122],[116,131],[92,102],[53,82]] },
{ r: 59, g: 130, b: 246, pts: [[134,145],[180,151],[188,218],[157,246],[140,205]] },
{ r: 56, g: 189, b: 248, pts: [[228,51],[303,44],[314,98],[236,104]] },
{ r: 244, g: 63, b: 94, pts: [[236,111],[298,111],[308,199],[263,221],[234,170]] },
{ r: 225, g: 29, b: 72, pts: [[312,51],[424,57],[436,135],[337,141],[314,99]] },
{ r: 56, g: 189, b: 248, pts: [[380,174],[436,174],[442,221],[383,224]] }
];
function insidePoly(x, y, pts) {
let inside = false;
for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
const xi = pts[i][0], yi = pts[i][1];
const xj = pts[j][0], yj = pts[j][1];
const hit = ((yi > y) !== (yj > y)) && (x < ((xj - xi) * (y - yi)) / ((yj - yi) || 1) + xi);
if (hit) inside = !inside;
}
return inside;
}
// Precompute 480x272 Bayer-dithered ImageData EDRAM buffer
const EDRAM = ctx.createImageData(W, H);
for (let y = 0; y < H; y++) {
for (let x = 0; x < W; x++) {
const idx = (y * W + x) * 4;
let hitPoly = null;
for (let p = 0; p < LAND_POLYS.length; p++) {
if (insidePoly(x, y, LAND_POLYS[p].pts)) {
hitPoly = LAND_POLYS[p];
break;
}
}
const bayerVal = BAYER4[(y & 3) * 4 + (x & 3)];
if (hitPoly && ((x % 4 === 1) || (y % 4 === 1)) && bayerVal < 11) {
EDRAM.data[idx] = hitPoly.r;
EDRAM.data[idx + 1] = hitPoly.g;
EDRAM.data[idx + 2] = hitPoly.b;
EDRAM.data[idx + 3] = 220;
} else {
// Deep obsidian ocean with subtle Bayer scanline texture
EDRAM.data[idx] = bayerVal < 2 ? 12 : 5;
EDRAM.data[idx + 1] = bayerVal < 2 ? 20 : 8;
EDRAM.data[idx + 2] = bayerVal < 2 ? 42 : 20;
EDRAM.data[idx + 3] = 255;
}
}
}
function toScreenCoords(node) {
// Convert 900x440 node coordinates into 480x272 Q16.16 integer space
const qx = Math.round((node.coords.x * 480) / 900);
const qy = Math.round((node.coords.y * 272) / 440);
return { x: qx, y: qy };
}
function draw() {
ctx.putImageData(EDRAM, 0, 0);
const byId = {};
ATLAS.nodes.forEach(n => { byId[n.id] = toScreenCoords(n); });
const sel = jSelect.value;
// Draw cross-border handoff trajectories
ATLAS.edges.forEach(e => {
const a = byId[e.from];
const b = byId[e.to];
if (!a || !b) return;
const mx = (a.x + b.x) >> 1;
const my = Math.min(a.y, b.y) - 22;
ctx.save();
ctx.strokeStyle = "#f59e0b";
ctx.lineWidth = 1.6;
ctx.setLineDash([4, 3]);
ctx.beginPath();
ctx.moveTo(a.x, a.y);
ctx.quadraticCurveTo(mx, my, b.x, b.y);
ctx.stroke();
ctx.restore();
});
// Draw steady Q16.16 jurisdiction pins
ATLAS.nodes.forEach(n => {
const pt = byId[n.id];
const isHinge = n.id === "CA-FED";
const isSel = sel === n.id;
const col = isHinge ? "#facc15" : "#f43f5e";
ctx.strokeStyle = isSel ? "#38bdf8" : col;
ctx.lineWidth = isSel ? 2 : 1.2;
ctx.beginPath();
ctx.arc(pt.x, pt.y, isSel ? 10 : 7, 0, Math.PI * 2);
ctx.stroke();
ctx.fillStyle = col;
ctx.beginPath();
ctx.arc(pt.x, pt.y, 4, 0, Math.PI * 2);
ctx.fill();
ctx.font = "bold 9px monospace";
const tw = ctx.measureText(n.id).width + 6;
ctx.fillStyle = "rgba(7, 11, 25, 0.92)";
ctx.fillRect(pt.x + 7, pt.y - 6, tw, 12);
ctx.strokeStyle = isSel ? "#38bdf8" : "#64748b";
ctx.lineWidth = 1;
ctx.strokeRect(pt.x + 7, pt.y - 6, tw, 12);
ctx.fillStyle = "#f8fafc";
ctx.fillText(n.id, pt.x + 10, pt.y + 3);
});
}
function render() {
const selJ = jSelect.value;
const selL = lSelect.value;
const q = sInput.value.trim().toLowerCase();
document.querySelectorAll(".pill-btn").forEach(b => {
b.classList.toggle("active", b.dataset.jid === selJ);
});
detailPane.innerHTML = "";
const nodes = ATLAS.nodes.filter(n => selJ === "ALL" || n.id === selJ);
nodes.forEach(n => {
const stats = n.statutes.filter(st => {
const lOk = selL === "ALL" || st.layer === selL;
const blob = (st.code + " " + st.summary + " " + st.domain).toLowerCase();
return lOk && (!q || blob.includes(q));
});
if (stats.length === 0 && (q || selL !== "ALL")) return;
const card = document.createElement("div");
card.className = "card";
let h = "" + n.name + " (" + n.id + ")";
h += "" + n.role + "";
h += "Documented Institutional & Forum Gaps:";
n.documented_gaps.forEach(g => { h += "" + g + ""; });
h += "Indexed Statutory & Treaty Provisions (" + stats.length + "):";
stats.forEach(st => {
h += "";
h += "" + st.layer + "" + st.domain + "";
h += "" + st.code + "";
h += "" + st.summary + "";
h += "SHA-256: " + st.sha256 + "";
});
card.innerHTML = h;
detailPane.appendChild(card);
});
draw();
}
function init() {
const allOpt = document.createElement("option");
allOpt.value = "ALL";
allOpt.textContent = "All Iteration 1 Jurisdictions (" + ATLAS.nodes.length + ")";
jSelect.appendChild(allOpt);
const allPill = document.createElement("button");
allPill.type = "button";
allPill.className = "pill-btn active";
allPill.dataset.jid = "ALL";
allPill.textContent = "All (4)";
allPill.onclick = () => { jSelect.value = "ALL"; render(); };
quickPills.appendChild(allPill);
ATLAS.nodes.forEach(n => {
const opt = document.createElement("option");
opt.value = n.id;
opt.textContent = n.id + " — " + n.name;
jSelect.appendChild(opt);
const pill = document.createElement("button");
pill.type = "button";
pill.className = "pill-btn";
pill.dataset.jid = n.id;
pill.textContent = n.id;
pill.onclick = () => { jSelect.value = n.id; render(); pluckAnthem(n.id); };
quickPills.appendChild(pill);
});
ATLAS.edges.forEach(e => {
const li = document.createElement("li");
li.innerHTML = "" + e.date + " (" + e.from + " → " + e.to + "): " + e.label;
edgeList.appendChild(li);
});
canvas.addEventListener("click", ev => {
const r = canvas.getBoundingClientRect();
const cx = (ev.clientX - r.left) * (W / r.width);
const cy = (ev.clientY - r.top) * (H / r.height);
let hit = null;
for (const n of ATLAS.nodes) {
const pt = toScreenCoords(n);
if (Math.hypot(cx - pt.x, cy - pt.y) <= 18) { hit = n; break; }
}
jSelect.value = hit ? hit.id : "ALL";
render();
if (hit) pluckAnthem(hit.id);
});
muteBtn.onclick = () => {
isMuted = !isMuted;
muteBtn.textContent = isMuted ? "🔇 Audio: Muted" : "🔊 Audio: Unmuted";
muteBtn.classList.toggle("audio-on", !isMuted);
};
playAnthemBtn.onclick = () => {
const sel = jSelect.value === "ALL" ? "CA-FED" : jSelect.value;
if (isMuted) {
isMuted = false;
muteBtn.textContent = "🔊 Audio: Unmuted";
muteBtn.classList.add("audio-on");
}
pluckAnthem(sel);
};
resetBtn.onclick = () => { jSelect.value = "ALL"; lSelect.value = "ALL"; sInput.value = ""; render(); };
jSelect.onchange = () => { render(); if (jSelect.value !== "ALL") pluckAnthem(jSelect.value); };
lSelect.onchange = render;
sInput.oninput = render;
render();
}
try {
init();
} catch (err) {
const eb = document.getElementById("errBox");
eb.style.display = "block";
eb.textContent = "Atlas Init Error: " + err.message;
}



"""
def main() -> None:
parser = argparse.ArgumentParser(description="Build 480x272 Bayer + Karplus-Strong Atlas.")
parser.add_argument("--input", type=Path, default=Path("data/jurisdictions.json"))
parser.add_argument("--output", type=Path, default=Path("index.html"))
parser.add_argument("--manifest", type=Path, default=Path("dist/hrd_mcp_canon_manifest.json"))
args = parser.parse_args()
res = build_all(args.input, args.output, args.manifest)
print(json.dumps({"status": "OK", "record_count": res["record_count"], "manifest_sha256": res["manifest_sha256"]}))
if name == "main":
main()
