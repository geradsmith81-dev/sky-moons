# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The wheel of moons: one year drawn as a circle, in SVG.

From the outside in: a spruce rim on a lichen-green field with a red-ochre motif for each moon; the ring of moons
(Middle Tanana name, English, dates); the seasons; a beadwork band; and in the center the Moon as it is today.
Moon 1 (the September moon, ninchuundeeghi) is at the top and the year runs clockwise.
"""
from __future__ import annotations

import html
import math
from datetime import date

from . import words as mw
import rockart
from . import theme

SIZE = 900
C = SIZE / 2


def _pt(r: float, deg: float) -> tuple[float, float]:
    a = math.radians(deg)
    return C + r * math.cos(a), C + r * math.sin(a)


def _sector(r0: float, r1: float, a0: float, a1: float) -> str:
    """Closed annular sector from angle a0 to a1 (degrees, clockwise, 0 = east)."""
    large = 1 if (a1 - a0) % 360 > 180 else 0
    x0, y0 = _pt(r1, a0)
    x1, y1 = _pt(r1, a1)
    x2, y2 = _pt(r0, a1)
    x3, y3 = _pt(r0, a0)
    return (f"M{x0:.1f},{y0:.1f} A{r1},{r1} 0 {large} 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} "
            f"A{r0},{r0} 0 {large} 0 {x3:.1f},{y3:.1f} Z")


def _arc_path(r: float, a0: float, a1: float, flip: bool) -> str:
    """Open arc for text: clockwise from a0 to a1, or anticlockwise (flip) so text on the lower half reads
    left to right."""
    if flip:
        x0, y0 = _pt(r, a1)
        x1, y1 = _pt(r, a0)
        return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 0 0 {x1:.1f},{y1:.1f}"
    x0, y0 = _pt(r, a0)
    x1, y1 = _pt(r, a1)
    return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}"


def _fit(text: str, fs: float, r: float, span_deg: float) -> float:
    """Font size at most fs that lets text fit an arc of span_deg degrees at radius r (rough glyph width)."""
    room = math.radians(max(span_deg, 1)) * r * 0.94
    need = 0.56 * fs * max(len(text), 1)
    return round(fs if need <= room else max(7.5, fs * room / need), 1)


def _split(name: str) -> list[str]:
    for pre in ("unenh ", "unen "):
        if name.startswith(pre) and len(name) > 15:
            return [pre.strip(), name[len(pre):]]
    if len(name) > 15 and " " in name:
        mid = len(name) // 2
        cut = min((i for i, ch in enumerate(name) if ch == " "), key=lambda i: abs(i - mid))
        return [name[:cut], name[cut + 1:]]
    return [name]


def _moon_disc(cx: float, cy: float, r: float, illum: float, waxing: bool) -> str:
    """The Moon's lit shape as seen from the northern hemisphere (waxing: lit on the right)."""
    k = max(0.0, min(1.0, illum))
    out = [f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#243447'/>"]
    if k <= 0.005:
        return out[0] + f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='#8aa0b4' stroke-width='1.5'/>"
    if k >= 0.995:
        return f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#fbf6e6' stroke='#d8c79a' stroke-width='1.5'/>"
    rx = r * abs(1 - 2 * k)
    top, bot = (cx, cy - r), (cx, cy + r)
    side = 1 if waxing else 0                    # the lit limb: right half when waxing
    term = (1 if k < 0.5 else 0) ^ (0 if waxing else 1)
    d = (f"M{top[0]},{top[1]} A{r},{r} 0 0 {side} {bot[0]},{bot[1]} "
         f"A{rx:.2f},{r} 0 0 {term} {top[0]},{top[1]} Z")
    out.append(f"<path d='{d}' fill='#fbf6e6'/>")
    return "".join(out)


def svg(moons: list, today: date | None = None, illum: float | None = None, waxing: bool = True,
        uid: str = "w") -> str:
    """The wheel for one year's moons (lunar.Moon objects)."""
    n = len(moons)
    step = 360.0 / n
    e = html.escape
    parts = [f"<svg class='sd-wheel' viewBox='0 0 {SIZE} {SIZE}' xmlns='http://www.w3.org/2000/svg' "
             f"role='img' aria-label='Wheel of the {n} moons of the year'>",
             "<defs>"
             f"<radialGradient id='{uid}ice' cx='50%' cy='45%' r='60%'><stop offset='0%' stop-color='#ffffff'/>"
             f"<stop offset='70%' stop-color='#e2ecdc'/><stop offset='100%' stop-color='#c5dabd'/></radialGradient>"
             f"<filter id='{uid}frost' x='0' y='0' width='100%' height='100%'>"
             "<feTurbulence type='fractalNoise' baseFrequency='0.006 0.03' numOctaves='3' seed='7' result='n'/>"
             "<feColorMatrix type='matrix' values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -1.4 1.05'/>"
             "</filter>"
             f"<clipPath id='{uid}disc'><circle cx='{C}' cy='{C}' r='440'/></clipPath></defs>",
             f"<circle cx='{C}' cy='{C}' r='440' fill='url(#{uid}ice)'/>",
             f"<g clip-path='url(#{uid}disc)'><circle cx='{C}' cy='{C}' r='440' fill='#ffffff' "
             f"filter='url(#{uid}frost)' opacity='.55'/></g>",
             f"<circle cx='{C}' cy='{C}' r='440' fill='none' stroke='{theme.RIM}' stroke-width='7'/>"]
    cur = None
    if today is not None:
        for m in moons:
            if m.start <= today <= m.end:
                cur = m
    # ---- moons
    for i, m in enumerate(moons):
        a0 = -90 - step / 2 + i * step
        a1 = a0 + step
        mid = (a0 + a1) / 2
        flip = 0 < (mid % 360) < 180          # lower half
        is_cur = cur is not None and m.key == cur.key and m.year == cur.year
        fill = "#fff4df" if is_cur else ("#f3dfc0" if m.is_leap_moon else theme.BIRCH)
        stroke = theme.RIM if is_cur else "#ffffff"
        parts.append(f"<path d='{_sector(215, 362, a0 + .6, a1 - .6)}' fill='{fill}' stroke='{stroke}' "
                     f"stroke-width='{3 if is_cur else 2}'/>")
        parts.append(f"<path d='{_sector(355, 358, a0 + 1.5, a1 - 1.5)}' fill='{theme.RIM}' opacity='.75'/>")
        info = m.info
        lines = [(343, f"{m.pos} · {m.start:%b %d}", 12.5, theme.MUTED, "400", False)]
        lt_lines = _split(info["mt"])
        if len(lt_lines) == 1:
            lines.append((316, lt_lines[0], 16, theme.INK, "700", True))
        else:
            lines.append((322, lt_lines[0], 15, theme.INK, "700", True))
            lines.append((302, lt_lines[1], 15, theme.INK, "700", True))
        eng = info["short"]
        if len(eng) > 18 and " " in eng:
            w = eng.split(" ")
            h = len(w) // 2 + (len(w) % 2)
            lines.append((276, " ".join(w[:h]), 12.5, theme.OCHRE, "600", False))
            lines.append((260, " ".join(w[h:]), 12.5, theme.OCHRE, "600", False))
        else:
            lines.append((270, eng, 12.5, theme.OCHRE, "600", False))
        lines.append((232, f"{m.length} days", 11.5, theme.MUTED, "400", False))
        for j, (r, txt, fs, col, wt, is_lt) in enumerate(lines):
            fs = _fit(txt, fs, r, a1 - a0 - 2)
            # turned over (lower half): mirror the line within the band so it still reads top to bottom
            rr = r if not flip else 575 - r
            pid = f"{uid}a{i}_{j}"
            parts.append(f"<path id='{pid}' d='{_arc_path(rr, a0 + 1, a1 - 1, flip)}' fill='none'/>")
            fam = theme.LT_FONT.replace("'", "&quot;") if is_lt else theme.SERIF.replace("'", "&quot;")
            lang = " lang='taa'" if is_lt else ""
            parts.append(f"<text font-family=\"{fam}\" font-size='{fs}' fill='{col}' font-weight='{wt}'{lang}>"
                         f"<textPath href='#{pid}' startOffset='50%' text-anchor='middle'>{e(txt)}</textPath></text>")
        # motif outside the ring
        key = info.get("motif", "")
        uri = rockart.data_uri(key)
        if uri:
            w0, h0 = rockart.size(key)
            hh = 50.0
            ww = hh * w0 / max(h0, 1)
            if ww > 74:
                ww, hh = 74.0, 74.0 * h0 / max(w0, 1)
            x, y = _pt(400, mid)
            parts.append(f"<image href='{uri}' x='{x - ww / 2:.1f}' y='{y - hh / 2:.1f}' width='{ww:.1f}' "
                         f"height='{hh:.1f}'><title>{e(rockart.MOTIFS.get(key, ''))}</title></image>")
    # ---- seasons
    runs = []
    for i, m in enumerate(moons):
        s = m.info["season"]
        if runs and runs[-1][0] == s:
            runs[-1][2] = i
        else:
            runs.append([s, i, i])
    for k, (s, i0, i1) in enumerate(runs):
        a0 = -90 - step / 2 + i0 * step
        a1 = -90 - step / 2 + (i1 + 1) * step
        mid = (a0 + a1) / 2
        flip = 0 < (mid % 360) < 180
        col = ["#d3e3cc", "#e6efe1"][k % 2]
        parts.append(f"<path d='{_sector(165, 210, a0 + .4, a1 - .4)}' fill='{col}' stroke='#ffffff' stroke-width='2'/>")
        info = mw.SEASONS[s]
        for j, (r, txt, fs, col2, is_lt) in enumerate([(193, info["mt"], 13.5, theme.INK, True),
                                                       (176, info["gloss"], 10.5, theme.MUTED, False)]):
            fs = _fit(txt, fs, r, a1 - a0 - 2)
            rr = r if not flip else 375 - r
            pid = f"{uid}s{k}_{j}"
            parts.append(f"<path id='{pid}' d='{_arc_path(rr, a0 + 1, a1 - 1, flip)}' fill='none'/>")
            fam = (theme.LT_FONT if is_lt else theme.SERIF).replace("'", "&quot;")
            parts.append(f"<text font-family=\"{fam}\" font-size='{fs}' fill='{col2}' font-weight='{700 if is_lt else 400}'"
                         f"{' lang=' + chr(39) + 'taa' + chr(39) if is_lt else ''}>"
                         f"<textPath href='#{pid}' startOffset='50%' text-anchor='middle'>{e(txt)}</textPath></text>")
    # ---- beadwork rays
    colours = [theme.RIM, theme.INK, "#ffffff", "#e0a526", "#ffffff", theme.INK]
    for i in range(n):
        mid = -90 + i * step
        half = step * 0.28
        r = 114.0
        band = 0
        while r < 158:
            parts.append(f"<path d='{_sector(r, r + 4.2, mid - half, mid + half)}' fill='{colours[band % len(colours)]}'/>")
            r += 4.6
            band += 1
    # ---- center
    parts.append(f"<circle cx='{C}' cy='{C}' r='104' fill='#ffffff' stroke='{theme.RIM}' stroke-width='5'/>")
    if illum is not None:
        parts.append(_moon_disc(C, C + 4, 36, illum, waxing))
    fam_lt = theme.LT_FONT.replace("'", "&quot;")
    fam = theme.SERIF.replace("'", "&quot;")
    parts.append(f"<text x='{C}' y='{C - 52}' text-anchor='middle' font-family=\"{fam_lt}\" font-size='17' "
                 f"font-weight='700' fill='{theme.INK}' lang='taa'>tetth zaa'</text>")
    if cur is not None and today is not None:
        parts.append(f"<text x='{C}' y='{C + 62}' text-anchor='middle' font-family=\"{fam}\" font-size='13' "
                     f"fill='{theme.MUTED}'>day {cur.day(today)} of moon {cur.pos}</text>")
        parts.append(f"<text x='{C}' y='{C + 79}' text-anchor='middle' font-family=\"{fam}\" font-size='12' "
                     f"fill='{theme.MUTED}'>{today:%d %b %Y}</text>")
    parts.append("</svg>")
    return "".join(parts)


def img(moons: list, today: date | None = None, illum: float | None = None, waxing: bool = True,
        uid: str = "w") -> str:
    """The wheel as an <img> holding the SVG as a data URI.

    st.html removes inline <svg> elements (Streamlit 1.67 sanitises the HTML it is given), so the wheel is drawn
    as an image instead. The motifs inside it are already data URIs, which an SVG shown as an image requires.
    """
    import base64
    s = svg(moons, today, illum, waxing, uid)
    n = len(moons)
    data = base64.b64encode(s.encode("utf-8")).decode("ascii")
    return (f"<img class='sd-wheel' src='data:image/svg+xml;base64,{data}' "
            f"alt='Wheel of the {n} moons of the year' width='900' height='900'>")
