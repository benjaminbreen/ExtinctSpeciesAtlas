# Snyderman et al. 2026, great auk extinction dates: paper, data, code and comparison with our occasion record

Internal research note, 7 December 2026.

## Citation

Snyderman, L. S., Burgio, K. R., Anderson, A. W., Olson, O. L., Turvey, S. T. & Mychajliw, A. M. 2026. "When dates disagree: radiocarbon and sighting-based models reveal range-wide variability in great auk (*Pinguinus impennis*) extinction estimates." *Biology Letters* 22 (11): 20260223. Published 4 November 2026. doi:10.1098/rsbl.2026.0223. CC BY 4.0. Open access; PMC13730643.

## Where the data and code are

The data accessibility statement says the data are in the supplementary material and also on GitHub.

| What | Location | Local copy |
|---|---|---|
| Full text (JATS XML from Europe PMC) | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13730643/fullTextXML | `research/extinction-pilot/data/raw/snyderman2026/fulltext.xml` (plain text: `fulltext.txt`) |
| Journal supplement (figshare collection) | https://doi.org/10.6084/m9.figshare.c.8690868 (5 items, posted 16 Oct 2026) | `.../snyderman2026/figshare/` |
| – ESM text (methods, Tables S1–S3, Figs S1–S5 captions, OxCal code, names table) | rsbl20260223_si_001.docx | same folder |
| – Radiocarbon dataset | rsbl20260223_si_002.xlsx | same folder |
| – Historical sighting dataset (143 records, run sheets, estimates sheet) | rsbl20260223_si_003.xlsx | same folder |
| – GRIWM script | rsbl20260223_si_004.R (identical to GitHub `Radiocarbon/GRIWM_GA.R`) | same folder |
| – Solow & Beet driver script | rsbl20260223_si_005.R (identical to GitHub `Sightings/SolowandBeet_GA.R`) | same folder |
| GitHub repository | https://github.com/luciasnyderman528/Great-auk-radiocarbon-historical-sighting-dataset (cloned 7 Dec 2026; head e01cdf9) | `.../snyderman2026/github-repo/` |

`.../snyderman2026/` is `research/extinction-pilot/data/raw/snyderman2026/` (Git-ignored). I read the code and data and ran nothing.

Language: R (paper: R 4.3.3). Files and what they produce:

| File (GitHub) | Packages | Produces |
|---|---|---|
| `Sightings/SolowandBeet(loadinbefore).R` | base R | Defines `solowbeet()` and helpers. An R port of Solow & Beet's (2014) MATLAB code as used by Burgio et al. 2021 (Carolina parakeet), Carlson et al. 2018 (thylacine) and Bond et al. 2019 (Tristan da Cunha). Must be sourced first. |
| `Sightings/SolowandBeet_GA.R` | ggplot2, dplyr, magrittr | Runs Model 2 on one sighting CSV at a time (the `DATA` line is edited by hand) and plots Fig. 3c–d and Fig. S3. All sighting-based estimates. |
| `Sightings/Solow & Beet csv files/*.csv` | – | Inputs: `allsightings`, `NWsightingsall`, `NEsightingsall`, `earliestofdaterange`, `middleofdaterange`, `lastofdaterange`, `expert&confirmedsightings`, `unconfirmed&confirmedsightings` (columns Year, Sightings = score). |
| `Sightings/Historical Sighting Dataset.xlsx` | – | Sheet "All" (143 records, Darwin Core-style columns), one sheet per run, and "Solow & Beet Extinction Estimates" (the integrand at each grid year for every run). |
| `Radiocarbon/GRIWM_GA.R` | MASS | GRIWM (Bradshaw et al. 2012 / Saltré code). Reads one of 17 CSVs in `Radiocarbon/GRIWM csv files/` (the `dat <-` lines are commented in or out by hand). All GRIWM estimates (Table S1). |
| `Radiocarbon/CRIWM/CRIWM_GA.R` | rcarbon, data.table, Rextinct (GitHub FredSaltre/CRIWM) | CRIWM on terrestrial dates only (`CRIWMall`, `CRIWMnorthwest`, `CRIWMnortheast`). Table S2. |
| `Radiocarbon/GRIWMSupplementalPlot.R` | ggplot2 | Fig. S2. |
| `Radiocarbon/Radiocarbon Dataset.xlsx`, `OxCal Thinning Code.docx` | OxCal 4.4 | 143 dates; calibration and thinning. Sheet "GRIWM Extinction Estimates". |
| `Figure 2 csv files/` | – | Map inputs for Fig. 2 (ArcGIS Online). |

## Sighting data

