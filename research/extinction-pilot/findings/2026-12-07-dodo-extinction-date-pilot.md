# Dodo extinction date: sighting-record pilot, 7 December 2026

Internal research record. Calculations by Claude (Opus 5.5); the literature inputs were gathered by an Opus subagent (`verification/dodo-extinction-estimates-literature.md`). Nothing here has been checked by a historian or a statistician. No public atlas data was changed.

## What was done

1. **A typed sighting record** (`sightings/dodo.json`, 27 entries, 1598–1691). Every entry points to the pilot's reconciled copy of Cheke & Parish 2020 Table A1 (`harness/baselines/dodo.json`) or to the pilot ledger (`ledger/records.jsonl`). Each is typed by place (mainland, islet, bird kept outside Mauritius), kind of evidence (described, named only, relayed, statement of absence) and identification (dodo, probable dodo, contested, red hen). Records from one voyage or stay form one group and count as one sighting. The identifications are this pilot's working classification, used to test sensitivity; they are not settled.
2. **Two estimators** (`sightings/estimators.py`): optimal linear estimation (OLE; Roberts & Solow 2003) and Solow's 1993 constant-rate test. The OLE code reproduces Roberts & Solow's published result from their own sighting list: computed 1690.4 (95% interval 1669.1–1798.9; shape 0.385) against published 1690 (1669–1797; 0.39). With Simon's 1674 claim added, computed 1699.9 (1679.0–1791.2) against published 1700 (1679–1790). The small difference in the upper bound is probably rounding.
3. **Six readings of the record and every combination of the three contested late records** (`sightings/run_dodo.py`; output in `sightings/dodo-results.json`). Tests: `tests/test_sightings.py`.

## Results (OLE on the ten most recent sightings)

| Reading | Estimate | 95% interval |
|---|---|---|
| Roberts & Solow 2003 list (replication) | 1690 | 1669–1799 |
| A. Certain records as Cheke & Parish 2020 classify them | 1696 | 1674–1835 |
| B. A + probable name-only records already in print (1616, 1625, 1629, 1632) | 1687 | 1669–1786 |
| C. B + the 1615 VOC journal record | 1690 | 1673–1812 |
| D. C + the 1647 Japan bird | 1683 | 1667–1762 |
| E. Mainland records only (C without the 1662 islet record) | 1644 | 1638–1666 |
| F. D + Simon (dated 1664), Harry 1681 and Lamotius 1685–88 as dodos | 1707 | 1691–1779 |

Adding the contested records one at a time to D: Simon alone gives 1673 (1665–1712), because it shortens the gap after 1662; Harry alone 1711 (1689–1829); Lamotius alone 1726 (1701–1883).

Solow's constant-rate test rejects survival to 1700 in readings A–E (p ≤ 0.009) and not in F (p = 0.105). That test assumes a steady sighting rate, which a record driven by ship visits and settlement does not have, so it is reported for comparison only.

## What the results show

- **The new 1615 record hardly changes the estimate** (1687 to 1690). OLE draws almost all its information from the spacing of the latest sightings, so filling gaps in the 1610s and 1620s matters little. New early records are useful as history, not for dating the extinction.
- **The published disagreement is mostly about whether the 1662 islet sighting belongs with the mainland record.** Mainland records alone give 1644 with an upper bound of 1666. That fits Cheke's mainland extinction in the 1640s. The 1662 Ile d'Ambre sighting falls inside that interval, so it is not statistically surprising as the end of the mainland series. Roberts (2013) made a related argument from the same fact. Pooling it with the mainland records is what produces the estimates near 1690.
- **Which late records count matters far more than any statistical choice.** Lamotius's "dodaarsen" of 1685–88 alone moves the estimate from 1683 to 1726. Cheke & Parish (2020) argue that these birds were very probably red hens. The statistics cannot settle that question; only the texts can.
- **The intervals are wide in every reading** (often a century). The record is too short and too uneven for a precise date, as Cheke & Parish say.

## Limits

- **OLE treats a gap in sightings as rarity.** In the dodo record, many gaps reflect who was writing and what they recorded. The first Dutch settlement (1638–1658) left no known faunal lists; the island was unoccupied from 1658 to 1664. Some later registers record animals but no birds at all (Wreede 1669–70, read in full by the pilot). Silence in those years says little about the dodo.
- The identification of each name-only record rests on the published argument that "dodaersen" meant the dodo before 1664 and the red hen after.
- The date assigned to Simon's claim (1664, the earliest plausible year) is a choice. Its range is 1662–1674.
- The paywalled studies that could change these inputs are listed in the literature note. They include Hume, Martill & Dewdney 2004, whose sighting list and k are not known (an estimate of 1693, 1688–1715, is reported second-hand), Cheke 2006 and Roberts 2013.

## Next step: a record of observation effort

The likely route to a genuinely new result is to count, for each year, the surviving documents that record Mauritian birds at all, and whether they name a dodo. Then a model can treat each such document as a survey with a detection probability, so that silence counts only where someone was recording birds. The GLOBALISE VOC corpus is the main source for 1638–1710. The pilot has already read in full several registers from 1667 to 1685. Some record no birds; Lamotius's 1677–78 register records geese but no dodaarsen. Building this effort series is a reading task suited to Opus agents. The statistical model (a sighting record with per-year detection probability, as in the uncertain-sighting literature) is a small addition to the code here.
