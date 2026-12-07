# Dodo extinction-date estimates: literature check

Compiled 7 December 2026 from openly reachable sources only. No sign-ins and no pirate copies. Each item states what was read. Quotations are kept short.

## 1. Roberts & Solow 2003

Roberts, D. L. & Solow, A. R. 2003. "Flightless birds: When did the dodo become extinct?" *Nature* 426 (20 November 2003): 245. doi:10.1038/426245a.

**Read:** full text of the printed page. A two-page PDF of *Nature* vol. 426 p. 245 (the page also carries an unrelated item) is openly hosted at https://users.sussex.ac.uk/~dienes/ball%20nature%202003.pdf. The PubMed abstract (PMID 14628039) matches it. The PDF's text layer garbles mathematical symbols, so I rebuilt the formulas and checked them by recomputing the published numbers (see below).

**Sighting list (p. 245, middle column).** The paper says the k = 10 most recent confirmed sightings are 1662, 1638, 1631, 1628, 1628, 1611, 1607, 1602, 1601 and 1598.
- 1628 appears twice.
- 1662 is the Evertsz sighting "on an islet off Mauritius".
- The paper does not name the source behind each year. It cites Cheke 1987 and Fuller 2002.

**Method.** The paper uses optimal linear estimation, which rests on the result that the joint distribution of the k most recent sightings has "the same 'Weibull form'" whatever the parent distribution (citing Cooke 1980, *Biometrika* 67: 257–258).

**Results (p. 245).**
- Estimated shape parameter: 0.39.
- Estimated extinction time: 1690.
- "Approximate 0.95 confidence interval": (1669, 1797).
- The authors note that the width of the interval reflects the low sighting rate at the end of the record.

**1674 sensitivity case (p. 245).** The paper mentions the escaped slave Simon's claim to have seen a dodo "as recently as 1674" and calls such later claims "open to question". Adding a 1674 sighting moves the estimate "only modestly to 1700" and narrows the interval to (1679, 1790).

**My reproduction.** I coded the formulas in item 5 below. The results are my own calculation, not figures printed in the paper.
- The 10-year list gives v̂ = 0.385, θ̂ = 1690.4 and a 95% CI of (1669.1, 1798.9). This matches the published 1690 and (1669, 1797). The upper bound differs by about two years, most likely from rounding or a slightly different computation.
- Adding 1674 to all ten years (k = 11) gives θ̂ = 1699.9 and a CI of (1679.0, 1791.2). This matches the published 1700 and (1679, 1790), which suggests the authors added 1674 without dropping 1598.

**Accompanying piece.** Pimm, S. "Expiry dates", *Nature* 426: 235–236 (2003), doi:10.1038/426235a. I checked the bibliographic record only.

## 2. Hume, Martill & Dewdney 2004, and any Roberts & Solow reply

Hume, J. P., Martill, D. M. & Dewdney, C. 2004. "Palaeobiology: Dutch diaries and the demise of the dodo." *Nature* 429 (10 June 2004). doi:10.1038/nature02688. It is a Brief Communication Arising, published online. Nature's page gives "volume 429, page 1", and PubMed gives "1 p following 621".

**Read:** abstract and reference list only, from the nature.com article page. The full text is paywalled, and I found no repository copy. OpenAlex, Unpaywall and Semantic Scholar all list it as closed.