- Sources: literature "including historical whaling archives, testimonies and diaries", GBIF museum records, searched under 89 names. Translations by Google Translate (ESM). Coordinates by GEOLocate.
- A sighting is one row of their sheet: a dated report of a bird seen, caught, killed, found dead, or an egg taken. Both contemporaneous reports and later recollections are included; the column `recordedThenorLater` marks T (then) or L (later), sometimes with the delay. They are not occasions in our sense: no visits that found nothing are recorded.
- Quality score (Table 3): **1** specimen collected at a known date; **2** confirmed sighting without a physical specimen; **3** unconfirmed sighting.
- Counts in the sheet: 143 records, 1527–1870. Score 1: 22; score 2: 105; score 3: 16.
- Regions: the model inputs split the records into Northwest Atlantic (Canada, United States, Greenland) and Northeast Atlantic (everything else, including Iceland). Grouping the 143 records by that rule reproduces `NWsightingsall.csv` and `NEsightingsall.csv` exactly. It gives 57 Northwest records (3 score 1) and 86 Northeast (19 score 1). The paper gives 55 and 75 (17 specimen-based in the Northeast); I could not reproduce those counts.
- Model input: one record per year, keeping the highest score ("If there were more than one sighting per year, we omitted duplicate sightings ... keeping the highest-scoring date"). The range-wide input therefore has 96 years: score 1 in 17 years, score 2 in 70, score 3 in 9. Records dated as a range ("1803 or 1805") are left out of the main run and entered as earliest, middle or latest year in three extra runs.
- Last score-1 year: 1844 range-wide and in the Northeast. In the Northwest it is 1821: the Copenhagen specimen with locality "Disko or Fiskernaes", Greenland. The last Newfoundland or Labrador score-1 record is 1776 (Pallas).
- Latest records: 1852 (score 2), 1853 (2), 1856 (3) and 1870 (3, Labrador) in Newfoundland and Labrador. 1859 (3) in Greenland. In the Northeast: 1845, 1846 and 1848 (all 2), 1849 (3), 1857 (3), 1869 (2, Thorsteinsson off east Iceland) and 1870 (3, twice).

The full list is in `research/extinction-pilot/sightings/snyderman-2026-sightings.json`, with our occasion ids where they match.

Discrepancies between their files:
- GitHub `allsightings.csv` has an extra first row, 1367 (score 2), not in the xlsx, and codes 1869 as 3 where the xlsx has 2. The published grid (first point 1845.99) implies a first year of 1527, so the published run used the xlsx version.
- `unconfirmed&confirmedsightings.csv` (scores 2+3) contains no score-1 rows. As the code is written, the last certain sighting then defaults to the first year (1527) and the posterior runs over 1530–1870. Yet the published table for this run starts at 1845.99. The published 2+3 result cannot have come from this file with this code. (Inferred from reading the code; not run.)

## Methods and settings

### Sighting-based: Solow & Beet (2014) Model 2

- Bayesian model for a mix of certain and uncertain sightings. Model 2 treats certain sightings as a Poisson process with constant rate up to the extinction time τE. Uncertain sightings are a mix of valid ones (constant rate up to τE) and false ones (constant rate over the whole observation period). Time is rescaled to [0, 1] from the first sighting to T.
- **Only score 1 is treated as certain.** The code sets `indmc <- (data[,2] == 1)`; scores 2 and 3 are pooled as uncertain and treated identically. The paper says the model gives "specimen-based and confirmed sightings ... a greater impact" than unconfirmed ones, but in the code a confirmed sighting (2) carries the same weight as an unconfirmed one (3). The 2/3 split matters only through the choice of subsets in the 1+2 and 2+3 runs.
- Settings, from `SolowandBeet_GA.R`:
  - `T = 1870`, the end of the observation period: the last (unconfirmed) sighting.
  - `posteriorPrior = "Unif"`, a uniform prior on τE between the last certain sighting and T.
  - `modelnumber = 2`.
  - `gamma = 6`. This is used only by the truncated-exponential prior, so it has no effect with the uniform prior.
  - `increment` and `increment2` were left at their defaults of 0.01. The ESM says "increments of 0.001", but the published grid spacing (3.43 years = 0.01 × 343) shows 0.01 was used.
  - The ESM also states a prior P(E) = 0.5 for the Bayes factor.
- The likelihood is evaluated only at grid points after the last certain sighting. With 0.01 steps over 1527–1870 that leaves seven points range-wide (1845.99, 1849.42, ..., 1866.57).
- **What they report as τE** is the grid year with the largest likelihood (the posterior mode under a uniform prior). They report the value of p(t|τE) at that point (for example 2.72 × 10^128; the exponents are positive and match the spreadsheet).
- **What they report as the "95% CI"** is the first and last grid point: the span from just after the last certain sighting to just before T. It is not a percentile or highest-density interval. Range-wide "1846–1867" = 1845.99 to 1866.57. Northwest "1825–1867" = 1825.41 to 1866.57, beginning just after the 1821 Disko specimen. Northeast "1848–1867" = 1847.53 to 1866.79.
- No other sighting method was run: no OLE or Solow 1993 test, and nothing else from Burgio and colleagues beyond this port of Model 2.
- Sensitivity runs:
  - Earliest, middle and latest year of ranged records.
  - Scores 1+2 and scores 2+3.
  - Northwest and Northeast separately.
  - T = 2000 for Northwest and Northeast (Figs S4–S5).

