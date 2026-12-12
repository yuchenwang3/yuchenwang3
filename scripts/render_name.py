# Usage: python render_name.py eb-garamond-latin-600-normal.woff ../assets
# (font file from the @fontsource/eb-garamond npm package)
"""Render the profile name as outlined SVG paths, so GitHub needs no web font."""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

NAME = "Yuchen (Ean) Wang"
SIZE = 60
INK = {"light": "#1d3b6e", "dark": "#a5c8ff"}


def fmt(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def main(font_path, out_dir):
    font = TTFont(font_path)
    gs, cmap, upm, hmtx = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm, font["hmtx"]
    s = SIZE / upm
    pen, bounds, x = SVGPathPen(gs, ntos=fmt), BoundsPen(gs), 0
    for ch in NAME:
        g = cmap[ord(ch)]
        t = (s, 0, 0, -s, x * s, 0)
        gs[g].draw(TransformPen(pen, t))
        gs[g].draw(TransformPen(bounds, t))
        x += hmtx[g][0]
    x0, y0, x1, y1 = bounds.bounds
    pad = 6
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad + 6
    for theme, ink in INK.items():
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{fmt(w)}" height="{fmt(h)}" viewBox="{fmt(x0 - pad)} {fmt(y0 - pad)} {fmt(w)} {fmt(h)}" role="img" aria-label="{NAME}">
<title>{NAME}</title>
<path d="{pen.getCommands()}" fill="{ink}"/>
</svg>
'''
        open(f"{out_dir}/name-{theme}.svg", "w").write(svg)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
