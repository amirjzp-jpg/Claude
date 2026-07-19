# -*- coding: utf-8 -*-
"""Generate Pawgato infographic slide 2 (HTML with inline isometric SVG)."""
import math, sys

# ---------- palette ----------
INK   = "#111111"
BG    = "#F4F4F3"
RED   = "#E4032E"
SHELF = "#E4E4E1"
TAN   = "#C9B79C"
TEAL  = "#8FA5A3"
WGRAY = "#CFC9BC"
CLAY  = "#C08B72"
GRAY_TXT  = "#8B8B86"
GRAY_SUPP = "#77776F"

FRAME_SW = 3.0
PROD_SW  = 1.9
THIN_SW  = 1.5

K, S = 0.89, 0.45   # isometric axes (~26.8 deg)

def darken(hexcol, f):
    r = int(hexcol[1:3],16); g = int(hexcol[3:5],16); b = int(hexcol[5:7],16)
    return "#%02x%02x%02x" % (int(r*f), int(g*f), int(b*f))

def P(x, y, z):
    return ((x - y) * K, (x + y) * S - z)

def fmt(pts):
    return " ".join("%.2f,%.2f" % p for p in pts)

svg = []

def poly(pts, fill, sw=PROD_SW, stroke=INK):
    svg.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="%.2f" stroke-linejoin="round"/>' % (fmt(pts), fill, stroke, sw))

def line(p1, p2, sw=THIN_SW, stroke=INK):
    svg.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.2f" stroke-linecap="round"/>' % (p1[0],p1[1],p2[0],p2[1],stroke,sw))

def box(x, y, z, w, d, h, fill, sw=PROD_SW, top_fill=None, side_fill=None):
    tf = top_fill or fill
    sf = side_fill or darken(fill, 0.93)
    poly([P(x,y,z+h), P(x+w,y,z+h), P(x+w,y+d,z+h), P(x,y+d,z+h)], tf, sw)      # top
    poly([P(x,y+d,z), P(x+w,y+d,z), P(x+w,y+d,z+h), P(x,y+d,z+h)], fill, sw)    # front-left
    poly([P(x+w,y,z), P(x+w,y+d,z), P(x+w,y+d,z+h), P(x+w,y,z+h)], sf, sw)      # right

def bag(x, y, z, w, d, h, fill, sw=PROD_SW):
    box(x, y, z, w, d, h, fill, sw)
    a = P(x + w*0.5, y + d*0.10, z + h)
    b = P(x + w*0.5, y + d*0.90, z + h)
    line(a, b, sw*0.7)

def cyl(cx, cy, z, r, h, fill, sw=PROD_SW):
    rx = r * math.sqrt(2) * K
    ry = r * math.sqrt(2) * S
    bx, by = P(cx, cy, z)
    tx, ty = P(cx, cy, z + h)
    d = ("M %.2f %.2f L %.2f %.2f A %.2f %.2f 0 0 0 %.2f %.2f L %.2f %.2f A %.2f %.2f 0 0 0 %.2f %.2f Z"
         % (tx-rx, ty, bx-rx, by, rx, ry, bx+rx, by, tx+rx, ty, rx, ry, tx-rx, ty))
    svg.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%.2f"/>' % (d, fill, INK, sw))
    svg.append('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s" stroke="%s" stroke-width="%.2f"/>' % (tx, ty, rx, ry, darken(fill,0.96), INK, sw))

def bottle(cx, cy, z, r, body_h, fill, sw=PROD_SW):
    cyl(cx, cy, z, r, body_h, fill, sw)
    nr = r * 0.40
    nh = body_h * 0.32
    cyl(cx, cy, z + body_h, nr, nh, fill, sw*0.9)
    cyl(cx, cy, z + body_h + nh, nr*1.3, nh*0.30, darken(fill,0.88), sw*0.85)

