# Sky Dołt'ol: validation record

> **Sky Moons note.** This page comes from the stand-alone Sky Doltol app, the Koyukon app that is now part of Sky Moons. Its Koyukon files are now in `languages/koyukon/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Each entry records a check that was actually run, the date, the command and its printed result. Checks that
were not run say so, with the reason.

## Koyukon words

- Date: 9 December 2026
- Source: Jetté and Jones, *Koyukon Athabaskan Dictionary* (2000), the searchable PDF supplied by Gerad Smith
  (printed page = PDF page - 96). The OCR text was used only to find entries; it loses ł, ʉ and ĥ. Every form
  the app uses was read from the page images by eye, cropped at 300 dpi. Corrections made that way include
  taabeeł (OCR taabeel), Nołdlaagh Noghe', Hʉyts'en' Lookk'e Noghe', nodzaanhts'ooggaat and k'edołt'oł.
- Command: `python tools/check_kywords.py --src loy=Loyens.txt gh=GudgelHolmes.txt kad=KAD.txt` (pdftotext
  output of each PDF).
- Result: `structure: 140 forms, 0 problem(s)`: every form cites a KAD page, and the one derived form lists its
  parts. `quotations: 27 not found`: every miss was looked up by eye. The KAD passages were checked on the page
  images (pp. 164, 470, 550, 739); this found and fixed one misquotation (Jetté wrote "Any of these may be inserted
  when necessary", not "according to need"). The Loyens and Gudgel-Holmes misses are OCR errors in the text copies
  (for example "Nuiato" for Nulato, "tc trap" for "to trap") or the two-column layout of Gudgel-Holmes; each
  was read in the text around it.
- **Not checked by anyone yet:** the one derived use (k'edołt'oł for the growing gibbous moon), the app's rule for
  choosing the embolismal month, and the page ranges for Loyens 1966, whose typescript page numbers are not all
  legible in the text copy. These need checking with Koyukon speakers and against the printed pages.

## Roman Catholic calendar against Sky Paschalion

- Date: 9 December 2026. `catholic.year(y, us=False)` (the general Roman calendar) was compared with Sky
  Paschalion's own engine (`feasts.feasts_for('latin_catholic', y)` and `saints.for_year`) for every year
  1900-2099, leaving out the four feasts that `catholic.py` transfers and Sky Paschalion does not.
- Result: `entries 27600 diffs 0`.
- The transfers and the US dates are checked by tests: the Annunciation 2027 on 5 April (25 March is Holy
  Thursday), St Joseph 2035 on 17 March, the Immaculate Conception 2024 on 9 December, the Nativity of St John
  the Baptist 2022 on 23 June; Epiphany 2027 on 3 January, the Ascension on 9 May and Corpus Christi on 30 May
  (US) against 6 January, 6 May and 27 May (general calendar).
- The US practice for the Ascension (all provinces but Boston, Hartford, New York, Newark, Philadelphia and
  Omaha transfer it to Sunday) was confirmed on the web on 9 December 2026 (USCCB and EWTN News pages).

## Alaska Orthodox calendar against Sky Paschalion

- Date: 9 December 2026 (Sky Unenh fifth build, shared unchanged here; with all of Sky Paschalion's Orthodox Church in America saints' days; the
  fourth build compared 8600 entries with 0 differences). `orthodox.py` was compared with Sky Paschalion's own engine (`feasts.feasts_for`,
  `feasts.fasts_for`, `saints.for_year`) with its Orthodox Church in America entry set to the Julian calendar, the
  calendar of the Diocese of Sitka and Alaska, for every year 1900-2099.
- Result: `years: 200; dated entries compared: 26000; years with differences: 0; fast periods compared: 1200;
  years with fast differences: 0`, and Pascha 1900-2099 against `paschalion.eastern_easter`: 0 differences.
- The first run differed only in one-day fasts (Theophany Eve, Good Friday), which Sky Paschalion lists with an
  end date equal to the start; `orthodox.py` now does the same, and the re-run had 0 differences.
- Not in that comparison: St Tikhon (placed on his Julian date, 25 March = 7 April civil, where Sky Paschalion's
  New Calendar entry has 7 April) and the three saints added from oca.org (St Jacob Netsvetov 26 July, the Synaxis
  of All Saints of Alaska 24 September, St Olga of Kwethluk 27 October = 9 November civil). Tests check their
  civil dates in 2026.

## Episcopal calendar data

- `episcopal.py` and `episcopal_data.py` are byte-for-byte the files of Sky Dodetili, where
  `tools/check_episcopal.py` was run against Lesser Feasts and Fasts 2024 (280 rows, 0 differences; see Sky
  Dodetili's VALIDATION.md). Not re-run here: the LFF 2024 PDF was not available in this build.
- Shared with Sky Unenh: `episcopal_notes.py`, the short summaries shown when a feast, fast, saint's day, Sunday,
  devotion or season name is clicked. A test checks that all 280 calendar names have a summary and that every
  name the calendar produces from 1 January 2026 to 31 December 2028 finds one. A separate run over every day
  from 1 January 2020 to 31 December 2044 found no name without a summary.
- The summaries were written for this app in its own words from the Book of Common Prayer (1979) and Lesser
  Feasts and Fasts 2024. They have not been checked line by line against the books.

## Year rule (solstice moon first, Jetté's embolismal months)

- Date: 9 December 2026. `lunar.build(Rules(64.7194, -158.1031, "America/Anchorage"), 1951, 2100)` (Nulato).
- 150 years: 55 of 13 moons (about 7 in 19). In every year the first moon held the December solstice; it began
  between 22 November and 21 December. Embolismal months used: m02 15 times, m06 17, m11 11, m16 12.
- At Fairbanks, 8 December 2026 is in Benenh K'ets'ooneelaa'ee (m15) of 2025-26, a year of 13 moons with
  Benenh Neełkk'aadzaanhyedelaayee (m02); the year 2026-27 has 12 moons and begins on 11 December 2026.

## Automated tests

- Command: `python -m pytest tests -q -p no:cacheprovider` (Streamlit 1.67.0, Python 3.13 on Linux, offline).
- Result: 60 passed (9 December 2026): page sweep (all 8 pages with both moon rules, phone layout, hosted copy
  without desktop controls, the three church calendars, Koyukon material on the Harvest, Church and Reading
  pages); moon lengths and continuity; 12 or 13 moons in Jetté's order; the first month holding the solstice
  (Fairbanks and Nulato); all four embolismal months used, each chosen by its check; Koyukon spelling (NFC,
  straight apostrophes, ł and ʉ); every word citing a KAD page; all sixteen month names and seven day names
  attested; subsistence notes with page citations; Easter; Catholic movable feasts, transfers, US dates, Our
  Lady of the Snows, Sundays, colors and holy days of obligation; Episcopal transfers and summaries; Orthodox
  Pascha and Julian days; text contrast of at least 7:1; ADF&G date parsing; the wheel picture.
- Live app, 9 December 2026: `streamlit run app.py --server.port 8521` started and answered its health check.
  The pages were not looked at in a browser in this build (no browser was available); the page sweep test
  renders every page.
- Not run: the tests on Windows, and the installer, desktop icon and network sharing. These need Windows and
  were not available in this build.

## Easter

`episcopal.easter()` is unchanged from Sky Dodetili, where it was compared with Sky Paschalion (1900-2100,
0 differences); the Catholic comparison above confirms it again for 1900-2099.
