"""Builds the light and dark profile banners (assets/header-light.svg, assets/header-dark.svg).

Customise the TEXT and THEMES values below, then run:  python assets/make_header.py
"""
from pathlib import Path

# ---- Text -------------------------------------------------------------
NAME = "connor symons"
LINE_1 = "economist by training, analyst by trade."
LINE_2 = "windsor, on  /  open to relocating"

# ---- Colours ----------------------------------------------------------
THEMES = {
    "dark": {
        "paper": "#0d1117",   # matches GitHub's dark background
        "grid": "#1a2129",    # graph-paper lines
        "ink": "#e6edf3",     # name
        "accent": "#6fd8c9",  # pixel mark + first line
        "muted": "#7d8590",   # second line
    },
    "light": {
        "paper": "#fbfaf6",
        "grid": "#e8e6df",
        "ink": "#1f2328",
        "accent": "#16857a",
        "muted": "#6e7781",
    },
}

# ---- Pixel mark (same pattern as the profile picture) ---------------------
# 1 = filled square. Edit the grid to change the mark.
MARK = [
    "11011",
    "00000",
    "01110",
    "10001",
    "01110",
]
CELL = 22

W, H = 1200, 220
FONT = "Consolas, 'SFMono-Regular', Menlo, 'Liberation Mono', monospace"


def build(t):
    grid = "".join(
        f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 1, 20)
    ) + "".join(
        f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H + 1, 20)
    )
    mx, my = 60, (H - CELL * len(MARK)) // 2
    mark = "".join(
        f'<rect x="{mx + c * CELL}" y="{my + r * CELL}" width="{CELL}" height="{CELL}"/>'
        for r, row in enumerate(MARK)
        for c, v in enumerate(row)
        if v == "1"
    )
    tx = mx + CELL * 5 + 50
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Connor Symons: economist by training, analyst by trade">
  <rect width="{W}" height="{H}" fill="{t["paper"]}"/>
  <g stroke="{t["grid"]}" stroke-width="1">{grid}</g>
  <g fill="{t["accent"]}">{mark}</g>
  <text x="{tx}" y="{my + 44}" font-family="{FONT}" font-size="46" font-weight="700" fill="{t["ink"]}">{NAME}</text>
  <text x="{tx + 2}" y="{my + 82}" font-family="{FONT}" font-size="20" fill="{t["accent"]}">{LINE_1}</text>
  <text x="{tx + 2}" y="{my + 108}" font-family="{FONT}" font-size="16" fill="{t["muted"]}">{LINE_2}</text>
</svg>
'''


out = Path(__file__).parent
for name, theme in THEMES.items():
    (out / f"header-{name}.svg").write_text(build(theme), encoding="utf-8")
    print("wrote", out / f"header-{name}.svg")
