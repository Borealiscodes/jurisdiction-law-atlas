#!/usr/bin/env python3
from __future__ import annotations
import hashlib, html, json
from pathlib import Path

raw = json.loads(Path("data/jurisdictions.json").read_text(encoding="utf-8"))
nodes = raw.get("nodes", [])
edges = raw.get("edges", [])

records = []
for n in nodes:
    jid = n.get("id", "")
    for st in n.get("statutes", []):
        canon = json.dumps(
            {"jurisdiction_id": jid, "code": st.get("code"), "layer": st.get("layer"), "domain": st.get("domain"), "summary": st.get("summary")},
            sort_keys=True, ensure_ascii=False,
        )
        digest = hashlib.sha256(canon.encode("utf-8")).hexdigest()
        st["sha256"] = digest
        records.append({"record_id": f"{jid}:{st.get('code')}", "sha256": digest})

root_hash = hashlib.sha256(json.dumps(records, sort_keys=True).encode("utf-8")).hexdigest()

# Build stippled dot-matrix SVG circles (HRF Tyranny Tracker aesthetic, zero JS required)
polys = [
    ("#2563eb", [(45,45),(168,38),(181,88),(152,122),(116,131),(92,102),(53,82)]),
    ("#3b82f6", [(134,145),(180,151),(188,218),(157,246),(140,205)]),
    ("#38bdf8", [(228,51),(303,45),(314,98),(236,104)]),
    ("#f43f5e", [(236,111),(298,111),(308,199),(263,221),(234,170)]),
    ("#e11d48", [(312,51),(424,57),(436,135),(337,141),(314,99)]),
    ("#38bdf8", [(380,174),(436,174),(442,221),(383,224)]),
]

def in_poly(x: int, y: int, pts: list[tuple[int, int]]) -> bool:
    inside = False
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / ((yj - yi) or 1) + xi):
            inside = not inside
        j = i
    return inside

