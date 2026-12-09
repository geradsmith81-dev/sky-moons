# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Red-ochre motifs from the Moose Creek Bluff pictographs, used as decoration.

The images in assets/rockart are traced from the inked copies of J. Louis Giddings' 1940 field sketches of the
pictographs at Moose Creek Bluff (on the Tanana River near the boundary between the Middle and Lower Tanana
groups), as reproduced in Gutoski and Smith (eds.), The Transformers' Rock Art Panels at Moose Creek Bluff
(Anthropological Papers of the University of Alaska, 2026), Figures 81-91 (the box-and-V from the pencil sketch, Fig. 90). The black ink was turned into a red
ochre color; nothing was redrawn. The toe of the bluff was dynamited in late summer 1940 and quarried for the Moose Creek flood-control dike
(monograph pp. 41-51).

Each moon shows one motif. The pairing is decoration chosen for this app, with one guide from the monograph: the
editors read the two sleds' tally marks as eight cold and four warm lunar months (pp. 339-340), so the four-mark
summer sled sits on a warm moon and the eight-mark winter sled on a cold one. No painting is known to name a moon.
"""
from __future__ import annotations

import base64
import os
from functools import lru_cache

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # the program folder (this file is in core/)
FOLDER = os.path.join(HERE, "assets", "rockart")

MOTIFS = {
    "yaachox": "The large central figure, read as Yaachox, Big Sky (Giddings figure d; monograph Fig. 89)",
    "circle": "Circle-and-cross with two figures inside (Giddings figure g; monograph Fig. 83)",
    "forked": "Forked element beside the circle-and-cross (Giddings figure g; monograph Fig. 83)",
    "three_figures": "Three figures on a line (Giddings figure e; monograph Fig. 87)",
    "five_figures": "Five small figures (Giddings figure f; monograph Fig. 81)",
    "figure_a": "Figure from the group of five (Giddings figure f; monograph Fig. 81)",
    "figure_b": "Figure from the group of five (Giddings figure f; monograph Fig. 81)",
    "figure_c": "Figure from the group of five (Giddings figure f; monograph Fig. 81)",
    "figure_d": "Figure from the group of five (Giddings figure f; monograph Fig. 81)",
    "figure_e": "Figure from the group of five (Giddings figure f; monograph Fig. 81)",
    "summer_sled": "Sled with five figures and four tally marks, Group 2 (Giddings figure h; monograph Fig. 85)",
    "winter_sled": "Sled with six figures and eight tally marks, Group 1 (Giddings figure i; monograph Fig. 91)",
    "raven_box": "Box-and-V, read as Raven with the sun and moon (pencil sketch; monograph Fig. 90)",
}

CREDIT = ("Rock-art motifs: Moose Creek Bluff pictographs, from the inked copies of J. L. Giddings' 1940 sketches "
          "in Gutoski and Smith (eds.) 2026, The Transformers' Rock Art Panels at Moose Creek Bluff, Figs. 81-91.")


def path(key: str) -> str:
    return os.path.join(FOLDER, f"{key}.png")


@lru_cache(maxsize=None)
def data_uri(key: str) -> str:
    """The motif as a data: URI ('' if the file is missing, so a page never fails on decoration)."""
    try:
        with open(path(key), "rb") as f:
            return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")
    except OSError:
        return ""


@lru_cache(maxsize=None)
def size(key: str) -> tuple[int, int]:
    """(width, height) in pixels, read from the PNG header (no image library needed)."""
    try:
        with open(path(key), "rb") as f:
            head = f.read(24)
        return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")
    except OSError:
        return (1, 1)


def img(key: str, height: int = 64, title: str = "") -> str:
    uri = data_uri(key)
    if not uri:
        return ""
    t = title or MOTIFS.get(key, "")
    return (f"<img src='{uri}' alt='{t}' title='{t}' class='sd-motif' "
            f"style='height:{height}px;width:auto;vertical-align:middle'>")
