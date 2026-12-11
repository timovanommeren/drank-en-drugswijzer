import io, math
from PIL import Image
# Bron van de emoji: npm install fluentui-emoji  (map node_modules/fluentui-emoji/icons/flat)
import re, cairosvg
from pathlib import Path
SRC = Path('/home/claude/icons/node_modules/fluentui-emoji/icons/flat')
OUT = Path('/home/claude/icons/out')
TEAL, INK, RED, GREEN, PAPER = '#0d6b6a', '#15212a', '#c8322b', '#2c7a4b', '#f3f5f4'

def emoji(name, x, y, size, rot=0, flip=False, recolor=None):
    s = (SRC / f'{name}.svg').read_text()
    for a, b in (recolor or {}).items(): s = s.replace(a, b)
    inner = re.sub(r'^<svg[^>]*>|</svg>\s*$', '', s.strip())
    k = size / 32
    tf = f'translate({x},{y}) rotate({rot},{size/2},{size/2}) scale({-k if flip else k},{k})' + (' translate(-32,0)' if flip else '')
    return f'<g transform="{tf}">{inner}</g>'

def save(slug, body, bg=None):
    bgsvg = {'teal': f'<rect width="512" height="512" rx="112" fill="{TEAL}"/>',
             'paper': f'<rect width="512" height="512" rx="112" fill="{PAPER}"/>', None: ''}[bg]
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">{bgsvg}{body}</svg>'
    (OUT / f'{slug}.svg').write_text(svg)
    for px in (512, 64, 32): cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUT / f'{slug}-{px}.png'), output_width=px, output_height=px)

# 1 Wijzende hand: de wijzer wijst naar bier en pil
save('01-wijzende-hand', emoji('backhand-index-pointing-right-default', 20, 150, 230) +
     emoji('beer-mug', 270, 70, 190, rot=-8) + emoji('pill', 300, 270, 170, rot=20), bg='paper')

# 2 Kompas met middelen op de windstreken
save('02-kompas', emoji('compass', 136, 136, 240) +
     emoji('beer-mug', 196, 0, 120) + emoji('pill', 392, 196, 120) + emoji('cigarette', 196, 392, 120) + emoji('herb', 0, 196, 120), bg='paper')

# 3 Meter van verbod (rood) naar vrij (groen), naald richting bier
import math
def arc(r0, r1, a0, a1, col):
    p = lambda r, a: (256 + r*math.cos(math.radians(a)), 330 - r*math.sin(math.radians(a)))
    (x0,y0),(x1,y1),(x2,y2),(x3,y3) = p(r1,a0),p(r1,a1),p(r0,a1),p(r0,a0)
    return f'<path d="M{x0:.1f},{y0:.1f} A{r1},{r1} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r0},{r0} 0 0 0 {x3:.1f},{y3:.1f}Z" fill="{col}"/>'
cols = ['#c8322b','#e07a2e','#e8b931','#8db63c','#2c7a4b']
gauge = ''.join(arc(150, 215, 180-36*i-1, 180-36*(i+1)+1, c) for i, c in enumerate(cols))
needle = f'<g transform="rotate(-35 256 330)"><path d="M248,330 L256,150 L264,330Z" fill="{INK}"/></g><circle cx="256" cy="330" r="26" fill="{INK}"/>'
save('03-meter', gauge + needle + emoji('prohibited', 40, 370, 100) + emoji('beer-mug', 372, 364, 104) + emoji('pill', 206, 390, 100, rot=10), bg='paper')

# 4 Proost: bierpul tikt aan tegen een pil
save('04-proost', emoji('beer-mug', 40, 120, 250, rot=-18) + emoji('pill', 250, 130, 230, rot=35) +
     ''.join(f'<path d="M{x},{y} l{dx},{dy}" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>' for x,y,dx,dy in [(256,96,0,-50),(206,110,-26,-40),(306,110,26,-40)]), bg='paper')

# 5 Stembus: bier en pil vallen in de stembus
save('05-stembus', emoji('ballot-box-with-ballot', 96, 180, 320) + emoji('beer-mug', 120, 10, 150, rot=-15) + emoji('pill', 270, 40, 130, rot=30), bg='paper')

# 6 Rood potlood: vakje met bier, rood ingekleurd zoals op het stembiljet
box = f'<rect x="70" y="120" width="250" height="250" rx="18" fill="#fff" stroke="{INK}" stroke-width="16"/>'
save('06-rood-potlood', box + emoji('beer-mug', 105, 150, 180) +
     f'<circle cx="195" cy="245" r="128" fill="none" stroke="{RED}" stroke-width="18" opacity=".9"/>' +
     emoji('pencil', 250, 190, 230, recolor={'#ff822d': RED}), bg='paper')

# 7 Weegschaal: bier tegen pil (dubbele maat)
save('07-weegschaal', emoji('balance-scale', 56, 90, 400) + emoji('beer-mug', 72, 236, 120) + emoji('pill', 330, 262, 110, rot=15), bg='paper')

