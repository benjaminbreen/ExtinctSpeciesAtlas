# Observation effort and extinction dates; the Steller's sea cow hunt. 7 December 2026

Internal research record. Calculations by Claude (Opus 5.5). The source records were compiled by Opus subagents; their notes are in `verification/`. I checked the key quotations listed under "Checks made" below. Nothing here has been checked by a historian, statistician or geneticist. No public atlas data was changed.

## 1. What was built

- **Occasion records** (`sightings/*-occasions.json`, format in `sightings/occasions-schema.md`). Each record lists every documented opportunity to observe a species, not only the sightings: a voyage, a register, an inspection. Each entry says whether the source records animals at all, and what it says about the species.

| Species | Occasions | Span | Notes |
|---|---|---|---|
| Dodo | 188 | 1598–1710 | 166 from VOC documents; 96 record wild animals (corrected 7–8 Dec 2026, see `2026-12-07-recall-and-dodo-geese.md`). `verification/dodo-effort-series.md` |
| Great auk | 106 | 1780–1860 | 46 Icelandic expeditions; whether each landed. `verification/great-auk-occasion-record.md` |
| Steller's sea cow | 45 | 1741–1883 | Every known party on the Commander Islands to 1801, and the later claims. `verification/seacow-voyage-record.md` |
| Aurochs (Jaktorów) | 16 | 1533–1755 | Royal inspections with herd counts. `verification/aurochs-jaktorow-record.md` |

- **An occasion model** (`sightings/effort_model.py`). Each occasion that recorded animals is treated as a search. A search detects the species with a probability that may fall as the population declines. The model gives a probability for each extinction year, and averages over how quickly detection fell. Contested records can be weighted as possibly false.
- **A simulation test** (`sightings/simulate.py`, results in `sightings/results/`). It compares the occasion model with optimal linear estimation (OLE, Roberts & Solow 2003) and Solow's 1993 test on simulated records with known extinction dates.
- **A sea cow population model** (`seacow/model.py`, `seacow/run_seacow.py`, results in `seacow/results.json`). It is age-structured and stochastic, and simulates females only.
- Tests: `tests/test_occasions.py`.

## 2. Simulation: when the standard estimators fail

Each set of 200 simulated records had a known extinction year, a fixed pattern of effort (constant, falling, rising, or with a 15-year gap shortly before the end), and detection that was either constant or falling as the population declined. The figures below are the share of 95% intervals that contained the true year.

| Effort pattern; detection falls with population | OLE | Solow 1993 | Occasion model |
|---|---|---|---|
| Constant | 0.85 | 0.32 | 0.97 |
| Falling | 0.84 | 0.19 | 0.98 |
| Rising | 0.82 | 0.60 | 0.97 |
| Gap before the end | 0.33 | 0.37 | 0.97 |

- When detection stays constant until extinction, all three methods are well calibrated (0.98–1.00).
- The failure that matters is a gap in recording during the decline. OLE's upper bound then fell before the true year in 39% of records. That is the error that declares a surviving species extinct. The dodo record has such a gap: no faunal record survives for most of the first settlement (1638–58), and the island was abandoned from 1658 to 1664.
- **The occasion model was also tested on conditions it does not assume**: detection varying from occasion to occasion, and a sudden drop rather than a gradual decline. Its coverage fell to 0.82–0.98, still above OLE's 0.31–0.86 (`sim-misspecified.txt`).
- **The cost is width.** The occasion model's estimates run later than the truth by up to 15 years when effort thins out, because it cannot rule out survival during the unobserved years.
- **Limit:** the simulations are synthetic. They show how the methods behave under these effort patterns; they do not show that historical effort followed these patterns.

## 3. Dodo

`run_occasions.py dodo`; output `sightings/results/dodo-occasions-results.json`. "Searches" means occasions that record animals but do not name the dodo.

| Reading | Searches | Occasion model | OLE |
|---|---|---|---|
| D. certain and probable records, 1662 islet included; every document recording wild animals counts as a search | 78 | 1669 (1663–1719) | 1683 (1667–1762) |
| E. mainland only; same searches | 80 | 1645 (1639–1679) | 1644 (1638–1666) |
| F1. D + Simon, Harry, Lamotius as genuine | 73 | 1721 (1691–1797) | 1700 (1689–1747) |
| D, but only documents naming a wild bird count as searches | 12 | 1669 (1663–1765) | 1683 (1667–1762) |
| E, the same | 12 | 1664 (1641–1761) | 1644 (1638–1666) |