### Radiocarbon-based

- 143 dates (134 associated, 9 direct on great auk bone, all Northeast) from CARD, PBDB and the literature. Each date has a quality score from 3 to 13 (Table 1).
- Calibration in OxCal 4.4: IntCal20 for terrestrial dates; Marine20 for marine dates, with ΔR as the weighted mean of the 10 nearest points in the 14CHRONO Marine Reservoir Database.
- Thinning: OxCal Combine for strata with fewer than three dates, or phase boundaries. This leaves 79 thinned dates from 28 sites.
- GRIWM (`GRIWM_GA.R`):
  - `iter = 10000`, `alpha = 0.05`.
  - Each calibrated mean is resampled from a normal distribution with its σ.
  - McInerny-type estimate on each subset, inverse-weighted by distance from the last date.
  - Reported as median and 2.5/97.5% quantiles in cal BP, converted to CE as 1950 − BP.
- CRIWM: `Rextinct::criwm`, defaults `biased = TRUE`, `alpha = 0.05`, `resample = 10000`, calibration by rcarbon. Terrestrial dates only, because the package cannot apply several marine reservoir corrections in one run.

## Observation and search effort

They do not model it.
- Model 2 assumes constant rates of certain, valid uncertain and false sightings over the whole period 1527–1870. Any change in how often anyone was looking (sixteenth-century fishing voyages, eighteenth-century feather crews, the specimen trade after 1830, Newton and Wolley's inquiries in 1858) is absorbed into those constant rates.
- The yearly deduplication turns the record into "at least one report this year", with no record of years in which places were visited and nothing was found.
- The discussion notes two biases: the record favours accessible sites (Eldey near Reykjanes), and nearly all sightings come from breeding sites in May–June. Fig. S3's caption adds that unconfirmed sightings cluster late, when public interest rose.
- They read these biases as leaving room for unrecorded persistence in remote areas. They do not use visits or searches that found nothing.

## Results

### Sighting-based (Solow & Beet Model 2, T = 1870 unless stated)

| Run (input) | Years in input | Reported τE | Reported "95% CI" (= grid span) | Reported p(t\|τE) | Mode in their own estimates table | Posterior mean (my arithmetic from their table) |
|---|---|---|---|---|---|---|
| Range-wide, all (allsightings) | 96 | 1860 | 1846–1867 | 2.72 × 10^128 | 1859.71 | 1856.5 |
| Range-wide, earliest of ranges | 99 | not in text (Table S3: 1859.71) | – | 3.08 × 10^133 | 1859.71 | – |
| Range-wide, middle of ranges | 97 | not in text (Table S3: 1859.71) | – | 2.17 × 10^130 | 1859.71 | – |
| Range-wide, latest of ranges | 103 | not in text (Table S3: 1859.71) | – | 9.43 × 10^140 | 1859.71 | – |
| Scores 1+2 | 87 | 1848 | none given ("95% CI: p(t\|τE) = 8.15 × 10^111") | 8.15 × 10^111 | **1855.32** (1.18 × 10^112) | – |
| Scores 2+3 | 79 | 1860 | 1846–1867 | 6.97 × 10^111 | **1856.28** (1.18 × 10^112) | – |
| Northwest Atlantic | 49 | 1860 | 1825–1867 | 2.21 × 10^56 | 1859.71 | 1849.4 |
| Northeast Atlantic | 55 | 1851 | 1848–1867 | 2.00 × 10^57 | 1850.74 | 1855.8 |
| Northwest, T = 2000 (Fig. S4) | 49 | 1880 | 1848–1994 | 7.60 × 10^137 | not tabulated | – |
| Northeast, T = 2000 (Fig. S5) | 55 | caption repeats the Northwest figures (1880; 1848–1994; 7.60 × 10^137), apparently a copy error | – | – | not tabulated | – |

Notes on this table:
- In the 1+2 and 2+3 rows the reported values do not match the mode of their own estimates table:
  - 1+2: they report the first grid point, 1848.48.
  - 2+3: they report the value at 1859.71.
  - The two runs share most of their integrand values, shifted by one row. This suggests a spreadsheet error.
- The 1+2 grid (1848.48, 1851.90, ...) fits T = 1869, not 1870. 1869 is the last year in that input.
- The posterior is nearly flat over the grid.
  - Range-wide: 0.10 to 0.23 per grid point.
  - Northwest: 0.05 to 0.15 per grid point across 1825–1867. The probability mass before 1851 is 0.48.
  - The reported modes therefore carry little information. The paper's own text says the ranges "overlap substantially".
- The Northwest "1860" depends on two things:
  - the 1821 Disko specimen, which ends the certain series;
  - the uncertain reports of 1852, 1853, 1856, 1859 and 1870, set against a constant false-report rate.

### Radiocarbon-based (GRIWM; their Table S1, CE)

| Run | n | Median | 95% interval |
|---|---|---|---|
| Range-wide, unthinned | 143 | 2037 | 1826–2234 |
| Range-wide, thinned | 79 | 2137 | 1853–3184 |
| Range-wide, unthinned, score ≥ 9 | 76 | 1416 | 1250–1641 |
| Range-wide, unthinned, score < 9 | 67 | 2162 | 1901–2384 (ESM Table S1 prints 2290) |
| Northwest, unthinned | 74 | 2074 | 1842–2290 |
| Northwest, thinned | 45 | 2157 | 1853–3305 |
| Northwest, score ≥ 9 | 41 | 1420 | 1240–1657 |
| Northwest, score < 9 | 33 | 2208 | 1911–2461 |
| Maine, unthinned | 59 | 2125 | 1870–2359 |
| Maine, thinned | 34 | 2185 | 1861–3347 |
| Maine, score ≥ 9 | 36 | 1419 | 1239–1667 |
| Maine, score < 9 | 21 | 2347 | 1957–2644 |
| Northeast, unthinned | 69 | 1722 | 1475–1960 |
| Northeast, thinned | 34 | 2019 | 1705–2304 |
| Northeast, score ≥ 9 | 26 | 2448 | 2162–2717 (the xlsx "Median (CE)" column wrongly gives 498) |
| Northeast, score < 9 | 43 | 847 | 520–1241 |
| Direct dates only | 9 | 3835 | 3434–4231 |

CRIWM, terrestrial dates only (Table S2):

| Run | n | Median | 95% interval |
|---|---|---|---|
| Range-wide | 108 | 1718 | 1564–1863 |
| Northwest | 57 | 1722 | 1559–1876 |
| Northeast | 51 | 713 | 63–1207 |

Fig. 3 shows the thinned GRIWM runs for Northwest (2157) and Northeast (2019).

## Comparison of their sighting list with our occasion record

Scope:
- Ours (`great-auk-occasions.json`, 106 occasions) covers 1780–1860 and records visits that found nothing as well as finds.
- Theirs covers 1527–1870 and records reports of birds only.
- Of their 143 records, 61 are before 1780 and 4 after 1860 (1869, and three of 1870). These fall outside our period and are not compared.
- The remaining 78 records fall in 1780–1860. 54 of them match one of 42 of our occasions. 24 have no counterpart in ours.

Certainty classes do not map one to one. Their score 1 means a specimen; 2 means any credible sighting; 3 means unconfirmed. Ours (`identification`) is certain, probable or contested, alongside `target` (killed, seen, relayed, absent_stated, ...). Because Model 2 pools 2 and 3, the class differences that matter most for their estimates are those involving score 1.

### Their records, 1780–1860

| Their id | Their year | Place (theirs) | Score | Our id | Our year | Our class | Note |
|---|---|---|---|---|---|---|---|
| 63 | 1783 | Mollösund, Sweden | 2 | – | – | – | Not in our record (Sweden not covered). |
| 64 | 1790 | Kiel Harbor, Germany | 2 | – | – | – | Not in our record (Baltic not covered). Probably the same Kiel bird as GreatAukObs66, dated "about 1790" by Grieve and 1794 by Charlton. |
| 65 | 1794 | St John's, Canada | 2 | – | – | – | Not entered as an occasion: Aaron Thomas's journal was not read (listed under sources not read). Same colony and decade as our 1791-1801-funk-slaughter-stuvitz-estimate. |
| 66 | 1794 | Kiel Harbor, Germany | 2 | – | – | – | Not in our record. Probably the same Kiel bird as GreatAukObs64. |
| 67 | 1798 | Fair Isle, Scotland | 3 | 1798-fair-isle-sighting | 1798 | probable, seen | They score 3 (unconfirmed); we class it probable. |
| 68 | 1799 | Faroe Islands, Denmark | 2 | 1799c-faroe-paul-joensen | 1799 | probable, seen | Same 1849 testimony to Wolley. They name the informant Jan Hansen; our source (Wolley 1850) gives Paul Joensen. |
| 69 | 1800 | Westman Islands, Iceland | 2 | 1801c-westman-geirfuglasker-bird-on-egg | 1801 | probable, killed | They date it 1800 ("about 1800"); we date it c.1801 ("about twenty years" before 1821). |
| 70 | 1803 or 1805 | Selvogur, Iceland | 2 | 1803c-selvogur-shore | 1803–1804 | probable, seen | They give 1803 or 1805; we give c.1802-1804 from the informant's age. Same event as GreatAukObs73. |
| 71 | 1802 | Horn Head, Ireland | 2 | 1802-londonderry-sampson | 1802 | contested, named | They score 2 (confirmed); we class it contested (Thompson took it for a razorbill). |
| 72 | 1802 | Faroe Islands, Denmark | 2 | 1808-faroe-stora-dimun | 1808 | probable, killed | Muller's 1862 estimate that the last Faroe bird was killed about sixty years earlier. We treat this as another dating of the last Faroe bird, not a separate event. |
| 73 | 1803 | Selvogur, Iceland | 2 | 1803c-selvogur-shore | 1803–1804 | probable, seen | Duplicate of GreatAukObs70 from a different secondary source (Bardarson 1986). |
| 74 | 1808 | Geirfuglasker, Iceland | 2 | 1808-salamine-geirfuglasker | 1808 | certain, killed | Same event as GreatAukObs75. |
| 75 | 1808 | Geirfuglasker, Iceland | 2 | 1808-salamine-geirfuglasker | 1808 | certain, killed | Same event as GreatAukObs74 (Dahlerup is a source for the 1808 privateer raid). |
| 76 | 1808 | Stóra Dimun, Faroe Islands | 1 | 1808-faroe-stora-dimun | 1808 | probable, killed | They score 1 (specimen); our sources do not name a surviving specimen and we class it probable. Date 1 July 1808 in theirs; Grieve doubts the precision of the date. |
| 77 | 1808 or 1810 | "between Skagen and Keblavik at Hellirsknipa", Iceland | 2 | 1809c-hellisknipa-two-shot | 1808–1810 | probable, killed | Same event as GreatAukObs78. |
| 78 | 1809 | Keflavík, Iceland | 2 | 1809c-hellisknipa-two-shot | 1808–1810 | probable, killed | Same event as GreatAukObs77 (Bardarson 1986 gives 1809, Keflavik). |
| 79 | 1812 | Papa Westra(y), Scotland | 1 | 1812-papa-westray-bullock | 1812 | certain, killed |  |
| 80 | 1813 | Fowl's Craig, Papa Westra(y), Scotland | 1 | 1812-papa-westray-bullock | 1812 | certain, killed | The second Papa Westray bird. Our sources put both deaths in 1812; Latham and later writers give 1813. Theirs adds a specimen-grade (score 1) record in 1813. |
| 81 | 1813 | "Cape Reykjanes"/Geirfuglasker, Iceland | 2 | 1813-faeroe-schooner-reykjanes | 1813 | certain, killed | Same event as GreatAukObs82. |
| 82 | 1813 | Geirfuglasker, Iceland | 2 | 1813-faeroe-schooner-reykjanes | 1813 | certain, killed | Same event as GreatAukObs81. |
| 83 | 1814 | Kattegat, Norway | 2 | – | – | – | Not in our record. Kattegat bird from Preyer 1862; we read Preyer pp. 337-352 for Iceland only. |
| 84 | 1814 | "on a skerry at Latrabjarg", Iceland | 2 | 1814-latrabjarg | 1814 | probable, killed |  |
| 85 | 1815 | Fiskenæsset (now Qeqertarsuatsiaat), Godthåb District, Greenland | 1 | 1815-fiskenaesset-heilmann | 1815 | probable, killed | Both treat it as a specimen-grade record (theirs 1, ours probable). |
| 86 | 1817 | Ranenfjord, Norway | 3 | – | – | – | Not in our record (Boie, Ranenfjord 1817). |
| 87 | 1818 | South Iceland, Iceland | 2 | 1818-south-iceland-one-caught | 1818 | contested, killed | They score 2 but call it unreliable in their remarks; we class it contested. |
| 88 | 1818 | Newfoundland coast, near Funk Island, Canada | 2 | – | – | – | Boardman, via Forbush, relaying a Methodist missionary. Possibly the same informant as our 1820-1834-newfoundland-wilson (Rev. William Wilson, Methodist missionary 1820-34); not verified. They enter one confirmed sighting for each year 1818-1823. |
| 89 | 1819 | Newfoundland coast, near Funk Island, Canada | 2 | – | – | – | See GreatAukObs88. |
| 90 | 1820 | Newfoundland coast, near Funk Island, Canada | 2 | – | – | – | See GreatAukObs88. |
| 91 | 1821 or 1822 | Scalpa, Scotland | 2 | 1821-stkilda-maclellan-capture | 1821 | certain, seen | The Scalpa (Glas) end of the 1821 St Kilda capture; same bird as GreatAukObs96. |
| 92 | 1821 | Newfoundland coast, near Funk Island, Canada | 2 | – | – | – | See GreatAukObs88. |
| 93 | 1821 | "Disko/Disco" or "Fiskernaes", Greenland | 1 | 1821-disko | 1821 | contested, killed | They score 1 and place it in the Northwest Atlantic. We class it contested: Thomas et al. 2019 list an NHMD bird killed 1821 with locality "Iceland". It is the last score-1 record in their Northwest series. |
| 94 | 1821 | Hólmsberg, Iceland | 1 | 1821-hellisknipa-gaff-two | 1821 | certain, killed | Holmsberg is beside Hellisknipa; Jon Jonsson is the same fowler. They score 1; no surviving skin is identified in our sources. |
| 95 | 1821 | "Garefowl Skerries", Iceland | 2 | 1821-hellisknipa-gaff-two | 1821 | certain, killed | Milne's '2 killed after Faber left' is most likely the same pair. Faber's own 1821 visit (our 1821-faber-raben-reykjanes) found no birds. |
| 96 | 1821 | St. Kilda, Outer Hebrides, United Kingdom | 1 | 1821-stkilda-maclellan-capture | 1821 | certain, seen | Same bird as GreatAukObs91 and GreatAukObs104. |
| 97 | 1822 | Newfoundland coast, near Funk Island, Canada | 2 | – | – | – | See GreatAukObs88. |
| 98 | 1823 | Eyrarbakki, Iceland | 1 | 1823-eyrarbakki-boy | 1823 | probable, killed | Newton suggests these were the 1821 Hellisknipa skins forwarded via Eyrarbakki; if so, a duplicate of GreatAukObs94. |
| 99 | 1823 | Newfoundland coast, near Funk Island, Canada | 2 | – | – | – | See GreatAukObs88. |
| 100 | 1828 | Geirfuglasker, Iceland | 1 | 1828-skin-to-copenhagen | 1828 | probable, killed | Their basis is Human Observation but score 1. |
| 101 | 1828 | Faroe Islands, Denmark | 2 | pre1828-faroe-vestmanna-on-egg | ––1828 | probable, killed | They date it 1828 (the year of Graba's visit); our record leaves it undated, before 1828. Graba himself found none (our 1828-faroe-graba). |
| 102 | 1829 | Lundy Island, Bristol Channel, United Kingdom | 2 | – | – | – | Not in our record (England not covered). |
| 103 | 1829 | Geirfuglasker, Iceland | 1 | 1842c-mechlenburg-pair | 1842–1843 | certain, killed | Date conflict. They date the Mechlenburg (Flensburg) pair 1829 following Kjaerbolling; Newton (1861 pp. 392-393) showed it was taken a year or two before 1844, and we date it 1842-43. Possibly the same pair as GreatAukObs129. |
| 104 | 1829 | St. Kilda, Outer Hebrides, United Kingdom | 2 | 1821-stkilda-maclellan-capture | 1821 | certain, seen | MacGillivray's capture by Murdoch M'Lellan 'in 1829', which Newton and Gray take to be the 1821 bird. Theirs keeps it as a separate 1829 sighting. |
| 105 | 1830 | Eldey Island, Iceland | 1 | 1830-eldey-brandur-1 | 1830 | certain, killed | Two 1830 voyages in ours (1830-eldey-brandur-1 and -2); one record in theirs. |
| 106 | 1830 | Normandy coast, France | 2 | 1830-normandy-drifted | 1830 | contested, relayed | They score 2; we class it contested. |
| 107 | 1831 | Eldey Island, Iceland | 2 | 1831-eldey-brandur | 1831 | certain, killed | They score 2 (24 birds taken); ours certain. |
| 108 | 1832 | Eldey Island, Iceland | 1 | 1832-reykjavik-three-skins | 1832 | probable, killed | Partial match. Theirs (Palsson 2020) has an 1832 Eldey record with one specimen kept; ours has only Preyer's three skins on sale in Reykjavik in 1832. |
| 109 | 1832 | United Kingdom, United Kingdom | 2 | – | – | – | Not in our record. No locality given (Hahn); cannot be matched. |
| 110 | 1832 | United Kingdom, United Kingdom | 2 | – | – | – | Not in our record. No locality given (Thorlacius); cannot be matched. |
| 111 | 1832 | off Newfoundland coast, Canada | 2 | 1833-audubon-fishermen-report | 1833 | contested, relayed | Audubon's fishermen report. They enter it twice (1832 and 1833) and as a confirmed sighting; we class it contested hearsay. |
| 112 | 1832 | "on a Skär near Iceland", Iceland | 2 | – | – | – | Lloyd's "Skär near Iceland", at least 10 killed. Probably one of the Eldey voyages of 1830-33; not resolved. |
| 113 | 1833 | Iceland, Iceland | 2 | – | – | – | Not in our record (Palsson 2020; not read). |
| 114 | 1833 | Eldey Island, Iceland | 1 | 1833-eldey-or-karl | 1833 | certain, killed |  |
| 115 | 1833 | Canada, Canada | 2 | 1833-audubon-fishermen-report | 1833 | contested, relayed | Duplicate of GreatAukObs111. |
| 116 | 1834 | Eldey Island, Iceland | 1 | 1834-eldey | 1834 | certain, killed |  |
| 117 | 1834 | Ballymacaw, Waterford Harbor, Republic of Ireland | 1 | 1834-waterford-ballymacaw | 1834 | certain, killed |  |
| 118 | 1835 | Eldey Island, Iceland | 1 | 1835-eldey-egg | 1835 | probable, killed |  |
| 119 | 1836 | Eldey Island, Iceland | 2 | – | – | – | Not in our record. Gaimard (French expedition, 1836), via Gaskell and Palsson; neither read. |
| 120 | 1837 or 1838 | Frederikstad, Norway | 2 | 1838-frederikstad | 1838 | contested, relayed | They score 2 ("dead bird found"); we class it contested. |
| 121 | 1838 or 1839 | Lundy Island, United Kingdom | 2 | – | – | – | Not in our record (England not covered). |
| 122 | 1840 or 1841 | Eldey Island, Iceland | 1 | 1840-eldey-egg | 1840 | probable, killed | Also overlaps 1841-eldey-stefan-sveinsson. |
| 123 | 1840 or 1844 | Isle of Skye, United Kingdom | 3 | 1840c-skye-two-shot | 1840–1844 | contested, killed |  |
| 124 | 1840 or 1843 | St. Kilda, Outer Hebrides, United Kingdom | 3 | 1840c-stac-an-armin | 1840 | contested, killed | Probably the Stac an Armin "witch" bird (c.1840, or c.1844 by Dixon's reckoning). Neil Mackenzie's own notes contain nothing on the great auk (our 1829-1843-stkilda-nmackenzie). |
| 125 | 1840 | Eldey Island, Iceland | 1 | 1840-eldey-egg | 1840 | probable, killed |  |
| 126 | 1840 | south of Newfoundland, Canada | 2 | – | – | – | Not in our record. Logbook of the whaler Beaver (Hudson, NY), Providence Public Library: a primary source we have not seen. |
| 127 | 1841 | Eldey Island, Iceland | 1 | 1841-eldey-stefan-sveinsson | 1841 | certain, killed |  |
| 128 | 1842 | Súlnasker, Iceland | 2 | 1843c-westman-young-bird | 1843 | contested, relayed | Probably the same young bird (Sulnasker is a Westman skerry). They date it 1842 and score 2; we date it c.1843 and class it contested. |
| 129 | 1842 or 1843 | Iceland, Iceland | 1 | 1842c-mechlenburg-pair | 1842–1843 | certain, killed | "A year or two prior to 1844": matches the Mechlenburg pair. If so, theirs counts this pair twice (1829 and 1842-43). |
| 130 | 1844 | Eldey Island, Iceland | 1 | 1844-eldey-vilhjalmur | 1844 | certain, killed | They give 3 July 1844; our sources give a departure between 2 and 5 June 1844. |
| 131 | 1845 | Belfast Bay, United Kingdom | 2 | 1845-belfast-bay-bell | 1845 | contested, seen | They score 2; we class it contested. |
| 132 | 1846 | Iceland, Iceland | 2 | – | – | – | Not in our record. David Graham's 1846 offer, via Gaskell; not read. |
| 133 | 1848 | Vardø/"Island of Wardoe", Norway | 2 | 1848-vardo-brodtkorb | 1848 | contested, killed | They score 2; we class it contested (Newton rejects it on the bill shape). |
| 134 | 1849 | Eldey Island, Iceland | 3 | – | – | – | Not in our record. Vilhjalmur's reported doubt about 1844 (Palsson 2020). Our nearest occasions are 1846-eldey-vilhjalmur (searched, none found) and 1860-eldey-vilhjalmur. |
| 135 | 1852 | Grand Banks, Canada | 2 | 1852-grand-banks-drummond-hay | 1852 | contested, seen | They score 2; we class it contested. |
| 136 | 1853 | Trinity Bay, Canada | 2 | 1853-trinity-bay-dead | 1853 | contested, relayed | They score 2; we class it contested. Their recordedBy field names Drummond-Hay; Newton gives the report separately. |
| 137 | 1856 | western shores of Newfoundland, Canada | 3 | – | – | – | Not in our record (Capt. Sterling, 1856, via Milne). |
| 138 | 1857 | southwest Iceland, Iceland | 3 | 1857-kjaerbolling-eggs-claim | 1857 | contested, relayed |  |
| 139 | 1859 | Greenland island, just outside harbor, Greenland | 3 | 1859-godhavn-propert | 1859 | contested, killed |  |
| 140 | 1859 or 1867 | Greenland, Greenland | 3 | – | – | – | Not in our record. Undated Greenland report (1859 or 1867) via Gaskell; may be a duplicate of GreatAukObs139. |

### Main differences

1. **Effort records.** 64 of our 106 occasions have no counterpart in their list. They include all 32 occasions with `target` `absent_stated` or `not_mentioned`, and the 5 with `unknown`. Examples:
   - Faber 1821, Graba 1828, Proctor 1833 and 1837, Vilhjálmur's searches of Eldey in 1846 and 1860, Wolley's visit to Faroe in 1849 and to Vardø in 1855.
   - Jukes 1840, Stuvitz at Funk Island 1841, Bryant at the Bird Rocks 1860.
   - Holbøll's residence in Greenland 1824–42; the St Kilda visits of 1822, 1838, 1841 and 1847.
2. **Duplicates.** Their records include duplicates that the one-per-year rule treats as separate years:
   - Selvogur 1803 / 1803 or 1805.
   - Kiel 1790 / 1794.
   - The St Kilda bird of 1821, entered again as Scalpa 1821–22 and as M'Lellan 1829.
   - Audubon's fishermen report in 1832 and 1833.
   - Possibly the Mechlenburg pair, in 1829 and 1842–43.
   - The Boardman missionary report entered as six yearly confirmed sightings for 1818–1823.
3. **Score-1 records that we class lower or date differently.** These change the last-certain-sighting structure that Model 2 depends on.
   - 1821 Disko: contested in ours; possibly Icelandic per the Thomas et al. 2019 sample table. If it is removed, the Northwest certain series ends in 1815.
   - 1829 Mechlenburg pair: ours dates it 1842–43, following Newton 1861.
   - 1808 Stóra Dímun, 1813 Papa Westray, 1821 Hólmsberg and 1828 Reinhardt: we do not identify surviving specimens for these.
   - The last certain record, 1844 Eldey, is the same in both. They date it 3 July; our sources give early June.
4. **Score-2 records that we class contested.**
   - 1802 Sampson; 1818 Kjærbølling; 1830 Normandy; 1832/33 Audubon's fishermen; 1838 Frederikstad.
   - 1845 Belfast Bay; 1848 Vardø; 1852 Grand Banks; 1853 Trinity Bay.
   - Under Model 2 this makes no difference, since 2 and 3 are pooled. It would matter in any model that weights classes differently.
5. **Reports in theirs and not in ours.**
   - The Beaver whaling log of 1840 (a manuscript primary source).
   - Gaimard 1836; Graham 1846; Vilhjálmur's 1849 doubt; Sigríður 1833; Captain Sterling 1856.
   - Kattegat 1814; Ranenfjord 1817; Mollösund 1783; Kiel; Lundy 1829 and 1838–39.
   - Several Icelandic items from Pálsson 2020, which we have not read.
   - England, Sweden and Germany are outside our record's area.
6. **Reports in ours and not in theirs.**
   - 1812c Hellisknípa (Jacob Jónsson); the 1819c French vessel; the second 1830 Eldey voyage; 1831c Grímsey (contested).
   - The 1830s Útskálar boat; 1835c South Greenland; 1845c Westman harbour (contested); 1860 Flyveposten eggs.
   - 1821c MacQueen boat; 1821c Gourock; 1834c second Waterford bird; pre-1844 Castle Freke.
   - The Funk Island feather-hunt and Cartwright documents of 1785–1831.
   - The eighteenth-century Faroe and St Kilda descriptions (Svabo, Mohr, Landt, Buchanan).

## What a rerun with search effort would need

1. **A reproduction of their published runs first.**
   - Source `SolowandBeet(loadinbefore).R`, then run `SolowandBeet_GA.R` on the run sheets of `rsbl20260223_si_003.xlsx`, not on the GitHub CSVs (which carry the extra 1367 row and recode 1869).
   - Use T = 1870 and increment 0.01.
   - Settle the 1+2 run (T = 1869?) and the 2+3 run (no score-1 rows).
   - Needs R with ggplot2, dplyr and magrittr.
2. **A year-by-year effort series for each region** over the analysis window.
   - Our occasions cover 1780–1860 only. Either restrict the analysis to 1780–1870 or extend the occasion record back to 1527.
   - Either way, add 1861–1870 to ours, to cover their 1869 and 1870 reports.
   - Assign each occasion to their Northwest/Northeast split (Greenland goes with Northwest, Iceland with Northeast).
3. **A deduplicated, re-scored record list.**
   - Use the matched list in `snyderman-2026-sightings.json`.
   - Resolve the duplicate pairs listed above.
   - Agree a mapping between their 1/2/3 scores and our certain/probable/contested classes.
   - Decide on the 1821 Disko and 1829/1842 Mechlenburg records.
4. **A model that takes effort.** Model 2's constant rates would be replaced in one of three ways:
   - (a) McCarthy's effort transform: rescale time to cumulative effort, then apply Solow & Beet on the rescaled axis. This needs an effort value for every year, including zeros.
   - (b) The Thompson et al. 2017 records-and-surveys model. This needs, for each survey, coverage, detection probability and record reliability.
   - (c) Our `sightings/effort_model.py`.
   - (a) and (b) are in the R package EDE.
   - The false-report rate also needs a decision. Their Fig. S3 shows unconfirmed reports rising with public interest after 1844, so it should probably scale with effort or with publicity rather than stay constant.
5. **Sources they use that we have not read:**
   - Pálsson 2020 (*Fuglinn sem gat ekki flogið*); Gaskell 2000; Bengtson 1984.
   - Hahn 1963; Bárðarson 1986; Thorlacius 1998; Lloyd 1854.
   - The Beaver logbook (Providence Public Library).
   - These are needed to confirm the records that appear only in their list.