# ---------- shelf unit ----------
X  = 620      # interior width
Y  = 100      # depth
PT = 13       # panel thickness
BASE_H = 40
SHELF_T = 12
L = [52, 232, 412]          # top surface z of the 3 shelf levels
TOP_Z = 592                 # top cap bottom
H = TOP_Z + SHELF_T

FRONT = Y - 10              # aligned product fronts

def draw_unit_back():
    box(-PT, 0, 0, X + 2*PT, Y, BASE_H, SHELF, FRAME_SW)                 # plinth
    box(-PT, 0, BASE_H, PT, Y, H - BASE_H, SHELF, FRAME_SW)              # left panel

def draw_shelf(z):
    box(0, 0, z - SHELF_T, X, Y, SHELF_T, SHELF, FRAME_SW)

def draw_unit_front():
    box(X, 0, BASE_H, PT, Y, H - BASE_H, SHELF, FRAME_SW)                # right panel
    box(-PT, 0, TOP_Z, X + 2*PT, Y, SHELF_T, SHELF, FRAME_SW)            # top cap

def draw_divider():
    xm = X/2.0
    line(P(xm, Y, L[0]), P(xm, Y, TOP_Z), THIN_SW)
    for z in L:
        line(P(xm, 0, z), P(xm, Y, z), THIN_SW)
    line(P(xm, 0, TOP_Z+SHELF_T), P(xm, Y, TOP_Z+SHELF_T), THIN_SW)

# ---------- product layout ----------
def row_xs(x0, x1, n, w, gap):
    total = n*w + (n-1)*gap
    s = x0 + (x1 - x0 - total)/2.0
    return [s + i*(w+gap) for i in range(n)]

def cluster_bags(x0, x1, z, n, w, d, h, fill, gap=8):
    for x in row_xs(x0, x1, n, w, gap):
        bag(x, FRONT-d, z, w, d, h, fill)

def cluster_boxes(x0, x1, z, n, w, d, h, fill, gap=8):
    for x in row_xs(x0, x1, n, w, gap):
        box(x, FRONT-d, z, w, d, h, fill)

def cluster_cans(x0, x1, z, n, r, h, fill, gap=9, stack=1):
    total = n*(2*r) + (n-1)*gap
    s = x0 + (x1 - x0 - total)/2.0 + r
    for i in range(n):
        cx = s + i*(2*r+gap)
        for k in range(stack):
            cyl(cx, FRONT - r, z + k*h, r, h, fill)

def cluster_bottles(x0, x1, z, n, r, body_h, fill, gap=11):
    total = n*(2*r) + (n-1)*gap
    s = x0 + (x1 - x0 - total)/2.0 + r
    for i in range(n):
        bottle(s + i*(2*r+gap), FRONT - r, z, r, body_h, fill)

DIV = X/2.0
DOG = (14, DIV - 16)     # left zone
CAT = (DIV + 16, X - 14) # right zone

def tiers(zone, outward_right):
    a, b = zone
    wsp = b - a
    t1, t2 = wsp*0.30, wsp*0.33
    if outward_right:   # cat: small near divider (left end of zone)
        return [(a, a+t1), (a+t1, a+t1+t2), (a+t1+t2, b)]
    else:               # dog: small near divider (right end of zone)
        return [(b-t1, b), (b-t1-t2, b-t1), (a, b-t1-t2)]

draw_unit_back()
for z in L:
    draw_shelf(z)

for zone, outward_right, cols in [(DOG, False, [WGRAY, TEAL, TAN]), (CAT, True, [TAN, CLAY, TEAL])]:
    T = tiers(zone, outward_right)
    # top shelf: bags, small -> large
    cluster_bags(*T[0], L[2], 2, 28, 22, 62,  cols[0])
    cluster_bags(*T[1], L[2], 2, 38, 25, 94,  cols[1])
    cluster_bags(*T[2], L[2], 2, 47, 28, 128, cols[2])
    # middle shelf: cans then boxes
    cluster_cans (*T[0], L[1], 3, 10, 29, cols[2], stack=2)
    cluster_boxes(*T[1], L[1], 2, 40, 32, 60, cols[0])
    cluster_boxes(*T[2], L[1], 2, 46, 34, 90, cols[1])
    # bottom shelf: bottles, boxes, big bags
    cluster_bottles(*T[0], L[0], 3, 9, 46, cols[1])
    cluster_boxes (*T[1], L[0], 2, 40, 34, 78,  cols[2])
    cluster_bags  (*T[2], L[0], 2, 48, 30, 124, cols[0])

