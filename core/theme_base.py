# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The look shared by every language: fonts, the page and card styles, pop-ups and tables.

Each language has its own colors (languages/<language>/theme.py: ice or lichen ground, a colored rim and a
beadwork band); css() fills them in. Text colors keep at least 7:1 contrast (WCAG AAA) on their backgrounds. The app
is always light, whatever the phone or computer is set to.
"""
from __future__ import annotations

import html
from types import SimpleNamespace

import streamlit as st

LT_FONT = "'Segoe UI', 'Noto Sans', 'Gentium Plus', 'Charis SIL', 'DejaVu Sans', sans-serif"
SERIF = "Georgia, 'Palatino Linotype', 'Book Antiqua', 'Times New Roman', serif"

# The colors every language shares unless it sets its own.
BASE = dict(SNOW="#ffffff", BIRCH="#f6ecd9", TAN="#d9b98a", OCHRE="#882b1b", INK="#17232b", MUTED="#3c4a53",
            LINK="#16568f", NIGHT="#e1e6ee")


def beads(rim: str, second: str) -> str:
    """The beadwork band: the rim color, black, white and a second color."""
    return (f"repeating-linear-gradient(90deg, {rim} 0 10px, #17232b 10px 13px, #ffffff 13px 19px, "
            f"{second} 19px 25px, #ffffff 25px 31px, #17232b 31px 34px)")


def palette(**colours) -> SimpleNamespace:
    """A language's palette: BASE with the language's colors (ICE, RIM, TODAY, BEADS, HEADER_RGBA ...)."""
    return SimpleNamespace(**{**BASE, **colours})


def css(p) -> str:
    return f"""
<style>
.block-container, [data-testid="stMainBlockContainer"] {{ padding-top: 4.4rem; }}
[data-testid="stAppViewContainer"] {{ background:
   radial-gradient(ellipse at 50% -20%, rgba(255,255,255,.9), rgba(255,255,255,0) 60%), {p.ICE}; }}
h1, h2, h3, h4 {{ font-family: {SERIF}; color: {p.OCHRE}; }}
.sd-head {{ display:flex; align-items:center; gap: 16px; margin: .3rem 0 .2rem 0; }}
.sd-title {{ font-family: {SERIF}; font-size: 2.1rem; font-weight: 700; color: {p.OCHRE}; line-height: 1.1; }}
.sd-sub {{ color: {p.MUTED}; font-size: .98rem; }}
.sd-lt, .sd-lt-i {{ font-family: {LT_FONT}; }}
.sd-lt {{ font-size: 1.35rem; color: {p.INK}; font-weight: 600; }}
.sd-lt-i {{ font-weight: 600; color: {p.INK}; }}
.sd-beads {{ height: 9px; background: {p.BEADS}; border-top: 2px solid {p.RIM}; border-bottom: 2px solid {p.RIM};
            margin: .35rem 0 .8rem 0; border-radius: 2px; }}
.sd-card {{ background: {p.BIRCH}; border: 1px solid {p.TAN}; border-left: 5px solid {p.RIM}; border-radius: 6px;
           padding: .9rem 1.1rem; margin-bottom: .8rem; color: {p.INK}; }}
.sd-card h3 {{ font-family: {SERIF}; color: {p.OCHRE}; margin: 0 0 .45rem 0; font-size: 1.08rem; font-weight: 700; }}
.sd-big {{ font-family: {SERIF}; font-size: 1.5rem; font-weight: 700; color: {p.INK}; line-height: 1.25; }}
.sd-muted {{ color: {p.MUTED}; font-size: .92rem; }}
.sd-src {{ color: {p.MUTED}; font-size: .8rem; font-style: italic; }}
.sd-note {{ margin: .25rem 0; }}
.sd-motif {{ filter: drop-shadow(0 1px 0 rgba(255,255,255,.6)); }}
.sd-grid {{ width: 100%; border-collapse: separate; border-spacing: 4px; table-layout: fixed; }}
.sd-grid th {{ font-family: {SERIF}; color: {p.OCHRE}; font-weight: 700; font-size: .88rem; padding: 2px 4px;
              text-align: left; border-bottom: 3px solid {p.RIM}; vertical-align: bottom; }}
.sd-grid th .sd-lt-i {{ display: block; font-size: .8rem; color: {p.MUTED}; font-weight: 600; }}
.sd-grid td {{ background: {p.SNOW}; border-radius: 4px; vertical-align: top; padding: 5px 6px; height: 96px;
              color: {p.INK}; border: 1px solid {p.TAN}; }}
