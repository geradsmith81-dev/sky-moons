# Sky Unenh: validation record

> **Sky Moons note.** This page comes from the stand-alone Sky Unenh app, the Middle Tanana app that is now part of Sky Moons. Its Middle Tanana files are now in `languages/middle_tanana/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Each entry records a check that was actually run, the date, the command and its printed result. Checks that
were not run say so, with the reason.

## Middle Tanana words and quotations against the Middle Tanana lexicon

- Date: 8 December 2026
- Source: James Kari, Middle Tanana Dene lexicon, `MTlexicon-current-july10.lex` (version 2.3); Gerad M. Smith,
  *The Gift of the Middle Tanana* (2022), text extracted from the PDF.
- Command: `python tools/check_mtlex.py MTlexicon-current-july10.lex Smith_GiftofMiddleTanana.txt`
- Result (second build, with the Cannon 2021 text as a third file): `forms checked: 128; parts of composed and
  derived forms: 27; lexicon quotations: 22; Smith 2022 quotations: 19; Cannon 2021 quotations: 2; failures: 0`
  (exit code 0). The first build checked 122 forms with 0 failures; the six new forms are the sky words compared in
  Cannon 2021.
- Fifth build with Mishler 1986 (9 December 2026), with the Smith, Cannon and Mishler texts as the second, third
  and fourth files: `forms checked: 136; parts of composed and derived forms: 27; lexicon quotations: 22; Smith 2022
  quotations: 19; Cannon 2021 quotations: 2; Mishler 1986 quotations: 11; failures: 0`. The eight new forms are the
  fishing, food and house words in `mt_words.FISH_WORDS`. To check that the tool would catch an error, it was also
  run on a copy of the Mishler text with one quoted word changed: it reported that quotation (1 failure).
- Plants build (9 December 2026), same four files: `forms checked: 158; parts of composed and derived forms: 27;
  lexicon quotations: 35; Smith 2022 quotations: 22; Cannon 2021 quotations: 2; Mishler 1986 quotations: 11;
  failures: 0`. The 22 new forms are the plant and material words in `mt_words.PLANT_WORDS`.
- The printed page of each Mishler note was found by a script that looks up its words in the OCR text and reads
  the page number printed at the foot of that page.
- Every attested form must be on the cited line of the lexicon file or within the next three lines; so must
  every attested part of a composed or derived form. Quotations are compared ignoring case and punctuation.
- The first run reported 12 failures: five forms cited one to four lines away from where the lexicon writes them
  (tetth zaa', saa, dzęę zaa, saanaat, shęę), the same tetth zaa' line counted again as a part of six phrases, and one Smith quotation that the PDF text splits with a hidden
  hyphen character. The line numbers were corrected, the tool was taught to join words split that way, and the
  check was re-run with 0 failures.
- The tool was also run on a copy with one form given a wrong line; it reported that form (1 failure, exit
  code 1).

## Alaska Orthodox calendar against Sky Paschalion

- Date: 9 December 2026 (fifth build, with all of Sky Paschalion's Orthodox Church in America saints' days; the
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
- New in Sky Unenh: `episcopal_notes.py`, the short summaries shown when a feast, fast, saint's day, Sunday,
  devotion or season name is clicked. A test checks that all 280 calendar names have a summary and that every
  name the calendar produces from 1 January 2026 to 31 December 2028 finds one. A separate run over every day
  from 1 January 2020 to 31 December 2044 found no name without a summary.
- The summaries were written for this app in its own words from the Book of Common Prayer (1979) and Lesser
  Feasts and Fasts 2024. They have not been checked line by line against the books.

## Year rule (solstice anchor)

- Date: 8 December 2026. `lunar.build(Rules(64.8378, -147.7164, "America/Anchorage"), 1950, 2100)`.
- 151 years: 56 of 13 moons (about 7 in 19). The first moon of a year began between 15 August and 13 September.
  In every year saa tsidl held the December solstice (also a test, for 2018-2032).
- The year 2026-27 has 13 moons; 8 December 2026 is day 28 of unenh tatedetiigi, moon 4.

## Automated tests

- Command: `python -m pytest tests -q -p no:cacheprovider` (Streamlit 1.67.0, Python 3.13 on Linux, offline,
  run on a copy of the app folder).
- Result: 56 passed (9 December 2026, build with plants): page sweep (all 8 pages with both moon rules, phone layout, hosted copy
  without desktop controls); moon lengths and continuity; 12 or 13 moons in the right order; the September start;
  saa tsidl holding the solstice; the Hebrew-cycle option; Middle Tanana spelling (NFC, straight apostrophes,
  barred ł); every word attested with a line or flagged with its parts; subsistence notes and motifs for every
  moon; Easter and Episcopal transfers; summaries for every church name; text contrast of at least 7:1; the
  ADF&G date parsing; Orthodox Pascha and Julian fixed days; summaries for every Orthodox item; the Moon page
  showing only the major church days; Cannon notes citing pages; the Church year statement word for word; the Church year page showing one calendar
  at a time with the 'Church calendar' switch; Julian dates; no page sending SVG straight into the page and the
  wheel picture well-formed; every Mishler note citing a page, and the Mishler notes, words and church history
  shown on their pages; every subsistence note citing a page or line and using a known activity; the plants
  card shown. (First build: 39 passed; second: 47; fourth: 48; fifth before Mishler 1986: 52; with Mishler 1986: 54.)
- The two new wheel tests were also run on a copy of the fourth build: both failed there (the wheel was sent as
  inline SVG), as they should.
- Not run: the tests on Windows, and the installer, desktop icon and network sharing. These need Windows and
  were not available in this build.
- The layout of the Today page, the Church page, the year wheel and an open church pop-up was checked on
  screenshots of the pages' HTML rendered by Google Chrome (headless). The live Streamlit page itself was not
  screenshotted. In the second build the Moon page (saa tsidl, 2026-27) and the Church page with the Alaska
  Orthodox column and an open saint pop-up were checked the same way.
- Fifth build, 9 December 2026: the live app (streamlit run, port 8517) was opened in Google Chrome (headless,
  driven by Playwright). Year wheel page: the wheel image is shown (432 by 432 pixels at a 1300-pixel window).
  Church year page: with 'Episcopal' chosen, 13 moon tables with an Episcopal column and none with an Orthodox
  column; with 'Alaska Orthodox' chosen, 13 tables with an Alaska Orthodox column, none with an Episcopal
  column, and 138 Orthodox pop-up names for 2026-27.

## Leap rule and Easter

`hebrew_rule.py` and `episcopal.easter()` are unchanged from Sky Dodetili, where they were compared with Sky Luach
(AM 5600-5920, 0 differences) and Sky Paschalion (1900-2100, 0 differences). Not re-run here.
