# How Sky Moons works

Sky Moons is one calendar app for several Alaska Dene languages. It joins five earlier apps into one program:

| Language | Earlier app | Language pack |
|---|---|---|
| Lower Tanana (the default) | Sky Dodetili | `languages/lower_tanana/` |
| Middle Tanana | Sky Unenh | `languages/middle_tanana/` |
| Tanacross | Sky Gheldzeey | `languages/tanacross/` |
| Upper Tanana | Sky Ch'aldzeek | `languages/upper_tanana/` |
| Koyukon | Sky Dołt'ol | `languages/koyukon/` |

The language picker at the top of the page switches between them. The choice is also kept in the page address
(`?lang=koyukon`, for example), so a bookmark or a shared link opens in the same language. Lower Tanana is the
default, and its icon is the program's desktop icon.

More languages can be added later without changing the rest of the program: see
[docs/ADDING_A_LANGUAGE.md](docs/ADDING_A_LANGUAGE.md).

## The parts of the program

- `app.py` is the page itself: the language picker, the settings panel (place, year rules and church calendars)
  and the eight pages (Today, Moon, Year wheel, the cycle page, Church year, Subsistence & ADF&G, the reading page,
  and How it works).
- `core/` is the engine that every language shares, kept in one copy:
  - `sky_engine.py` works out new moons, full moons, sunrise, sunset and the solstices from the NASA JPL DE440s
    ephemeris (`ephem/de440s.bsp`), using Skyfield.
  - `episcopal*.py`, `orthodox*.py`, `catholic*.py` and `hebrew_rule.py` are the church calendars.
  - `church_history.py` is the corrected history of the missions and the Comity Plan (see below).
  - `adfg.py` reads the ADF&G season table in `data/adfg_seasons.csv`; `docs/ADFG_SOURCES.md` describes it.
  - `places.py` and `locator.py` find places; `rockart.py` serves the rock-art images in `assets/rockart/`.
  - `theme_base.py` holds the page style that each language colors in its own way.
- `languages/<id>/` holds everything that belongs to one language: its words and their sources, how it counts
  moons and years, what each page says, its lore and seasonal round, its starting places, and its colors.
  `docs/<id>/` holds that language's own notes (HOW_IT_WORKS, VALIDATION and, for most, WORD_SOURCES), carried over
  from the earlier app.
- `sharedcore/`, `desktop.py`, `app_spec.py` and the `.pyw` files (in the Windows desktop copy) start the program on Windows, make the desktop
  icon and share the calendar on the local network, as the earlier apps did. Sky Moons runs on port 8525.
- `tests/` checks that every page of every language opens, and that the calendars are right.

## Church and mission history

The church notes were corrected against Williams, "The Comity Agreement: Unity and Disunity among the Christian
Churches of Alaska" (in *The Alaska Native Reader*, 2009, pp. 151-162), and the Alaska Comity Plan map of about
1890 that Williams published (`assets/comity_plan_map_c1890.jpg`). The main points, with Williams's page numbers, are in
`core/church_history.py`, which also shows a Comity Plan card with the map at the bottom of the Church year page.

- The Comity Plan was the Protestant missions' agreement of the mid-1880s, brokered by Sheldon Jackson, to divide
  Alaska among them. It gave the Episcopal Church the Yukon valley, which includes the Tanana. The Russian Orthodox
  and Roman Catholic churches were never part of it.
- Anglican work on the Yukon began at Fort Yukon in 1847, with the Hudson's Bay Company, and reached Nuklukayet,
  near Tanana, in 1883. The Episcopal mission at Anvik opened in 1887.
- Catholic priests were at Nulato in 1877-78. The Jesuits made Nulato their first Yukon mission in 1887 (Father
  Tosi) and opened Holy Cross in 1888.
- The Orthodox were baptizing on the lower Yukon from the 1840s (Ikogmiut, later Russian Mission, 1845).
- In Fairbanks, a Catholic mission came in 1902 before the first Episcopal service.

Quotations from sources are left exactly as published.
