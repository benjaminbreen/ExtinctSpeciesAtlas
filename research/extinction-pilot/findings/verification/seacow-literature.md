# Steller's sea cow: modern literature and model parameters

Compiled 2026-12-07 for the sea cow extinction question (doomed before 1741, or ended by hunting 1741–c.1768). The voyage-by-voyage kill record from primary sources is being compiled separately; this file covers the modern literature only. Machine-readable values are in `research/extinction-pilot/seacow/parameters.json`. Open copies used are saved in `research/extinction-pilot/data/raw/scholarship/seacow/`.

Conventions: "States" means the paper says it. "Inference" means my reading or arithmetic, not the authors'. Page numbers refer to the journal pagination unless a section is named.

## What could and could not be read

Read in full (open access):
- Turvey & Risley 2006, Biol. Lett. 2: 94–97 (PMC HTML, and the 2016 publisher PDF via the Internet Archive). The electronic supplementary material (sensitivity analysis and "other parameter values") could not be read: PMC, Europe PMC and the Royal Society site all returned bot-check pages, and no archived copy was found.
- Sharko et al. 2021, Nat. Commun. 12: 2215, with Supplementary Information, peer review file and source data.
- Le Duc et al. 2022, Sci. Adv. 8: eabl6496, with the Supplementary Materials PDF (SM1–SM4, Table S1).
- Campos et al. 2022 (Matters Arising, Nat. Commun. 13: 3674) and Sharko et al. 2022 reply (Nat. Commun. 13: 3672).
- Estes, Burdin & Doak 2016, PNAS 113: 880–885 (eScholarship author copy; PMC returned a reCAPTCHA page).
- Crerar et al. 2014, Biol. Lett. 10: 20140878, and its 2016 correction; Pyenson et al. 2016 comment (Biol. Lett. 12: 20150149).
- Tian et al. 2024, Nat. Commun. (sirenian genomes, dugong population genomics).
- Roopnarine, Banker & Sampson 2022, Front. Ecol. Evol. 10: 983558.
- Runge et al. 2017, USGS Scientific Investigations Report 2017-5030 (Florida manatee).
- Kyriazis, Wayne & Lohmueller 2021, Evol. Lett. 5: 33–47; Kyriazis, Robinson & Lohmueller 2025, TREE 40: 874–884; Teixeira & Huber 2021, PNAS 118: e2015096118.

Abstract only (full text not openly available or blocked):
- Robinson et al. 2022, Science 376: 635–639 (vaquita). Repository PDF at research.rug.nl returned a bot-check page.
- Dehasque et al. 2024, Cell (Wrangel mammoth genome erosion).
- Kardos et al. 2021, PNAS 118: e2104642118.
- Heinsohn et al. 2004, Anim. Conserv. 7: 417–425 (dugong PVA). Note: Turvey & Risley cite it as pp. 1–9; Crossref gives 417–425.
- Marsh, Heinsohn & Marsh 1984, Aust. J. Zool. 32: 767–788 (dugong life history).
- Marmontel, Humphrey & O'Shea 1997, Conserv. Biol. 11: 467–481 (Florida manatee PVA).
- Ralls, Ballou & Templeton 1988, Conserv. Biol. 2: 185–193 (lethal equivalents).
- Bullen et al. 2021, Glob. Ecol. Biogeogr. 30: 2101–2118.

