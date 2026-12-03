# Make 1200x630 share-card art for iLand Roots (demo-host noindex era).
# Plate: jerk-smoke brown-black ground, gold tree-stump mark with sprout, scotch-bonnet
# pepper accents, cream type: NOW OPEN kicker / brand / tagline / NAP. PIL only (lane canon).
import pathlib, math
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
S = "https://iland-roots-demo.up.railway.app"
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "public" / "og.png"

INK = (18, 13, 9)        # jerk smoke
CREAM = (246, 239, 224)
GOLD = (223, 162, 47)
GOLD2 = (237, 187, 94)
PEPPER = (181, 67, 43)
MIST = (199, 180, 146)
SERIF = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
SERIF_R = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"

def fit(path, text, maxpx):
    size = 130
    while size > 12:
        w = ImageFont.truetype(path, size).getlength(text)
        if w <= maxpx:
            return ImageFont.truetype(path, size), w
        size -= 1
    raise RuntimeError("no fit " + text[:20])

def vdraw(d, pts, w=6, fill=None, outline=None):
    segs = []
    for a, b in zip(pts, pts[1:]):
        n = max(int(math.hypot(b[0] - a[0], b[1] - a[1]) / 3), 2)
        segs += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    segs.append(pts[-1])
    for p in segs:
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=fill, outline=outline)

im = Image.new("RGB", (W, H), INK)
dr = ImageDraw.Draw(im)
# vertical smoke gradient: smoke-deep ground -> deep brown with a warm horizon band
for y in range(H):
    t = y / H
    r = int(18 + 26 * (1 - t) ** 2)
    g = int(13 + 17 * (1 - t) ** 2)
    b = int(9 + 11 * (1 - t) ** 2)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# plate zone (left)
M = 72
k = ImageFont.truetype(SERIF, 21)
W0 = fit(SERIF, "iLand Roots", 640)
Wf, Ww = W0
S1 = fit(SERIF_R, "Jamaican kitchen: jerk, oxtail, curry goat.", 640)[0]
M1 = ImageFont.truetype(SERIF, 23)
M2 = ImageFont.truetype(SERIF, 19)
N1 = ImageFont.truetype(SERIF, 19)

def block(y, lines):
    for fnt, txt, col, lh in lines:
        dr.text((M, y), txt, font=fnt, fill=col)
        y += lh
    return y

kicker = "NOW OPEN  ·  19289 BURNHAM AVE  ·  LANSING, IL"
block(M + 30, [
    (k, kicker, GOLD, 34),
    (Wf, "iLand Roots", CREAM, 100),
    (S1, "Jamaican kitchen: jerk, oxtail, curry goat.", MIST, 52),
])
# gold rule under brand line
dr.rectangle([M, M + 172, M + 96, M + 177], fill=GOLD, outline=GOLD)
y2 = M + 210
block(y2, [
    (M1, "Open Mon, Wed-Fri 12-7  ·  Sat 12-6  ·  Sun 12-5", CREAM, 38),
    (M2, "Closed Tuesday  ·  Catering & delivery", MIST, 32),
])
# NAP ground line + hairline
dr.line([(M, H - 96), (W - M, H - 96)], fill=(64, 50, 34), width=1)
dr.text((M, H - 74), "19289 Burnham Avenue  ·  Lansing, Illinois 60438", font=N1, fill=MIST)

# art zone (right): gold tree-stump mark + sprout, scotch-bonnet peppers
cx = 942
cy = 268
# table line under the stump
vdraw(dr, [(cx - 108, cy + 132), (cx + 108, cy + 132)], 8, fill=GOLD2, outline=GOLD2)
# stump: trapezoid outline + top ellipse + ring
st = [(cx - 58, cy + 122), (cx - 40, cy + 4), (cx + 40, cy + 4), (cx + 58, cy + 122)]
vdraw(dr, st + [st[0]], 7, outline=GOLD)
dr.ellipse([cx - 44, cy - 6, cx + 44, cy + 18], fill=(46, 33, 22), outline=GOLD)
dr.ellipse([cx - 26, cy + 1, cx + 26, cy + 11], fill=None, outline=GOLD2)
# sprout leaves from the top
leafL = [(cx, cy + 6), (cx - 26, cy - 46), (cx - 66, cy - 58), (cx - 34, cy - 12), (cx, cy + 6)]
leafR = [(cx, cy + 6), (cx + 30, cy - 52), (cx + 72, cy - 64), (cx + 38, cy - 16), (cx, cy + 6)]
vdraw(dr, leafL, 6, fill=GOLD2, outline=GOLD2)
vdraw(dr, leafR, 6, fill=GOLD2, outline=GOLD2)
vdraw(dr, [(cx, cy + 6), (cx, cy - 34)], 5, fill=GOLD2, outline=GOLD2)

# two scotch-bonnet peppers (round lantern shape + stem), one per side low
def pepper(d, px, py, s, col):
    for dx, dy in ((-1, 0), (1, 0)):
        pass
    body = [(px - 13 * s, py), (px - 15 * s, py - 16 * s), (px, py - 21 * s), (px + 15 * s, py - 16 * s), (px + 13 * s, py), (px + 8 * s, py + 13 * s), (px - 8 * s, py + 13 * s)]
    vdraw(d, body + [body[0]], int(16 * s), fill=col, outline=col)
    vdraw(d, [(px, py - 21 * s), (px + 2 * s, py - 33 * s)], int(5 * s), fill=(95, 62, 30), outline=(95, 62, 30))
pepper(dr, cx - 132, cy + 118, 1.25, PEPPER)
pepper(dr, cx + 132, cy + 118, 1.0, PEPPER)
pepper(dr, cx + 106, cy - 96, 0.6, GOLD2)

# asserts — all text inside margins, art zone x>=840
for box, txt in [
    ((M, M + 30, M + 24 + k.getlength(kicker), M + 58), "kicker"),
    ((M, M + 74, M + Ww, M + 134), "wordmark"),
    ((M, y2, M + ImageFont.truetype(SERIF, 23).getlength("Open Mon, Wed-Fri 12-7  ·  Sat 12-6  ·  Sun 12-5"), y2 + 30), "menu line"),
    ((M, H - 74, M + ImageFont.truetype(SERIF, 19).getlength("19289 Burnham Avenue  ·  Lansing, Illinois 60438"), H - 48), "NAP"),
]:
    x0, y0, x1, y1 = box
    assert x0 >= M - 2 and x1 <= W - M + 4 and y0 >= 20 and y1 <= H - 30, "text out of margins: " + txt

assert 730 <= cx - 160 and cx + 160 <= W - 24, "art zone overruns plate"

OUT.parent.mkdir(exist_ok=True)
im.save(OUT, "PNG")
print("wrote", OUT, im.size)
EOF = None