- *Corrected 8 Dec 2026.* The F1 row counted every 1674 occasion from Hugo's papers as a dated dodo record (23 detections; three of them placed at 1664); only the journal extract with the runaway's report is one. On the corrected record F1 is 1724 (1692–1796) and D 1668 (1663–1716); see `2026-12-08-dodo-red-hen-names.md`.
- **Counting every document that records wild animals as a search narrows the dodo estimate to 1663–1719.** It moves the central date earlier than OLE (1669 against 1683). The probability of survival ten years past 1662 is 0.28.
- *Corrected 7 Dec 2026.* These figures were first computed with VOC scan ranges estimated from folio numbers and a loose "records animals" flag (95 searches, 1670, 1663–1731). The ranges have since been checked on the images, and the flag now requires a named wild animal or game; 28 Mauritius documents missing from the record were added on 8 Dec; see `2026-12-07-recall-and-dodo-geese.md`.
- That reading is too generous. Most VOC letters record animals only as food or pests, and a writer listing game and tortoises would not necessarily mention a rare bird. Counting only documents that name a wild bird leaves twelve searches after the last record, and intervals as wide as OLE's or wider. The mainland-only reading moves from 1645 (1639–1679) to 1664 (1641–1761), because almost no document from 1639–1661 names birds.
- **What this shows:** the answer depends on how well each kind of document searched, more than on which estimator is used. The model makes that dependence explicit. The next step is to give each class of document its own detection rate, rather than treat all searches alike.
- **Finds while building the series** (no new dodo mention):
  - Cornelis Gooyer to the directors, 20 Dec 1638 (VOC inv. 1.04.02 1128, scan 0360), describes a trip round the island in November 1638 and lists "bocken varkens koebeesten gansz velthoenderen eenden duijven" (bucks, pigs, cattle, geese, field-hens, ducks, doves) without the dodo. The agent read the image; I checked the machine text.
    - Cheke & Parish (2020) say no bird list is known for the first settlement. If that holds, this is the only one.
    - It is one sentence about game, so the omission is weak evidence.
  - Lamotius, 7 Sep 1681 (inv. 4016, scan 0416), says the English ships took geese and teal. This is the visit at which Benjamin Harry wrote of dodos. Machine text only; not checked against the image.

## 4. Great auk

`run_occasions.py great-auk`. Searches after 1844 are few. Eldey was landed on and searched in 1846 and 1860 (Newton, Ibis 3, 1861, p. 393, checked). Bryant landed on the Bird Rocks in 1860 and listed the breeding seabirds without the great auk (Proc. Boston Soc. Nat. Hist. 8, checked). There were also inquiries at St Kilda (1847), Vardø (1855) and Westman (1858). No one landed on Geirfugladrangur after 1821.

| Reading | Occasion model | OLE |
|---|---|---|
| G1. All regions; certain and probable finds (last 1844) | 1853 (1845–1890) | 1845 (1844–1852) |
| G2. G1 + the seven contested claims after 1844, each 50% likely | 1855 (1846–1894) | — |
| G3. G1 + the 1852 Grand Banks sighting as genuine | 1860 (1853–1897) | 1859 (1854–1887) |
| G4. Iceland only | 1857 (1845–1898) | 1846 (1844–1855) |

- OLE puts the end within eight years of 1844 because it assumes observation continued. Few documented searches after 1844 reached a breeding site, so the record by itself cannot exclude survival into the 1850s. The accepted date rests on the absence of later specimens in a period when collectors were paying high prices. That reasoning is sound, but it is not in any of these models.
- This is the clearest case for testing the methods: the end is fairly well known, and OLE's interval is narrower than the documented effort supports.

## 5. Steller's sea cow