Could not read (no open copy found; tried publisher, Crossref links, Europe PMC, Semantic Scholar OA links):
- Anderson 1995, Mar. Mammal Sci. 11: 391–394 (closed; no abstract in Crossref).
- Anderson 2002, J. Mammal. Evol. 9: 55–98 (the source of Turvey & Risley's life-history values).
- Forsten & Youngman 1982, Mammalian Species 165 (OUP PDF link returned a bot-check page).
- Marsh, O'Shea & Reynolds 2011, *Ecology and Conservation of the Sirenia* (Cambridge; closed). Marsh 1995 (in *Population Biology of the Florida Manatee*), Marsh et al. 2002 UNEP dugong status report: no open copy reached.
- Domning's encyclopedia entries (Anderson & Domning 2002; later editions): closed.
- O'Grady et al. 2006, Biol. Conserv. 133: 42–51: no abstract available; its often-cited figure of about 12 diploid lethal equivalents is not verified here.
- OpenAlex could not be used (daily anonymous rate limit exhausted); Semantic Scholar was partly rate-limited.

## 1. Turvey & Risley 2006

### Model structure (pp. 95–96)
- Population viability analysis in VORTEX 9.42, 10,000 iterations per simulation (p. 95).
- Three approaches: (a) the estimated historical hunt compared with two counterfactuals, one "efficient (non-wasteful) hunting", one "without provisioning for ongoing voyages but with wasteful hunting"; (b) maximum sustainable hunt, by simulating fixed hunts of 15 to 25 animals per year in steps of one, recording extinction probability; (c) a sensitivity analysis (in the supplement, not read).
- After the end of the historical data, hunting continued at each regime's mean annual rate until extinction (p. 95).
- Density dependence in breeding: B = 100/γ − (100/γ − α)(N/K)², where B is the percentage of animals breeding per year, γ the interbirth interval and α an adjustment factor chosen so that unhunted populations equilibrate at K. Without hunting, P(extinction) < 0.0001 (p. 95).
- Hunting was entered as a "survival-only catastrophe" per scenario, because yearly hunts varied (p. 95).
- Median and 2.5/97.5 percentiles were computed from the 10,000 runs in Excel (p. 95).

### Parameters stated in the article (p. 95)
- Life-history values "taken from Anderson (2002), using estimate range mid-points where appropriate".
- Life expectancy 90 years, "based on extrapolation from living sirenians".
- Annual mortality by age: 10% (0–1), 5% (1–2), 3% (2–10), 2.5% (10–16), 1.37% (17+). Standard deviations half these rates.
- Calves per birth = 1.
- Age at first breeding, interbirth interval, sex ratio, K and α are "given in the electronic supplementary material", which could not be read.
- Initial ("pre-human") population: 1500 (Stejneger's figure); alternatives 2000 and 2900 (p. 96).

### How kills were estimated
- States (p. 94): Stejneger (1887) "collected records of all Russian hunting and trading expeditions known to have overwintered there, including crew numbers and duration of stay"; one report reproduced by Domning (1978) says one sea cow could feed 33 men for a month; meat was stored for onward voyages "of at least 12 months"; the records "suggest that five times as many animals were killed as were actually utilized".
- Table 1 (p. 95) lists 19 expeditions to Bering Island, 1743–1762, with men, months, provisioning (yes/no) and "estimated sea cows hunted". Total of the column: 2466.
- Inference (arithmetic check): every row of Table 1 is reproduced exactly by kills = ceiling(5 × men × (months + 24 × provisioning) / 33). Provisioning voyages were therefore credited with 24 months of extra rations, not 12. The non-wasteful series (ceiling of men × (months + 24 × provisioning) / 33) sums to 499, i.e. 24.95 per year over 20 years, matching the paper; the no-provisioning series sums to 943, i.e. 47.15 per year, matching the paper. 2466 / 20 = 123.30, the paper's mean "between 1743 and 1763". The "hunting records" are therefore modelled consumption from crew size and stay, multiplied by a wastage factor of 5; they are not counts of animals killed.
- No kills are entered for 1741–42 (the Bering expedition itself) in Table 1.

### Results (pp. 95–96)
- r_max = 1.35%, "within the lower range of dugong r_max values given by Marsh et al. (2004)", and similar to the body-size-scaled range 0.53–3.40%.
- Maximum sustainable catch (P[extinction after 100 years] ≤ 0.1, IUCN Criterion E threshold): 17 per year.
- Historical mean 123.30 per year = 7.25 × sustainable; no provisioning 47.15 (2.77 ×); no wastage 24.95 (1.47 ×).
- "The species could not have survived the persecution levels of any of these possible hunting regimes (p < 0.001)."
- N0 = 1500: median extinction 1756 (95% CI 1754–1757); no provisioning 1778 (1770–1786); no wastage 1817 (1799–1841).
- N0 = 2000: median 1760 (1756–1763).
- N0 = 2900 is "necessary for the species to persist until 1768"; the authors suggest the surplus "may represent the additional small population found around Copper Island".
- Sensitivity analysis (as summarized in the main text): "most variation in extinction date is explained by initial population density".
- Discussion (p. 96): Stejneger called his data "very defective", and unrecorded expeditions may have stopped at Bering Island, so hunting pressure may have been higher. They conclude that sea otter removal had minimal effect, by analogy with extant sirenians, which decline mainly through direct human mortality.

## 2. Sharko et al. 2021

### Specimen
- One petrous bone, field number Ber/07/Yk-1, collected on Bering Island for the Museum of the World Ocean, Kaliningrad (Methods). States: "The skull bones (including the petrous bone) preservation suggested that the animal died in the last years of the H. gigas population's existence on the Commander Islands (during the 1760s)." Not radiocarbon dated ("impossible ... due to the proximity of these dates to the present day"). The 1760s date is therefore an assumption from preservation, not a measurement.
- Sex: chrX/chr8 coverage ratio 1.03, reported as female (Results). In the peer review file the authors' response says the animal was male; the published paper says female.
- An earlier mitogenome (Sharko et al. 2019) used humerus 14574, "collected in the mid-to-late 1800s" on the Commander Islands.

### Coverage and data
- Endogenous DNA about 55%; four libraries deep-sequenced (412,855,578 to 480,168,784 reads each).
- Coverage: 25.4× against their own de novo assembly (998,083 scaffolds, N50 1,345 bp, 1,239 Mbp). The peer review file shows the mapping coverage to the manatee genome was 10.8×; the authors switched to 25.4× against the de novo assembly after a reviewer cited Nadachowska-Brzyska et al. 2016 on minimum coverage for PSMC.
- Data: NCBI BioProject PRJNA484555; mitogenome MT495612.

### Heterozygosity (Results; Supplementary Table 4)
- Mean autosomal heterozygosity 1.19 per 1000 bp (CI 1.18–1.19), estimated with mlRho (θ).
- Comparators in the same table: Wrangel mammoth 1.03 (1.00–1.05); Oimyakon mammoth 1.25; dugong 2.19 (2.17–2.21); narwhal 0.49; polar bear 0.435; walrus 0.634; beluga 0.962.
- Sequencing error ε for the sea cow (1.63) is the highest in the table.

### ROH, inbreeding, genetic load
- No runs of homozygosity or inbreeding coefficient reported. A reviewer wrote that ROH-based inbreeding estimates "are probably not possible" with one genome; the authors replied that genetic load analysis would need more genomes.
- 8,514 high-impact and 30,956 moderate-impact variants called against the manatee reference (Results). These are divergence from manatee, not a load estimate.

### PSMC
- Generation time 27 years; mutation rate listed as 1.19e-09 (Supplementary Table 10). Inference: this number equals the sea cow's heterozygosity value, and the two mammoth rates (1.25e-09, 1e-09) likewise equal their heterozygosity values, so the table may contain a transcription error; the paper's formula (pairwise distance × generation time / 2 × 41.3 Myr divergence) is given without the distance.
- Fig. 1D plots scaled units only (4μNe × 10³ against 2μT); no Ne in individuals or calendar dates are given. The single bottleneck "bottomed out around 400 thousand years ago" (Introduction).
- States that PSMC "is not suitable for past millennia". The authors' reply to a reviewer: "PSMC does not work over the past few thousand years."
- No estimate of Ne or census size near 1741.

### Claims about timing
- Title and abstract: the species "began going extinct before the arrival of Paleolithic humans"; "the extinction of this marine mammal starts along the North Pacific coastal line much earlier than the first Paleolithic humans arrived".
- Introduction: "Steller's sea cow definitively embarked on the road toward extinction long before the arrival of the first Paleolithic hunter-gatherers in the Beringia, which is estimated to have occurred at least 25,000–30,000 years ago."
- Discussion: the Commander Islands population "was subject to reduced genetic diversity and possibly, despite the size (around 2000 animals), was on the verge of extinction by the time of the arrival of the Vitus Bering's Great Northern Expedition." The 2000 figure is cited to Steller in Jordan (1899).
- The Discussion attributes decline to Pleistocene climate and sea-level change; it names a "dramatic post-glacial sea-level rise" and sea-level stabilization about 5000 years ago, but these Holocene statements are not derived from their genome analysis, which has no resolution in that period.
- Caveats in the paper itself: one individual; PSMC unsuitable for recent millennia. No claim is made about vital rates or 18th-century viability beyond the sentence quoted above.

### Responses
- Campos et al. 2022 (Matters Arising): the Commander Islands population was likely isolated by deep channels (180 km to Kamchatka, about 120 km at glacial maxima; 330 km from Medny to Attu); the PSMC signal may reflect time since isolation of this population rather than decline of the species; "it is not justified to extrapolate results from a single specimen from the Commander Islands population to the rest of the North Pacific". The same objection is applied to Le Duc et al. 2022.
- Sharko et al. 2022 reply: maintain the conclusion; argue for westward gene flow via the Alaskan Stream until the Last Glacial Maximum; say they "did not propose a panmictic character"; conclude that more genomes from other periods and places are needed.

## 3. Le Duc et al. 2022

### Specimens (main text; SM1; Table S1)
- Bone fragments from 25 individuals collected from beaches of the Commander Islands (ribs drilled in situ by A. Burdin in 2006 and 2007), plus SNMB N51667 (Braunschweig Natural History Museum; donated 1910 by Adolph Dattan of Vladivostok). The main text says "beaches of Bering Island"; SM1 says "Commander Islands".
- 12 yielded nuclear genomes. All radiocarbon dated, uncalibrated 14C years BP (Table S1):
  - SC16.JK043 1,380±20 (2.28×); JK044 1,250±15 (1.97×); JK052 1,245±15 (2.14×); JK057 1,300±15 (2.28×); JK061 not available (3.78×); JK064 1,565±15 (3.38×); JK066 2,205±15 (3.95×); JK069 1,155±20 (2.58×); JK070 1,250±15 (2.69×); JK076 1,300±15 (2.77×); SNMB N51667 1,267±19 (15.86×); SC16.JK045 1,260±15 / 1,255±15 / 1,270±20 (15.63×).
- The main text summarizes the range as 2205 to 1155 B.P.
- None of the 12 is from the hunting period. No marine reservoir correction or calibration is reported in the paper or Table S1. Inference: marine-mammal bone dates need a reservoir correction, so calendar ages are probably younger than the 14C ages; the size of the shift is not given in the paper and should not be assumed without a local ΔR source.
- Both ~15× individuals are female (X:autosome coverage ratios 0.93 and 1.23; SM4).
- Data: ENA PRJEB43951 (sea cow reads), PRJEB43952 (dugong assembly).

### Diversity, ROH, inbreeding, load
- No per-individual heterozygosity values, no ROH, no inbreeding coefficients, no genetic-load estimate are reported.
- Pairwise differences between individuals of similar date (Consensify pseudohaploid sequences, 10,000 random 50-kb blocks; Fig. 3B, SM4): the ~15× individuals "dated to approximately 1250 B.P., show ∼17 differences in 10,000 sites, a level similar to extant brown bears". Medians read from Fig. 3B (approximate, my reading): about 10.5 per 10 kb for 1245 vs 1155; about 16 for 1270 vs 1267; about 21 for 1300 vs 1300; about 22 for 2205 vs 1565.
- States: "Steller's sea cow diversity was already declining some 900 to 800 years before their discovery by Steller." Inference: the comparison mixes ~2–4× pairs with the one ~15× pair, and rests on uncalibrated dates.

### Demographic inference (main text; SM4)
- PSMC on three individuals (their two ~15× genomes plus Sharko's): decline "for at least the last 500,000 years", possibly stabilizing in MIS 5, then slow decline "until the approach loses power to detect demographic change some 10,000 to 30,000 years ago" (main text).
- Mutation rate 0.225e-9 per site per year (mean of 2.315e-10 from dugong divergence at 28.6 Myr and 2.186e-10 from manatee divergence at 41.6 Myr; SM4).
- Generation times tried: 3, 5, 6 and 10 years, justified by sexual maturity at 3–10 years (citing Animal Diversity Web; SM4, Fig. S6). These are ages at maturity, not generation times; Sharko used 27 years. Generation time changes Ne but not the time axis in their setup.
- Fig. 3A (approximate reading): Ne about 6–7 × 10⁴ at 2–3 Myr, falling to about 1 × 10⁴ by about 100 kyr; the most recent SNMB N51667 values rise to about 1.5–2 × 10⁴. The generation time used for Fig. 3A is not stated in the caption.
- Caveats stated: "all available samples to date come from a single location"; "undetected population structure, in addition to the small number of available high coverage genomes (N = 3), could confound this reconstructed demographic history."

### Population size at extinction
- States: "The only published information on historical Steller's sea cow population size is Steller's first-hand report from Bering Island during the winter of 1741–1742. That account indicates that Steller's sea cows numbered in the general range of a thousand animals." The citation given is Turvey & Risley 2006, not Steller.
- SM4 uses 1,000 animals on 429 km² (shore to 20 m depth at Bering Island) to extrapolate prehistoric populations: Alaska 99,600; North America 133,760; North America plus Kamchatka and Kuriles 204,150 (main text: "roughly 200,000").
- States: "there is little doubt that the Steller's sea cow's final demise was caused either directly (6) or indirectly (1) by humans" (refs: Marsh et al. 2012; Estes et al. 2016); and "Steller's sea cow populations had most probably been small for many thousands of years before their observation by Steller".

## 4. Other studies

### Estes, Burdin & Doak 2016 (PNAS 113: 880–885)
- Argue that sea cow extinction "would have almost inevitably occurred without a single direct human take of the species" (p. 881).
- On Turvey & Risley (p. 881): "it is not possible to establish a link between sea cow mortality and human hunting. The mere presence of overwintering fur hunters in the Commanders does not demonstrate that these people were substantially exploiting sea cows".
- Sea otters (p. 882): "Only 25 of the 8,226 sea otters reportedly harvested from the Commander Islands were taken after 1753." Fig. 1 assumes exponential decline from maximum density in 1743 to extinction by 1753. From the Adak/Amchitka analogue (kelp density down 10-fold, phase shift 5–8 years after otter decline began), they estimate the Commander Islands kelp collapse "probably occurred around 1750".
- Model (pp. 883, 885): age-structured, sex-independent survival; life histories from Turvey & Risley (100 random versions, drawn from normal distributions) and from Heinsohn et al. 2004 (all 36 combinations of maximum and minimum values for three vital rates). Interbirth interval adjusted to give a stable population; 1,500 animals at stable age distribution in 1750. Starvation survival multipliers from dugong numbers after seagrass loss (Preen & Marsh): 1,753 → 71 and 257; 2,206 → 1,106 and 604, giving annual survival 0.041, 0.147, 0.501, 0.274; alternative half-mortality set 0.520, 0.573, 0.751, 0.637. Reproduction stopped. Starvation mortality constant from 1750. The methods mention "236 alternate demographic descriptions" (inference: 100 + 36 = 136, so the number is unexplained in the text).
- Results (p. 883): mean of one survivor by 1768, median zero, maximum six; an annual starvation mortality of 31% would give a median of one survivor in 1768. Emigration not modelled. Cites Aleut oral tradition on Attu of sea cows present after the Bering Island extinction (Turner's notes, as recounted by Domning et al. 2007).

### Anderson 1995
- Could not read. As summarized by Turvey & Risley (p. 94) and Estes et al. (p. 881): proposed that kelp loss after sea otter removal drove the extinction.

### Crerar et al. 2014 and the 2016 exchange
- Five rib fragments said to come from St Lawrence Island, purchased from knife-handle traders; cytochrome b match to H. gigas; conventional 14C ages 1030–1150 ± 30 BP; one Bering Island bone 1060 ± 30 BP (Table 1). δ15N differs: Bering Island 11.0 ± 0.5‰ vs St Lawrence 15.5 ± 0.6‰. Their Table 1 gives 2-sigma calibrated ranges of about CE 780–1030; the table does not state whether a marine calibration or reservoir correction was used.
- Pyenson et al. 2016 objected that the samples were trade specimens without vouchers or verifiable provenance. The 2016 correction records deposit at George Mason University in December 2015.
- Not a body-size study. The St Lawrence identification and provenance remain disputed.

### Roopnarine, Banker & Sampson 2022; Bullen et al. 2021
- Ecosystem models and hypotheses about sea cow effects on kelp forests. They do not model the hunt or use genomic data.

### Tian et al. 2024 (Nat. Commun., sirenian genomes)
- Dugong genome-wide heterozygosity averages 8.80 × 10⁻⁴ (π 8.79 × 10⁻⁴); Moreton Bay (n = 32) 1.40 × 10⁻³.
- Okinawa dugong: heterozygosity 5.65 × 10⁻⁴, about one third of the genome in ROH > 1 Mb (389 ROH, 934.4 Mb).
- Queensland dugongs (99 individuals): ROH generally small, no evidence of recent inbreeding.
- All dugongs examined show an Ne decline in the mid-Pleistocene until about 400–500 kya, "also observed in a population of cold-resistant Steller's sea cow". Inference: the decline Sharko and Le Duc report is shared with a dugong population that remained large, so a mid-Pleistocene PSMC decline is not by itself evidence that the sea cow was failing.
- Inference: Sharko's sea cow value (1.19 × 10⁻³) is in the range Tian et al. report for Australian dugongs (about 1 × 10⁻³). Different pipelines; not a direct comparison.

### Genomic measures and extinction risk
- Ralls, Ballou & Templeton 1988 (abstract): lethal equivalents for juvenile survival in 40 captive mammal populations ranged −1.4 to 30.3, mean 4.6, median 3.1; parent-offspring or full-sib mating raised juvenile mortality by 33%.
- Kyriazis et al. 2021 (simulation; Evol. Lett.): historically large populations carry more recessive strongly deleterious variation and face higher extinction risk when they contract; small populations purge it. Inference for the sea cow: if the Commander population had long been small (as Le Duc argue), purging would lower inbreeding-depression risk.
- Kyriazis, Robinson & Lohmueller 2025 (TREE): ID_risk = F_ROH × π_non-ROH (ROH ≥ 2 Mb; heterozygosity in het/kb). Highest empirical values: Florida panther 0.86, Chatham Island black robin 0.60, Isle Royale wolves 0.58. No sea cow ROH exists, so this cannot yet be computed for the sea cow.
- Teixeira & Huber 2021: "no simple general relationship exists between neutral genetic diversity and the risk of species extinction."
- Kardos et al. 2021 (abstract): argue the opposite emphasis, that conserving genome-wide variation is generally the best approach.
- Robinson et al. 2022 (abstract): vaquita, about 10 individuals left; 20 genomes; historical rarity left "a low burden of segregating deleterious variation"; simulations suggest recovery if bycatch stops.
- Dehasque et al. 2024 (abstract): Wrangel Island mammoths isolated about 10,000 years ago, persisted "for over 200 generations" to about 4,000 years ago, demographically stable for six millennia, with highly deleterious mutations purged. Inference: Sharko compare the sea cow's heterozygosity to this population (1.03 vs 1.19), which persisted for about 6,000 years at that diversity.
- Inference on translation to vital rates: no published method converts a single heterozygosity value into survival or fecundity. The usual route is lethal equivalents applied to an inbreeding coefficient (as in VORTEX), which needs F (from ROH or pedigree) for the 1741 population. Neither sea cow genome study provides F.

### Population estimates for 1741
- Stejneger (1887), as cited by Turvey & Risley: ≤ 1500 on Bering Island.
- Domning 1978 and Anderson & Domning 2002, as cited by Turvey & Risley: 2000.
- Turvey & Risley: 2900 needed for persistence to 1768 under their hunting estimates.
- Sharko et al. 2021: "around 2000 animals", cited to Steller in Jordan (1899).
- Le Duc et al. 2022: "the general range of a thousand animals", cited to Turvey & Risley.
- Estes et al. 2016: start their model with 1,500 in 1750.
- Inference: the published figures do not trace to a single counted source; the primary-source compilation should establish what Steller and Stejneger actually wrote.

## 5. Sirenian life history

| Species | Parameter | Value | Source | Status |
|---|---|---|---|---|
| Steller's sea cow (assumed) | Annual mortality by age | 10% (0–1), 5% (1–2), 3% (2–10), 2.5% (10–16), 1.37% (17+) | Turvey & Risley 2006, p. 95 | read |
| Steller's sea cow (assumed) | Life expectancy | 90 years | Turvey & Risley 2006, p. 95 | read |
| Steller's sea cow (model output) | r_max | 1.35% per year | Turvey & Risley 2006, p. 95 | read |
| Dugong, scaled to sea cow size | r_max range | 0.53–3.40% | Turvey & Risley 2006, p. 95 | read |
| Dugong | Pre-reproductive period | minimum 9–10 years, both sexes, very variable | Marsh, Heinsohn & Marsh 1984 | abstract |
| Dugong | Calving interval | 3–7 years across populations | Marsh, Heinsohn & Marsh 1984 | abstract |
| Dugong | Gestation; lactation | about 1 year; at least 1.5 years | Marsh, Heinsohn & Marsh 1984 | abstract |
| Dugong | Adult survival needed for a stationary population | about 0.90 per year under the most optimistic schedule | Marsh, Heinsohn & Marsh 1984 | abstract |
| Dugong | Longevity | up to 70 years | Marsh & Sobtzick 2019, cited in Ecol. Evol. 2025 (PMC12434184) | secondary |
| Dugong | Generation time | about 20 years; 22–25 years | Marsh & Sobtzick 2019; Brownell et al. 2019, as cited in PMC12434184 | secondary |
| Dugong | Survival after catastrophic seagrass loss | 0.041–0.501 (see Estes et al.) | Preen & Marsh, via Estes et al. 2016, p. 885 | read (secondary) |
| Dugong | Hunted-population PVA | median quasi-extinction 123 and 42 years | Heinsohn et al. 2004 | abstract |
| Florida manatee | Adult survival | 0.9729 (Atlantic), 0.9790 (Upper St Johns), 0.9780 (Northwest), 0.9759 (Southwest) | Runge et al. 2017, Table 1, p. 17 | read |
| Florida manatee | Breeding probability per year (female not breeding the previous year) | 0.307–0.384 | Runge et al. 2017, Table 1, p. 17 | read |
| Florida manatee | Density dependence in reproduction | α median 0.25 (0.15–0.50); β median 2 (1–4) | Runge et al. 2017, p. 9 | read |
| Florida manatee | PVA growth rate, 1976–1991 data | −0.003 per year; 10% rise in adult mortality leads to extinction over 1000 years | Marmontel et al. 1997 | abstract |
| Sirenians generally | Age at sexual maturity | 3–10 years | Animal Diversity Web, cited in Le Duc et al. 2022 SM4 | secondary |

Inference: a breeding probability of 0.31–0.38 corresponds to an interval of roughly 2.6–3.3 years for Florida manatees; dugongs are slower (3–7 years). Turvey & Risley's r_max of 1.35% sits at the low end. Marsh's often-cited dugong maximum growth rate of about 5% per year could not be verified from an open source.

## 6. Has anyone combined the kill record with the genomic evidence?

### Searches done
- Europe PMC: "steller sea cow" and "Hydrodamalis" (all records, about 150), and full-text queries combining sea cow terms with Turvey/Stejneger and heterozygosity, PSMC, runs of homozygosity, genetic load, population viability, VORTEX or inbreeding depression.
- Crossref bibliographic search for "Steller's sea cow" and "Hydrodamalis gigas" since 2006.
- Semantic Scholar: all citing papers of Turvey & Risley 2006, Sharko et al. 2021, Le Duc et al. 2022 and Estes et al. 2016 (151 unique records, 2006–2026), with abstracts checked for the relevant ones.
- OpenAlex: not available (rate limit). Google Scholar: not used.

### What has not been done
- No published study found puts the 1741–c.1768 hunting record and the genomic evidence into one model.
- The two population models (Turvey & Risley 2006; Estes et al. 2016) use Stejneger-derived crew-months or sea otter harvest records and dugong life history; neither uses genetic data, and both predate the genomes.
- The genomic papers (Sharko 2021; Le Duc 2022; the 2022 exchange; Tian 2024) do not model the 18th-century hunt or estimate Ne, F or vital rates for 1741. Neither sea cow genome study reports ROH or a genetic-load estimate.
- No study has sequenced a sea cow securely dated to 1741–1768. Sharko's specimen is undated (assumed 1760s); Le Duc's are 1155–2205 14C BP, uncalibrated.
- Kill numbers used so far are modelled from crew size and stay (33 man-months per animal, five-fold wastage, 24 extra months for provisioning voyages), not counted kills. Estes et al. 2016 make this objection directly.
- Gaps that a joint model would need to address: an inbreeding coefficient for the 18th-century population (needs ROH from a genome of known date); a calibrated chronology for the Le Duc samples; a sensitivity analysis of the kill-estimation rule; and a link from genomic measures to vital rates (lethal equivalents or an ID_risk-type statistic).
- Possible gaps in this search: Russian-language literature, theses (for example Bullen 2020, UBC, not read), and works that cite none of the four core papers.
