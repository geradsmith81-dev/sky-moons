# Sky Gheldzeey: validation record

> **Sky Moons note.** This page comes from the stand-alone Sky Gheldzeey app, the Tanacross app that is now part of Sky Moons. Its Tanacross files are now in `languages/tanacross/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Each entry records a check that was actually run, the date, the command and its printed result. Checks that
were not run say so, with the reason.

## Tanacross words and quotations

- Date: 9 December 2026
- Sources: the Tanacross Learners' Dictionary (Arnold and Holton 2009), from a PDF of the online dictionary's
  pages (printed 8 December 2026, 174 pages, supplied by Gerad Smith); McRoy, *Beginning Tanacross Dictionary*
  (1973), read from the PDF page images; Haynes and Simeone 2007, Simeone 1990 and Smith 2020 as text extracted
  from their PDFs; Simeone 1998 as OCR text of the scanned PDF.
- Command: `python tools/check_tcwords.py --src hs07=HaynesSimeone2007.txt sim90=Simeone1990.txt
  sim98=Simeone1998.txt smith20=Smith2020.txt`
- Result: `words: 167 forms checked; quotations: 56 checked; all good` (exit code 0).
- The structure check confirms that each attested form cites a TLD headword or a McRoy (or ethnography) page,
  that each composed or derived form lists its parts with a citation for each, and that every form is NFC with
  straight apostrophes, the barred l (ł) and no unconverted underline brackets.
- TLD forms against the dictionary pages: the PDF's hidden OCR text misreads the special letters (ł, į, ą, the
  tone marks and the underlines), so every TLD entry the app uses (the eleven month names and about 45 other
  entries) was cropped from the page images at 300 dpi and read by eye. Each form in `tc_words.py` was then
  written as the page shows it, with its tone marks and underlined letters. An earlier build, made from a Word
  file of the same scan, had read several letters wrongly (for example zaa' for S̲ăa', diłtsiig for dit-tsiig,
  ldįįkeey for łdíikeey); all were corrected from the page images, and no form now carries a 'spelling: check'
  flag.
- Quotations are compared ignoring case, spacing and punctuation. The printed page of each quotation was found by a
  script that looks up its words in the source text and reads the page number printed on that page.
- **Not checked by machine:** that each McRoy form is spelled exactly as on McRoy's page. McRoy is a typed list
  with hand-drawn underlines and hooks that the OCR text does not keep, so each form was read from the page images
  by eye.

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

## Year rule (solstice anchor, thirteenth moon at the end of the year)

- Date: 9 December 2026. `lunar.build(Rules(63.3762, -143.3570, "America/Anchorage"), 1951, 2100)` (Tanacross).
- 150 years: 55 of 13 moons (about 7 in 19). The first moon of a year began between 25 August and 24 September.
  In every year the December moon held the December solstice (also a test, at Fairbanks, 2018-2032), and in every
  year of 13 moons the 13th moon came last.
- The year 2026-27 has 12 moons, from 13 September 2026 to 2 September 2027; 8 December 2026 is day 28 of
  Demee S̲ăa', moon 3. The year 2027-28 has 13 moons.

## Automated tests

- Command: `python -m pytest tests -q -p no:cacheprovider` (Streamlit 1.67.0, Python 3.13 on Linux, offline,
  run on a copy of the app folder).
- Result: 55 passed (9 December 2026): page sweep (all 8 pages with both moon rules, phone layout, hosted copy
  without desktop controls); moon lengths and continuity; 12 or 13 moons in the right order, with the 13th moon
  last; the late-August-to-September start; the December moon holding the solstice; the Hebrew-cycle option; Tanacross
  spelling (NFC, straight apostrophes, barred ł, no leftover underline brackets); every attested word citing a TLD headword
  or a page, with 'spelling: check' exactly where a reading note is given, and every other word flagged with its
  parts; eleven moon names attested in the TLD and the other two flagged 'derived: check' with their parts;
  subsistence notes with page citations and motifs for every moon; every ethnographic note citing a page; Easter
  and Episcopal transfers; summaries for every church name; text contrast of at least 7:1; the ADF&G date parsing
  and the Tanacross-country area group; Orthodox Pascha and Julian fixed days; summaries for every Orthodox item;
  the Moon page showing only the major church days; Cannon notes citing pages; the Church year statement word for
  word; Julian dates; the wheel picture; the harvest words and the Orthodox history shown on their pages.
- Live app, 9 December 2026: `streamlit run app.py` (port 8518) opened in Google Chrome (headless, driven by
  Playwright). All eight pages opened with no error box; the Today, Year wheel and Reading Tanacross pages were
  checked on screenshots. That check found the Middle Tanana word tetth zaa' still in the center of the year
  wheel; it was replaced with the Tanacross word for 'moon'. The check was repeated after the TLD month names were
  added.
- Not run: the tests on Windows, and the installer, desktop icon and network sharing. These need Windows and
  were not available in this build.

## Leap rule and Easter

`hebrew_rule.py` and `episcopal.easter()` are unchanged from Sky Dodetili, where they were compared with Sky Luach
(AM 5600-5920, 0 differences) and Sky Paschalion (1900-2100, 0 differences). Not re-run here.
