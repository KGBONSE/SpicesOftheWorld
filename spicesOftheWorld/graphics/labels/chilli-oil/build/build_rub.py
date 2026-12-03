"""Chilli Oil Rub: derives the three rub labels from the chilli-oil label HTML
(title becomes "Chilli Oil Rub") and wraps each on a wide-mouth glass jar.

Usage:  python build_rub.py labels   -> writes <region>-rub-label.html
        python build_rub.py jars     -> writes <region>-rub-jar.html (needs <region>-rub-label.png)
Run render_rub.sh to do both plus the PNG rendering.
"""
import base64
import os
import random
import sys
import xml.dom.minidom as _m

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

# region -> (title font-size in the source label, new title size so "Chilli Oil Rub" fits)
REGIONS = {"africa": (150, 104), "eastasia": (124, 88), "southasia": (124, 88)}


def labels():
    for r, (old, new) in REGIONS.items():
        html = open(os.path.join(OUT, f"{r}-label.html"), encoding="utf-8").read()
        assert "Chilli&nbsp;Oil</div>" in html and f".title{{font-size:{old}px" in html, r
        html = html.replace("Chilli&nbsp;Oil</div>", "Chilli&nbsp;Oil&nbsp;Rub</div>")
        html = html.replace(f".title{{font-size:{old}px", f".title{{font-size:{new}px")
        html = html.replace("Chilli Oil with Spices", "Chilli Oil Rub with Spices")
        with open(os.path.join(OUT, f"{r}-rub-label.html"), "w", encoding="utf-8") as f:
            f.write(html)
        print("label written:", f"{r}-rub-label.html")


# Jar geometry (1200x1200 stage) - Kofi's real rub jar (photo 2026-11-23): squat round glass jar,
# rounded shoulders, short flat black screw lid, dark chilli oil packed with seeds, flakes and leaves.
BODY = ("M418 448 C 418 424, 436 412, 470 410 L 730 410 C 764 412, 782 424, 782 448 "
        "C 800 462, 806 480, 806 506 L 806 930 Q 806 968 768 968 L 432 968 Q 394 968 394 930 "
        "L 394 506 C 394 480, 400 462, 418 448 Z")
LW = 300
LH = round(LW / 0.813)
LX = 600 - LW // 2
LY = 540