svg_dots = []
for y in range(24, 256, 6):
    for x in range(28, 456, 6):
        for col, pts in polys:
            if in_poly(x, y, pts):
                svg_dots.append(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{col}" opacity="0.82"/>')
                break

node_pos = {}
for n in nodes:
    nx = round((n["coords"]["x"] * 480) / 900)
    ny = round((n["coords"]["y"] * 272) / 440)
    node_pos[n["id"]] = (nx, ny)

svg_edges = []
for e in edges:
    if e["from"] in node_pos and e["to"] in node_pos:
        x1, y1 = node_pos[e["from"]]
        x2, y2 = node_pos[e["to"]]
        mx, my = (x1 + x2) // 2, min(y1, y2) - 24
        svg_edges.append(f'<path d="M{x1},{y1} Q{mx},{my} {x2},{y2}" fill="none" stroke="#f59e0b" stroke-width="1.6" stroke-dasharray="4,3"/>')

svg_pins = []
for n in nodes:
    jid = n["id"]
    px, py = node_pos[jid]
    col = "#facc15" if jid == "CA-FED" else "#f43f5e"
    slug = jid.lower()
    svg_pins.append(
        f'<g class="pin pin-{slug}">'
        f'<circle cx="{px}" cy="{py}" r="8" fill="none" stroke="{col}" stroke-width="1.4"/>'
        f'<circle cx="{px}" cy="{py}" r="4" fill="{col}"/>'
        f'<rect x="{px+7}" y="{py-7}" width="{len(jid)*6+8}" height="13" rx="2" fill="#070b19" stroke="#64748b" stroke-width="0.8"/>'
        f'<text x="{px+11}" y="{py+2.5}" fill="#f8fafc" font-family="monospace" font-size="9" font-weight="bold">{html.escape(jid)}</text>'
        f'</g>'
    )

edge_items = "\n".join(
    f'<li><strong>{html.escape(e["date"])} ({html.escape(e["from"])} → {html.escape(e["to"])}):</strong> {html.escape(e["label"])}</li>'
    for e in edges
)

cards_html = []
for n in nodes:
    jid = n["id"]
    slug = jid.lower()
    gaps = "\n".join(f'<div class="gap-box">{html.escape(g)}</div>' for g in n.get("documented_gaps", []))
    stats = []
    for st in n.get("statutes", []):
        stats.append(
            f'<div class="stat-item">'
            f'<span class="tag">{html.escape(st["layer"])}</span>'
            f'<span class="tag domain">{html.escape(st["domain"])}</span>'
            f'<div class="stat-code">{html.escape(st["code"])}</div>'
            f'<div class="stat-sum">{html.escape(st["summary"])}</div>'
            f'<div class="sha">SHA-256: {html.escape(st["sha256"])}</div>'
            f'</div>'
        )
    cards_html.append(
        f'<section class="card j-card card-{slug}">'
        f'<h2>{html.escape(n["name"])} ({html.escape(jid)})</h2>'
        f'<div class="role">{html.escape(n["role"])}</div>'
        f'<strong>Documented Institutional &amp; Forum Gaps:</strong>'
        f'{gaps}'
        f'<div style="margin-top:12px;"><strong>Indexed Statutory &amp; Treaty Provisions ({len(stats)}):</strong></div>'
        f'{"".join(stats)}'
        f'</section>'
    )

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Jurisdiction Law Atlas — Iteration 1 (Pure HTML/CSS + Optional KS-DSP)</title>
<style>
  :root {{ --bg:#070b19; --panel:#0e162e; --border:#1e2d52; --text:#f8fafc; --muted:#94a3b8; --cyan:#38bdf8; --amber:#facc15; --crimson:#f43f5e; --ok:#34d399; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,sans-serif; background:var(--bg); color:var(--text); line-height:1.5; }}
  .banner {{ background:#2a1205; border-bottom:2px solid #f59e0b; padding:10px 16px; font-size:0.85rem; }}
  header {{ padding:12px 16px; border-bottom:1px solid var(--border); }}
  h1 {{ margin:0; font-size:1.15rem; }}
  .sub {{ color:var(--muted); font-size:0.82rem; margin-top:2px; }}
  .radio-hide {{ position:absolute; opacity:0; pointer-events:none; }}
  .toolbar {{ padding:10px 16px; background:var(--panel); border-bottom:1px solid var(--border); display:flex; flex-wrap:wrap; gap:8px; align-items:center; }}
  .btn {{ display:inline-block; background:#1e293b; border:1px solid #334155; color:#f8fafc; padding:7px 12px; border-radius:999px; font-size:0.85rem; cursor:pointer; user-select:none; }}
  .btn:hover {{ border-color:var(--cyan); }}
  #tab-all:checked ~ .toolbar label[for="tab-all"],
  #tab-us-ct:checked ~ .toolbar label[for="tab-us-ct"],
  #tab-ca-fed:checked ~ .toolbar label[for="tab-ca-fed"],
  #tab-us-dc:checked ~ .toolbar label[for="tab-us-dc"],
  #tab-uk-gb:checked ~ .toolbar label[for="tab-uk-gb"] {{
    background:#0284c7; border-color:#38bdf8; font-weight:bold;
  }}
  #tab-us-ct:checked ~ .layout .j-card:not(.card-us-ct),
  #tab-ca-fed:checked ~ .layout .j-card:not(.card-ca-fed),
  #tab-us-dc:checked ~ .layout .j-card:not(.card-us-dc),
  #tab-uk-gb:checked ~ .layout .j-card:not(.card-uk-gb) {{
    display:none;
  }}
  #tab-us-ct:checked ~ .layout .pin-us-ct circle:first-child,
  #tab-ca-fed:checked ~ .layout .pin-ca-fed circle:first-child,
  #tab-us-dc:checked ~ .layout .pin-us-dc circle:first-child,
  #tab-uk-gb:checked ~ .layout .pin-uk-gb circle:first-child {{
    stroke:#38bdf8; stroke-width:2.5;
  }}
  .layout {{ display:grid; grid-template-columns:1.15fr 1fr; }}
  @media (max-width:900px) {{ .layout {{ grid-template-columns:1fr; }} }}
  .map-pane {{ padding:14px; border-right:1px solid var(--border); display:flex; flex-direction:column; gap:10px; }}
  svg {{ width:100%; height:auto; background:#050814; border:1px solid var(--border); border-radius:6px; display:block; }}
  .legend {{ display:flex; flex-wrap:wrap; gap:12px; font-size:0.8rem; color:var(--muted); }}
  .swatch {{ display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:5px; vertical-align:middle; }}
  .detail-pane {{ padding:14px 16px; }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:6px; padding:12px 14px; margin-bottom:12px; }}
  .card h2 {{ margin:0 0 4px 0; font-size:1.06rem; }}
  .role {{ color:var(--cyan); font-size:0.84rem; margin-bottom:10px; }}
  .tag {{ display:inline-block; font-size:0.74rem; padding:2px 7px; border-radius:999px; background:#0284c7; color:#fff; margin-right:6px; }}
  .tag.domain {{ background:#334155; }}
  .gap-box {{ border-left:3px solid var(--crimson); padding-left:10px; margin:8px 0; color:#fecdd3; font-size:0.88rem; }}
  .stat-item {{ border-top:1px solid var(--border); padding-top:8px; margin-top:8px; }}
  .stat-code {{ font-weight:bold; margin-top:4px; }}
  .stat-sum {{ font-size:0.88rem; margin-top:2px; }}
  .sha {{ font-family:monospace; font-size:0.72rem; color:var(--muted); word-break:break-all; margin-top:6px; }}
  .audio-bar {{ display:flex; flex-wrap:wrap; gap:6px; align-items:center; margin-left:auto; }}
  .audio-on {{ border-color:var(--ok) !important; color:var(--ok) !important; }}
</style>
</head>
<body>
  <div class="banner"><strong>⚠️ VISUALIZATION &amp; ARCHIVAL ORGANIZATION TOOL ONLY — NOT LEGAL ADVICE:</strong> Currently maintained for personal research organization; jurisdictions are limited to the active nexus hinge and do not constitute legal advice or a judicial determination.</div>
  <header>
    <h1>🗺️ Jurisdiction Law Atlas — Iteration 1: The Canadian Nexus Hinge</h1>
    <div class="sub">Pure HTML/CSS Dot-Matrix SVG Atlas · Manifest SHA-256: {root_hash[:16]}... · Optional Karplus-Strong Audio (Muted by Default)</div>
  </header>

  <input class="radio-hide" type="radio" name="jur" id="tab-all" checked>
  <input class="radio-hide" type="radio" name="jur" id="tab-us-ct">
  <input class="radio-hide" type="radio" name="jur" id="tab-ca-fed">
  <input class="radio-hide" type="radio" name="jur" id="tab-us-dc">
  <input class="radio-hide" type="radio" name="jur" id="tab-uk-gb">

  <div class="toolbar">
    <label class="btn" for="tab-all">All Jurisdictions (4)</label>
    <label class="btn" for="tab-us-ct">🇺🇸 US-CT (Connecticut)</label>
    <label class="btn" for="tab-ca-fed">🇨🇦 CA-FED (Canada Hinge)</label>
    <label class="btn" for="tab-us-dc">🇺🇸 US-DC (Federal)</label>
    <label class="btn" for="tab-uk-gb">🇬🇧 UK-GB (United Kingdom)</label>
    <div class="audio-bar">
      <button class="btn" id="muteBtn" type="button">🔇 Audio: Muted</button>
      <button class="btn" id="anthemBtn" type="button">🎵 Pluck Anthem</button>
    </div>
  </div>

  <div class="layout">
    <div class="map-pane">

{"".join(svg_dots)}
{"".join(svg_edges)}
{"".join(svg_pins)}


Nominal Democratic Backdrop
Originating Cross-Border Hinge (CA-FED)
Forum Capture / Jus Cogens Drift Node
Cross-Border Handoff Trajectory


Cross-Border Nexus Handoff Edges (Iteration 1)
{edge_items}
{"".join(cards_html)}

let muted = true, ac = null, lfsr = 0xACE1;
function nextNoise() {{
const b = ((lfsr >> 0) ^ (lfsr >> 2) ^ (lfsr >> 3) ^ (lfsr >> 5)) & 1;
lfsr = (lfsr >> 1) | (b << 15);
return (lfsr & 1) ? 16384 : -16384;
}}
function ksBuf(ctx, freq, sec) {{
const sr = ctx.sampleRate, len = Math.floor(sr * sec), per = Math.max(2, Math.floor(sr / freq));
const ring = new Int32Array(per);
for (let i = 0; i < per; i++) ring.set(Int32Array.of(nextNoise()), i);
const buf = ctx.createBuffer(1, len, sr), out = buf.getChannelData(0);
let idx = 0;
for (let n = 0; n < len; n++) {{
const nxt = (idx + 1) % per;
ring.set(Int32Array.of((((ring.at(idx) + ring.at(nxt)) >> 1) * 253) >> 8), idx);
out.set(Float32Array.of((ring.at(idx) / 32768.0) * 0.28), n);
idx = nxt;
}}
return buf;
}}
const SONGS = new Map(Array.of(
Array.of("tab-us-ct", "392:0.24 330:0.24 262:0.38 330:0.38 392:0.38 523:0.65"),
Array.of("tab-us-dc", "392:0.24 330:0.24 262:0.38 330:0.38 392:0.38 523:0.65"),
Array.of("tab-ca-fed", "440:0.45 523:0.26 523:0.45 349:0.65 392:0.26 440:0.26 466:0.26 523:0.26 587:0.26 392:0.75"),
Array.of("tab-uk-gb", "392:0.36 392:0.36 440:0.36 370:0.50 392:0.22 440:0.36 494:0.36 494:0.36 523:0.36 494:0.50 440:0.22 392:0.36")
));
function pluckSelected() {{
if (muted) return;
const checked = document.querySelector('input[name="jur"]:checked');
const key = checked ? checked.id : "tab-ca-fed";
const seq = SONGS.get(key) || SONGS.get("tab-ca-fed");
if (!ac) {{ const C = window.AudioContext || window.webkitAudioContext; if (!C) return; ac = new C(); }}
if (ac.state === "suspended") ac.resume();
let t = ac.currentTime + 0.03;
seq.split(" ").forEach(tok => {{
const p = tok.split(":"), s = ac.createBufferSource();
s.buffer = ksBuf(ac, Number(p.at(0)), Number(p.at(1)) * 1.15);
s.connect(ac.destination); s.start(t); t += Number(p.at(1));
}});
}}
document.getElementById("muteBtn").onclick = function() {{
muted = !muted;
this.textContent = muted ? "🔇 Audio: Muted" : "🔊 Audio: Unmuted";
this.classList.toggle("audio-on", !muted);
}};
document.getElementById("anthemBtn").onclick = function() {{
if (muted) {{
muted = false;
const mb = document.getElementById("muteBtn");
mb.textContent = "🔊 Audio: Unmuted";
mb.classList.add("audio-on");
}}
pluckSelected();
}};



"""
Path("index.html").write_text(page, encoding="utf-8")
print("WROTE PURE HTML/CSS index.html OK, bytes:", Path("index.html").stat().st_size)