.sd-grid td.sd-empty {{ background: transparent; border: none; }}
.sd-grid td.sd-dark {{ background: {p.NIGHT}; }}
.sd-grid td.sd-today {{ border: 3px solid {p.TODAY}; }}
.sd-dn {{ font-family: {SERIF}; font-weight: 700; font-size: 1.25rem; color: {p.INK}; }}
.sd-greg {{ float: right; font-size: .8rem; color: {p.MUTED}; }}
.sd-line {{ display: block; font-size: .76rem; color: {p.MUTED}; margin-top: 2px; }}
.sd-line b {{ color: {p.INK}; }}
.sd-list {{ width: 100%; border-collapse: collapse; }}
.sd-list td {{ border-bottom: 1px solid {p.TAN}; padding: 7px 4px; vertical-align: top; color: {p.INK}; }}
.sd-list td.sd-dark {{ background: {p.NIGHT}; }}
.sd-list td.sd-today {{ outline: 3px solid {p.TODAY}; }}
.sd-table {{ width: 100%; border-collapse: collapse; font-size: .93rem; }}
.sd-table th {{ font-family: {SERIF}; color: {p.OCHRE}; text-align: left; border-bottom: 2px solid {p.RIM}; padding: 5px 6px; }}
.sd-table td {{ color: {p.INK}; border-bottom: 1px solid {p.TAN}; padding: 5px 6px; vertical-align: top; }}
.sd-table tr.sd-cur td {{ background: #fff6e6; font-weight: 600; }}
.sd-cycle {{ display: inline-block; width: 2.2rem; height: 2.2rem; line-height: 2.2rem; text-align: center;
            border-radius: 50%; margin: 2px; font-weight: 700; font-size: .9rem; }}
.sd-cycle.leap {{ background: {p.RIM}; color: #ffffff; }}
.sd-cycle.common {{ background: {p.BIRCH}; color: {p.INK}; border: 1px solid {p.TAN}; }}
.sd-cycle.now {{ outline: 3px solid {p.LINK}; outline-offset: 2px; }}
.sd-wheel {{ width: 100%; height: auto; max-width: 860px; margin: 0 auto; display: block; }}
.sd-alpha {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 6px; }}
.sd-alpha div {{ background: {p.SNOW}; border: 1px solid {p.TAN}; border-radius: 5px; padding: 6px 8px; }}
.sd-alpha .sd-letter {{ font-family: {LT_FONT}; font-size: 1.5rem; font-weight: 700; color: {p.OCHRE}; margin-right: .4rem; }}
.sd-pop {{ display: inline-block; position: relative; vertical-align: top; }}
.sd-pop > summary {{ list-style: none; cursor: pointer; display: inline; }}
.sd-pop > summary::-webkit-details-marker {{ display: none; }}
.sd-pop > summary .sd-chip {{ text-decoration: underline dotted rgba(23,35,43,.6); text-underline-offset: 3px; }}
.sd-pop[open] > summary .sd-chip {{ outline: 2px solid {p.RIM}; outline-offset: 1px; }}
.sd-popbody {{ position: absolute; z-index: 1000; left: 0; top: calc(100% + 4px); width: 380px; max-width: 86vw;
              max-height: 70vh; overflow-y: auto; background: {p.SNOW}; color: {p.INK}; border: 1px solid {p.TAN};
              border-top: 4px solid {p.RIM}; border-radius: 6px; padding: .7rem .85rem;
              box-shadow: 0 8px 24px rgba(23,35,43,.28); font-size: .86rem; line-height: 1.45; text-align: left;
              white-space: normal; font-weight: 400; }}
.sd-pop-r .sd-popbody {{ left: auto; right: 0; }}
.sd-pop-title {{ font-family: {SERIF}; color: {p.OCHRE}; font-weight: 700; font-size: 1.02rem; margin-bottom: .3rem; }}
.sd-pop-h {{ font-family: {SERIF}; color: {p.OCHRE}; font-weight: 700; font-size: .9rem; margin: .55rem 0 .15rem 0;
            border-bottom: 2px solid {p.TAN}; }}
.sd-pop-text {{ color: {p.INK}; margin: .18rem 0; }}
.sd-pop-src {{ color: {p.MUTED}; font-size: .78rem; font-style: italic; }}
.sd-adfg {{ font-size: .86rem; }}
.sd-fold {{ margin: .3rem 0; }}
.sd-fold > summary {{ cursor: pointer; color: {p.INK}; padding: 3px 0; }}
.sd-fold > summary b {{ color: {p.OCHRE}; }}
.sd-adfg td {{ padding: 4px 5px; }}
.sd-tag {{ display: inline-block; border-radius: 3px; padding: 0 5px; font-size: .74rem; font-weight: 700;
          margin-right: 3px; }}
.sd-tag.feast {{ background: #fff6e6; color: {p.OCHRE}; border: 1px solid {p.TAN}; }}
.sd-flag {{ display: inline-block; border-radius: 3px; padding: 0 4px; font-size: .68rem; font-weight: 700;
           background: #fff1c2; color: #6b3a00; border: 1px solid #d9b24a; font-family: {SERIF}; font-style: normal;
           vertical-align: middle; }}
.sd-tag.orth, .sd-tag.ortho {{ background: #eef0fa; color: #2b2f6b; border: 1px solid #a9add6; }}
.sd-tag.est {{ background: #fff3d6; color: #7a4b00; border: 1px dashed #c9a24a; font-style: italic; }}
.sd-est {{ margin: 0 0 .45rem 1.1rem; font-size: .88rem; color: {p.MUTED}; }}
.sd-tag.cath {{ background: #f6ecf3; color: #6b1f4f; border: 1px solid #d2a8c3; }}
.sd-swatch {{ display: inline-block; width: .8rem; height: .8rem; border-radius: 50%; border: 1px solid #8a8a8a; margin-right: .2em; vertical-align: -1px; }}
.sd-tag.open {{ background: #e5f2e5; color: #1d5a24; border: 1px solid #9cc79f; }}
a {{ color: {p.LINK}; }}
@media (pointer: coarse) {{
  .sd-grid td {{ height: auto; min-height: 80px; }}
  div[data-testid="stRadio"] label {{ padding: 6px 4px; }}
  button {{ min-height: 44px; }}
}}
@media (max-width: 640px) {{ .sd-title {{ font-size: 1.55rem; }} .sd-big {{ font-size: 1.25rem; }}
  .sd-popbody {{ position: static; width: auto; max-width: none; max-height: none; margin-top: 4px; }} }}
</style>
"""


def force_light(p) -> str:
    """Page ground, Streamlit's own text and the sidebar stay light even when the device is in dark mode."""
    return (f'.stApp, [data-testid="stApp"], [data-testid="stAppViewContainer"], [data-testid="stMain"] '
            f'{{ background-color: {p.ICE} !important; }}\n'
            f'[data-testid="stHeader"] {{ background-color: {p.HEADER_RGBA} !important; }}\n'
            f'[data-testid="stSidebar"] > div:first-child {{ background-color: {p.BIRCH} !important; }}\n'
            + widgets_light(p))


def widgets_light(p) -> str:
    """Streamlit's own widgets in the light colors, even when the theme in .streamlit/config.toml is missing (for
    example when GitHub's web upload skipped the hidden .streamlit folder) and the device is in dark mode, so that
    Streamlit falls back to its dark theme: light labels, dark select boxes and dark radio buttons on the light
    page. With config.toml in place these rules change nothing that can be seen."""
    ink, muted, snow, birch, tan, rim = p.INK, p.MUTED, p.SNOW, p.BIRCH, p.TAN, p.RIM
    PRIMARY = "#c22a2e"    # primaryColor in .streamlit/config.toml (the selected radio button, as with the config)
    return f"""
:root, .stApp {{ color-scheme: light; }}
.stApp, [data-testid="stMain"], [data-testid="stSidebar"], [data-testid="stMarkdownContainer"],
[data-testid="stCaptionContainer"], [data-testid="stText"], [data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label, [data-testid="stRadio"] label,
[data-testid="stRadio"] label p, [data-testid="stCheckbox"] label, [data-testid="stCheckbox"] label p,
[data-testid="stToggle"] label p, [data-testid="stExpander"] summary, [data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary svg, button[role="tab"] p, [data-testid="stHeader"] button,
[data-testid="stHeader"] a, [data-testid="stHeader"] span, [data-testid="stToolbar"] button,
[data-testid="stMetricValue"], [data-testid="stMetricLabel"] {{ color: {ink} !important; }}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
[data-testid="stTooltipIcon"] svg, [data-testid="stTooltipHoverTarget"] svg {{ color: {muted} !important; }}
[data-testid="stTooltipIcon"] svg, [data-testid="stTooltipIcon"] svg * {{ stroke: {muted} !important; }}
[data-testid="stExpander"] details {{ border-color: {tan} !important; background-color: transparent !important; }}
[data-testid="stExpander"] summary:hover, [data-testid="stExpander"] summary:hover p {{ color: {rim} !important; }}
html, body {{ background-color: {p.ICE} !important; }}
[data-testid="stRadioOption"] > div > div:first-child {{ background-color: {snow} !important;
  box-shadow: inset 0 0 0 1px {muted} !important; }}
[data-testid="stRadioOption"][data-selected="true"] > div > div:first-child {{ background-color: {PRIMARY} !important;
  box-shadow: none !important; }}
[data-testid="stRadioOption"] > div > div:first-child > div {{ background-color: {snow} !important; }}
.react-aria-ComboBox > [role="group"], [data-testid="stTextInputRootElement"], [data-testid="stNumberInputContainer"],
[data-testid="stTextAreaRootElement"], [data-testid="stDateInput"] [role="group"], [data-testid="stTimeInput"] [role="group"] {{
  background-color: {birch} !important; border-color: {tan} !important; color: {ink} !important; }}
.react-aria-ComboBox input, [data-testid="stTextInputRootElement"] input, [data-testid="stNumberInputContainer"] input,
[data-testid="stTextAreaRootElement"] textarea, [data-testid="stDateInput"] input, [data-testid="stDateInput"] [role="group"] *,
.react-aria-ComboBox > [role="group"] > button, [data-testid="stNumberInputContainer"] button {{ color: {ink} !important;
  -webkit-text-fill-color: {ink} !important; }}
.react-aria-ComboBox input::placeholder, [data-testid="stTextInputRootElement"] input::placeholder {{ color: {muted} !important;
  -webkit-text-fill-color: {muted} !important; opacity: .8; }}
[data-testid="stSelectboxVirtualDropdown"], [data-testid="stSelectboxVirtualDropdown"] > div, [role="listbox"], [role="dialog"],
[data-testid="stPopoverBody"], [data-testid="stTooltipContent"] {{ background-color: {snow} !important; color: {ink} !important; }}
[role="listbox"] [role="option"], [role="listbox"] [role="option"] *, [data-testid="stTooltipContent"] * {{
  color: {ink} !important; }}
[role="listbox"] [role="option"][data-focused="true"] > div, [role="listbox"] [role="option"]:hover > div {{
  background-color: {birch} !important; }}
[data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-tertiary"], [data-testid="stDownloadButton"] button {{
  background-color: {snow} !important; color: {ink} !important; border-color: {tan} !important; }}
[data-testid="stBaseButton-secondary"] p, [data-testid="stDownloadButton"] button p {{ color: {ink} !important; }}
[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primary"] * {{ color: #ffffff !important; }}
[data-baseweb="tab-list"] {{ background-color: transparent !important; }}
[data-baseweb="slider"] [role="slider"] {{ background-color: {PRIMARY} !important; }}
[data-testid="stSliderTickBarMin"], [data-testid="stSliderTickBarMax"], [data-testid="stSliderThumbValue"] {{ color: {ink} !important; }}
[data-testid="stTable"] table, [data-testid="stTable"] th, [data-testid="stTable"] td {{ color: {ink} !important;
  border-color: {tan} !important; }}
"""


def apply(p):
    st.html(css(p))
    st.html("<style>" + force_light(p) + "</style>")


def span(text: str, lang: str, cls: str = "sd-lt-i") -> str:
    """Native-language text, tagged with its ISO 639-3 code for the browser and screen readers."""
    return f"<span class='{cls}' lang='{lang}'>{html.escape(text)}</span>"


def card(title: str, body: str) -> str:
    return f"<div class='sd-card'><h3>{title}</h3>{body}</div>"


def beads_html() -> str:
    return "<div class='sd-beads' role='presentation'></div>"


def header_html(motif_html: str, title: str, sub_html: str) -> str:
    return (f"<div class='sd-head'>{motif_html}<div><div class='sd-title'>{html.escape(title)}</div>"
            f"<div class='sd-sub'>{sub_html}</div></div></div><div class='sd-beads' role='presentation'></div>")