### The record
- **No source counts kills.** Of 45 occasions, none states how many sea cows a party killed.
- First-hand kills (no numbers) are recorded for Bering Island in 1742, 1756–57, 1758, 1759–60 and 1762–63, and on Copper Island in 1758–59.
- Turvey & Risley's (2006) kill table follows a formula. All 19 figures equal ceiling(5 × men × (months + 24 if provisioning) / 33); I checked this against their Table 1 (test in `tests/test_occasions.py`). The 33 is Iakovlev's ration (one animal feeds 33 men a month, via Stejneger), the 5 is Stejneger's own wastage guess ("I should think it no exaggeration"), and the 24 months of provisioning are Stejneger's assumption. Their paper calls these figures estimates.
- The voyage record corrects their list in several places (`verification/seacow-voyage-record.md`):
  - the *Kapiton* made a 2–3 week stop in 1758, not an eight-month wintering;
  - three Bering Island parties are missing;
  - at least seven Copper Island parties are omitted;
  - provisioning flags contradict the sources in two cases.
- **Cross-check on the ration.** Cherepanov (1762) gives about 150 pud of meat and 60 pud of fat per animal: about 2,460 kg of meat and 980 kg of fat. Spread over 33 men for 30 days, that is about 2.5 kg of meat and 1 kg of fat per man per day. That is a large but possible ration for men living on meat, so the two independent figures roughly agree. This is my arithmetic, not a source's statement.
- **The documented end.**
  - The last first-hand kill is Korovin's, 1762–63.
  - The first strong absence is Bragin's wintering of 1773–74: his report lists sea otters, sea lions, seals, fur seals and foxes, and no sea cow (Pallas 1781, p. 310). Stejneger and Nordenskiöld put this wintering in 1772.
  - Sauer's 1768 date is second-hand; he never landed, and he names no informant.
  - Only one possible wintering party is known for 1764–72, and nothing survives about its stay.

### What the hunt must have been
- Eating alone: the parties' man-months on the two islands, at one animal per 33 man-months, give about 360 animals in 1742–63, or 16.5 a year. Turvey & Risley's no-waste series is 499, because it adds 24 months of provisioning.
- Twenty-one of 34 parties lack a crew size or length of stay; they were given the medians of the known parties, 44 men and 9.5 months.
- The model asks how many animals had to die for each animal eaten (m) for the median extinction to fall by 1768. About 80% of the simulated populations then end within the documented window (alive at the end of 1763, gone by 1773).

| Population in 1741 | m needed (growth rate 0 to 1.35% a year) |
|---|---|
| 1,000 | 2.9–3.4 |
| 1,500 | 4.4–5.2 |
| 2,000 | 5.9–7.0 |
| 2,900 | 8.7–10.1 |