draw_unit_front()
draw_divider()

illustration = "\n".join(svg)

corners = [P(x,y,z) for x in (-PT, X+PT) for y in (0, Y) for z in (0, H)]
xs = [c[0] for c in corners]; ys = [c[1] for c in corners]
minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
print("bbox", minx, maxx, miny, maxy, file=sys.stderr)

# ---------- placement ----------
W_CANVAS, H_CANVAS = 1536, 2048
ILL_TOP, ILL_H = 615, 1260
SC = 1.03
TX, TY = 768, 790
CXOFF = -(minx + maxx)/2.0

def world_to_svg(x, y, z):
    wx, wy = P(x, y, z)
    return (TX + (wx + CXOFF)*SC, TY + wy*SC)

labels = []
def svgline(x1,y1,x2,y2,sw=THIN_SW):
    labels.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.2f" stroke-linecap="round"/>' % (x1,y1,x2,y2,INK,sw))

# zone labels above the unit with straight vertical leaders down to the cap
cat_pt = world_to_svg(X*0.75, Y*0.5, TOP_Z + SHELF_T)
dog_pt = world_to_svg(X*0.25, Y*0.5, TOP_Z + SHELF_T)
for pt, txt in [(cat_pt, "&#x00AB;گربه&#x00BB;"), (dog_pt, "&#x00AB;سگ&#x00BB;")]:
    ly = pt[1] - 108
    labels.append('<text x="%.1f" y="%.1f" class="svgtext" font-size="31" font-weight="700" fill="%s" text-anchor="middle">%s</text>' % (pt[0], ly - 16, INK, txt))
    svgline(pt[0], ly, pt[0], pt[1] - 10)

# age bracket down the left edge
lb_top = world_to_svg(-PT, Y, TOP_Z)
lb_bot = world_to_svg(-PT, Y, L[0] - SHELF_T)
bx = min(lb_top[0], lb_bot[0]) - 44
y_top, y_bot = lb_top[1], lb_bot[1]
svgline(bx, y_top, bx, y_bot)
svgline(bx, y_top, bx+15, y_top)
svgline(bx, y_bot, bx+15, y_bot)
ym = (y_top + y_bot)/2
svgline(bx, ym, bx-13, ym)
labels.append('<text x="%.1f" y="%.1f" class="svgtext svgrtl" font-size="26" font-weight="500" fill="%s" text-anchor="start">&#x00AB;بر اساسِ سن&#x00BB;</text>' % (bx - 24, ym + 9, INK))

LABELS = "\n".join(labels)

html = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<style>
@font-face { font-family:'Vazirmatn'; src:url('Vazirmatn-Regular.ttf'); font-weight:400; }
@font-face { font-family:'Vazirmatn'; src:url('Vazirmatn-Medium.ttf');  font-weight:500; }
@font-face { font-family:'Vazirmatn'; src:url('Vazirmatn-Bold.ttf');    font-weight:700; }
@font-face { font-family:'Vazirmatn'; src:url('Vazirmatn-Black.ttf');   font-weight:900; }
* { margin:0; padding:0; box-sizing:border-box; }
html,body { width:%(W)dpx; height:%(H)dpx; background:%(BG)s; overflow:hidden;
  font-family:'Vazirmatn', sans-serif; -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility; }
.page { position:absolute; top:0; left:0; width:%(W)dpx; height:%(H)dpx; background:%(BG)s; }

