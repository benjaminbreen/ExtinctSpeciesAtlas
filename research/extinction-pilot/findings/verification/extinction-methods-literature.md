# Extinction-date methods that use observation effort: literature survey

Compiled 7 December 2026 by Claude (Opus subagent). Internal research record.

Only open copies were used: publisher open access, PMC and Europe PMC, institutional repositories (Imperial College Spiral, UCL Discovery), an author's web page, and package sources on CRAN and GitHub. No sign-ins and no pirate copies. Wiley, bioRxiv and Springer pages, and the IUCN resources page, returned bot checks or 403 errors to automated access, so several key papers were seen only as abstracts. Each entry says what was read. OpenAlex's free daily quota for this network was exhausted, so searches went through Crossref, Semantic Scholar, Europe PMC (including full-text search) and web search.

Open copies saved in `data/raw/scholarship/methods/`:
- Thompson et al. 2017, 2019 and Keith et al. 2017 accepted manuscripts (.docx, Imperial Spiral)
- Akçakaya et al. 2017 accepted manuscript (UCL)
- Boakes et al. 2015 accepted manuscript (UCL)
- Caley & Barry 2014; Black et al. 2013 (PLoS ONE)
- Gotelli et al. 2012 (author's copy)
- Roberts & Jarić 2020 (Oryx, open)
- IUCN Red List Guidelines v16 (2024)
- Europe PMC full-text XML of Snyderman et al. 2026, Roberts & Jarić 2016 and McCrea et al. 2024
- PMC text of Turvey & Risley 2006

The dodo-specific literature, the OLE formulas and the Solow 1993 constant-rate test are in `dodo-extinction-estimates-literature.md` and are not repeated here.

## Summary answer to question 4 (archival effort records)

I found **no published study that treats documentary records of searches as observation effort in an extinction-date estimator for a historical species**. By documentary records of searches I mean ship visits, inspections, expeditions or registers that could have recorded the species and did not. Nor did I find a study that tests an estimator against a historical extinction whose end is known from such records. The closest precedents fall into four groups.

1. **Museum collecting as an effort index.**
   - Burgman, Grimson & Ferson 1995 and McCarthy 1998 (the "partial Solow equation").
   - Roberts & Jarić 2020 applied McCarthy's test to Malagasy orchids, with collections back to the 1840s.
   - In these, effort is the yearly number of specimens of all species collected: an aggregate proxy, not a list of occasions on which someone looked for the target and failed.
   - Gotelli et al. 2012 used ivory-billed woodpecker specimen counts as a proxy for population size. They argued from historical market prices that the post-1894 fall in specimens reflects abundance rather than collecting effort, but did not model effort.
2. **Records-and-surveys models built for Red List work.**
   - Thompson et al. 2017 is the model behind the IUCN extinction-probability tool.
   - Thompson et al. 2019 is its Bayesian-updating variant; Lee 2014 is a spreadsheet that includes survey effort.
   - These take a year-by-year series of records and unsuccessful surveys, each survey with a coverage and a detection probability. That is the structure the project needs.
   - Published applications are to modern species with field surveys. The nearest to historical material is van der Colff et al. 2023 on South African plants (abstract only), described second-hand below.
3. **Archival effort used for other purposes.**
   - Turvey & Risley 2006 used Stejneger's (1887) list of Russian expeditions that wintered on Bering Island, 1743–1762 (crew size, months, sea cows killed). They used it as hunting pressure in a population viability model, not as observation effort in a sighting-date estimator.
   - The same archival material could define sea cow observation occasions.
4. **Historical sighting databases analysed without effort.**
   - Snyderman et al. 2026 compiled great auk sightings from whaling archives, diaries and testimonies, and applied Solow & Beet's model 2. They note that the record is biased toward accessible sites and the breeding season, but do not model effort.
   - Black et al. 2013 (Barbary lion) and Bond, Carlson & Burgio 2019 (Tristan da Cunha birds, abstract only) are similar.
   - Turvey, Crees & Di Fonzo 2015 used Chinese local gazetteers for gibbon range collapse, with no estimator of this kind.

Experimental tests of estimators under varying search effort exist (Clements et al. 2013; Clements et al. 2014; Rivadeneira et al. 2009, simulation). None uses a historical extinction with documented effort.

**Inference (mine):** a test of these estimators against archivally documented effort, for cases whose end is known or nearly known, appears not to have been done. The effort-aware models that could be applied are the McCarthy effort-transformed Solow test, the Thompson records-and-surveys model, and a Caley & Barry-type per-period detection model. All three are already implemented in the R package EDE (CRAN, 2026). The project's `effort_model.py` is a close relative of the Caley & Barry and Thompson models.

## 1. Methods that model observation effort or per-period detection

### 1.1 Effort-transformed Solow test (McCarthy 1998; Burgman et al. 1995)

**McCarthy, M. A. 1998.** "Identifying declining and threatened species with museum data." *Biological Conservation* 83 (1): 9–17. doi:10.1016/S0006-3207(97)00048-7.
- Not read; closed. Semantic Scholar's auto-summary says it tested methods on museum records of south-west Western Australian marsupials and monotremes.

**Burgman, M. A., Grimson, R. C. & Ferson, S. 1995.** "Inferring threat from scientific collections." *Conservation Biology* 9 (4): 923–928. doi:10.1046/j.1523-1739.1995.09040923.x.
- Abstract only. Exact formulas for sightings recorded as frequencies in time intervals, generalising Solow's binary-sighting expression.

**Formulas, as given by Roberts & Jarić 2020** (read in full; *Oryx* 54 (2): 161–166, doi:10.1017/S0030605319000590), p. 162:
- Solow (1993), their eq. 1: p = (t_n / T)^n.
- Burgman et al. (1995) discrete form, eq. 2: p = (C_e / C_T)^n.
  - C_T is the number of equal time units in (0, T).
  - C_e is the number of units from the start of observation to the last collection.
- McCarthy (1998) "partial Solow equation", eq. 3: **p = ( Σ_{i=0}^{t_n} e_i / Σ_{i=0}^{T} e_i )^n**.
  - e_i is the collection effort in time unit i. Roberts & Jarić take it as the annual number of specimens of all species collected.
  - With one specimen (n = 1), p is the share of total effort expended before the specimen was collected.
- The equation layout in the PDF text layer is broken. I rebuilt it from the surrounding text, which defines each term.

**General form (Boakes et al. 2015, accepted manuscript, section on frequentist methods).**
- "The Solow 1993a method extends naturally to the case when the sighting rate λ(t) is not constant (McCarthy 1998)."
- The p-value is [Λ(t_n)/Λ(T)]^n, with Λ(t) the integrated rate.
- Boakes et al. add: "If search effort is well understood, the sighting record could be standardised across periods of equal effort rather than years."
- **Inference:** if the sighting rate is proportional to effort and abundance is constant until extinction, Λ is cumulative effort, and the McCarthy equation follows.

**Assumptions** (Roberts & Jarić 2020, pp. 162–163):
- No systematic trend in detectability, such as gradual decline before extinction.
- Effort is uniform over the studied area.
- The effort proxy's species composition stays constant.
- Their simulations varied effort trend (stable, increasing, decreasing) and extinction type (instant or gradual). I did not extract their quantitative results.

**Data needed:** sighting years plus a numeric effort value for every time unit from the origin to the test year.

**Code:**
- Roberts & Jarić 2020, Supplementary Material 2: an R script (not opened).
- EDE `mccarthy1998()` (see section 5).

### 1.2 Records-and-surveys model (Thompson et al. 2017) and Bayesian updating (Thompson et al. 2019)

**Thompson, C. J., Koshkina, V., Burgman, M. A., Butchart, S. H. M. & Stone, L. 2017.** "Inferring extinctions II: A practical, iterative model based on records and surveys." *Biological Conservation* 214: 328–335. doi:10.1016/j.biocon.2017.07.029.
- Read: the accepted manuscript, Imperial Spiral hdl 10044/1/53885; .docx saved.
- Equation numbers below are the manuscript's and may differ in the typeset version.
- The manuscript's Word equations lose operators when extracted. Where I rebuilt a formula, it is marked.

Each year is one of three kinds:
- a **record** year;
- a year with an **unsuccessful dedicated survey**;
- a gap year, treated as an unsuccessful **passive survey** with default inputs ε′, p′(r), p′(i).

Inputs, each given as lower and upper bounds:
- p(ci): the probability that a record is a correct identification of the extant taxon.
- ε: the proportion of the taxon's habitat within its likely range that was surveyed.
- p(r): the probability that the taxon would have been recorded in the survey if present.
- p(i): the probability that it could have been reliably identified.

Equations:
- Eq. (1), record year: P(X_{t+1}) = P(X_t) + p(ci)(1 − P(X_t)).
- Eq. (2): P(E_{t+1}) = 1 − P(X_{t+1}) = [1 − p(ci)] P(E_t). The bracket is lost in the extracted text; rebuilt from eq. (1).
- Eq. (3), unsuccessful survey year: P(X_{t+1}) = p(u) P(X_t).
- Eq. (4): p(u) = 1 − ε p(r) p(i).
- Eq. (5) combines the two rules.

Other points from the manuscript:
- The model is explicitly "not based on Bayes rule". P(X_t) is updated by these rules from an initial P(X_0).
- Uncertainty is propagated two ways: interval arithmetic on the bounds, and Monte Carlo sampling that treats the bounds as 5th and 95th percentiles of normal distributions.
- Example: the Alaotra grebe, 1929–2009.
- "software code in R provided as a Supplementary Information File" (not seen).
- Of earlier work, the manuscript says those approaches "do not incorporate information on the adequacy of surveys". It calls Lee (2014) a simplified version of Thompson et al. (2013) that can give "probabilities that exceed unity" in some cases.

**IUCN use.** IUCN Red List Guidelines v16 (March 2024), section 11.3 (read, saved):
- The Records and Surveys Model and Keith et al.'s Threats Model are the two prescribed ways of computing P(E).
- Thresholds: CR(PE) if 0.5 ≤ P(E) < 0.9; EX if P(E) ≥ 0.9. These come from Akçakaya et al. 2017.
- Tool files: EX_data.xlsx, EX_instructions.pdf and RecordsSurveysModel.R, at https://www.iucnredlist.org/resources/ex-probability. That page returned 403 to automated access, so the files were not checked.
- Input rules include "For each year, enter a maximum of 1 record or 1 survey".
- The Guidelines warn that records may not be independent, as the model assumes.

**Thompson, C. J., Kodikara, S., Burgman, M. A., Demirhan, H. & Stone, L. 2019.** "Bayesian updating to estimate extinction from sequential observation data." *Biological Conservation* 229: 26–29. doi:10.1016/j.biocon.2018.11.003.
- Read: the accepted manuscript, Spiral hdl 10044/1/67835.

Model:
- Yearly Bayes factor b_t = P(s_t | E_t) / P(s_t | X_t), eq. (5).
- Posterior odds carried forward, eq. (6).
- Closed form, eq. (7): P(X_{t+1}) = {1 + B_t [1/P(X_1) − 1]}^{−1}, with B_t = Π_{j=1}^{t} b_j, eq. (8).
- Eq. (11):
  - b_t = 1 − p(ci) in a record year;
  - b_t = [1 − ε p(ri)]^{−1} in an active unsuccessful survey year, with p(ri) = p(r)·p(i);
  - the same with primed inputs in passive years.
- The survey factor's bracket was lost in extraction. I rebuilt it from eq. (3) and the manuscript's statements that P(u|x) = 1 − ε p(ri) and P(u|e) = 1.

Points from the manuscript:
- Solow & Beet (2014) "does not use information on detection probability and survey effort".
- Solow & Beet's model was applied by Bond et al. 2018 (the Tristan da Cunha paper, published 2019).

**Data needed (both models):** a year-by-year list of records (with reliability) and unsuccessful searches (with coverage and detection probability), plus a default for gap years. This maps directly onto the project's occasion records.
- **Inference (mine):** `recorded_fauna: yes`, `target: not_mentioned` is a survey year with p(r)p(i) set by how thoroughly the source records animals. `target: killed/seen` is a record with p(ci) set by `identification`.

**Code:**
- R supplement to Thompson et al. 2017 (not seen).
- IUCN RecordsSurveysModel.R (not seen).
- EDE `thompson2017()` and `thompson2019()`.

### 1.3 Lee 2014 spreadsheet; Lee et al. 2014; Thompson et al. 2013

**Lee, T. E. 2014.** "A simple numerical tool to infer whether a species is extinct." *Methods in Ecology and Evolution* 5 (8): 791–796. doi:10.1111/2041-210X.12227.
- Abstract only; the Wiley PDF was blocked.
- An Excel spreadsheet implementing a Bayesian model "which includes uncertainty around the prior, uncertain sightings and survey effort". Example: the Pohnpei mountain starling.
- The abstract says "Survey effort has not been included in extinction models before". That overlooks McCarthy 1998.
- The spreadsheet is a supplement to the paper (not seen).

**Lee, T. E., McCarthy, M. A., Wintle, B. A., Bode, M., Roberts, D. L. & Burgman, M. A. 2014.** "Inferring extinctions from sighting records of variable reliability." *Journal of Applied Ecology* 51 (1): 251–258. doi:10.1111/1365-2664.12144.
- Abstract only.
- Bayesian; certain and uncertain sightings follow independent uniform-rate processes linked by a common extinction date. Implemented in OpenBUGS.
- Examples include the Caribbean monk seal, black-footed ferret and Alaotra grebe.

**Thompson, C. J., Lee, T. E., Stone, L., McCarthy, M. A. & Burgman, M. A. 2013.** "Inferring extinction risks from sighting records." *Journal of Theoretical Biology* 338: 16–22. doi:10.1016/j.jtbi.2013.08.023.
- Abstract only.
- Boakes et al. 2015 (read) say it "also takes into account historical search effort … using expert-derived estimates of the probability of sighting the species during a survey". They cite it as 2014.

### 1.4 Per-period detection with a latent extinction time (Caley & Barry 2014)

**Caley, P. & Barry, S. C. 2014.** "Quantifying extinction probabilities from sighting records: inference and uncertainties." *PLoS ONE* 9 (4): e95857. doi:10.1371/journal.pone.0095857.
- Read in full; PDF saved.
- In the text layer the Greek letters come out as "w" and "l". I read them as φ and λ, which the definitions confirm.

**Constant model.** Each period t = 1…T has y_t = 1 if the population was detected.
- Extinction occurs in a period with probability φ.
- An extant population is detected with probability λ; an extinct one is not.
- z is the extinction period (z = T+ if extant at T).
- Likelihood (unnumbered): [y | z, φ, λ] = Π_{t=1}^{z−1} λ^{y_t}(1−λ)^{1−y_t} for z ≤ T, and Π_{t=1}^{T} λ^{y_t}(1−λ)^{1−y_t} for z = T+.
- Prior on z: [z | φ] = (1−φ)^{z−1} φ for z ≤ T, (1−φ)^T for z = T+.
- Priors on φ and λ are Beta; fitting uses a Gibbs sampler (Code S1, R).
- The paper notes this model implicitly assumes "both population size and sighting effort are effectively constant".

**Non-constant model:**
- Eq. (2): N_t = N_0 e^{rt}.
- Eq. (3): λ_t = 1 − e^{−d N_t}.
- Eq. (4): ln[φ_t/(1−φ_t)] = ε_0 − ε_1 ln(N_t).
- Example: red fox carcass finds in Tasmania.

**Inference (mine):** with documented occasions, a natural extension is λ_t = 1 − exp(−d·e_t·N_t), or one Bernoulli trial per documented occasion with its own detection probability. That is essentially the model in the project's `effort_model.py`. I did not find this extension published with a historical effort series.

**Code:** Code S1 in the paper's supplement (R). EDE `caley_barry2014()` notes that Code S1 counts the extinction period as a non-detection, which shifts the λ prior by one.

### 1.5 Bayesian models for certain and uncertain sightings

These do not take an effort series. They are listed because the project's late dodo, auk and sea cow records are of mixed certainty.

**Solow, A., Smith, W., Burgman, M., Rout, T., Wintle, B. & Roberts, D. 2012.** "Uncertain sightings and the extinction of the Ivory-billed Woodpecker." *Conservation Biology* 26 (1): 180–184. doi:10.1111/j.1523-1739.2011.01743.x.
- Abstract only.
- Valid and invalid sightings follow independent Poisson processes, with noninformative priors.
- Ivory-billed woodpecker: Bayes factor 4.03 for extinction.

**Solow, A. R. & Beet, A. R. 2014.** "On uncertain sightings and inference about extinction." *Conservation Biology* 28 (4): 1119–1123. doi:10.1111/cobi.12309.
- Abstract only.
- Model 1: certain and valid uncertain sightings come from the same process. Model 2: they come from independent processes.
- For the woodpecker, model 1 did not favour extinction and model 2 did.
- The likelihoods are summarised in McCrea et al. 2024 (read; see 2.4).
- The EDE package documentation transcribes Solow et al. 2012 eq. 5 as λ^n ω^{m−n} (1−ω)^{m(τ)} exp(−λ(τ + (1−ω)/ω (T − t_L))). I did not check this against the paper. EDE reports it cannot reproduce one published Bayes factor (4.97).

**Kodikara, S., Demirhan, H. & Stone, L. 2018.** "Inferring about the extinction of a species using certain and uncertain sightings." *Journal of Theoretical Biology* 442: 98–109. doi:10.1016/j.jtbi.2018.01.015.
- Abstract only.
- Model 1 is more sensitive to the last uncertain sighting; model 2 to the last certain one.

**Kodikara, S., Demirhan, H., Wang, Y., Solow, A. & Stone, L. 2020.** "Inferring extinction year using a Bayesian approach." *Methods in Ecology and Evolution* 11 (8): 964–973. doi:10.1111/2041-210X.13408.
- Abstract only.
- Hierarchical Bayesian posterior for the extinction year, implemented in JAGS. Woodpecker: 1940–1945.

**Kodikara, S., Demirhan, H., Wang, Y. & Stone, L. 2021.** "Inferring extinction date of a species using non-homogeneous Poisson processes with a change-point." *Methods in Ecology and Evolution* 12 (3): 530–538. doi:10.1111/2041-210X.13542.
- Abstract only.
- Certain and uncertain sightings follow independent non-homogeneous Poisson processes, with a change-point in the uncertain-sighting rate at extinction.
- This could absorb a changing effort through the rate function, but does not take a separate effort series.

**Carlson, C. J., Bond, A. L. & Burgio, K. R. 2018.** "Estimating the extinction date of the thylacine with mixed certainty data." *Conservation Biology* 32 (2): 477–483. doi:10.1111/cobi.13037.
- Abstract only; the bioRxiv preprint doi:10.1101/123331 was blocked by a bot check.
- Physical evidence, expert-validated and unconfirmed sightings; mainly a Bayesian model with valid and invalid sightings as independent processes.
- Most likely extinction date 1940; range 1936–1943 across models.
- No R package by these authors was found. Their later papers say they implemented Solow & Beet model 2 in R.

**Brook, B. W., Buettel, J. C. & Jarić, I. 2019.** "A fast re-sampling method for using reliability ratings of sightings with extinction-date estimators." *Ecology* 100 (9): e02787. doi:10.1002/ecy.2787.
- Abstract only.
- Resamples sightings with reliability as the inclusion probability, then runs any estimator.
- Code: GitHub BWBrook/extdyn (README read), archived at Zenodo doi:10.5281/zenodo.3247189 (DOI given by EDE). A reply in *Ecology* 104 (2023), doi:10.1002/ecy.4124, exists; not read.

**Jarić, I. & Roberts, D. L. 2014.** "Accounting for observation reliability when inferring extinction based on sighting records." *Biodiversity and Conservation* 23 (11): 2801–2815. doi:10.1007/s10531-014-0749-8.
- Abstract only. Adds sighting reliabilities to the Solow 1993 method.

### 1.6 Other methods named in the brief

**Solow, A. R. 1993a.** "Inferring extinction from sighting data." *Ecology* 74 (3): 962–964. doi:10.2307/1940821.
- Not read; closed.
- I found no open statement of an "effort-varying version" in Solow 1993a itself. The effort-varying form in the literature is McCarthy 1998 (above).

**Solow, A. R. 1993b.** "Inferring extinction in a declining population." *Journal of Mathematical Biology* 32 (1): 79–82. doi:10.1007/BF00160376.
- Not read. Boakes et al. say it uses λ(t) = exp(a + bt).

**Solow, A. R. 2005.** "Inferring extinction from a sighting record." *Mathematical Biosciences* 195: 47–55. doi:10.1016/j.mbs.2005.02.001.
- Abstract only (review).

**Solow, A. R. & Roberts, D. L. 2003.** "A nonparametric test for extinction based on a sighting record." *Ecology* 84 (5): 1329–1332.
- Not read.

**McInerny, G. J., Roberts, D. L., Davy, A. J. & Cribb, P. J. 2006.** "Significance of sighting rate in inferring extinction and threat." *Conservation Biology* 20 (2): 562–567.
- Abstract only. The abstract names "trends in data collection and the political climate of a country" as sources of sighting-rate variation.

**Jarić, I. & Ebenhard, T. 2010.** "A method for inferring extinction based on sighting records that change in frequency over time." *Wildlife Biology* 16 (3): 267–275. doi:10.2981/09-044.
- Abstract only. A trend-in-sighting-intervals index.

**Rout, T. M., Salomon, Y. & McCarthy, M. A. 2009.** "Using sighting records to declare eradication of an invasive species." *Journal of Applied Ecology* 46 (1): 110–117. doi:10.1111/j.1365-2664.2008.01586.x.
- Abstract only.
- Decision framework on the number of "absent surveys". Includes a declining-rate Bayesian variant, λ(t) = m t^{−a} per McCrea et al. 2024.

**Reed, J. M. 1996.** "Using statistical probability to increase confidence of inferring species extinction." *Conservation Biology* 10 (4): 1283–1285.
- Not read.
- Semantic Scholar's machine summary says it addresses how many visits without a sighting are needed to be confident of absence. Unverified.

**Alroy, J. 2014.** "A simple Bayesian method of inferring extinction." *Paleobiology* 40 (4): 584–607. doi:10.1666/13074.
- Abstract only.
- An iterative per-interval posterior, using sampling probability = frequency of sightings within the range.
- Comment: Solow 2016, *Ecology* 97: 796–798. Reply: Alroy 2016, *Ecology* 97: 798–800. Neither read.
- **Inference:** the per-interval structure would accept an interval-specific sampling probability from documented effort, but Alroy estimates it from the record.

**Gotelli, N. J., Chao, A., Colwell, R. K., Hwang, W.-H. & Graves, G. R. 2012.** "Specimen-based modeling, stopping rules, and the extinction of the Ivory-billed Woodpecker." *Conservation Biology* 26 (1): 47–56. doi:10.1111/j.1523-1739.2011.01715.x.
- Read in full (author's copy, saved).
- 239 specimens, 1853–1932, in 4-year bins, fitted with a Poisson GAM.
- μ_t = p n_t, so n_t ≈ μ̂_t / p ≈ μ̂_t N.
- Persistence probability 1 − exp(−n_t).
- Stopping rules from singleton counts in 2006–07 bird censuses.
- They argue the post-1894 decline in specimens reflects abundance, not effort, citing high market prices when supply dried up.
- Benchmark: the model implies persistence in 1941–44, when birds were still being seen. Persistence in 2011 < 6.4 × 10⁻⁵.

**Fisher, D. O. & Blomberg, S. P. 2011.** "Correlates of rediscovery and the detectability of extinction in mammals." *Proceedings of the Royal Society B* 278: 1090–1097. doi:10.1098/rspb.2010.1579.
- Abstract only.

**Fisher, D. O. & Blomberg, S. P. 2012.** "Inferring extinction of mammals from sighting records, threats, and biological traits." *Conservation Biology* 26 (1): 57–67. doi:10.1111/j.1523-1739.2011.01797.x.
- Abstract only. Cox regression models; mentions search effort as an indicator.

**Lee, T. E., Fisher, D. O., Blomberg, S. P. & Wintle, B. A. 2017.** "Extinct or still out there? Disentangling influences on extinction and rediscovery helps to clarify the fate of species on the edge." *Global Change Biology* 23 (2): 621–634. doi:10.1111/gcb.13421.
- Abstract only.
- Cure-rate survival models for 99 missing mammals; search effort predicts rediscovery in larger species.
- This is the "Lee 2017" of the brief. No "Lee et al. 2016 review" was found.

**Keith, D. A. et al. 2017.** "Inferring extinctions I: A structured method using information on threats." *Biological Conservation* 214: 320–327. doi:10.1016/j.biocon.2017.07.026.
- Accepted manuscript saved, not studied. Threat-based P(E).

**Akçakaya, H. R. et al. 2017.** "Inferring extinctions III: A cost-benefit framework for listing extinct species." *Biological Conservation* 214: 336–342. doi:10.1016/j.biocon.2017.07.027.
- Accepted manuscript saved, skimmed only. Thresholds for P(E).

**Butchart, S. H. M. et al. 2018.** "Which bird species have gone extinct? A novel quantitative classification approach." *Biological Conservation* 227: 9–18. doi:10.1016/j.biocon.2018.08.014.
- Abstract only. Applies the threats and records-and-surveys models to 61 bird species.

Corrections to names in the brief:
- "Thompson et al. 2017, *A framework for inferring extinction*" is "Inferring extinctions II".
- Rivadeneira et al. 2009 is in *Ecology*, not *Evolution*.
- Clements et al. 2013 is in *Journal of Animal Ecology*.
- "Lee et al. 2015" is the PeerJ Barbary lion paper.
- Vogel et al. 2009 is about goodness of fit of sighting distributions, not effort bias.
- Roberts, Elphick & Reed 2010 is about anomalous late reports, not museum effort.
- I found nothing by Chisholm et al. on the Labrador duck.

## 2. Tests of estimators against known or simulated extinctions

**Rivadeneira, M. M., Hunt, G. & Roy, K. 2009.** "The use of sighting records to infer species extinctions: an evaluation of different methods." *Ecology* 90 (5): 1291–1300. doi:10.1890/08-0316.1.
- Abstract only. The Smithsonian repository link returned HTML, not the PDF.
- Simulations of seven methods. Performance depends on sudden versus gradual extinction and on sampling effort over time: "When the probability of sampling a species declines over time, many of the methods perform poorly".

**Collen, B., Purvis, A. & Mace, G. M. 2010.** "When is a species really extinct? Testing extinction inference from a sighting record to inform conservation assessment." *Diversity and Distributions* 16 (5): 755–764. doi:10.1111/j.1472-4642.2010.00689.x.
- Abstract only. OLE on Australian and Asian mammals and birds.
- Concludes that OLE, "in combination with other data sources, and knowledge of recording effort", may be useful.

**Clements, C. F., Worsfold, N. T., Warren, P. H., Collen, B., Clark, N., Blackburn, T. M. & Petchey, O. L. 2013.** "Experimentally testing the accuracy of an extinction estimator: Solow's optimal linear estimation model." *Journal of Animal Ecology* 82 (2): 345–354. doi:10.1111/1365-2656.12005.
- Abstract only. A green copy exists at doi:10.5167/uzh-75636 but was not opened.
- Ciliate microcosms with known extinction dates. Accuracy of OLE is affected by "change in search effort", search regularity and species identity.

**Clements, C. F., Collen, B., Blackburn, T. M. & Petchey, O. L. 2014.** "Effects of recent environmental change on accuracy of inferences of extinction status." *Conservation Biology* 28 (4): 971–981. doi:10.1111/cobi.12329.
- Abstract only.
- Six methods tested on microcosms and recorded wild extirpations. OLE was most robust and best with more than 10 sighting events.
- "it may be appropriate to use a different method if information regarding historic search efforts is available."

**Boakes, E. H., Rout, T. M. & Collen, B. 2015.** "Inferring species extinction: the use of sighting records." *Methods in Ecology and Evolution* 6 (6): 678–687. doi:10.1111/2041-210X.12365.
- Accepted manuscript read (saved).
- The main review: Table 1 covers performance, Table 2 assumptions, data and code. The tables are images in the manuscript and were not transcribed.
- The relevant caution: "if sightings occur from sporadic expeditions separated by periods of no effort … this assumption may not be justifiable."

**Vogel, R. M., Hosking, J. R. M., Elphick, C. S., Roberts, D. L. & Reed, J. M. 2009.** "Goodness of fit of probability distributions for sightings as species approach extinction." *Bulletin of Mathematical Biology* 71: 701–719. doi:10.1007/s11538-008-9377-3.
- Abstract only. On North American and Hawaiian bird records, the uniform distribution fitted best and the Weibull poorly.

**McCrea, R. S., Cheale, T., Campillo-Funollet, E. & Roberts, D. L. 2024.** "Inferring species extinction from sighting data." *Cambridge Prisms: Extinction* 2: e19. doi:10.1017/ext.2024.18.
- Full text read (Europe PMC XML saved). Its formulas are images and were not transcribed here.
- Credits McCarthy 1998 with accounting for collection effort, and Caley & Barry 2014 with separating abundance from sighting effort.
- Collates the frequentist methods in an RShiny app: https://tommy-cheale-shinyapps.shinyapps.io/New_ext_pap/ (not opened).

**Fossil-record methods (abstracts only):**
- Saltré, F. et al. 2015. "Uncertainties in dating constrain model choice for inferring extinction time from fossil records." *Quaternary Science Reviews* 112: 128–137. doi:10.1016/j.quascirev.2015.01.022.
- Wang, S. C. & Marshall, C. R. 2016. "Estimating times of extinction in the fossil record." *Biology Letters* 12: 20150989. doi:10.1098/rsbl.2015.0989. Review.
- Neither uses documentary effort. Snyderman et al. 2026 (section 3) show that radiocarbon-based GRIWM gives post-1950 or future dates for the great auk.

**Roberts & Jarić 2020** (section 1.1) simulated the McCarthy test under stable, rising and falling effort.

**Gotelli et al. 2012** benchmarked their model against the known 1941–44 persistence of the woodpecker.

## 3. Applications to historical species

**Dodo.** See `dodo-extinction-estimates-literature.md`:
- Roberts & Solow 2003: OLE, 1690 (1669–1797).
- Hume, Martill & Dewdney 2004: abstract only; 1693 (1688–1715), second-hand.
- Cheke 2006: not read.
- Roberts 2013: mainland-only interval 1639–1686.
- Cheke 2014/2015 and Cheke & Parish 2020.
- None models effort. Hume et al. draw on Lamotius's day registers, which are archival, but as sightings, not as effort.

**Great auk.**
- **Snyderman, L. S., Burgio, K. R., Anderson, A. W., Olson, O. L., Turvey, S. T. & Mychajliw, A. M. 2026.** "When dates disagree: radiocarbon and sighting-based models reveal range-wide variability in great auk (*Pinguinus impennis*) extinction estimates." *Biology Letters* 22: 20260223. doi:10.1098/rsbl.2026.0223. Full text read (Europe PMC, CC BY).
  - Sources searched: historical whaling archives, testimonies and diaries, and GBIF museum records, under 89 names.
  - Quality scores: 1 specimen, 2 confirmed sighting, 3 unconfirmed.
  - Of 143 historical sightings, 96 are unique, dated 1527–1870.
  - Model: Solow & Beet model 2 in R, uniform prior, observation period ending 1870.
  - Results:
    - Scores 1+2, range-wide: 1848.
    - Scores 2+3: 1860 (95% CI 1846–1867).
    - Northwest Atlantic: 1860 (1825–1867).
    - Northeast Atlantic: 1851 (1848–1867).
  - The authors note the bias toward accessible sites and the breeding season, but do not model effort.
  - Data: GitHub luciasnyderman528/Great-auk-radiocarbon-historical-sighting-dataset (has a `Sightings` folder); figshare doi:10.6084/m9.figshare.c.8690868.
- **Roberts, D. L. & Jarić, I. 2016.** "Inferring extinction in North American and Hawaiian birds in the presence of sighting uncertainty." *PeerJ* 4: e2426. doi:10.7717/peerj.2426. Full text read.
  - Jarić & Roberts 2014 reliability-weighted Solow 1993, applied to the Elphick et al. 2010 records.
  - Table 1 rows used here, giving T_E (upper 95% bound) for the upper, mean and lower reliability settings:

| Species | Last sighting | n | Upper | Mean | Lower |
|---|---|---|---|---|---|
| Great auk | 1888 | 24 | 1872 (1879) | 1865 (1872) | 1855 (1863) |
| Labrador duck | 1878 | 13 | 1880 (1889) | 1879 (1889) | 1879 (1890) |
| Heath hen | 1932 | 39 | 1933 (1936) | 1933 (1936) | 1933 (1936) |
| Passenger pigeon | 1907 | 26 | 1906 (1909) | 1905 (1908) | 1904 (1907) |
| Carolina parakeet | 1950 | 50 | 1946 (1950) | 1942 (1947) | 1933 (1938) |

- **Elphick, C. S., Roberts, D. L. & Reed, J. M. 2010.** "Estimated dates of recent extinctions for North American and Hawaiian birds." *Biological Conservation* 143 (3): 617–624. doi:10.1016/j.biocon.2009.11.026.
  - Abstract only. 38 of 52 taxa analysed with Solow 1993 and Solow & Roberts 2003, using physical evidence and expert-accepted records.
  - The great auk, Labrador duck, passenger pigeon, heath hen and Carolina parakeet are among the 52 (per Roberts & Jarić 2016, Table 1).

**Carolina parakeet.** Burgio, K. R., Carlson, C. J., Bond, A. L., Rubega, M. A. & Tingley, M. W. 2021. "The two extinctions of the Carolina parakeet *Conuropsis carolinensis*." *Bird Conservation International* 32: 498–505. doi:10.1017/S0959270921000241.
- Abstract only.
- Bayesian model on specimens and observations. Western subspecies about 1914; eastern late 1930s or mid-1940s.

**Tristan da Cunha birds.** Bond, A. L., Carlson, C. J. & Burgio, K. R. 2019. "Local extinctions of insular avifauna on the most remote inhabited island in the world." *Journal of Ornithology* 160: 49–60. doi:10.1007/s10336-018-1590-8.
- Abstract only.
- Mixed-certainty sightings "compiled from historical documents", Bayesian methods.
- Tristan moorhen, Inaccessible finch and Tristan albatross extirpated from the main island between 1869 and 1880.
- This is a pre-1900 case built from documents, without effort as far as the abstract shows.

**Barbary lion.**
- Black, S. A., Fellous, A., Yamaguchi, N. & Roberts, D. L. 2013. "Examining the extinction of the Barbary lion and its implications for felid conservation." *PLoS ONE* 8: e60174. doi:10.1371/journal.pone.0060174. Read; saved.
  - Solow's uniform-model estimate and upper bound, applied to sightings and kills from published accounts and interviews since 1839.
  - No effort model.
- Lee, T. E., Black, S. A., Fellous, A., Yamaguchi, N., Angelici, F. M., Al Hikmani, H. et al. 2015. "Assessing uncertainty in sighting records: an example of the Barbary lion." *PeerJ* 3: e1224. doi:10.7717/peerj.1224.
  - Abstract read. Expert elicitation of the validity of 32 sightings.

**Steller's sea cow.** Turvey, S. T. & Risley, C. L. 2006. "Modelling the extinction of Steller's sea cow." *Biology Letters* 2: 94–97. doi:10.1098/rsbl.2005.0415. Read (PMC text saved).
- Table 1 reproduces Stejneger 1887's list of expeditions that wintered on Bering Island, 1743–1762, giving year, men, months, provisioning and estimated sea cows hunted. Example rows: 1743, 30 men, 8 months, 37 sea cows; 1754, 40 men, 8 months, 194 sea cows.
- The list is used in a Vortex population viability model. With a starting population of 1500, median extinction is 1756 (95% CI 1754–1757). "A starting population of 2900 animals is necessary for the species to persist until 1768."
- The paper notes Stejneger thought his data "very defective" and that other expeditions may have gone unrecorded.
- No sighting-date estimator was found for the sea cow.

**Aurochs.** No statistical extinction-date study found. Web searches gave only general histories, for example Rokosz 1995, *Animal Genetic Resources Information* 16 (abstract page only), and secondary accounts of the Jaktorów counts. The figures attributed to Antonius were not verified.

**Bluebuck, Cuban macaw.** No statistical estimate found.

**Thylacine.**
- Carlson et al. 2018 (above).
- Brook, B. W., Sleightholme, S. R., Campbell, C. R., Jarić, I. & Buettel, J. C. 2023. "Resolving when (and where) the Thylacine went extinct." *Science of the Total Environment* 877: 162878. doi:10.1016/j.scitotenv.2023.162878.
  - Abstract only.
  - 1237 Tasmanian records from 1910 on, each assigned a probability.
  - High-quality records imply extinction in the 1940s–1970s. Modelling the whole record gives the late 1980s to early 2000s.
  - The abstract does not mention effort.
- Prowse, T. A. A. et al. 2013. "No need for disease: testing extinction hypotheses for the thylacine using multi-species metamodels." *Journal of Animal Ecology* 82: 355–364. doi:10.1111/1365-2656.12029.
  - Abstract only. A population model with human harvest. The abstract does not say whether bounty returns were used.

**Caribbean monk seal.** McClenachan, L. & Cooper, A. B. 2008. "Extinction rate, historical population structure and ecological role of the Caribbean monk seal." *Proceedings of the Royal Society B* 275: 1351–1358. doi:10.1098/rspb.2007.1757. Read (PMC page).
- 140 archival and published observations up to 1952.
- Unseen colonies estimated with richness-type (Chao) estimators, chosen because "observational effort data are unreliable".
- A colony-level extinction-rate model; not a sighting-date estimator.
- Lee et al. 2014 and Thompson et al. 2013 used the monk seal as an example (abstracts).

**Gibbons in China (documentary series).** Turvey, S. T., Crees, J. J. & Di Fonzo, M. M. I. 2015. "Historical data as a baseline for conservation: reconstructing long-term faunal extinction dynamics in Late Imperial–modern China." *Proceedings of the Royal Society B* 282: 20151299. doi:10.1098/rspb.2015.1299. Read.
- 535 records from 420 local gazetteers, 1368–1949.
- Isolated populations persisted about 40 years.
- Notes "spatially and temporally variable and non-standardized sampling" but does not use an estimator with effort.

**Singapore flora.** Kristensen, N. P. et al. 2020. "Extinction rate of discovered and undiscovered plants in Singapore." *Conservation Biology* 34: 1229–1240. doi:10.1111/cobi.13499.
- Abstract only. Herbarium records since 1822, "after accounting for sampling effort".
- Community-level extinction counts, not species extinction dates. Chisholm et al. 2023 (*PNAS* 120: e2309034120) extends it to ten groups.

**South African plants.** van der Colff, D. et al. 2023. "Drivers, predictors, and probabilities of plant extinctions in South Africa." *Biodiversity and Conservation* 32: 4313–4336. doi:10.1007/s10531-023-02696-7.
- Abstract only; the Springer page blocked access.
- A "survey-effort approach" applied to two taxa.
- Humphreys et al. 2026 (*New Phytologist*, doi:10.1111/nph.70552, read in Europe PMC) say these were *Leucadendron grandiflorum* and *Isolepis bulbifera*. They were analysed with the Thompson et al. 2017 model "based on the timing and number of sites of specific searches reported in the National Red List database".
- I could not see the search years.

## 4. Closest precedents to using archival effort records

| Work | Material | How effort enters | Difference from the project's plan |
|---|---|---|---|
| McCarthy 1998; Roberts & Jarić 2020 | Museum and herbarium collections, from the 1840s for Madagascar | Yearly count of all specimens collected, in the partial Solow equation | Effort is an aggregate proxy, not documented occasions of looking for the target |
| Burgman et al. 1995 | Collections | Frequencies per time interval | Same |
| Thompson et al. 2017/2019; IUCN tool; Lee 2014 | Modern records and dedicated surveys | Each unsuccessful survey with coverage ε and detection p(r)p(i) | Same structure the project needs; applied to modern surveys, not archival ones |
| van der Colff et al. 2023 | Searches reported in the South African Red List database | Thompson model | Abstract only; dates of searches unseen |
| Turvey & Risley 2006 | Stejneger's 1887 list of Bering Island expeditions | Men × months as hunting pressure in a population model | Same archival source; used for hunting, not as observation effort |
| Gotelli et al. 2012 | Woodpecker specimens 1853–1932 | Argued from market evidence that collecting effort did not fall | Qualitative effort argument; no effort series |
| Snyderman et al. 2026 | Archival great auk sightings, 1527–1870 | Not modelled; bias discussed | Sightings only |
| McClenachan & Cooper 2008 | Archival monk seal records | Effort judged unreliable; richness estimators used instead | Not an extinction-date estimator |
| Clements et al. 2013, 2014; Rivadeneira et al. 2009 | Microcosms, simulations | Search effort varied experimentally | Known extinctions, but not historical |

Searches run with no closer precedent found:
- Europe PMC full-text queries combining "sighting record", "extinction", "effort" with "ship", "voyage", "logbook", "expedition", "archival", "chronicle", "gazetteer", "historical records" and "detection probability".
- Species-specific queries for the great auk, sea cow, aurochs, passenger pigeon, Labrador duck, Carolina parakeet and heath hen.
- Semantic Scholar and Crossref queries for "documentary records extinction date estimation" and "archival records extinction inference sighting".
- Web searches for historical effort-based extinction dating, aurochs statistical estimates, and bluebuck and Cuban macaw estimates.

The remaining risk is unread closed papers, notably:
- Collen & Turvey 2009, "Probabilistic methods for determining extinction chronologies", in Turvey (ed.), *Holocene Extinctions*, pp. 181–192 (OUP), doi:10.1093/acprof:oso/9780199535095.003.0009. Not accessible; its title suggests historical applications.
- Elphick et al. 2010.
- Cheke 2006.

## 5. Implementable methods

| Method | Citation | Data needed | Formula reference | Code |
|---|---|---|---|---|
| Effort-transformed Solow test ("partial Solow") | McCarthy 1998; formula as in Roberts & Jarić 2020, eq. 3 | Sighting years; effort value for every year from origin to test year | p = (Σ_{0}^{t_n} e_i / Σ_{0}^{T} e_i)^n; Boakes et al. 2015 general form [Λ(t_n)/Λ(T)]^n | EDE `mccarthy1998()`; Roberts & Jarić 2020 Suppl. 2 R script (not opened) |
| Discrete Solow (frequencies per interval) | Burgman et al. 1995; Roberts & Jarić 2020, eq. 2 | Counts per interval | p = (C_e/C_T)^n | EDE `burgman1995()`; sExtinct `Burgman` |
| Records-and-surveys model | Thompson et al. 2017, eqs 1–5 (accepted manuscript) | Year-by-year records with p(ci); unsuccessful surveys with ε, p(r), p(i); passive defaults; initial P(X0); all as bounds | P(X_{t+1}) = p(ci) + (1 − p(ci))P(X_t) or (1 − ε p(r) p(i)) P(X_t) | IUCN RecordsSurveysModel.R (listed in Guidelines v16; page blocked); paper's R supplement (not seen); EDE `thompson2017()` |
| Bayesian updating version | Thompson et al. 2019, eqs 5–11 | As above | P(X_{t+1}) = {1 + B_t[1/P(X_1) − 1]}^{−1}; b = 1 − p(ci) or [1 − ε p(ri)]^{−1} | EDE `thompson2019()` |
| Per-period detection with latent extinction time | Caley & Barry 2014, likelihood p. 3 and eqs 2–4 | Detection or non-detection per period; extension to per-period effort is the project's own | See 1.4 | Paper's Code S1 (R, Gibbs); EDE `caley_barry2014()` (exact constant model; MCMC for non-constant) |
| Survey-effort spreadsheet with uncertain sightings | Lee 2014 | Certain and uncertain sightings, survey effort, prior | Not seen | Excel supplement (not seen); EDE `lee2014()` |
| Certain/uncertain Bayesian models 1 and 2 | Solow et al. 2012; Solow & Beet 2014; Kodikara et al. 2018, 2020, 2021 | Sighting times typed certain or uncertain | Not seen in the originals; EDE transcribes Solow et al. 2012 eq. 5 | EDE `kodikara2020()`, `kodikara2021()` (EDE's Solow et al. 2012 and Solow & Beet functions are not exported, because the published Bayes factors are not yet reproduced); Snyderman et al. 2026 GitHub repository |
| Reliability resampling around any estimator | Brook et al. 2019 | Sightings with reliability probabilities | Not seen | GitHub BWBrook/extdyn; Zenodo 10.5281/zenodo.3247189; EDE `brook2019()` |
| Iterative per-interval Bayesian ("creeping shadow") | Alroy 2014 | Presence or absence per interval | EDE transcription of eqs 3–4; not checked | EDE `alroy2014()` |
| OLE; Solow 1993 | Roberts & Solow 2003; Solow 1993a | Sighting dates | See the dodo note | Project `estimators.py`; sExtinct; EDE |

**Packages checked.**

- **EDE** ("Extinction Date Estimation from Sighting Records").
  - Version 0.4.0, published on CRAN 18 November 2026, GPL-3. GitHub rodrigosqrt3/EDE.
  - Source downloaded and documentation read; not run.
  - It implements nearly every method above. Its documentation records where its results do and do not reproduce published figures.
  - It is new and single-authored, so its transcriptions should be checked against the papers before use.
- **sExtinct** (Christopher Clements).
  - Archived on CRAN 26 January 2019; last CRAN version 1.1 (2013). Maintained on GitHub at ExperimentalConservation/sExtinct.
  - OLE, Strauss, Solow 1993 eq. 2, Solow 2005 eq. 7, Robson 1964, Burgman.
  - No effort input.
- **extdyn** (Brook): GitHub, R scripts.
- **McCrea et al. RShiny app**: URL above; not opened.

**Inference (mine) on fit to the project's data.**
- Of the methods that take effort explicitly, the Thompson records-and-surveys model and a Caley & Barry-type per-period detection model fit the occasion schema directly. Each documented voyage, inspection or register becomes a trial with its own detection probability.
- The McCarthy test needs only a numeric effort series, such as occasions or ship-months per year, and is the simplest check on OLE and Solow 1993.
- The Thompson model is the one IUCN uses, which makes it the natural point of comparison.
- None of these handles the dodo's mainland and islet split; that has to be done by defining the area and record set.

## 6. Works that could not be read

Closed, or blocked to automated access; abstract or bibliographic record only, or nothing:
- Solow 1993a; Solow 1993b; Solow 2005 (abstract); Solow & Roberts 2003; Solow 2016, *PNAS* 113: 2333 (PMC page blocked); Solow 2016, *Ecology* comment (repository returned HTML).
- McCarthy 1998 (nothing); Burgman et al. 1995 (abstract); Reed 1996 (nothing).
- Lee 2014 (abstract); Lee et al. 2014 (abstract); Thompson et al. 2013 (abstract).
- Solow et al. 2012 (abstract); Solow & Beet 2014 (abstract).
- Kodikara et al. 2018, 2020, 2021 (abstracts).
- Carlson et al. 2018 and its bioRxiv preprint (bot check); Carlson, Burgio, Dallas & Bond 2018, "Spatial extinction date estimation", bioRxiv doi:10.1101/279679 (title only).
- Brook et al. 2019 (abstract); Brook et al. 2023 (abstract); Brook 2026, "Explainer: Time to extinction", *Cambridge Prisms: Extinction* 4, doi:10.1017/ext.2026.10026 (abstract).
- Burgio et al. 2021 and its preprint (abstract); Bond et al. 2019 (abstract).
- Elphick et al. 2010 (abstract); Roberts, Elphick & Reed 2010 (nothing).
- Rivadeneira et al. 2009 (abstract); Collen et al. 2010 (abstract); Clements et al. 2013, 2014 (abstracts).
- Jarić & Ebenhard 2010 (abstract); Jarić & Roberts 2014 (abstract); McInerny et al. 2006 (abstract).
- Fisher & Blomberg 2011, 2012 (abstracts); Lee et al. 2017 (abstract).
- Alroy 2014 (abstract); Butchart et al. 2018 (abstract).
- Saltré et al. 2015 (nothing); Wang & Marshall 2016 (abstract).
- Vogel et al. 2009 (abstract); Rout et al. 2009 (abstract).
- van der Colff et al. 2023 (abstract); Kristensen et al. 2020 (abstract).
- Turvey et al. 2010 baiji, *Proc. R. Soc. B* 277: 3139 (abstract); Turvey et al. 2019, *Phil. Trans. R. Soc. B* 374: 20190217 (abstract).
- Collen & Turvey 2009 (nothing).
- Prowse et al. 2013 (abstract).
- The IUCN ex-probability resources page and its files (403).
- Thompson et al. 2017 R supplement; Lee 2014 spreadsheet; Roberts & Jarić 2020 R script (supplements not retrieved).