- m rises in proportion to the starting population. Faster or slower breeding (maturity at 6 or 10 years, calving every 2.5 or 5 years) changes it by under 2%. The growth rate matters more: 3% a year raises m by about 40%.
- **The question therefore reduces to two numbers that no source gives:** the population in 1741, and how many animals were wounded and lost or salted for the onward voyage per animal eaten. Stejneger's 1,500 is his own estimate; Steller gives no number. Stejneger's account of the hunt (via Iakovlev's diary, which could not be read) says struck animals were "in most cases" lost. A multiplier of 3–5 is consistent with that description; 9–10 would need a population near 3,000 and very wasteful hunting or heavy provisioning.

### What the genomes add
- **No sea cow genome dates from the hunting period**, and neither genome study estimates the 1741 population size, inbreeding or vital rates.
  - Sharko et al. 2021: one undated petrous bone, assumed 1760s.
  - Le Duc et al. 2022: twelve ribs, 1155–2205 uncalibrated radiocarbon years BP.
  - Their PSMC curves lose resolution in the last 10,000–30,000 years.
- **A slow earlier decline cannot explain an extinction within 27 years.** Le Duc et al. say diversity was falling 800–900 years before Steller but give no rate. If the population had fallen tenfold over those 850 years (0.27% a year), a population of 1,000–2,000 would take about 2,500–2,800 years to die out without hunting; a hundredfold fall would still take 1,300–1,400 years. Adding such a decline to the hunting model changes the needed multiplier by about 3%. The "already doomed" argument would need a cause acting on decades, not millennia.
- **The low-diversity claim rests partly on the comparison.**
  - Sharko et al. give the sea cow's heterozygosity as 1.19 per 1,000 sites and compare it with a dugong figure of 2.19.
  - Tian et al. 2024, with dozens of Australian dugongs (a large population), report about 0.88 × 10⁻³ (0.88 per 1,000 sites) on average, 1.40 × 10⁻³ for Moreton Bay, and 1.60 × 10⁻³ in an earlier single genome.
  - The two studies used different pipelines (mlRho against PLINK on SNP calls), so the figures are not strictly comparable. Even so, the sea cow value falls within the range measured for large dugong populations.
  - Tian et al. also find the same mid-Pleistocene decline in dugongs. Campos et al. 2022 argue that the sea cow's PSMC curve may record the isolation of the Commander Islands population rather than a decline of the species.
- **The one competing mechanism with a matching timescale is Estes, Burdin & Doak 2016.** In their account, sea otter hunting from 1743 let urchins strip the kelp, which they date to about 1750, and the sea cows starved. That is also a human cause. The voyage record bears on it:
  - Their model starts 1,500 starving animals in 1750, with annual survival of 0.04–0.50 and no births. That leaves a mean of one survivor in 1768, and very few animals after the mid-1750s.
  - First-hand kills continue on Bering Island in 1756–57, 1758, 1759–60 and 1762–63, and on Copper Island in 1758–59. (The Copper Island hunt also conflicts with Stejneger's claim, from Iakovlev, that sea cows were gone from Copper Island by 1754.)
  - Repeated kills a decade after 1750 fit starvation only at the upper end of their survival range. They do not count against kelp loss as a contributing cause.

### Dating the end from the sighting record
- OLE on the first-hand records gives 1765 (1763–1776). The occasion model gives 1790 (1764–1875).
- The difference comes from effort. OLE assumes observation continued after 1763. The record shows almost no documented visit between 1764 and 1772, and only a few after that (1773–74, 1783–84, 1879).
- With Sauer's 1768 date accepted, OLE gives 1772 (1768–1789).
- The search period was ended at 1879, the Vega visit, after which Stejneger's interviews (1882–83) establish absence.
- The 1846 "sighting" was probably a narwhal (Stejneger 1884). Burdukovskii's account is hearsay, and the arrival it depends on coincides with Bragin's party, whose list omits the sea cow.

### Is this new
The literature search (`verification/seacow-literature.md`) found no study combining the kill record with the genomic evidence. It covered Europe PMC full text, Crossref, and 151 papers citing the core studies, but not Google Scholar, Russian-language work or theses.

## 6. Aurochs: a case with a known end

The Jaktorów herd is recorded by royal inspections. The 1564, 1599, 1602, 1620 and 1630 extracts are printed in Jarocki, *Pisma rozmaite* II (1830), pp. 279–280; the 1564 figures are confirmed by the 1566 forest lustration (AGAD, Metryka Koronna XVIII 4, k. 108v–109, edited 2023).

| Inspection | Count |
|---|---|
| 1564 | 30 seen, plus 8 bulls reported by the huntsmen |
| 1599 | 24, young included |
| 1602 | 4 (3 bulls, 1 cow), "which we examined ourselves" |
| 1620 | 1 cow |
| 1630 | none; the villagers said the cow "zdechła od lat trzech" (died three years ago) |

The usual date of 1627 is 1630 minus three, so the death falls in about 1626–28. The 1570 inspection could not be read. Output: `sightings/results/aurochs-test.txt`.

| Data used | Occasion model | OLE |
|---|---|---|
| All Jaktorów records, 1533–1620, and the 1630 inspection | 1635 (1621–1698); P(alive after 1630) 0.52 | 1635 (1621–1703) |
| The same without 1630 | 1663 (1623–1699) | 1635 (1621–1703) |
| The four inspections only, and 1630 | 1660 (1622–1699) | 1644 (1622–2573) |

- Every interval contains the true end, but none is useful: each spans about 80 years or more.
- With an inspection only every 20 years, a single negative inspection in 1630 does not establish absence in a presence-only model. The occasion model still gives even odds of survival past 1630.
- **The informative evidence here is the counts, which presence-only methods discard.** A herd going from 38 to 24, then 4, then 1 says more than any number of yes-or-no records.
- Many historical records give counts or relative numbers: kills per voyage, birds taken per expedition, herd censuses. A method that uses them, such as a population trend fitted to counts with detection, is the natural next step. The aurochs is the test case to start with.

## 7. What the methods literature has done (`verification/extinction-methods-literature.md`)

- **The occasion model is not a new method.** Its structure (records plus unsuccessful surveys, year by year, with detection probability and uncertain records) is that of Thompson et al. 2017 ("Inferring extinctions II", *Biological Conservation* 214: 328–335) and its 2019 Bayesian version, which underlie the IUCN Red List extinction-probability tool. It also overlaps with Caley & Barry 2014 (a detection probability for each period). My implementation differs in letting detection fall with the population and in averaging over how quickly it falls. It should be checked against the published models, for example through the R package EDE 0.4.0, which the agent read but did not run.
- **No study was found that uses documented failed searches from archives as observation effort**: ship visits, inspections, expeditions that landed and found nothing. Nor was one found that tests an estimator against a historical extinction documented in this way. The closest precedents:
  - Burgman et al. 1995, McCarthy 1998 and Roberts & Jarić 2020 use museum collecting of all species per year as a proxy for effort.
  - Turvey & Risley 2006 used Stejneger's expedition list, but as hunting pressure, not effort.
  - Several publishers blocked automated access, so some papers were seen only as abstracts, and closed works such as Collen & Turvey 2009 might hold a precedent.
- **Snyderman, Burgio, Anderson, Olson, Turvey & Mychajliw 2026** ("When dates disagree", *Biology Letters*, published 4 Nov 2026; existence checked on Crossref). They dated the great auk from archival sightings and radiocarbon dates: 1848–1860 range-wide and 1860 (1825–1867) for the Northwest Atlantic. Their data are said to be on GitHub. Their estimates are later than OLE on the record here (§4), and they do not use search effort. This is the study to compare with first.

## 8. Summary

- **What the occasion records change.** They show where the standard estimators' narrow intervals rest on observation that did not happen: the sea cow after 1763, the great auk after 1844, the dodo in 1639–61. In each case OLE's interval is narrower than the documented effort supports.
- **Where the uncertainty comes from.** The occasion model replaces OLE's confidence with a wider and more honest uncertainty. How wide depends on what counts as a search, which is a historical judgment about each kind of document.
- **What would make the dates sharper:** detection rates by class of document, and use of counts where the sources give them (aurochs, great auk expeditions).
- **Sea cow.** The voyage record and a population model show that "hunting sufficed" holds only if three to ten animals died per animal eaten, depending on a starting population no source gives. The genomes cannot supply that number. A slow earlier decline of the kind they suggest would have no visible effect over 27 years.


## Checks made

- **Turvey & Risley's Table 1:** all 19 kill figures follow the ration formula (arithmetic, and a test).
- **Gooyer 1638:** the machine text of inv. 1128 scan 0360 reads "gansz velthoenderen eenden duijnen", where "duijnen" is a misreading of *duijven*. It matches the agent's reading from the image.
- **Heterozygosity:** Sharko et al.'s 1.19 per kb and dugong 2.19, and Tian et al.'s 8.80 × 10⁻⁴, 1.40 × 10⁻³ and 1.60 × 10⁻³, checked in the saved full texts.
- **Newton 1861, p. 393** (Eldey visited in 1846, no birds found) and **Bryant 1861** (the Bird Rocks breeding list), checked in the Internet Archive text.

## Limits

- **Treatment of searches.** Every search is treated alike; documents differ in how likely they were to mention a rare animal. Giving each class of document its own detection rate is the next step.
- **Unread sources and machine text.**
  - Many sources could not be read; each verification note lists them. The most important are Iakovlev's diary, Brandt's *Symbolae Sirenologicae*, the Turvey & Risley supplement, Fuller 1999 and timarit.is.
  - The dodo series rests mostly on searches of machine-transcribed text, not on readings of the page images.
- **The sea cow model's simplifications.** It simulates females only and uses no density dependence beyond a fixed growth rate. It assumes kills are random by age and sex and that animals did not move between the islands.
