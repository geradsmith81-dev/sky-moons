# Sky Dodetili: validation record

> **Sky Moons note.** This page comes from the stand-alone Sky Dodetili app, the Lower Tanana app that is now part of Sky Moons. Its Lower Tanana files are now in `languages/lower_tanana/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Each entry records a check that was actually run, the date, the command and its printed result.

## Episcopal calendar data against Lesser Feasts and Fasts 2024

- Date: 8 December 2026
- Source: Lesser Feasts and Fasts 2024, final corrected version posted 10 March 2025
  (www.episcopalcommonprayer.org). The calendar is on PDF pages 15-26 (printed pages 7-18); the script
  reads PDF pages 15-30 and stops at the next section of the book.
- Command: `python tools/check_episcopal.py LFF2024.pdf`
- Result: `app rows: 280; dates in app: 278; dates in PDF: 278; differences: 0` (exit code 0).
  Two dates carry two names each, so 280 rows cover 278 dates.
- A first run reported one difference on 31 December, caused by the script reading past the end of the
  calendar into the next section of the book; the end-of-calendar marker was corrected and the check re-run.

## Lower Tanana words and quotations against the Lower Tanana Dene Dictionary

- Date: 8 December 2026
- Source: Kari (2024), Lower Tanana Dene Dictionary, PDF (printed page = PDF page - 52).
- Command: `python tools/check_ltdd.py LTDD.pdf`
- Result: `forms checked: 81; alphabet examples: 49; quotations: 35; failures: 0` (exit code 0).
  Forms are checked on the printed page the app cites; quotations ignoring case and punctuation.
- The tool was also run with one form given a wrong page and one altered quotation added; it reported both
  (2 failures, exit code 1). An earlier version of the leap-moon note quoted the wording of p. 197 ("moving up")
  with the citation p. 112; it now quotes p. 112 exactly.

## Leap rule against Sky Luach's fixed Hebrew calendar

- Date: 8 December 2026. `hebrew_rule.nisan_1(y)` and `hebrew_rule.is_leap(y)` were compared with
  Sky Luach's `fixed_calendar.to_gregorian(y, NISAN, 1)` and `fixed_calendar.is_leap(y)` for AM 5600-5920.
- Result: 321 years, 0 differences.

## Western Easter against Sky Paschalion

- Date: 8 December 2026. `episcopal.easter(y)` was compared with Sky Paschalion's
  `paschalion.western_easter(y)` for 1900-2100.
- Result: 201 years, 0 differences.

## Moons at Fairbanks, 2000-2040 (first-crescent rule, naked eye, Hebrew cycle)

- Date: 8 December 2026. `lunar.build(Rules(64.8378, -147.7164, "America/Anchorage"), 2000, 2040)`.
- 507 moons: 269 of 30 days, 238 of 29 days. 128 moons began without a predicted sighting (by month of the
  new moon: Apr 1, May 11, Jun 18, Jul 16, Aug 20, Sep 19, Oct 16, Nov 18, Dec 9). Day 1 fell 1 day (4 moons),
  2 days (153), 3 days (323) or 4 days (27) after the local date of the new moon. In every year the number of
  moons (12 or 13) matched the Hebrew leap rule.

## Automated tests

- Command: `python -m pytest tests -q -p no:cacheprovider` (Streamlit 1.66.1, Python 3.14, offline).
- Result: 39 passed (8 December 2026, Streamlit 1.67.0, Python 3.14 in a Linux sandbox): page sweep (all 8 pages with both moon rules, phone layout, hosted copy
  without desktop controls), moon lengths and continuity 2018-2032, leap years against the Hebrew rule, Nisan
  moon placement, weekdays, Lower Tanana spelling (NFC, straight apostrophes, looped ɬ), subsistence notes and
  motifs present for every moon, Easter dates, Episcopal transfers, the ADF&G date parsing, a church-year note for all 280 calendar names and for every feast, fast, season and devotion shown from 2024 to 2031, the year wheel delivered as an image, the Alaska Orthodox dates (Christmas 7 January, Theophany 19 January, Orthodox Pascha 2024-2027, Herman, Olga and the Synaxis of Alaska on their Julian dates), the Moon page showing only major church days, and the crescent-tilt readings.
- The visual layout (Today, Moon, Year wheel, an open pop-up) was checked on screenshots of the pages' HTML
  rendered by Microsoft Edge; the live Streamlit page itself could not be screenshotted in the test sandbox.

## Year wheel (fixed 8 December 2026)

- Fault: the Year page showed the table of moons but no wheel. Streamlit's `st.html` sanitises its HTML and removes inline `<svg>` elements, so the wheel never reached the browser.
- Fix: `wheel.img_tag` sends the same SVG as an `<img>` with a data URI. Checked in headless Chromium against the running app: the image loads (900 px natural width) and draws all moons, seasons and rock-art motifs.

## Alaska Orthodox calendar (8 December 2026)

- `python tools/check_orthodox.py <sky-paschalion>` against Sky Paschalion (app zip of 8 December 2026), its Orthodox Church in America entry given the Julian fixed calendar: 1900-2100, 6,030 feast dates, 1,206 fast periods and 19,095 saints' days compared; 0 differences.
- The five added saints of Alaska were checked to fall on their Julian dates (24 September, 26 July, 28 October O.S.) every year 1901-2099. Sources: oca.org saint pages and the Proclamation of Glorification of St Olga ("November 10 (October 28, old style)").

## Cannon 2021 additions (8 December 2026)

- `python tools/check_ltdd.py <LTDD.pdf>`: 103 forms (22 new sky words), 49 alphabet examples and 40 quotations, 0 failures. Cannon page numbers are the dissertation's printed pages, located from its text.

## Plants, medicine and materials (8 December 2026)

- 28 new subsistence notes (plants, berries, sap, medicines, materials and tools, and further fish, birds and small game) and 27 Lower Tanana plant and harvest words. `python tools/check_ltdd.py <LTDD.pdf>`: 130 forms, 49 alphabet examples and 68 quotations, 0 failures.
