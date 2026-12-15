"""Builds the light and dark profile banners (assets/header-light.svg, assets/header-dark.svg).

Customise the TEXT, THEMES and CURVE values below, then run:  python assets/make_header.py
"""
import math
from pathlib import Path

# ---- Text -------------------------------------------------------------
NAME = "Connor Symons"
KICKER = "ECONOMIC ANALYSIS  ·  DATA  ·  AUTOMATION &amp; AI"
PLACE = "Windsor, Ontario"
CAPTION = "Fig. 1 — Curiosity, indexed (2022 = 100)"

# ---- Colours: warm neutrals with one rust accent ------------------------
THEMES = {
    "light": {"paper": "#f6f2ea", "ink": "#22201c", "soft": "#8a8378",
              "rule": "#d9d2c5", "accent": "#b5532d"},
    "dark":  {"paper": "#171512", "ink": "#efe9dd", "soft": "#958d80",
              "rule": "#3a352e", "accent": "#d9764b"},
}

# ---- The little chart (decorative, not real data) ----------------------
CURVE = [100, 103, 101, 107, 112, 109, 116, 121, 118, 127, 134, 131, 140, 149]

W, H = 1200, 240
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"
CX0, CX1, CY0, CY1 = 790, 1130, 170, 62   # chart box: left, right, bottom, top


def chart():
    lo, hi = min(CURVE), max(CURVE)
    step = (CX1 - CX0) / (len(CURVE) - 1)
    pts = [(CX0 + i * step, CY0 - (v - lo) / (hi - lo) * (CY0 - CY1)) for i, v in enumerate(CURVE)]
    length = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    return pts, length


def build(t):
    pts, length = chart()
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    ex, ey = pts[-1]
    ticks = "".join(
        f'<line x1="{CX0 + i * (CX1 - CX0) / 4:.1f}" y1="{CY0 + 6}" x2="{CX0 + i * (CX1 - CX0) / 4:.1f}" y2="{CY0 + 11}"/>'
        for i in range(5)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Connor Symons: economic analysis, data, automation and AI">
  <rect width="{W}" height="{H}" fill="{t["paper"]}"/>

  <text x="72" y="82" font-family="{SANS}" font-size="13" letter-spacing="2.6" fill="{t["accent"]}">{KICKER}</text>
  <text x="68" y="146" font-family="{SERIF}" font-size="60" fill="{t["ink"]}">{NAME}</text>
  <line x1="72" y1="170" x2="132" y2="170" stroke="{t["accent"]}" stroke-width="2"/>
  <text x="72" y="198" font-family="{SERIF}" font-style="italic" font-size="18" fill="{t["soft"]}">{PLACE}</text>

  <g stroke="{t["rule"]}" stroke-width="1">
    <line x1="{CX0}" y1="{CY0 + 6}" x2="{CX1}" y2="{CY0 + 6}"/>
    <line x1="{CX0}" y1="{CY1 + 22}" x2="{CX1}" y2="{CY1 + 22}" stroke-dasharray="2 4"/>
    {ticks}
  </g>
  <polyline points="{line}" fill="none" stroke="{t["ink"]}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"
            stroke-dasharray="{length:.0f}" stroke-dashoffset="0">
    <animate attributeName="stroke-dashoffset" from="{length:.0f}" to="0" dur="2.6s" begin="0.3s" fill="freeze"
             calcMode="spline" keySplines="0.3 0 0.2 1" keyTimes="0;1"/>
  </polyline>
  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="4.5" fill="{t["accent"]}">
    <animate attributeName="opacity" values="0;0;1" keyTimes="0;0.9;1" dur="2.9s" fill="freeze"/>
  </circle>
  <text x="{CX0}" y="{CY0 + 36}" font-family="{SERIF}" font-style="italic" font-size="14" fill="{t["soft"]}">{CAPTION}</text>
</svg>
'''


out = Path(__file__).parent
for name, theme in THEMES.items():
    (out / f"header-{name}.svg").write_text(build(theme), encoding="utf-8")
    print("wrote", out / f"header-{name}.svg")