# 8 Van verbod tot vrij: verbodsbord dat half wegvalt
save('08-verbod-tot-vrij', f'<defs><clipPath id="l"><rect width="256" height="512"/></clipPath></defs>' +
     f'<g clip-path="url(#l)">{emoji("prohibited", 56, 56, 400)}</g>' + emoji('pill', 108, 170, 170, rot=25) + emoji('beer-mug', 270, 150, 200, rot=8), bg='paper')

# 9 App-icoon: hand-wijzer op petrol
save('09-hand-petrol', emoji('index-pointing-up-default', 140, 40, 230) + emoji('beer-mug', 60, 270, 190, rot=-10) + emoji('pill', 280, 280, 170, rot=25), bg='teal')
print(sorted(p.name for p in OUT.glob('*.svg')))

# ---------- Ronde 2 ----------
# 3a Meter: roken bij streng (rood), pil in het midden, bier bij vrij (groen)
save('03a-meter', gauge + needle + emoji('cigarette', 30, 368, 110) + emoji('pill', 203, 380, 106, rot=10) + emoji('beer-mug', 372, 364, 108), bg='paper')
# 3b Meter: de middelen rond de boog, naald wijst
gauge_b = ''.join(arc(120, 175, 180-36*i-1, 180-36*(i+1)+1, c) for i, c in enumerate(cols))
needle_b = f'<g transform="rotate(-20 256 330)"><path d="M249,330 L256,175 L263,330Z" fill="{INK}"/></g><circle cx="256" cy="330" r="22" fill="{INK}"/>'
save('03b-meter-rond', gauge_b + needle_b + emoji('cigarette', 8, 168, 96, rot=-20) + emoji('pill', 210, 50, 92, rot=20) + emoji('beer-mug', 410, 168, 92, rot=8) +
     f'<text x="88" y="420" font-family="Archivo, Arial, sans-serif" font-weight="800" font-size="34" fill="{RED}">verbod</text><text x="350" y="420" font-family="Archivo, Arial, sans-serif" font-weight="800" font-size="34" fill="{GREEN}">vrij</text>', bg='paper')

# 6a Rood potlood: vakje met bier en pil, rood omcirkeld
box = f'<rect x="56" y="110" width="290" height="250" rx="18" fill="#fff" stroke="{INK}" stroke-width="16"/>'
save('06a-potlood-bier-pil', box + emoji('beer-mug', 76, 150, 160, rot=-8) + emoji('pill', 190, 190, 140, rot=30) +
     f'<ellipse cx="201" cy="240" rx="150" ry="128" fill="none" stroke="{RED}" stroke-width="18" opacity=".9"/>' +
     emoji('pencil', 260, 200, 230, recolor={'#ff822d': RED}), bg='paper')
# 6b Stembiljet: drie rijen (tabak, drugs, alcohol) met vakjes, rood potlood kleurt in
rows = ''
for i, name in enumerate(['cigarette', 'pill', 'beer-mug']):
    y = 96 + i*110
    fill = RED if i == 1 else '#fff'
    rows += f'<rect x="96" y="{y+14}" width="62" height="62" rx="10" fill="{fill}" stroke="{INK}" stroke-width="10"/>' + emoji(name, 186, y, 90) + f'<rect x="296" y="{y+40}" width="80" height="12" rx="6" fill="#c9d1cf"/>'
paper = f'<rect x="60" y="60" width="360" height="390" rx="16" fill="#fff" stroke="{INK}" stroke-width="12"/>'
save('06b-stembiljet', paper + rows + emoji('pencil', 300, 250, 200, recolor={'#ff822d': RED}), bg='paper')
RAMP = ['#0b4f4e', '#16797a', '#3a9e9a', '#7cc3bb', '#bfe3dc']   # neutraal: één tint, van donker naar licht
def content_box(name, rot=0):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">{emoji(name, 0, 0, 256, rot=rot)}</svg>'
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=256, output_height=256)))
    return [v/256 for v in im.getbbox()]  # fracties van het vak
def placed(name, cx, cy, h, rot=0):
    """Zet een emoji zo dat het zichtbare deel op (cx, cy) gecentreerd is en h hoog is."""
    x0, y0, x1, y1 = content_box(name, rot); size = h / (y1 - y0)
    return emoji(name, cx - size*(x0+x1)/2, cy - size*(y0+y1)/2, size, rot=rot)
def fitted(name, cx, cy, w, h, rot=0):
    """Zet een emoji zo groot mogelijk in een vak van w×h, met het zichtbare deel gecentreerd."""
    x0, y0, x1, y1 = content_box(name, rot); size = min(w/(x1-x0), h/(y1-y0))
    return emoji(name, cx - size*(x0+x1)/2, cy - size*(y0+y1)/2, size, rot=rot)
