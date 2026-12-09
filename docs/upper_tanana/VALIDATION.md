# Sky Ch'aldzeek: validation record

> **Sky Moons note.** This page comes from the stand-alone Sky Chaldzeek app, the Upper Tanana app that is now part of Sky Moons. Its Upper Tanana files are now in `languages/upper_tanana/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Each entry records a check that was actually run, the date, the command and its printed result. Checks that
were not run say so, with the reason.

## Upper Tanana words and quotations

- Date: 9 December 2026
- Sources: Paul Milanowski, *Nee'aaneegn' Tetlin Dictionary* (2007), a scanned PDF supplied by Gerad Smith;
  McKennan, *The Upper Tanana Indians* (1959) and Mishler and Simeone (eds.), *Tanana and Chandalar* (2006), PDFs
  supplied by Gerad Smith. Every Tetlin form the app uses was read from the dictionary's page images by eye
  (the scan's OCR text was used only to find entries), including the 34 plant words of the Berries and Plant
  categories (NV pp. 3, 15). McKennan's thirteen moon names and alternatives were read from the page images of
  pp. 111-112.
- Command: `python tools/check_utwords.py --td ut.txt --src mck59=McKennan1959.txt mck06=McKennanJournals.txt`
  (pdftotext output of each PDF).
- Result: `words: 204 forms checked`, `quotations: 63 checked`, `all good` (exit code 0). The structure check
  confirms that each attested form cites a TD section and page or McKennan 1959 and a page, that each composed or
  derived form lists its parts with a citation for each, and that every form is NFC with straight apostrophes.
  The quotation check finds every passage in double quotes from McKennan 1959 and the journals in the text of the
  book (ignoring case, spacing and punctuation).
- The `--td` option lists 28 attested forms it cannot find in the dictionary's OCR text; each was looked up on
  the page image and is in the dictionary as cited. The misses are OCR misreadings of ł, ü and the hooks.
- Page numbers: each McKennan and journal citation was taken from the printed page number on the page where the
  passage stands, found with a script and checked against the page headers.
- One quotation was shortened because the OCR text misreads its first word (McKennan 1959 p. 34, "Mter" for
  "After").
- **Not re-run here:** the word-for-word check of the English quotations from Haynes and Simeone 2007, Simeone
  1990 and 1998 and Smith 2020. Those neighbor notes are unchanged from Sky Gheldzeey, where the check passed
  (37 quotations); the source PDFs were not available in this build.
- **Not checked by anyone yet:** the thirteen Tetlin-spelling moon names (built from McKennan's names), the day
  names and the phase phrases. They are proposals and need checking with Upper Tanana speakers.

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

## Year rule (solstice anchor, October start, thirteenth moon at the end of the year)

- Date: 9 December 2026. `lunar.build(Rules(63.1369, -142.5203, "America/Anchorage"), 1951, 2100)` (Tetlin).
- 150 years: 55 of 13 moons (about 7 in 19). The first moon of a year began between 24 September and 23 October.
  In every year the December moon held the December solstice (also a test, at Fairbanks, 2018-2032), and in every
  year of 13 moons the 13th moon came last.
- The year 2025-26 has 13 moons, the last ending on 12 October 2026. The year 2026-27 has 12 moons, from
  13 October 2026 to 1 October 2027; 8 December 2026 is day 28 of *dibee saa* (McKennan's *tabe-sa*), moon 2.

## Automated tests

- Command: `python -m pytest tests -q -p no:cacheprovider` (Streamlit 1.67.0, Python 3.13 on Linux, offline,
  run on a copy of the app folder).
- Result: 59 passed (9 December 2026): page sweep (all 8 pages with both moon rules, phone layout, hosted copy
  without desktop controls); moon lengths and continuity; 12 or 13 moons in the right order, with the 13th moon
  last; the October start; the December moon holding the solstice; the Hebrew-cycle option; Upper Tanana spelling
  (NFC, straight apostrophes); every attested word citing a TD section and page; all thirteen moon names flagged
  'derived: check' with parts that spell the name and McKennan's form and page beside each; McKennan's notes for
  every month citing pages; the plant words attested in the dictionary; the Tetlin sentences citing the dictionary; Sunday as the
  dictionary's holiday word; subsistence notes with page citations and motifs for every moon; Easter and Episcopal
  transfers; summaries for every church name; text contrast of at least 7:1; the ADF&G date parsing and the
  Upper Tanana area group; Orthodox Pascha and Julian fixed days; the Moon page showing only the major church days;
  Cannon notes citing pages; the Church year statement word for word; Julian dates; the wheel picture.
- Live app, 9 December 2026: `streamlit run app.py --server.port 8519` started and answered its health check
  (HTTP 200). The pages were not looked at in a browser in this build (no browser was available); the page sweep
  test renders every page.
- Not run: the tests on Windows, and the installer, desktop icon and network sharing. These need Windows and
  were not available in this build.

## Leap rule and Easter

`hebrew_rule.py` and `episcopal.easter()` are unchanged from Sky Dodetili, where they were compared with Sky Luach
(AM 5600-5920, 0 differences) and Sky Paschalion (1900-2100, 0 differences). Not re-run here.
