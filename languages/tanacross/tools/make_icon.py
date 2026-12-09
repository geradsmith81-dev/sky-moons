"""Draw the Sky Gheldzeey icon: a waxing crescent moon and stars over spruce, hills and river, in red ochre,
inside a beaded ring. Usage: python languages/tanacross/tools/make_icon.py assets/gheldzeey_moon_icon  (writes .png and .ico)."""
import math, sys
from PIL import Image, ImageDraw
S = 2048; c = S / 2
im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
OCHRE = (158, 52, 36, 255); NAVY = (27, 52, 92, 255); FACE = (232, 238, 246, 255)
BEADS = [(255, 255, 255, 255), (200, 40, 45, 255), (27, 52, 92, 255), (226, 165, 40, 255), (40, 110, 160, 255)]
R = S * 0.49
d.ellipse([c - R, c - R, c + R, c + R], fill=NAVY)
r2 = R * 0.91
d.ellipse([c - r2, c - r2, c + r2, c + r2], fill=FACE)
# bead ring
n = 40; rb = R * 0.82; br = S * 0.019
for i in range(n):
    a = 2 * math.pi * i / n - math.pi / 2
    x, y = c + rb * math.cos(a), c + rb * math.sin(a)
    col = BEADS[[0, 1, 0, 2, 0, 3, 0, 4][i % 8]]
    d.ellipse([x - br, y - br, x + br, y + br], fill=col, outline=(30, 30, 40, 255) if col[0] == 255 else None, width=4)
# clip region for the scene
inner = R * 0.72
mask = Image.new("L", (S, S), 0); ImageDraw.Draw(mask).ellipse([c - inner, c - inner, c + inner, c + inner], fill=255)
scene = Image.new("RGBA", (S, S), (0, 0, 0, 0)); sd = ImageDraw.Draw(scene)
# crescent moon (waxing), ochre
mr = S * 0.17; mx, my = c - S * 0.01, c - S * 0.15
sd.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=OCHRE)
off = mr * 0.55
sd.ellipse([mx - mr - off, my - mr - off * 0.35, mx + mr - off, my + mr - off * 0.35], fill=(0, 0, 0, 0))
# three stars
for sx, sy, sr in [(0.22, -0.2, 0.022), (0.1, -0.3, 0.015), (-0.25, -0.05, 0.016)]:
    x, y, rr = c + S * sx, c + S * sy, S * sr
    pts = []
    for k in range(8):
        a = math.pi / 4 * k - math.pi / 2; q = rr if k % 2 == 0 else rr * 0.38
        pts.append((x + q * math.cos(a), y + q * math.sin(a)))
    sd.polygon(pts, fill=OCHRE)
# rolling hills
hill = [(c - inner, c + S * 0.14)]
for i in range(0, 101):
    t = i / 100; x = c - inner + 2 * inner * t
    y = c + S * 0.11 - S * 0.06 * math.sin(math.pi * t * 1.6 + 0.4) - S * 0.025 * math.sin(math.pi * t * 4.2)
    hill.append((x, y))
hill += [(c + inner, c + inner), (c - inner, c + inner)]
sd.polygon(hill, fill=NAVY)
# river band
sd.polygon([(c - inner, c + S * 0.25), (c + inner, c + S * 0.21), (c + inner, c + S * 0.255), (c - inner, c + S * 0.29)],
           fill=FACE)
# spruce trees, ochre
def spruce(x, base, h, w):
    sd.rectangle([x - w * 0.06, base - h * 0.12, x + w * 0.06, base], fill=OCHRE)
    for k in range(4):
        top = base - h + k * h * 0.2; bot = base - h * 0.08 - (3 - k) * h * 0.18
        ww = w * (0.32 + 0.22 * k)
        sd.polygon([(x, top), (x - ww, bot), (x + ww, bot)], fill=OCHRE)
for x, base, h in [(-0.2, 0.21, 0.27), (-0.1, 0.22, 0.2), (0.17, 0.2, 0.23)]:
    spruce(c + S * x, c + S * base, S * h, S * h * 0.55)
im.paste(scene, (0, 0), Image.composite(scene, Image.new("RGBA", (S, S)), mask).split()[3])
out = im.resize((512, 512), Image.LANCZOS)
out.save(sys.argv[1] + ".png")
im.resize((256, 256), Image.LANCZOS).save(sys.argv[1] + ".ico",
    sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