**What the abstract says:**
- The evidence is records of hunting caches noted by Opperhoofd Isaac Joan Lamotius.
- These show specimens were "collected regularly for at least 26 years beyond 1662", which takes the record to 1688.
- The new estimate "differs by only three years" from Roberts and Solow's, and the abstract says it "greatly narrows the confidence interval".
- The authors used "a statistical treatment similar to theirs" (that is, Roberts and Solow's).

**Sources cited (from the reference list):**
- Lamotius's day register, 1685–1688, Cape Archives C2238–C2240.
- Hugo's 1674 letter to the Cape, Cape Archives C293.
- Sleigh 1998; Moree 1998; Pitot 1905; Cheke 1987.

**Numbers reported second-hand, not verified from the paper:**
- Several secondary sources give 1693 with a 95% interval of 1688–1715.
- 1693 = 1690 + 3, which fits the abstract's "three years".
- I could not see the exact sighting list or k. Mlíkovský's summary below says the Lamotius material comprises 12 records, 1685–1688, so the late part of the list is likely heavily weighted to 1685–1688.

**Attribution error to avoid.** English Wikipedia's Dodo article (checked 7 Dec 2026) wrongly credits the 1693 (1688–1715) estimate to Roberts & Solow 2003. It belongs to Hume et al. 2004.

**Roberts & Solow reply.** None found.
- PubMed's "Comment in" links for the 2003 paper list only Pimm 2003 and Hume et al. 2004.
- The nature.com page for Hume et al. shows no linked Reply.
- Mlíkovský 2004 cites only the two Nature items.

**Related item: Mlíkovský 2004 (full text read).** Mlíkovský, J. 2004. "Extinction of the Dodo *Raphus cucullatus* (Aves: Raphidae): dating reconsidered." *Časopis Národního muzea, Řada přírodovědná* 173 (1–4): 111–112. Open PDF: https://publikace.nm.cz/file/e028389e9b5231a75de23fc3515e6d05/15371/173-2004-Mlikovsky.pdf. It is not statistical, but it gives the full sighting list it disputes (p. 111):
- 1598 van Neck; 1601 Cornelisz; 1602 van West-Zanen; 1606 Matelief; 1607 van der Hagen; 1611 Verhuffen; 1617 van den Broecke; 1628 Herbert; 1628 Altham.
- pre-1631 Anonymous; 1638 Cauche; 1662 Evertszen.
- 1663–1674 Simon in Hugo (2 records); 1673 Hugo; 1685–1688 Lamotius (12 records).

Mlíkovský's objections (pp. 111–112):
- There is "no available record of the dodo from 1631". The anonymous text was written in 1631 but describes earlier observations. This bears directly on Roberts & Solow's 1631.
- The Cauche 1638 account is doubtful.
- Evertsz's birds were "swiftly running".
- "dodaers" was applied to several birds.
- He concludes the dodo probably died out between 1628 and 1638.

## 3. Roberts 2013 and Cheke 2014 (and Cheke 2006)

### Roberts 2013

Roberts, D. L. 2013. "Refuge-effect hypothesis and the demise of the Dodo." *Conservation Biology* 27 (6): 1478–1480. doi:10.1111/cobi.12134.

**Read:** abstract only (PubMed 23992554; Kent repository record https://kar.kent.ac.uk/38394/, which has no file). Its keywords include extreme order statistics and the Gumbel domain of attraction.

**What the abstract says:**
- The 1662 Ile d'Ambre sighting came "nearly 25 years after" the previous mainland sighting.
- The 1662 sighting "was not temporally isolated" from the mainland sightings, so the islet was not a refuge.
- The islet lies about 350 m from the mainland.

**Snippet seen in search results only (not verified in the full text).** Text attributed to the Wiley PDF of this paper says Cheke (2006) failed to give the approximate 0.95 confidence intervals, which are "calculated here at 1639 and 1686", and that 1662 falls within that period.

**My reproduction (my calculation, not Roberts's).** Running OLE on Roberts & Solow's list minus 1662:
- k = 9 (1638 to 1598) gives θ̂ ≈ 1647.5 and a CI of (1638.8, 1687.1).
- k = 10, padding with a second 1598, gives (1639.2, 1687.5).
- Both are consistent with the reported "1639 and 1686". So Roberts's interval appears to be the mainland-only OLE.

### Cheke 2014/2015

Cheke, A. S. "Speculation, statistics, facts and the Dodo's extinction date." *Historical Biology* 27 (5): 624–633 (2015; online 22 April 2014). doi:10.1080/08912963.2014.904301.

**Read:** abstract and the opening paragraphs, as reproduced on potomitan.info (https://potomitan.info/dodo/c39.php). That site also links a PDF of the whole article. I did not open it because its permissions are unclear. Tandfonline is closed.

**What the abstract says:**
- It answers two papers claiming a late (1680s+) extinction: Jackson 2013 and Roberts 2013.
- Cheke holds that the evidence supports extinction "on mainland Mauritius in the 1640s and on an offshore refuge in 1662".
- Newly accessible manuscripts show Dutch settlers "saw no Dodos during 1664–1674".

**Snippet seen in search results only.** One snippet attributed to this paper gives "1640–1692, Cheke (2006), recalculated by Roberts to 1639–1686". I could not verify the full sentence or what "1640–1692" denotes.

### Cheke 2006 (not requested, but central)

Cheke, A. S. 2006. "Establishing extinction dates – the curious case of the Dodo *Raphus cucullatus* and the Red Hen *Aphanapteryx bonasia*." *Ibis* 148: 155–158. doi:10.1111/j.1474-919X.2006.00478.x.

**Read:** nothing. The paper is closed. Wiley, ResearchGate and Academia.edu all refused automated access.

**Second-hand only:**
- Roberts 2013 says Cheke applied the Roberts & Solow method to dodo records without giving CIs, and that Cheke argued 1662 should be excluded as a refuge.
- One search snippet attributes "1690 with 95% limits of 1675–1730 (Cheke 2006)" to an OLE run excluding "the 1693 record". Since 1693 is Leguat's red-hen ("gelinotte") date, this is probably Cheke's red-hen estimate, not a dodo one. It is unverified and should not be used until the paper is seen.

### Jackson 2013

Jackson, A. "Added credence for a late Dodo extinction date." *Historical Biology* 26 (2014), 699–701; online 2013. Secondary reports describe it as resting on Benjamin Harry's 1681 note. I found nothing indicating a statistical estimate.

### Cheke & Parish 2020

Cheke, A. S. & Parish, J. C. 2020. "The Dodo and the Red Hen, a saga of extinction, misunderstanding, and name transfer: a review." *Quaternary* 3 (1): 4. doi:10.3390/quat3010004.

**Read:** full text, open access (MDPI).

- It gives no new statistical estimate.
- Section 3 says statistical results are "highly dependent on which dates are chosen".
- Appendix Table A2 notes that the 25 November 1688 Lamotius entry for two dodos was a mistake.
- It reads the 1673 Hugo, 1681 Harry and 1685–88 Lamotius "dodaers" records as probably red hens.

## 4. Other quantitative estimates for the dodo or red hen

I found none beyond the items above.

**Dodo:**
- Roberts & Solow 2003: 1690 (1669–1797); with 1674 added, 1700 (1679–1790).
- Hume et al. 2004: 1693 (1688–1715), second-hand.
- Roberts 2013: a mainland-only CI of 1639–1686, from a snippet and consistent with my reproduction.
- Cheke 2006: unverified.

**Red hen:**
- No verified statistical estimate.
- Cheke 2013 gives a qualitative "c.1695" in the extinction table on pp. 12–13 (Cheke, A. S. 2013, "Extinct birds of the Mascarenes and Seychelles", *Phelsuma* 21: 4–19; full text read at https://islandbiodiversity.com/Phelsuma%2021b.pdf). The same table gives the dodo as "c.1640s on mainland, 1662 on offshore islet; some claim 1680s [disputed]".

**General methods literature checked for dodo applications:**
- Solow & Beet 2014 (*Conservation Biology* 28: 1119–1123): abstract read. The worked example is the Ivory-billed Woodpecker.
- Lee et al. 2014 (PLoS ONE, PMC4005750): full text checked. No dodo.
- Boakes, Rout & Collen 2015: accepted manuscript read. It cites Roberts & Solow 2003 as the first OLE application but adds no new dodo estimate.
- McCrea et al. 2024 (*Cambridge Prisms: Extinction* 2: e19, doi:10.1017/ext.2024.18): full text read. It notes the OLE "was used to estimate the extinction time of the Dodo" (p. 3) and gives no new number.
- Thompson et al. 2017 and Brook et al. 2019 (uncertain-sighting frameworks): I found no dodo application by search, but did not read them.

**Kittelberger et al. 2024** ("Correlates of avian extinction timing around the world since 1500 CE", *Avian Research* 15: 100213, doi:10.1016/j.avrs.2024.100213, open access): abstract only. It models extinction years for 216 species. A secondary site attributes a red hen date of 1699 to it, which I could not check. Its abstract does not say how the years were set, so do not treat it as a sighting-record estimate.

## 5. Formulas

### (a) Optimal linear estimation (Roberts & Solow 2003)

**Sources read:**
- Roberts & Solow 2003, p. 245, middle column. This is the primary source.
- Cross-checked against McCrea et al. 2024, Table 1 and its notes, p. 3. That table attributes the Weibull row to Solow & Roberts 2003 "with mathematical detail given in Solow (2005)".

Solow 2005 itself (*Mathematical Biosciences* 195: 47–55, doi:10.1016/j.mbs.2005.02.001) is closed. I read only its PubMed abstract. McCrea et al. note that Solow (2005) suggested k between 5 and 10.

**Notation.** T1 > T2 > … > Tk are the k most recent sighting times, ordered from most recent.

**Shape estimate:**

v̂ = (1/(k−1)) · Σ_{i=1}^{k−2} log[(T1 − Tk) / (T1 − T_{i+1})]

**Estimator:** θ̂ = Σ_{i=1}^{k} a_i T_i, with weights a = (eᵀ Λ⁻¹ e)⁻¹ Λ⁻¹ e.
- e is a vector of k ones.
- Λ is the symmetric k×k matrix with Λ_ij = Γ(2v̂ + i) Γ(v̂ + j) / (Γ(v̂ + i) Γ(j)) for j ≤ i.

**Approximate 1−α confidence interval (two-sided, as used for the dodo):**

( T1 + (T1 − Tk)/(S_L − 1) , T1 + (T1 − Tk)/(S_U − 1) )

- S_L = (−log(1 − α/2) / k)^(−v̂)
- S_U = (−log(α/2) / k)^(−v̂)

**One-sided upper bound (McCrea et al. 2024, Table 1):**

T_U = (t_n − c(α) t_{n−k+1}) / (1 − c(α)), with c(α) = (−log α / k)^{v̂}

This is the same bound written with α in place of α/2: since c = 1/S, T_U = T1 + (T1 − Tk)/(1/c − 1).

**Test for extinction (McCrea et al. 2024, Table 1).** The p-value for H0: extinction has not occurred by T is

p = exp[ −k ((T − t_n)/(T − t_{n−k+1}))^{1/v̂} ]

**Check.** My implementation of these formulas reproduces the 2003 numbers (item 1).

### (b) Solow 1993 stationary Poisson test

Solow, A. R. 1993. "Inferring extinction from sighting data." *Ecology* 74: 962–964. I did not read it directly.

**Sources read:**
- Boakes, Rout & Collen 2015, "Inferring species extinction: the use of sighting records", *Methods in Ecology and Evolution* 6: 678–687, doi:10.1111/2041-210X.12365. Accepted manuscript at https://discovery.ucl.ac.uk/id/eprint/1467373/1/BoakesEtAlMEEAcceptedPDF.pdf, section "Frequentist methods".
- McCrea et al. 2024, Table 1, "Uniform" row.

**Formulas:**
- The observation period is [0, T], with n sightings and the most recent at t_n.
- Sightings follow a Poisson process with a constant rate until extinction at T_E.
- Given n, the sighting times are independent and uniform on (0, T_E).
- p-value for H0 (not extinct by T): p = (t_n / T)^n.
- Upper (1−α) confidence limit for T_E: t_n · α^{−1/n}.
- McCrea et al. also list the point estimate T̂_E = ((n+1)/n) · t_n.
- Time zero must be set by the analyst. The result depends on it and on whether multiple sightings in one year are counted separately.
