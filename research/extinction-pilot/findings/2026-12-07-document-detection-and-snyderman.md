# Measuring how well documents searched; the effort test on Snyderman et al. 2026. 7 December 2026

Internal research record. Calculations by Claude (Opus 5.5). The Snyderman et al. data and code were located and compared with our record by an Opus subagent (`verification/snyderman-2026-great-auk.md`). Nothing here has been checked by a historian or statistician. Follows `2026-12-07-occasion-records-and-seacow.md`.

*Corrected 7 Dec 2026.* Sections 1–3 were first computed with VOC scan ranges estimated from folio numbers. Most of those ranges were wrong in part, and some pointed at other documents. All have since been checked on the page images, geese mentions were reread to separate wild from kept geese, and 28 missing Mauritius documents were added (8 Dec). The figures in sections 1–3 below are the corrected ones. Details in `2026-12-07-recall-and-dodo-geese.md`.

## 1. How often each kind of Mauritius document mentions animals known to be present

`sightings/document_detection.py` reads the machine text (HTR) of the 156 VOC documents with machine text in the dodo occasion record. It classes each document by its catalogue description and records whether it mentions control animals that were certainly on the island. The deer, pigs and goats were introduced; the giant tortoises, geese, teal and red hen are native. Output: `sightings/results/document-detection.json` and `.txt`.

Share of documents mentioning each animal. Native birds are counted to 1690, while they were still present.

| Document type | Documents | Deer | Pigs | Goats | Tortoises | Geese, teal or red hen (to 1690) |
|---|---|---|---|---|---|---|
| Day register | 12 | 0.67 | 0.67 | 0.58 | 0.33 | 0.27 |
| Report or memorandum | 5 | 0.40 | 0.60 | 0.40 | 0.20 | 0.33 |
| Other | 53 | 0.25 | 0.26 | 0.26 | 0.13 | 0.15 |
| Declaration or attestation | 8 | 0.25 | 0.13 | 0.25 | 0.13 | 0.17 |
| Letter | 70 | 0.39 | 0.19 | 0.23 | 0.19 | 0.14 |
| Resolutions | 8 | 0 | 0 | 0 | 0.13 | 0 |

- **Single documents rarely mention a given animal**, even common and hunted ones. A day register of about 20,000 words names geese in about a quarter of cases while geese were plentiful. A letter to the directors names them in about one case in eight.
- So the silence of any one document about the dodo is weak evidence, and silence across a series is what matters.
- The bird column comes from the text search and includes some kept geese and misread words.
- Day registers search about 1.85 times as well as the average document; resolutions about half as well. These are the "relative strength" figures used below, averaged over the four control mammals and tortoises.
- **Text search problems found and fixed.**
  - The machine text writes "Hartte Beesten" and "harte beesten" for deer; bare "hart" usually means hard or heart, and "gans" usually means whole.
  - The search terms were tuned against the full readings of the Hugo 1673 and Lamotius 1677–78 registers. Deer mentions in day registers rose from 33% to 58% as a result (67% after the scan ranges were corrected).
  - The remaining misses include short documents and words the machine text misreads (recall about 0.9; see the recall check). All rates are lower bounds.

## 2. Checks: geese and the red hen

The same model is run on two native birds whose ends are roughly known. Output: `sightings/results/document-model.txt` and `.json`.