def arc_at(cx, cy, r0, r1, a0, a1, col):
    p = lambda r, a: (cx + r*math.cos(math.radians(a)), cy - r*math.sin(math.radians(a)))
    (x0,y0),(x1,y1),(x2,y2),(x3,y3) = p(r1,a0),p(r1,a1),p(r0,a1),p(r0,a0)
    return f'<path d="M{x0:.1f},{y0:.1f} A{r1},{r1} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r0},{r0} 0 0 0 {x3:.1f},{y3:.1f}Z" fill="{col}"/>'
def needle_at(cx, cy, length, w, hub, ang=90):
    return f'<g transform="rotate({90-ang} {cx} {cy})"><path d="M{cx-w},{cy} L{cx},{cy-length} L{cx+w},{cy}Z" fill="{INK}"/></g><circle cx="{cx}" cy="{cy}" r="{hub}" fill="{INK}"/>'

# ---- 3a: favicon/logo voor de stemhulp ----
g = ''.join(arc_at(256, 300, 140, 205, 180-36*i-1.2, 180-36*(i+1)+1.2, c) for i, c in enumerate(RAMP))
row = fitted('pill', 116, 414, 118, 78, rot=45) + fitted('cigarette', 256, 414, 118, 78) + fitted('beer-mug', 396, 414, 118, 78)
save('3a-final', g + needle_at(256, 300, 165, 9, 26) + row, bg='paper')

# ---- 3b: groot, voor rapport en uitnodiging ----
W, H, cx, cy, r0, r1 = 1600, 1100, 800, 700, 300, 500
labels = ['verbod', 'medisch', 'speciaalzaak', 'supermarkt', 'vrij']
icons = [('locked', 0), ('stethoscope', 0), ('convenience-store', 0), ('shopping-cart', 0), ('unlocked', 0)]
parts, defs = [], []
for i, (c, lab) in enumerate(zip(RAMP, labels)):
    a0, a1 = 180-36*i, 180-36*(i+1); mid = (a0+a1)/2
    parts.append(arc_at(cx, cy, r0, r1, a0-0.8, a1+0.8, c))
    rm = (r0+r1)/2 - 12; p = lambda a: (cx + rm*math.cos(math.radians(a)), cy - rm*math.sin(math.radians(a)))
    (sx, sy), (ex, ey) = p(a0-2), p(a1+2)
    defs.append(f'<path id="t{i}" d="M{sx:.1f},{sy:.1f} A{rm},{rm} 0 0 1 {ex:.1f},{ey:.1f}"/>')
    tcol = '#ffffff' if i < 3 else INK
    parts.append(f'<text font-family="Archivo, Arial Narrow, Arial, sans-serif" font-weight="800" font-size="31" fill="{tcol}" text-anchor="middle"><textPath href="#t{i}" startOffset="50%">{lab}</textPath></text>')
    ri = r1 + 85; ix, iy = cx + ri*math.cos(math.radians(mid)), cy - ri*math.sin(math.radians(mid))
    parts.append(placed(icons[i][0], ix, iy, 96))
body = f'<defs>{"".join(defs)}</defs>' + ''.join(parts) + needle_at(cx, cy, 330, 14, 40)
body += fitted('pill', 620, 850, 150, 100, rot=45) + fitted('cigarette', 800, 850, 150, 100) + fitted('beer-mug', 980, 850, 150, 100)
F = 'font-family="Archivo, Arial, sans-serif" font-weight="800" font-size="64"'
body += f'<text x="1010" y="1030" text-anchor="end" {F} fill="{INK}">DRANK-EN-DRUGS</text><text x="1010" y="1030" {F} fill="{TEAL}">WIJZER</text>'
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{body}</svg>'
(OUT/'3b-rapport.svg').write_text(svg)
cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUT/'3b-rapport.png'), output_width=W, output_height=H)
# Compact: alleen de meter, strak bijgesneden, dikkere boog, geen achtergrondvlak
cx, cy, r0, r1 = 256, 330, 120, 250
g = ''.join(arc_at(cx, cy, r0, r1, 180-36*i-1.5, 180-36*(i+1)+1.5, c) for i, c in enumerate(RAMP))
body = g + needle_at(cx, cy, 215, 16, 42)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 60 512 300">{body}</svg>'
(OUT/'3a-compact.svg').write_text(svg)
# favicon: vierkant, meter iets omhoog
fav = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="96" fill="#ffffff"/><g transform="translate(0,40)">{body}</g></svg>'
(OUT/'3a-favicon.svg').write_text(fav)
for n,s,w,h in [('3a-compact',svg,512*2,300*2),('3a-favicon',fav,512,512)]:
    cairosvg.svg2png(bytestring=s.encode(), write_to=str(OUT/f'{n}.png'), output_width=w, output_height=h)
for px in (32,16): cairosvg.svg2png(bytestring=fav.encode(), write_to=str(OUT/f'3a-favicon-{px}.png'), output_width=px, output_height=px)
