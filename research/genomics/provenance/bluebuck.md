# Bluebuck: provenance of specimens with genetic data

Internal research note, 7 December 2026. Nothing here feeds the public site. Companion data: `bluebuck.json` in this folder.

The question is whether the paper trail for each bluebuck (*Hippotragus leucophaeus*) object that has DNA data agrees with what the DNA says. All historical-specimen data are mitochondrial except the Stockholm mount (NRM 590107), which has nuclear genomes (Hempel et al. 2022, 2024). The Nelson Bay Cave tooth also has a low-coverage nuclear genome. No study has sexed any specimen genetically in the papers read here.

## Sources read and not read

Read:

- Hempel, E. et al. 2021. "Identifying the true number of specimens of the extinct blue antelope." *Scientific Reports* 11: 2100. https://doi.org/10.1038/s41598-020-80142-2. Main text, Table 1, and Supplementary Document S1 (specimen histories, Tables S1–S7).
- Plaxton, L., Hempel, E. et al. 2023. "Assessing the identity of rare historical museum specimens of the extinct blue antelope ... using an ancient DNA approach." *Mammalian Biology* 103: 549–560. https://doi.org/10.1007/s42991-023-00373-4. The publisher blocked command-line access; the full text was read in the built-in browser, and the Supplementary Information (ESM1 PDF) was downloaded from Springer's static server.
- Hempel, E. et al. 2022. "Blue turns to gray." *Molecular Biology and Evolution* 39: msac241 (PMC9750129), for the Nelson Bay Cave tooth and NRM 590107.
- Glenn, I. 2020. "The Paris bloubok ... and its provenance." *Zoosystema* 42: 77–84. https://doi.org/10.5252/zoosystema2020v42a5 (MNHN open PDF).
- Husson, A. M. and Holthuis, L. B. 1969. "On the type of *Antilope leucophaea* Pallas, 1766 ..." *Zoologische Mededelingen* 44: 147–157. Naturalis repository, CC BY: https://repository.naturalis.nl/pub/318078.
- Rookmaaker, L. C. 1992. "Additions and revisions to the list of specimens of the extinct blue antelope." *Annals of the South African Museum* 102: 131–141. Internet Archive `annalsofsoutha102199sout` (djvu text).
- Rookmaaker, L. C. 1989. *The Zoological Exploration of Southern Africa 1650–1790.* Internet Archive `1989-zoological-exploration-southern-africa` (djvu text, uploaded by the Rhino Resource Center). Species account 49 (pp. 300–301), the Immelman letter (section 10.9), and Sparrman section 9.
- Thunberg (praeses), *Museum naturalium Academiae Upsaliensis* pars 1 (1787), p. 26, checked on the page image: https://archive.org/details/museumnaturalium00upps/page/n29.
- Kohl, F. F. 1886. "Ueber neue und seltene Antilopen." *Ann. k.k. Naturhist. Hofmus. Wien* 1: 75–86, pp. 83–84. ZOBODAT PDF: https://www.zobodat.at/pdf/ANNA_1_0075-0086.pdf.
- Gray, J. E. 1843. *List of the Specimens of Mammalia in the Collection of the British Museum*, p. 158. Internet Archive `listofspecimenso00brit_0` (OCR text).
- Gray, J. E. 1873. *Hand-list of the Edentate, Thick-skinned and Ruminant Mammals in the British Museum*, p. 103. Internet Archive `handlistofedenta1873brit` (OCR text; letter suffixes partly garbled).
- Lydekker, R. 1914. *Catalogue of the Ungulate Mammals in the British Museum (Natural History)*, vol. 3, pp. 132–133. Internet Archive `catalogueofungul03britrich` (OCR text).
- Sclater, P. L. and Thomas, O. 1899. *The Book of Antelopes*, vol. 4, pp. 5–12. Project Gutenberg ebook 71276.
- Renshaw, G. 1904. *Natural History Essays*, "The Blaauwbok", pp. 38–58. Internet Archive `naturalhistoryes00rens`.
- Naturalis Biodiversity Center specimen API records for RMNH.MAM.20681.a, RMNH.MAM.20681.b, ZMA.MAM.18623 and RMNH.MAM.60580 (https://api.biodiversitydata.nl, queried 7 Dec. 2026).
- GenBank records and BioSample metadata already in `research/genomics/data/raw/` (`bluebuck.gb`, `bluebuck-biosample.json`), plus the roan and sable reference mitogenomes NC_020712 and NC_020713 fetched from NCBI.
- The atlas's own records in `data/passages.json` (species `bluebuck`) and the earlier lead note `research/extinction-pilot/findings/leads-bluebuck-specimens.md`.

Could not read:

- Mohr, E. 1967. *Der Blaubock.* No open copy. Everything attributed to Mohr below comes through Husson & Holthuis 1969, Rookmaaker 1989/1992, Glenn 2020 or Hempel 2021.
- Lindroth, P. G. 1788. *Museum Naturalium Grillianum Söderforssiense.* No open scan found (Internet Archive and Google Books searches). It is the only cited source for Thunberg as the supplier of the Stockholm mount (via Hempel 2021).
- Robinson, T. J. et al. 1996. *Naturwissenschaften* 83: 178–182 (paywalled). Only its GenBank record AH006574 was read.
- Espregueira Themudo, G. and Campos, P. F. 2018 (*Zool. J. Linn. Soc.* 182). Only its GenBank records MF043256/NC_035309 and BioSample SAMN06237512 were read.
- Jentink 1887 (*Catalogue ostéologique*) and 1892 (*Catalogue systématique*); Temminck 1853; Allamand 1778 and 1781; Van Marum 1803 and 1812; Lichtenstein 1814; Sundevall 1846; Harris 1840; the 1819 Bullock sale catalogue; Gray's manuscript registers (GMCM, GERM); the Vienna acquisition catalogue of 1806; Sundevall's c.1840 Stockholm catalogue; the 1809 Geoffroy Saint-Hilaire inventory and the Archives nationales F/17/1241 dossier. All are known here only through the works listed above.
- The Vienna museum history of Georg Scholl's consignments. Not found in open sources.

## Summary of the genetic picture

- Five historical objects are confirmed bluebuck by mitochondrial genomes: Stockholm mount, Vienna mount, Leiden skull fragments, Uppsala horns, London frontlet (Hempel 2021; Plaxton 2023). The Nelson Bay Cave tooth is a confirmed early Holocene bluebuck (Hempel 2022).
- The five historical mitogenomes fall into two haplotype groups. Stockholm and Uppsala are identical (Hempel 2021). Vienna, London and the Leiden fragments are identical or nearly so (Plaxton 2023 report one ambiguous control-region base in Leiden).
- My own check, aligning the GenBank sequences with MAFFT (scratch work, not published): OQ587911 (London), OQ587912 (Vienna) and OQ587913 (Leiden) show 0 differences at unambiguous bases; MW222233 (Stockholm) and MW222234 (Uppsala) show 0; the two groups differ at 7–8 sites; the fossil ON101842 differs from the historical genomes at 13–15 sites.
- No mounted skin other than Stockholm and Vienna has been sampled. The Leiden lectotype mount and the Paris mount remain untested.

## Specimen dossiers

### 1. Stockholm, NRM 590107 (mounted skin, subadult male)

Custody:

1. Origin, collector, date and locality: not recorded. Hempel 2021 call it a specimen without locality information. Confidence in any origin: none documented.
2. C. P. Thunberg to Adolf Ulric Grill (1752–1797; dates from Rookmaaker 1992, p. 132). Stated by Hempel 2021 (main text p. 3 and S1), citing Lindroth 1788. Could not read Lindroth. Rookmaaker 1989 (p. 300) and 1992 (p. 132) say instead that nothing is known of the provenance beyond Grill. Confidence: low to medium; one secondary citation of an unread catalogue.
3. A Sparrman origin was proposed by Brinck 1955 and rejected by Mohr 1967 because no record mentions such a skin (Rookmaaker 1989, Sparrman section, and p. 300). Confidence that it is not Sparrman's: medium.
4. Donated to the Naturhistoriska riksmuseet by Grill's heirs, 1829 (Rookmaaker 1989, p. 300, citing Mohr 1967: 29; Hempel 2021). Confidence: high (multiple concordant secondary sources).
5. Sundevall's catalogue, c.1840: entered as female with skull inside ("cr fix"); later called a juvenile male by Sundevall without correcting the entry (Hempel 2021 S1, from a catalogue photograph, Fig. S1b). Sundevall examined it (Sundevall 1848, *Pecora* p. 72, as quoted by Kohl 1886, p. 84). Confidence: high for the catalogue entry; Sundevall 1848 itself not read.
6. 2010s: no bone found in the head; the "cr fix" skull appears never to have been present or was not removed (Hempel 2021 S1). Confidence: medium (inspection, not X-ray, reported).

Genetics: complete mitogenome MW222233 (104×), the reference for the species (Hempel 2021); nuclear genomes at 3.44× (Hempel 2022) and about 40× (Hempel 2024); BioSample records male. Identical mitogenome to Uppsala.

Tensions:

- The Thunberg link rests on one cited source not available here (Lindroth 1788), while Rookmaaker, who worked through Thunberg's papers, did not accept it. Hempel 2021's suggestion that the identical Stockholm and Uppsala mitogenomes mean the two animals came from "the same herd" depends on this link. The Uppsala skin itself was bought from an unnamed Cape Town tradesman (see below), so even with a Thunberg link neither specimen has a herd or locality. With only two haplotypes among five historical animals, sharing a haplotype is weak evidence of a common origin.
- Sex: the c.1840 catalogue says female; Sundevall later said juvenile male; Hempel 2021 and the BioSample record say male. Whether the nuclear genomes were used to confirm sex is not stated in the papers read.

Untested: date of death (Hempel 2022 call it about 200 years old without a direct date); any geographic origin.

Atlas passages: `thunberg-1774-tigerhoek` (Thunberg's knowledge of the animal; he does not say he obtained one), `sparrman-1776-krakeel-skin` (relevant only because a Sparrman origin was once proposed).

### 2. Vienna, NMW ST 715 (mounted skin, adult female)

Custody:

1. Collected by Georg Scholl, during the 1786–88 Cape expedition or in later years he spent there (Hempel 2021 S1). Hempel 2021 do not name the document this comes from. Rookmaaker 1992 (p. 132) wrote that nothing was known of the history. Confidence: low to medium.
2. "Caput bonae spei" is the only locality note (Hempel 2021 S1). Confidence: high that the note exists; it says nothing finer than the Cape.
3. First recorded in the museum in 1806, per the acquisition catalogue (Hempel 2021, main text p. 3; S1). Not seen. Confidence: medium.
4. Kohl 1886, pp. 83–84: first published description; he states it is a female, gives measurements and 26 horn rings, and gives no provenance. Read. Confidence: high.
5. X-ray, June 2017: no skull, one phalanx in each foreleg (Hempel 2021 S1, Fig. S2). Confidence: high.

Genetics: partial mitogenome MW228401 (6.2×; Hempel 2021); complete mitogenome OQ587912 (68×) after hybridisation capture of the same library (Plaxton 2023). Identical to the London frontlet. GenBank AH006574 (Robinson et al. 1996, two cytochrome b fragments, 484 bp) is also catalogued under "NMW-St 715".

Tensions:

- AH006574 records the source animal as "male" and "adult"; the Vienna mount is the only known female (Kohl 1886; Hempel 2021).
- My alignment check: the two AH006574 fragments differ from the Vienna mitogenome OQ587912 at 22 of 252 and 25 of 232 unambiguous bases (about 9–11 %). The first fragment is closer to the sable reference NC_020713 (14 of 252). Within the bluebuck, complete mitogenomes differ at no more than 15 sites in 16,500. The 1996 sequence therefore does not match the DNA later recovered from the same specimen. Contamination or sequencing error in the 1990s work is the likely explanation; I have not read Robinson et al. 1996 or any later comment on it. This should be checked before the 1996 sequence is cited as Vienna data.
- The Scholl collection window (1786 to the extinction around 1799–1800) is bounded by hearsay late records (Lichtenstein 1811, 1812; Barrow 1804), which do not fix the extinction date.

Untested: collector, date, locality; whether "Caput bonae spei" refers to the Overberg range of the species. Mitochondrial DNA cannot address these with the present reference data.

Atlas passages: `lichtenstein-1803-leiden-skin`, `lichtenstein-1804-inner-valleys`, `barrow-bluebuck` (all bear on the end date of the window in which Scholl could have obtained a fresh skin).

### 3. Leiden, RMNH.MAM.20681.a (premaxilla and mandible fragments) and the lectotype mount RMNH.MAM.20681.b

The DNA comes from the fragments (.a). The documentary history belongs to the mount (.b), so both are covered here.

Custody of the mount:

1. Skin bought "dans la boutique d'un marchand", origin unknown but judged from its packing to have come from the Cape, by J. C. Klöckner, Amsterdam taxidermist (Allamand 1778: 152, as quoted by Husson & Holthuis 1969, p. 152). Klöckner settled in Amsterdam in 1764 (Amsterdam municipal archives via Husson & Holthuis, p. 152). Date of purchase unknown. Confidence: high for the shop purchase as reported by Allamand; Allamand not read directly.
2. Mounted by Klöckner; passed to J. C. Sylvius van Lennep of Haarlem (Husson & Holthuis, p. 150). Confidence: high.
3. Figured by Allamand 1778 (supplement 4 to the Amsterdam *Buffon*, pp. 151–153, plate), apparently from the mounted animal (Mohr 1967: 35 via Husson & Holthuis, p. 149). Confidence: medium.
4. Van Lennep died 17 December 1776; his mounted animals went by bequest to the Hollandsche Maatschappij der Wetenschappen, Haarlem (Husson & Holthuis, p. 150; Rookmaaker 1989, p. 300). Confidence: high.
5. Listed in Van Marum's 1803 catalogue of the Haarlem cabinet (Rookmaaker 1992, p. 134); seen there around 1800 by Rudolphi (1804: 120, via Rookmaaker 1989, p. 300). Confidence: high for the listing.
6. 23 July 1805: a second bluebuck skin with horns, sent by J. A. Uytenhage de Mist, reached Van Marum at Haarlem (Van Marum's letter, in Lefebvre & De Bruyn 1976: 239, via Rookmaaker 1992, p. 137); listed by Van Marum 1812: 166 (via Rookmaaker 1992, p. 138). From 1805 Haarlem held two bluebuck skins. Confidence: medium to high.
7. 15 April 1842: auction of Haarlem mammals by A. Engesmet; the newspaper notice lists one blaauwbok (*Opregte Haarlemsche Courant*, 5 April 1842, via Husson & Holthuis, p. 151). H. Schlegel bought two lots of mammals for f 47.10 (receipt of 18 April 1842 and a slip reading "Antilope leucophaea", Leiden museum archives, via Husson & Holthuis, p. 151). Confidence: high for a purchase of one bluebuck in 1842.
8. Temminck 1853: 192 calls the Leiden adult male the type of Pallas (via Husson & Holthuis, p. 148). Jentink 1892: 166 lists it as specimen "a" (via Husson & Holthuis, p. 153).
9. 1969: Husson & Holthuis select the mount as lectotype and restrict the type locality to the Swellendam District (pp. 153–154).

Custody of the fragments:

1. Jentink 1887: 135 lists skull "b", "Crâne d'un individu adulte. Cap" (via Husson & Holthuis, p. 155). The board under the fragments carries an ink note read by Husson & Holthuis as "Antilope leucophaea / v: sp: A. / Cap", which they took to mean "of specimen a", that is, the mount. Their explanation is that a skull removal was planned, only the front of the jaws was taken out, and the horn cores remain inside the mount (pp. 155–156). Confidence that the fragments come from the mount: medium; it rests on one label and an inferred workshop history.
2. The fragments now share the number 20681 with the mount (Husson & Holthuis, p. 156).

Genetics (fragments only): partial mitogenome MW228402 (3.9×; Hempel 2021); complete mitogenome OQ587913 (934×; Plaxton 2023). Haplotype identical to Vienna and London apart from one ambiguous base. Sex not tested.

Tensions:

- The a/b labels. In the catalogues the mount was Jentink's skin specimen "a" and the fragments Jentink's skull "b". The current suffixes are reversed: RMNH.MAM.20681.a is the fragments and .b the mount (Hempel 2021 main text and Table 1; Naturalis API). Hempel 2021 S1 then contradicts itself: one paragraph gives "b" for the mount and "a" for the fragments, the next gives "a" for the mount and "b" for the fragments. The Naturalis API marks both .a and .b as "lectotype", and Plaxton 2023 write that both are "now assigned as lectotype". Husson & Holthuis designated the mounted specimen. The GenBank voucher RMNH.MAM.20681.a matches current Naturalis usage, so the sequence is attached to the fragments correctly, but any citation of "the lectotype was sequenced" is an inference from the fragment–mount link, not a sample of the mount.
- Which Haarlem skin went to Leiden. Husson & Holthuis say the history is "entirely accounted for" from 1776 but did not consider the De Mist skin, which Rookmaaker reported in 1992. With two bluebucks in Haarlem after 1805 and one sold in 1842, the identification of the Leiden mount with Van Lennep's animal rests on Mohr's observation that it resembles the Allamand 1778 figure (Rookmaaker 1992, p. 139). If the 1842 skin were De Mist's, the lectotype would be an animal killed around 1799–1800 and could not be a Pallas syntype.
- The Pallas link itself is an argument from possibility. Pallas wrote that he had seen "plurimas ... pelles" sent from the Cape (Pallas 1766: 4; atlas passage `pallas-1766-skins`); he did not name a cabinet. Husson & Holthuis argue there is "not the slightest indication" the Leiden skin was unavailable to him in 1764–66, but nothing places it in his hands. Hempel 2021's statement that Pallas worked from "several skins in The Hague" goes beyond what the 1766 text says; The Hague is the place of publication.
- Lichtenstein (1811: 265; atlas passage `lichtenstein-1803-leiden-skin`) says the skin of an animal shot in 1800 was "now in Leiden". The Leiden University cabinet list of 1 May 1834 contains no bluebuck (Husson & Holthuis, p. 149), and the present mount was in Haarlem until 1842. Lichtenstein's skin is therefore either lost, a confusion with De Mist's Haarlem skin (Rookmaaker 1992), or a mistake.
- Naturalis records give "Swellendam" with coordinates as the gathering locality of both .a and .b. That is the restricted type locality chosen in 1969, not a collection record.
- Horn rings: Renshaw 1904 (p. 49) counted 35 on the Leiden horns, against 26 (Vienna, Kohl 1886), 28 (Paris, Renshaw 1904 and Glenn 2020) and 20 (London frontlet, Renshaw 1904). Not a test of identity, but relevant to arguments that match specimens to drawings by ring counts.

Untested: whether the mount and the fragments are one animal (sampling the mount skin would test it, but because the Leiden haplotype is shared with Vienna and London, a match would not be decisive; nuclear data would be needed); whether the mount is Van Lennep's or De Mist's skin; the date of death of either.

Atlas passages: `pallas-1766-skins` (type series), `kolb-1719-troop-1708` and `kolb-1719-range` (Kolb's "Capra coerulea" is part of Pallas's basis), `lichtenstein-1803-leiden-skin` (the "now in Leiden" statement), `pennant-bluebuck` (another skin bought in Amsterdam before 1771, showing that more than one Cape skin was in Dutch trade).

### 4. Uppsala, UPSZMC 78488 (pair of horns with traces of fur, no frontlet)

Custody:

1. 25 March 1781: D. F. Immelman in Cape Town wrote to Thunberg that he had bought for him, from "a reasonable tradesman", skins including "1 skin of blauwbok rds. 8" (Immelman's letter in Thunberg's correspondence, Uppsala University Library, translated in Rookmaaker 1989, section 10.9). No hunter, date of death or locality is given. Confidence: high that a bluebuck skin was bought in Cape Town in 1781; Rookmaaker adds "We must assume that Thunberg in fact received this shipment."
2. Thunberg (praeses), *Museum naturalium Academiae Upsaliensis* pars 1 (1787), p. 26: "Capra ... leucophea" in the list of mammals. Checked on the page image. Rookmaaker cites the same list as 1787: 25. A bare name; no note on source. Confidence: high that Uppsala had a specimen by 1787; medium that it is Immelman's skin (no other source is known).
3. Thunberg 1811 (*Mém. Acad. St-Pétersbourg* 3: 314/323) also mentions it (Rookmaaker 1989; Kohl 1886 synonymy). Not read.
4. Seen by Sundevall (Sundevall 1848: 72, quoted in Kohl 1886, p. 84; Sclater & Thomas 1899). Present in 1846 (Rookmaaker 1989, p. 300, citing Mohr 1967: 42). Confidence: medium.
5. Still listed as a mounted specimen in Uppsala by Kohl 1886 (p. 84) and Renshaw 1904 (no. 11). Hempel 2021 S1 suggest it was dismantled after 1846, possibly as late as 1886, 1899 or 1904, leaving the horns. No document of the dismantling is cited. Confidence that the horns are from that skin: medium (inference).

Genetics: complete mitogenome MW222234 (17.7×, skin and bone; Hempel 2021); identical to Stockholm. Hempel 2021 state that Espregueira Themudo & Campos generated their mitogenome (MF043256, also RefSeq NC_035309) from this specimen. The GenBank record gives no voucher; BioSample SAMN06237512 says "adult", "male", "horn".

Tensions:

- My alignment check: MF043256 differs from MW222234 at 47 unambiguous sites, but all 47 are in the control region (positions 15,662–16,495 of MW222234). The coding region is identical. This fits the same animal with an assembly problem in the repetitive control region, so it is not evidence against the Uppsala attribution. It does mean the 2017 control region should not be used for diversity estimates.
- Sex: BioSample SAMN06237512 says male; Hempel 2021 give sex as unknown.
- Hempel 2021 say Thunberg "acquired" both Swedish specimens and that this makes a common herd likely. For Uppsala the acquisition was a purchase in the Cape Town trade by an intermediary; the letter does not say where the animal was killed.

Untested: that the horns come from the 1781 skin rather than another Uppsala acquisition; where and when the animal died.

Atlas passages: `thunberg-1774-tigerhoek` (Thunberg's account of where the animal lived; he did not obtain this specimen in the field), `sparrman-1776-krakeel-skin` (Immelman accompanied Sparrman in 1775–76, Rookmaaker 1989 section 9.7.2; the Krakeel skin shows skins were kept at Cape farms, but is not linked to this specimen).

### 5. London, NHMUK GERM 636e (frontlet with horns)

Earlier numbers: GMCM 105e (Gray's manuscript catalogue and Gray 1843) and GERM 636c (Gray's early register and Gray 1873). Lydekker 1914 used 636e, and the specimen now carries both 636c and 636e (Plaxton 2023, Supplementary Information, from R. Portela Miguez).

Custody:

1. Origin unknown. Two hypotheses:
   - (a) The horns of the skin "bought at Amsterdam, brought from the Cape" described by Pennant (*Synopsis of Quadrupeds*, 1771, pp. 24–25; atlas passage `pennant-bluebuck`), whose horns he gives as "twenty inches long" with "twenty prominent rings". Proposed by Renshaw 1904 (p. 55); Mohr 1967 called the match inconclusive (via Hempel 2021 S1). Confidence: low.
   - (b) "89 Blue Antelope, A. Leucophaea", Bullock's Museum sale, 10th day, 14 May 1819, bought by Dr W. E. Leach for £1 1s for the British Museum (annotated sale catalogue in the NHM, via Rookmaaker 1992, p. 134). Rookmaaker doubted it was a bluebuck because of the low price. Confidence that lot 89 is this frontlet: low; no register entry is cited.
2. 1843: Gray's *List*, p. 158, under "The Blaue Bock. Aegocerus leucophaeus", item e: "Horns on base of skull. S. Africa." No donor. Gray's synonymy includes *A. equina*: he treated roan and bluebuck as one species, and his items a–d include roan material. Read (OCR). Confidence: high that the object was in the British Museum by 1843.
3. 1873: Gray's *Hand-list*, p. 103, 636c "Horns on frontal bone. S. Africa." under *Aegocerus leucophaeus*, again a combined roan–bluebuck taxon. Read (OCR, suffixes partly garbled; Plaxton's reading followed). Confidence: high.
4. 1899: Sclater & Thomas, *Book of Antelopes* IV: 11, fig. 88: first referred specifically to the bluebuck, horns 20 in., "long in the Museum", origin not known. Confidence: high.
5. 1904: Renshaw counts 20 rings on each horn and makes the Pennant comparison (pp. 54–55).
6. 1914: Lydekker, vol. 3, p. 133: "636, e. Frontlet and horns, provisionally referred to this species. South Africa ... Old collection—no history." Confidence: high.

Genetics: complete mitogenome OQ587911 (180×, bone and horn; Plaxton 2023). Bluebuck; identical to Vienna.

Tensions:

- None between the label and the DNA: the object labelled bluebuck is one. But the early registers (1843, 1873) do not support a bluebuck identification in the modern sense, because Gray's *Aegocerus leucophaeus* included the roan. The specific identification starts with Sclater & Thomas 1899.
- The Pennant hypothesis is usually dated "before 1781" (Renshaw 1904; Hempel 2021 S1), following Pennant's *History of Quadrupeds*. Pennant's account is already in the 1771 *Synopsis*. Pennant writes "From a skin bought at Amsterdam" and does not say who bought it or where it went.
- The Bullock 1819 lot and the Pennant skin are separate hypotheses. Neither is tied to the register. Lydekker 1914 says there is no history.
- Renshaw also suggested the Sloane collection (1753). Nothing supports it.

Untested: both custody hypotheses. Mitochondrial DNA cannot discriminate between them, and the Pennant skin is lost. A register entry for 1819 in the British Museum's accession records would test hypothesis (b).

Atlas passages: `pennant-bluebuck`.

### 6. Paris, MNHN-ZM-MO-1994-1103 (mounted skin, adult male), no sequence data

Custody, alternative chains:

- Levaillant chain (Glenn 2020):
  1. Bluebuck shot by Levaillant's Khoikhoi hunter near Tigerhoek / the Soetemelk valley; Levaillant kept the skin (Levaillant 1790, vol. 1, pp. 112–113 in the atlas edition; p. 82 in the edition Glenn cites; atlas passage `levaillant-1781-soetemelk`). Date: after Levaillant left Cape Town on 18 December 1781; the atlas gives late December 1781 or soon after; Glenn 2020 says early 1782; Hempel 2021 S1 says 1781. Confidence: high that Levaillant kept a male skin.
  2. Levaillant's collection sold to the Muséum under his former wife's name (Marguerite Suzanne Denoor, later Chénié), with a mammal list including "une grande gazelle non décrite" (Archives nationales F/17/1241, carton 4, dossier Denoor; Rookmaaker et al. 2004: 451; both via Glenn 2020, p. 80). Confidence: medium; the identification of the "gazelle" with the bluebuck is Glenn's reading.
  3. Geoffroy Saint-Hilaire 1809 lists three new mammals from "un cabinet acquis de madame Chénié" (via Glenn 2020, p. 81). Glenn takes the bluebuck to be one of the three. Confidence: low to medium.
  4. Physical evidence: cut marks and unusual skinning, 28 horn rings, height at withers about 112 cm; Glenn finds a better fit with the Leiden University Library drawing of Levaillant's animal (27–28 rings) than with Gordon's drawing (about 23 and 25 rings). Glenn examined the specimen in September 2018. Confidence: medium.
- Gordon chain (Mohr 1967; Rookmaaker 1989, 1992):
  1. R. J. Gordon sent skins of the "pasan" and the "tzeiran" to Allamand in Leiden around 1780 (Allamand 1781: 38, footnote, via Rookmaaker 1989, p. 301 and 1992, p. 134).
  2. Hypothetical passage to the cabinet of Willem V and seizure to Paris in 1795 (Harris 1840, unsourced, via Glenn 2020 and Rookmaaker 1989). Glenn notes that Allamand's collection went to Leiden University, that the French seized only the Stadholder's cabinet, and that no account of the seizure lists a bluebuck. Husson & Holthuis (p. 149) found no bluebuck in the 1834 list of the Leiden University cabinet. Confidence: low.
- Delegorgue attribution on the museum label: rejected by all; Delegorgue travelled 1838–44 and the specimen was known in Paris before 1840 (Rookmaaker 1989; Glenn 2020). Dorst 1952 called it "sans provenance" (via Glenn 2020).
- Seen by Sundevall (Kohl 1886, p. 84) and by Gray (Renshaw 1904); Renshaw records the label "Delgorgue. Afrique Australe" (p. 53).

Genetic result: none. Hempel 2021 and Plaxton 2023 count it as very likely a bluebuck on morphology. Andrew Smith and Gray had considered it a young roan (Renshaw 1904, p. 53).

Tensions:

- Glenn 2020 proposed that the Amsterdam skull ZMA.MAM.18623 might be the remains of Gordon's skin or of the skin Levaillant saw in Amsterdam. Hempel 2021 showed that skull is a sable. If Gordon's skin was a bluebuck, the ZMA skull is not its remnant. This weakens one part of Glenn's argument (the alternative home for Gordon's skin) without settling the Paris question.
- The hunt date varies between sources (1781, late December 1781, early 1782).

Untested: whether the mount is a bluebuck at all (no DNA); every link in both chains. DNA alone could not decide between Levaillant and Gordon, since both animals came from the same small range.

Atlas passages: `levaillant-1781-soetemelk`.

### 7. Nelson Bay Cave, NBC RB4 D3 (lower left deciduous fourth premolar; fossil)

Custody:

1. Excavated by R. G. Klein in 1971–72 at Nelson Bay Cave, Robberg Peninsula, Plettenberg Bay; stratum RB (Hempel 2022, citing Klein 1972). Confidence: high.
2. Curated by the Archaeology Unit, Iziko Museums of South Africa (Hempel 2022, figure credits). Confidence: high.
3. Identified as *H. leucophaeus* on dental morphology and size (Hempel 2022, citing Klein 1974 and Faith 2012). Confidence: high, now confirmed by DNA.
4. Dated by association: stratum RB has AMS dates of 8,447 ± 39 and 8,550 ± 39 14C BP and a Bayesian model range of 9,800–9,300 cal BP (Loftus et al. 2016, via Hempel 2022). Confidence: medium; the tooth itself was not dated.

Genetics: nuclear genome 2.14×, mitogenome ON101842 (234.67×; Hempel 2022). Bluebuck; 13–15 differences from the historical mitogenomes (my alignment).

Tensions: none.

Untested: the tooth's own radiocarbon age (the date is from the layer).

Atlas passages: none. The atlas covers written testimony; this is a fossil.

## Specimens shown by DNA not to be bluebuck

From Hempel 2021 (Table 1, S1) and Plaxton 2023 (main text and Supplementary Information):

| Specimen | Material | Claimed history | DNA result |
|---|---|---|---|
| BPM 2234, Bell Pettigrew Museum, St Andrews | frontlet with horns | Label "Blaubok? Ozanna leucophaeus (Pall.) South Africa, now extinct"; no history | roan (MW228403) |
| MNHN-ZM-AC-1896-100, Paris | cranium with horns | Catalogue: Senegal, donor "Houdelot(?)", late-19th-century catalogue | roan (MW228404) |
| ZMB MAM 8859, Berlin | cranium with horns | Formerly bluebuck, relabelled roan, possibly after Mohr 1967; no date, locality or sex | roan (MW228405) |
| GLAHM:Z4884, Hunterian, Glasgow | cranium and mandible, no horn sheaths | In the museum before 1923, probably before 1902; Broom 1949, Mohr 1967 and Groves & Westwood 1995 called it bluebuck; Klein 1974 thought sable | sable (MW228406) |
| SAM ZM 40759, Iziko, Cape Town | frontlet with horns | J. Piek family collection, Observatory; donated 1989; Ozinsky 1989; Rookmaaker 1992 "likely" bluebuck | sable (MW228407) |
| ZMA.MAM.18623 (Leiden 2), Naturalis | skull with horns and mandible | Found in the Amsterdam Zoological Museum; Erdbrink 1988 "cf. leucophaeus"; Rookmaaker 1992 suggested Haarlem cabinet remains (possibly De Mist's skin); Glenn 2020 suggested Gordon's or Levaillant's Amsterdam skin. Naturalis API date "Before 1800" | sable (MW228408) |
| NMS.Z.2004.105, National Museums Scotland | frontlet with horns | Ex Anatomy Museum, University of Edinburgh Medical School, listed as "Hippotragus Leucophaeus or Roan Antelope (Bastard Eland)"; a horn cast was compared with the Leiden mount by Groves and Smeenk; early 19th century | roan, East-central lineage (OQ590031) |
| NHMUK ZD 1997.126 / GERM 636a | right horn with frontlet | Labelled roan; South Africa; collected before 1817; listed beside 636e by Lydekker 1914 | roan (OQ587914) |
| NHMUK ZD 1888.8.20.3 (formerly 636.K) | skull with horns (head skin of same animal labelled *H. equinus gambianus*) | Skull labelled bluebuck; male, upper Gambia River | roan (OQ587915) |
| NHMUK ZD 1842.4.11.9 | flat skin (skull also held) | Labelled roan; male, Cape Colony; pale sandy colour. Gray 1873, p. 103 lists a stuffed male "S. Africa. 42.4.11.9. Smith" under his combined *Aegocerus leucophaeus* | roan, Southern lineage (OQ590032) |

Points that bear on documentary claims:

- Three hypotheses tied the ZMA skull to documented bluebuck skins: De Mist's Haarlem skin (Rookmaaker 1992), Gordon's skin to Allamand, and the Amsterdam skin seen by Levaillant (Glenn 2020). The sable result rules out the skull as the remnant of any of them, if those skins were bluebucks. The Naturalis API still carries the older bluebuck identification as a non-preferred determination.
- Naturalis also holds RMNH.MAM.60580, a skeleton ex "Prieur", Senegal, determined as roan, with older determinations as *Aegocerus leucophaeus* and *Antilope leucophaea*. Husson & Holthuis (p. 155) found that Temminck's 1853 "Antilope leucophaea" skeleton (Jentink 1887 "a") and Jentink's c–f fall within roan measurements. I have not confirmed that RMNH.MAM.60580 is one of these. It has not been sequenced.

## Not sequenced and still claimed or possible

- Leiden mount RMNH.MAM.20681.b and Paris mount MNHN-ZM-MO-1994-1103 (above).
- Brussels RBINS 3785 (skull or horns; Giltay donation; "cf. leucophaeus"); Berlin ZMB MAM 8855 (relabelled sable by Mohr) and 8860 (Sudan, Schweinfurth; labelled roan); nine genus-only *Hippotragus* specimens at the Amathole Museum (Hempel 2021).
- Lost: the De Mist skin (Haarlem, from 1805); Pennant's Amsterdam skin; the skin Lichtenstein described in 1814 (shot 1799). Sclater & Thomas 1899 and Renshaw 1904 place it in Berlin, but Lichtenstein did not say where it was (Husson & Holthuis, p. 148; Rookmaaker 1992, p. 138). Also the Royal College of Surgeons cranium 1356, destroyed 1941 (Mohr identified it as roan), the Albany Museum horns, Levaillant's "Governor's" specimen, and the Amsterdam skin Levaillant saw "preserved for more than fifteen years" (Levaillant 1790, quoted in Sclater & Thomas 1899; Husson & Holthuis, p. 154, note it cannot be the Klöckner/Van Lennep skin).

## Checks done for this note

- The pairwise mitogenome comparisons were made by aligning all bluebuck sequences in `research/genomics/data/raw/bluebuck.gb` with the roan and sable references using MAFFT (`--auto`). Differences were counted only where both bases were A, C, G or T. The Robinson 1996 fragments were placed by ungapped scanning against each reference. This is a quick check, not a published analysis. The control-region result for MF043256 and the mismatch of AH006574 with Vienna should be confirmed before use.