def jar(region):
    lbl = base64.b64encode(open(os.path.join(OUT, f"{region}-rub-label.png"), "rb").read()).decode()
    random.seed(11)
    bits = ""
    for _ in range(320):  # seeds (fennel/cumin), chilli flakes and leaf bits packed in the oil
        x = random.uniform(396, 804); y = random.uniform(440, 966)
        kind = random.random()
        if kind < .55:    # pale seeds
            rx = random.uniform(5, 9); ry = rx * random.uniform(.3, .45)
            col = random.choice(["#b89a5e", "#a88a4e", "#c9ad70", "#8f7440"])
        elif kind < .9:   # chilli flakes
            rx = random.uniform(3, 8); ry = rx * random.uniform(.5, .9)
            col = random.choice(["#5c0f05", "#7a1608", "#9b2a10", "#3d0a03"])
        else:             # leaf bits
            rx = random.uniform(6, 12); ry = rx * random.uniform(.5, .8)
            col = random.choice(["#3f5a24", "#56722e", "#2f4419"])
        a = random.uniform(-80, 80)
        bits += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.1f}" ry="{ry:.1f}" '
                 f'transform="rotate({a:.0f} {x:.0f} {y:.0f})" fill="{col}" opacity="{random.uniform(.6,.95):.2f}"/>')
    html = f'''<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<title>Fudi People &mdash; Chilli Oil Rub jar ({region})</title>
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  html,body{{width:100%;height:100%}}
  body{{display:flex;align-items:center;justify-content:center;
    background:radial-gradient(circle at 50% 38%, #f7f3ec 0%, #ece3d4 62%, #e0d6c4 100%)}}
  .stage{{position:relative;width:1200px;height:1200px}}
  .stage>*{{position:absolute;left:0;top:0}}
  .label{{width:{LW}px;left:{LX}px;top:{LY}px;z-index:6;border-radius:3px;overflow:hidden;
    box-shadow:0 2px 10px rgba(0,0,0,.35);
    -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%);
            mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%)}}
  .label img{{display:block;width:100%}}
  .curve{{width:{LW}px;height:{LH}px;left:{LX}px;top:{LY}px;z-index:7;pointer-events:none;border-radius:3px;
    background:linear-gradient(90deg,rgba(0,0,0,.32) 0%,rgba(0,0,0,.05) 15%,rgba(255,255,255,.14) 50%,
      rgba(0,0,0,.05) 85%,rgba(0,0,0,.32) 100%)}}
</style></head><body>
<div class="stage">
<svg width="1200" height="1200" viewBox="0 0 1200 1200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="rub" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#1a0703"/><stop offset="0.15" stop-color="#3a1007"/>
      <stop offset="0.4" stop-color="#5a1c0b"/><stop offset="0.55" stop-color="#6b2410"/>
      <stop offset="0.8" stop-color="#3f1308"/><stop offset="1" stop-color="#150502"/>
    </linearGradient>
    <linearGradient id="rubV" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#c0602a" stop-opacity=".35"/>
      <stop offset="0.15" stop-color="#c0602a" stop-opacity="0"/>
      <stop offset="0.85" stop-color="#000" stop-opacity="0"/>
      <stop offset="1" stop-color="#000" stop-opacity=".45"/>
    </linearGradient>
    <linearGradient id="glassEdge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".0"/>
      <stop offset="0.02" stop-color="#ffffff" stop-opacity=".7"/>
      <stop offset="0.06" stop-color="#ffffff" stop-opacity=".0"/>
      <stop offset="0.92" stop-color="#000000" stop-opacity=".0"/>
      <stop offset="0.98" stop-color="#ffffff" stop-opacity=".35"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity=".0"/>
    </linearGradient>
    <linearGradient id="lid" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#050505"/><stop offset=".2" stop-color="#1c1c1c"/>
      <stop offset=".45" stop-color="#2e2e2e"/><stop offset=".7" stop-color="#151515"/>
      <stop offset="1" stop-color="#030303"/>
    </linearGradient>
    <clipPath id="bodyclip"><path d="{BODY}"/></clipPath>
  </defs>

  <ellipse cx="600" cy="986" rx="250" ry="24" fill="rgba(50,30,10,.25)"/>

  <g clip-path="url(#bodyclip)">
    <rect x="380" y="400" width="440" height="580" fill="url(#rub)"/>
    <rect x="380" y="400" width="440" height="580" fill="url(#rubV)"/>
    {bits}
    <rect x="380" y="400" width="440" height="30" fill="#e9e0d0" opacity=".35"/>
  </g>

  <path d="{BODY}" fill="url(#glassEdge)"/>
  <path d="{BODY}" fill="none" stroke="rgba(255,255,255,.45)" stroke-width="1.5"/>
  <g clip-path="url(#bodyclip)">
    <path d="M428 470 C 414 620, 414 820, 428 950" stroke="rgba(255,255,255,.75)" stroke-width="10" fill="none" stroke-linecap="round"/>
    <path d="M444 476 C 434 620, 434 820, 444 946" stroke="rgba(255,255,255,.25)" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M776 480 C 788 640, 788 820, 774 946" stroke="rgba(255,255,255,.25)" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M440 452 C 520 430, 680 430, 760 452" stroke="rgba(255,255,255,.35)" stroke-width="4" fill="none"/>
  </g>

  <!-- lid: short, flat, glossy black -->
  <rect x="414" y="352" width="372" height="66" rx="12" fill="url(#lid)"/>
  <rect x="420" y="356" width="360" height="12" rx="6" fill="rgba(255,255,255,.18)"/>
  <rect x="414" y="406" width="372" height="12" rx="6" fill="rgba(0,0,0,.5)"/>
  <rect x="414" y="352" width="372" height="66" rx="12" fill="none" stroke="rgba(0,0,0,.6)" stroke-width="1.5"/>
</svg>
<div class="label"><img src="data:image/png;base64,{lbl}" alt="Chilli Oil Rub label"/></div>
<div class="curve"></div>
</div>
</body></html>'''
    _m.parseString(html[html.index("<svg"):html.index("</svg>") + 6])
    with open(os.path.join(OUT, f"{region}-rub-jar.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("jar written:", f"{region}-rub-jar.html")


if __name__ == "__main__":
    if (sys.argv[1:] or [""])[0] == "labels":
        labels()
    elif (sys.argv[1:] or [""])[0] == "jars":
        for r in REGIONS:
            jar(r)
    else:
        sys.exit(__doc__)