| Species | Last mention in this series | Estimate | Documented end |
|---|---|---|---|
| Geese (Mauritius sheldgoose) | 1682 | 1714 (1684–1758) | Gone by 1698: a letter of that year says the wild geese are gone |
| Red hen | 1696 (Leguat's stay, 1693–96) | 1729 (1699–1759) | Usually put at about 1700 |

Both intervals contain the documented end, but both are wide. (*8 Dec 2026:* after Hugo's 1673 letters to Batavia were read, the checks are geese 1714 (1684–1758) and red hen 1728 (1699–1759); the runaway's cassowary-sized bird of 1674 is no longer counted as a red hen. See `2026-12-08-dodo-red-hen-names.md`.) Wild geese are named in 8 VOC documents and accounts from 1638 to 1682, once kept and imported geese and misread words are removed (the first run counted 13). For the red hen the documented end sits at the lower edge of the interval.

## 3. The dodo with document-type detection

- **Relative strength by document type.** Each VOC document's relative strength comes from the table above. Published ship and travel accounts, which are not in the VOC corpus, get the average strength (1.0), or that of a day register (1.85) as a test of sensitivity.

| Reading | Estimate | P(alive 10 years after last record) |
|---|---|---|
| D. Certain and probable records, 1662 islet included, full record | 1665 (1663–1679) | 0.06 |
| D, with travel accounts at day-register strength | 1667 (1663–1708) | 0.20 |
| E. Mainland only | 1642 (1639–1666) | 0.15 |
| F. D + Simon, Harry, Lamotius as uncertain | 1665 (1663–1679) | 0.06 |
| D, 1638 onward only | 1676 (1663–1764) | 0.57 |

- **Bias in the early voyage list.** The pre-1638 list was compiled largely from accounts that mention the dodo (Cheke & Parish's table of records), with only a few calls whose accounts do not. That makes the dodo look easy to detect, which makes later silence look more informative. Using only 1638 onward removes the bias, but leaves too few dodo records to estimate how often it would have been mentioned, so the interval is wide.
- **Borrowing the rate from geese.** From 1638 to 1682 the documents name wild geese at a rate of 0.14 per unit of document strength. The table asks what follows if the dodo was mentioned as often as geese, or half or a quarter as often.

| Dodo mentioned... | D (1662 islet included) | E (mainland) |
|---|---|---|
| as often as geese | 1668 (1663–1704) | 1651 (1639–1682) |
| half as often | 1676 (1663–1779) | 1657 (1639–1732) |
| a quarter as often | 1701 (1664–1794) | 1667 (1640–1786) |

- **Reading these figures.**
  - If the dodo was mentioned as readily as the geese, the documents make survival past about 1704 unlikely on any reading. If it was mentioned a quarter as often, they say little.
  - The question has become how conspicuous a bird in the dodo's state would have been to these writers, relative to geese. That is a question the sources can address. Gooyer's 1638 list names geese, field-hens, ducks and doves but no dodo, and Mundy says in 1638 that he saw none. Both suggest that by 1638 the dodo was already much rarer than the geese.
  - The method turns the dispute over the dodo's end into one explicit, arguable number, a historical judgment, in place of the estimator's hidden assumption of a constant sighting rate.

## 4. Snyderman et al. 2026: reproduction and the effort test

Snyderman, Burgio, Anderson, Olson, Turvey & Mychajliw, "When dates disagree", *Biology Letters* (4 Nov 2026). The data and code (R) are on figshare and GitHub; local copies are in `data/raw/snyderman2026/` (Git-ignored).

### Reproduction
- `sightings/solow_beet.py` ports their Solow & Beet Model 2 code to Python. Run on their sighting sheets, it reproduces their published likelihood curves to within 1 part in 10⁸ (test in `tests/test_occasions.py`).
- **Their reported dates.** Their reported date is the grid point with the highest likelihood. The posterior is flat, so that point carries little weight. The table gives the posterior median and the central 95% interval from the same curves.

| Run | Published | Median and 95% interval from their curve |
|---|---|---|
| Range-wide | 1860 (1846–1867) | 1856 (1846–1867) |
| Northwest Atlantic | 1860 (1825–1867) | 1853 (1825–1867) |
| Northeast Atlantic | 1851 (1848–1867) | 1854 (1848–1867) |

- **Run labels.** The sheet labelled "Expert & confirmed sightings" reproduces the published run labelled "Unconfirmed & Confirmed Sightings". The posted sheet for the other run has no specimen records and gives a meaningless result. This bears out the agent's finding that the two runs' labels or inputs are mixed up.

### The window matters
- Their model assumes one constant sighting rate from 1527 to 1870. The record is sparse before 1780 and dense in the collecting era after it.
- Run on 1780–1870 only, the same model and data give **1848 (1845–1862)** range-wide, against 1856 (1846–1867) on the full window.
- Part of their later date therefore comes from long gaps in the sixteenth- to eighteenth-century record, which have nothing to do with the 1840s and 1850s.

### Adding the documented searches
Same sightings, 1780–1870. The occasion model is run first on their sightings alone, then with the searches from our record that found no birds (`results/snyderman-compare.txt`).

| Region | Solow & Beet, 1780 on | Occasion model, sightings only | With searches added | P(alive after 1850): sightings only → with searches |
|---|---|---|---|---|
| Range-wide (26 searches) | 1848 (1845–1862) | 1857 (1845–1869) | 1854 (1845–1866) | 0.76 → 0.70 |
| Northeast (18) | 1849 (1845–1860) | 1857 (1845–1869) | 1853 (1845–1868) | 0.76 → 0.62 |
| Northwest (8) | 1836 (1822–1867) | 1848 (1823–1869) | 1835 (1822–1865) | 0.45 → 0.13 |
| Northwest, 1821 Disko record uncertain | 1838 (1818–1868) | 1847 (1818–1868) | 1837 (1816–1867) | 0.43 → 0.25 |

- **The documented searches matter most in the Northwest Atlantic.** The eight used are:
  - Anspach on Newfoundland, 1819;
  - the 1839 *Gloucester Telegraph* report;
  - Stuvitz's landing on Funk Island, 1841, which found only bones;
  - Bonnycastle on the Banks, 1842;
  - Holbøll's residence in Greenland, 1824–42, counted once, at 1842;
  - Bryant's landing on the Bird Rocks, 1860, which lists the breeding birds without the great auk;
  - the McClintock and Young Arctic voyages, 1860;
  - Newton's 1861 inquiries.

  Jukes at Cape Freels (1840) is left out because he did not land.

  With these searches added, survival in the Northwest past 1850 has a probability of 0.13–0.25. Snyderman et al. report 1860 (1825–1867) for the region. Their late Northwest records (Grand Banks 1852, Trinity Bay 1853, Godhavn 1859) are all uncertain, and the searches weigh against them.
- **In the Northeast,** the searches (Eldey 1846 and 1860, Westman 1858, Vardø 1855, St Kilda 1847 and others) narrow the estimate a little but leave survival into the 1850s possible. Few searches after 1844 reached a breeding site.
- **Duplicates in their list.** Their Northwest list counts one missionary's report as six confirmed sightings (1818–1823), and several other reports twice (`verification/snyderman-2026-great-auk.md`). Removing these would lower the sighting rate before the last certain record, which widens every model's interval. That has not been run.

## What these two steps show

- **Measuring document detection with control animals works on this corpus, and the geese check passes, though with a wide interval (1684–1758).** It shows how weak single-document silence is, and turns the dodo question into one parameter that historians can argue about.
- **Documented searches change a published result.** For the Northwest Atlantic, where landings on Funk Island and the Bird Rocks are recorded, survival after 1850 goes from about even odds to about one in five or less. Range-wide the change is small, because few post-1844 searches reached the Icelandic skerries.
- **Neither result needs new statistics.** Both come from treating archival visits that found nothing as data.

## Limits

- **The text search and how documents were classed.** Text search of machine transcriptions undercounts mentions, and the scan ranges are estimates. Document types are assigned from catalogue descriptions by keyword.
- **The relative-strength figures.** Each figure assumes that how often a document type mentions deer, pigs, goats and tortoises reflects how often it would mention a bird. Geese are the closer analogue for the dodo, but there are too few documents to estimate their rate by type.
- **The Snyderman comparison.** It uses their sightings as they score them, without the deduplication and rescoring our record would apply. Our searches stop in 1861, while their window runs to 1870. Searches that are only inquiries (Newton 1861, Rae 1860) are counted the same as landings.
