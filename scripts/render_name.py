# Usage: python render_name.py playfair-display-latin-700-normal.woff ../assets  (font from @fontsource/playfair-display)
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
font=TTFont(sys.argv[1]); out=sys.argv[2]
gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm
hmtx=font['hmtx']
def path(text,size,x0,base):
    pen=SVGPathPen(gs); s=size/upm; x=0
    for ch in text:
        g=cmap.get(ord(ch))
        if g is None: continue
        gs[g].draw(TransformPen(pen,(s,0,0,-s,x0+x*s,base)))
        x+=hmtx[g][0]
    return pen.getCommands(), x*s
name="Yuchen (Ean) Wang"
d,w=path(name,56,4,62)
W=int(w+12); H=84
for theme,(c1,c2,c3) in {"light":("#1f6feb","#8250df","#0e9f8f"),"dark":("#58a6ff","#bc8cff","#3fd6c0")}.items():
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{name}">
<title>{name}</title>
<defs><linearGradient id="g" x1="0" y1="0" x2="{W*2}" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
<stop offset="0" stop-color="{c1}"/><stop offset="0.5" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/>
<animateTransform attributeName="gradientTransform" type="translate" values="0 0;-{W} 0;0 0" dur="8s" repeatCount="indefinite"/>
</linearGradient></defs>
<path d="{d}" fill="url(#g)"/>
</svg>
'''
    open(f"{out}/name-{theme}.svg","w").write(svg)
print(W,H)
