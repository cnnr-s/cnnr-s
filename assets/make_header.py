"""Builds the light and dark profile header banners (assets/header-*.svg).

To customise: edit NAME / TAGLINE / SUBLINE or the colours in THEMES,
then run:  python assets/make_header.py
"""
from pathlib import Path

NAME = "Connor Symons"
TAGLINE = "Economic Analysis  ·  Data Analysis  ·  Automation &amp; AI"
SUBLINE = "Economics grad  ·  Data Analyst  ·  Windsor, ON  ·  Open to relocating"

THEMES = {
    "dark": {
        "bg1": "#0d1b22", "bg2": "#0f2a2c", "border": "#1f3d40",
        "name": "#e6f4f1", "accent": "#3fd0bd", "muted": "#8fa9a6",
        "grid": "#1d3a3c", "area": "#3fd0bd",
    },
    "light": {
        "bg1": "#f3fbf9", "bg2": "#e3f5f1", "border": "#c5e6df",
        "name": "#0f2a2c", "accent": "#11897a", "muted": "#557370",
        "grid": "#cfe8e2", "area": "#11897a",
    },
}

W, H = 1200, 260
# A gently rising line chart on the right-hand side (purely decorative).
values = [38, 44, 41, 52, 49, 58, 55, 66, 63, 74, 71, 84, 92]
cx0, cx1, cy0, cy1 = 760, 1140, 200, 60


def chart_points():
    lo, hi = min(values), max(values)
    step = (cx1 - cx0) / (len(values) - 1)
    return [
        (cx0 + i * step, cy0 - (v - lo) / (hi - lo) * (cy0 - cy1))
        for i, v in enumerate(values)
    ]


def build(t):
    pts = chart_points()
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f"{cx0},{cy0} " + line + f" {cx1},{cy0}"
    grid = "".join(
        f'<line x1="{cx0}" y1="{y}" x2="{cx1}" y2="{y}" stroke="{t["grid"]}" stroke-width="1"/>'
        for y in (60, 107, 153, 200)
    )
    dots = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{t["bg1"]}" stroke="{t["accent"]}" stroke-width="2"/>'
        for x, y in pts[::3]
    )
    lx, ly = pts[-1]
    font = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME}: economic analysis, data analysis, automation and AI">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t["area"]}" stop-opacity="0.28"/><stop offset="1" stop-color="{t["area"]}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#bg)" stroke="{t["border"]}" stroke-width="2"/>
  <rect x="64" y="70" width="6" height="120" rx="3" fill="{t["accent"]}"/>
  <text x="96" y="122" font-family="{font}" font-size="52" font-weight="700" fill="{t["name"]}">{NAME}</text>
  <text x="98" y="160" font-family="{font}" font-size="22" font-weight="600" fill="{t["accent"]}">{TAGLINE}</text>
  <text x="98" y="190" font-family="{font}" font-size="16" fill="{t["muted"]}">{SUBLINE}</text>
  {grid}
  <polygon points="{area}" fill="url(#fade)"/>
  <polyline points="{line}" fill="none" stroke="{t["accent"]}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  {dots}
  <circle cx="{lx:.1f}" cy="{ly:.1f}" r="6" fill="{t["accent"]}"/>
</svg>
'''


out = Path(__file__).parent
for name, theme in THEMES.items():
    (out / f"header-{name}.svg").write_text(build(theme), encoding="utf-8")
    print("wrote", out / f"header-{name}.svg")
