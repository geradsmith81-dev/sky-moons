# Sky Moons

Alaska Native calendars of moons, from NASA JPL astronomy (DE440s via Skyfield), in five languages, with English translations, for any place you choose.

| Language | Calendar | Starts at | Address |
|---|---|---|---|
| **Lower Tanana** (the default) | Sky Dodetili | Troth Yeddha', Fairbanks | `?lang=lower_tanana` |
| Middle Tanana | Sky Unenh | Salcha | `?lang=middle_tanana` |
| Tanacross | Sky Gheldzeey | Tanacross | `?lang=tanacross` |
| Upper Tanana | Sky Ch'aldzeek | Tetlin | `?lang=upper_tanana` |
| Koyukon | Sky Dołt'ol | Nulato | `?lang=koyukon` |

- **Pick the language** at the top right of the page. The choice is kept in the page address, so a bookmark (for example `https://sky-moons.streamlit.app/?lang=koyukon`) opens the same language.
- **Pages:** Today (the day of the moon, the moon's name, the day of the week, the phase, sunrise and sunset, and what people hunted, fished, trapped, gathered and stored in this moon), Moon, Year wheel, the 19-year cycle (Lower Tanana) or 12 and 13 moons (the others), Church year (Episcopal, Alaska Orthodox and Roman Catholic, with the history of the churches and the Comity Plan of the 1880s), Subsistence & ADF&G (with harvest seasons for the plants, marked "estimate" where they are the app's own estimates), and Reading (the alphabet with an example word for each letter).
- Many forms in the Middle Tanana, Tanacross, Upper Tanana and Koyukon calendars are marked "derived: check" or "composed: check": they were built for these calendars from attested words and need checking with speakers. Every word and its source: `docs/<language>/WORD_SOURCES.md`.
- **ADF&G seasons** for Units 20A, 20B, 20C and 20F and the Tanana River fisheries, regulatory year 2026-2027 (`docs/ADFG_SOURCES.md`). Seasons change by emergency order: check www.adfg.alaska.gov before you go.
- **More languages** can be added as folders in `languages/` (see `docs/ADDING_A_LANGUAGE.md`).

See `HOW_IT_WORKS.md` for how the moons are counted, and `docs/<language>/` for each language's notes and checks.

## Put it online (GitHub + Streamlit Community Cloud)

1. On github.com, create a new repository named `sky-moons`.
2. Choose **Add file → Upload files** and drag in *everything in this folder*. Upload the `assets`, `core`, `data`, `docs`, `ephem`, `languages`, `sharedcore`, `tests` and `tools` folders as folders.
3. Browsers often skip the hidden `.streamlit` folder. If it is missing after the upload, choose **Add file → Create new file**, type the name `.streamlit/config.toml`, and paste the *contents* of `config.toml for GitHub (paste).txt`. **Do not skip this step.** Without `.streamlit/config.toml`, a phone or computer in dark mode gets Streamlit's dark theme on Sky Moons' light page (the app's own style sheet now covers most of this, but tables and some widgets still follow the theme). Whenever `.streamlit/config.toml` changes, paste the new `config.toml for GitHub (paste).txt` into it on GitHub too.
4. At https://share.streamlit.io choose **Create app**, select the repository, branch `main` and file `app.py`. Under **Advanced settings** pick **Python 3.12**, and set the app's address to `sky-moons` (the launcher opens https://sky-moons.streamlit.app/), then **Deploy**.
5. The first start downloads the NASA JPL file (32.7 MB) if `ephem/de440s.bsp` was not uploaded.

## Run it on a computer

```
pip install -r requirements.txt
streamlit run app.py
```

The Windows desktop copy (with the desktop icon, offline use and sharing on the local network) is the separate SkyMoonsApp download.

## License

Copyright (c) 2026 Gerad Smith. All rights reserved. Free of charge for personal, non-commercial and teaching use only; see [LICENSE](LICENSE). The words, quotations, drawings, map and data from other sources keep their own terms: see [THIRD_PARTY.md](THIRD_PARTY.md).