.pagenum { position:absolute; top:84px; left:96px; direction:ltr;
  font-size:26px; font-weight:500; letter-spacing:6px; color:%(GRAY_TXT)s;
  font-variant-numeric:tabular-nums; }

.textblock { position:absolute; top:148px; right:110px; left:110px; text-align:right; }
h1 { font-size:76px; font-weight:900; color:%(INK)s; line-height:1.35; }
h1 .red { color:%(RED)s; }
.body { margin-top:42px; font-size:38px; font-weight:700; color:%(INK)s; line-height:1.72; }
.support { margin-top:36px; font-size:25px; font-weight:400; color:%(GRAY_SUPP)s; }

.illus { position:absolute; left:0; right:0; top:%(ILL_TOP)dpx; height:%(ILL_H)dpx; }
.illus svg { display:block; margin:0 auto; }
.svgtext { font-family:'Vazirmatn'; }
.svgrtl { direction:rtl; }

.footer { position:absolute; left:96px; bottom:74px; display:flex;
  align-items:center; gap:24px; direction:ltr; }
.footer .tagline { direction:rtl; font-size:24px; font-weight:500; color:%(INK)s; }
.footer .word { direction:rtl; font-size:34px; font-weight:900; color:%(INK)s; }
.footer .sep { width:1.5px; height:34px; background:#B9B9B4; }
</style>
</head>
<body>
<div class="page">

  <div class="pagenum">&#x6F2; / &#x6F1;&#x6F0;</div>

  <div class="textblock">
    <h1>&#x6F1;. اول <span class="red">منطقه&zwnj;بندی</span>، بعد چیدمان</h1>
    <div class="body">گربه از سگ جدا.<br>بعد بر اساس سن:<br>بچه، بالغ، مسن.</div>
    <div class="support">مشتری انتظار داره هر چیزی که نیاز داره، همون&zwnj;جا پیدا کنه.</div>
  </div>

  <div class="illus">
    <svg width="%(W)d" height="%(ILL_H)d" viewBox="0 0 %(W)d %(ILL_H)d">
      <g transform="translate(%(TX).1f, %(TY).1f) scale(%(SC).3f)">
        <g transform="translate(%(CXOFF).2f, 0)">
%(ILL)s
        </g>
      </g>
%(LABELS)s
    </svg>
  </div>

  <div class="footer">
    <svg width="60" height="60" viewBox="0 0 64 64">
      <ellipse cx="32" cy="42" rx="14" ry="11.5" fill="%(INK)s"/>
      <ellipse cx="14" cy="27" rx="6.4" ry="8" fill="%(INK)s" transform="rotate(-18 14 27)"/>
      <ellipse cx="26" cy="18" rx="6.4" ry="8.4" fill="%(INK)s" transform="rotate(-6 26 18)"/>
      <ellipse cx="39" cy="18" rx="6.4" ry="8.4" fill="%(INK)s" transform="rotate(6 39 18)"/>
      <ellipse cx="50" cy="27" rx="6.4" ry="8" fill="%(INK)s" transform="rotate(18 50 27)"/>
    </svg>
    <span class="word">پاوگاتو</span>
    <span class="sep"></span>
    <span class="tagline">تهیه &nbsp;|&nbsp; افزایش فروش &nbsp;|&nbsp; توسعه</span>
  </div>

</div>
</body>
</html>
"""

out = html % dict(W=W_CANVAS, H=H_CANVAS, BG=BG, INK=INK, RED=RED,
                  GRAY_TXT=GRAY_TXT, GRAY_SUPP=GRAY_SUPP,
                  ILL=illustration, LABELS=LABELS,
                  ILL_TOP=ILL_TOP, ILL_H=ILL_H, TX=TX, TY=TY, SC=SC, CXOFF=CXOFF)

with open("slide2.html", "w", encoding="utf-8") as f:
    f.write(out)
print("written slide2.html")
