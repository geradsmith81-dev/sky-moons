"""Make the home-screen launcher's icons from assets/sky_moons.png (the Lower Tanana icon; needs Pillow and numpy).

    python tools/make_launcher_icons.py [folder]

Writes apple-touch-icon.png (180), favicon-32.png, icon-192.png, icon-512.png and icon-maskable-512.png into
the folder given (default: launcher/icons). The round icon keeps its clear corners in favicon-32, icon-192 and
icon-512; apple-touch-icon and the maskable icon are filled with the page color (river ice), because iPhones
and Android masks need a square. The maskable icon is shrunk into the central circle of radius 40%; the script
checks that no art lies outside it.
"""
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICE = (0xea, 0xf3, 0xf9)


def on_ice(im: Image.Image, size: int, scale: float = 1.0) -> Image.Image:
    bg = Image.new("RGB", (size, size), ICE)
    n = round(size * scale)
    art = im.resize((n, n), Image.LANCZOS)
    bg.paste(art, ((size - n) // 2, (size - n) // 2), art)
    return bg


def main(out: str) -> int:
    src = Image.open(os.path.join(HERE, "assets", "sky_moons.png")).convert("RGBA")
    os.makedirs(out, exist_ok=True)
    outs = {
        "favicon-32.png": src.resize((32, 32), Image.LANCZOS),
        "icon-192.png": src.resize((192, 192), Image.LANCZOS),
        "icon-512.png": src.resize((512, 512), Image.LANCZOS),
        "apple-touch-icon.png": on_ice(src, 180, 0.94),
        "icon-maskable-512.png": on_ice(src, 512, 0.78),
    }
    for name, im in outs.items():
        im.save(os.path.join(out, name), optimize=True)
    m = np.asarray(outs["icon-maskable-512.png"]).astype(int)
    yy, xx = np.mgrid[0:512, 0:512]
    outside = (xx + 0.5 - 256) ** 2 + (yy + 0.5 - 256) ** 2 > (0.4 * 512) ** 2
    bad = int((np.abs(m - np.array(ICE)).max(axis=2)[outside] > 0).sum())
    print(f"maskable icon: {bad} art pixels outside the 40% safe circle (must be 0)")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "launcher", "icons")) else 0)
