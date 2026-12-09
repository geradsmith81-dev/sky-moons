# Adding a language to Sky Moons

Every language is a folder in `languages/`. The app finds every folder there that holds a `pack.py` and adds it
to the language picker at the next start; nothing else in the program needs to change.

## Steps

1. Copy the language folder that is closest to the new one (for example `languages/upper_tanana/`) to a new folder
   whose name is the new language's ID, in lowercase with underscores: `languages/gwichin/`, for example.
2. Change the files in the new folder, as described below. Begin with `pack.py` and `words.py`.
3. Add the language's icon as `assets/icons/<id>.png` (256 × 256 pixels).
4. Put the language's notes in `docs/<id>/`: at least a HOW_IT_WORKS.md that says where the words come from and how
   the moons are counted. If the language has its own word checker, put it in `languages/<id>/tools/`.
5. Run the tests (`python -m pytest tests -q`). `tests/test_pages.py` opens every page in every language, so the
   new language is checked with the others.
6. Desktop copy only: rebuild the integrity list so the desktop launcher accepts the new files:
   `python -c "from sharedcore.integrity import write_manifest; write_manifest('.')"` from the program folder.
7. Hosted copy: upload the new folders to the GitHub repository; Streamlit Community Cloud restarts the app.
   Then add the language to the home-screen launcher: one line in the `LANGS` list in the launcher's
   `index.html` (its ID, its picker name and its `TITLE`, copied exactly from `pack.py`).

## The files in a language folder

| File | What it holds |
|---|---|
| `pack.py` | What the app needs to know about the language (see the next table). |
| `words.py` | Every word in the language that the app shows, with its gloss and source. Mark forms the app has composed and that still need checking with speakers. |
| `lunar.py` | How the language counts moons and years: `Rules`, `START_RULES`, `LEAP_RULES`, `CRITERIA`, `build(rules, y0, y1)` and `year_of(...)`. |
| `pages.py` | What each page shows: `render_today`, `render_month`, `render_year`, `render_cycle`, `render_church`, `render_harvest`, `render_reading` and `render_about`. |
| `popups.py`, `wheel.py` | The pop-up notes and the year wheel drawing that `pages.py` uses. |
| `lore.py`, `subsistence.py` | Sky lore and the seasonal round. Plants that the sources list without a season get an estimated harvest time in `PLANT_SEASONS` (see `core/plant_seasons.py`); these are always shown marked "estimate". |
| `places.py` | `PRESETS`: the starting places, each with its name in the language. The first one is the default place. |
| `theme.py` | The language's colors, built with `core/theme_base.py`, with `apply()` and `header()`. |

## The settings in pack.py

| Setting | Meaning |
|---|---|
| `ID` | The folder name. |
| `NAME` | The name shown in the language picker. |
| `TITLE` | The calendar's own name, in the language. |
| `ORDER` | Its position in the picker (Lower Tanana is 10; leave gaps). |
| `ICON` | The path of its icon in `assets/icons/`. |
| `ISO` | The ISO 639-3 code. |
| `PLACE_FIELD`, `PRESET_LABEL`, `place_note(place)` | Which field of a place holds its name in the language, the label of the place list, and the caption under the place settings. |
| `PAGE_LABELS` | The names of the cycle page and the reading page. |
| `CHURCHES` | The church calendars offered on the settings panel: `(key, label, help, on by default)`. The keys are `church` (Episcopal), `orthodox` and `catholic`. |
| `ADFG` | Which ADF&G areas are offered (`groups`, built from the group lists in `core/adfg.py`), which are ticked at first (`default`: `"all"` or `"first"`), and a note on the areas not yet compiled (`gap`). |
| `SOURCES` | The sources line shown at the foot of every page. |

## Things that are shared

Do not copy these into a language folder; use them from `core/`:

- the sky engine, the ephemeris and the church calendars (the Roman Catholic year on the Church year page comes from
  `core/catholic_page.py`);
- the church and mission history in `core/church_history.py` (add a statement there for the new language's region,
  sourced as the others are);
- the ADF&G table (`data/adfg_seasons.csv`). If the new language's area is not compiled, say so in `ADFG["gap"]`
  and add a line to section 4 of `docs/ADFG_SOURCES.md`.
