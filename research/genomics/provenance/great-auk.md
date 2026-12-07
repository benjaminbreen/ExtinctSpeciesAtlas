# Great auk: provenance of specimens with genetic data

Internal research note, 7 December 2026. Nothing here feeds the public site. Companion data: `great-auk.json` in this folder.

The question is whether the paper trail for each sequenced great auk object agrees with what its DNA says it is. All sequence data are mitochondrial except two 2025 nuclear sequencing projects: the Cincinnati skin (PRJNA1226911, used for its mitogenome) and the female heart (PRJNA1228327, a nuclear genome that has not been published).

## Sources read and not read

Read:

- Newton, A. 1861. "Abstract of Mr. J. Wolley's Researches in Iceland respecting the Gare-fowl or Great Auk." *Ibis* 3: 374–399, especially pp. 390–392. Read from the Internet Archive scan of *Ibis* vol. 3, https://archive.org/details/ibis03brit (atlas passage `newton`; BioStor https://biostor.org/reference/292413).
- Grieve, S. 1885. *The Great Auk, or Garefowl.* Internet Archive https://archive.org/details/cihm_06624. The Appendix is mostly Blasius's census of skins in translation, with notes by Grieve that quote letters from Steenstrup.
- Parkin, T. 1911. *The Great Auk: a record of sales of birds and eggs by public auction in Great Britain, 1806–1910.* https://archive.org/details/greataukrecordof00park. None of the sequenced skins appears in it. Rowley's two skins and the Brussels skin were not sold at auction in Britain before 1911.
- Newton (ed.), *Ootheca Wolleyana* vol. 2, pts 3–4 (1905–07), *Alca impennis* section pp. 364 ff. https://archive.org/details/oothecawolleyana02wollfo. It covers eggs only. A search of the OCR text found no mention of the 1844 birds, Hansen or Möller.
- Thomas, J. E. et al. 2017. "An 'Aukward' Tale." *Genes* 8: 164. https://doi.org/10.3390/genes8060164 (full text, including Tables 1–3).
- Cavill, E. L., Hernández Alonso, G., Imhoff, E., Farrington, H., Knapp, M., Gilbert, M. T. P. and Thomas, J. E. 2025. "The hunt for the last great auks: ancient DNA resolves a 180-year-old mystery." *Zoological Journal of the Linnean Society* 205(1): zlaf097. https://doi.org/10.1093/zoolinnean/zlaf097. The publisher's site blocked automated access, so I read the open-access PDF (CC BY-NC-ND) from the Norwegian NVA repository (https://hdl.handle.net/11250/5351339). This is the 2025 Cincinnati study named in `research/genomics/README.md`.
- Cincinnati Museum Center press release, 9 Oct. 2025 (https://www.cincymuseum.org/press/great-auk-paper/), and the curator's blog post of 13 Oct. 2025 (https://www.cincymuseum.org/2025/10/13/mystery-solved-is-this-the-last-great-auk-part-2/).
- GBIF occurrence records for NHMO-BI-77944 (https://www.gbif.org/occurrence/1208944705) and the NCBI BioSample metadata in `research/genomics/data/raw/great-auk-biosample.json`.

Could not read:

- Fuller, E. 1999. *The Great Auk* (privately published). No open copy, and the Google Books API was over quota. Wherever Fuller is cited below, the citation comes through Thomas 2017 or Cavill 2025.
- Wolley's manuscript "Gare-fowl Books" and Newton's notes at Cambridge. Again, only what Newton 1861, Grieve 1885, Thomas 2017 and Cavill 2025 report.
- The 1934 Stevens's Auction Rooms catalogue (NHM London Library) and the 1993 Bourne letter. Known only from the reproductions and summaries in Cavill 2025, Figs 5–9.
- Steenstrup 1855 (*Videnskabelige Meddelelser*), Collett 1884, Hahn 1963, Clugston and Fuller 2021, and Anmarkrud and Lifjeld 2017 (*Mol. Ecol. Resour.*, the Oslo mitogenome). I did not try to read them in this pass.

## The 1844 capture, and how the organs reached Copenhagen

According to Newton 1861, pp. 390–392:

- The party had fourteen men under Vilhjalmur Hákonarson and left Kirkjuvogr (Newton: "Kyrkjuvogr") between 2 and 5 June 1844. Three men landed on Eldey: Jón Brandsson, Sigurðr Ísleifsson and Ketill Ketilsson.
- Two great auks were seen and both were taken. Jón caught one and Sigurðr the other. Ketill found an egg, saw that it was broken and left it. Newton adds that "Whether there was not also another egg is uncertain." The birds were strangled.
- The expedition had been undertaken at the instance of the Reykjavík merchant Carl F. Siemsen. The next day Vilhjalmur set out to take the birds to him, but on the way sold them to Christian Hansen for eighty rigsbank-dollars. Newton gives a sterling equivalent that is illegible in the OCR (could not read); Grieve 1885, p. 21 and p. 91 gives "about £9", or £4 10s each. The person called "Carl/Christian Siemssen" in the brief is two different people: Carl Siemsen commissioned the trip, and Christian Hansen bought the birds.
- From Hansen the birds went to "Herr Müller", then the apothecary at Reykjavík. Steenstrup corrected the name to Möller and said Möller's only claim to be an apothecary was that he prepared skins (Grieve 1885, p. 21 n. 47). Before having the birds skinned, Möller had the French artist Vivien paint one of the dead birds. In 1858–61 the painting hung in the house of his successor, Randrup.
- Citing Steenstrup 1855, p. 78, Newton reports that the bodies were preserved in spirit in the University Museum, Copenhagen. Newton was unsure what happened to the skins.

Later statements:

- Steenstrup, in letters quoted by Grieve 1885, p. 87 (table of physiological preparations), said he did not know who bought the skins, that the remains are "male and female", and that the birds "were skinned, and the skins sold". This is the earliest statement I found that assigns sexes to the organs.
- Blasius (Grieve 1885, App. p. 19) says the two last birds "came in spirits to Copenhagen in 1844".
- Fuller 1999, via Thomas 2017, cites Newton's Cambridge notes of 1861. In them Reinhardt believed that Professor Eschricht bought the skins and organs for the museum and took the skins to the Congress of German Naturalists in Bremen in autumn 1844. This is second-hand, and I have not checked it against the notes.
- Cavill 2025 adds that hearts, eyes and oesophagi survive. Their Fig. 2 shows the oesophagi and the hearts of both birds, catalogued NHMD 153069 (male) and NHMD 153070 (female).

Every 1844 source agrees on the count: two birds killed and no eggs kept. The broken egg was left on the rock.

## Specimen by specimen

### NHMD 153069, organs of the male (Copenhagen)

- **Custody.** Killed on Eldey in June 1844 by Jón Brandsson or Sigurðr Ísleifsson (Newton does not say which bird became which specimen). Then Vilhjalmur, then Christian Hansen, then Möller in Reykjavík, who skinned the bird. The body or organs went in spirit to the University Museum, Copenhagen (Newton 1861, citing Steenstrup). Eschricht may have been the buyer (Reinhardt via Newton's notes via Fuller via Thomas 2017; low confidence). Now in the Natural History Museum of Denmark. The links from Hansen to Copenhagen are documented. The step from Möller to the museum is not, beyond the fact that the remains arrived.
- **DNA.** MK131_LastGA1, oesophagus, GenBank MF188883, 74× coverage. Thomas 2017, Table 1 and Fig. 3a, identify MK131 as NHMD 153069, "Oesophagus (male)". The alias marked provisional in `link_specimens.py` is therefore confirmed by the paper. The heart of this bird survives (Cavill 2025, Fig. 2B) but has not been sequenced.
- **Sex.** The sex comes from the jar label and Steenstrup's 1883 letter. Thomas 2017 calls it "the individual labelled male". Neither paper reports genetic sexing.

### NHMD 153070, organs of the female (Copenhagen)

- **Custody.** The same chain as the male.
- **DNA.**
  - The oesophagus (MK132) gave only 6× coverage and was not deposited.
  - Thomas 2017 sequenced the heart instead: LastGA2_Heart, MF188889, 430×.
  - In 2025 the heart was sequenced again as a nuclear genome (BioSample SAMN47047800, PRJNA1228327, released 1 Jan. 2026, unpublished). The BioSample gives the sex as "female".
- **Sex.** As for the male, the sex rests on labels. The nuclear data could test it directly (female birds are ZW), but no result has been published.

### RBINS 5355, the Brussels skin, identified as the male

| Date | Event | Source |
|---|---|---|
| June 1844 | Killed on Eldey, then passed through Hansen and Möller | Newton 1861 |
| 1845 | In the hands of "Israel of Copenhagen", a dealer | Fuller 1999 via Thomas 2017 |
| 1845 | Israel sold it to Lintz, a Hamburg merchant | Fuller via Thomas 2017; Cavill 2025 |
| 1845 | Lintz sold it to G. A. Frank, Amsterdam, together with a second skin. Newton's notes record that Frank believed the two were the last pair | Fuller via Thomas 2017 |
| 1847 | Bought by Viscount Bernard du Bus de Gisignies for the Brussels museum | Fuller via Thomas 2017; Grieve 1885, App. p. 8 |

- **Source notes.** Grieve says only that the skin was bought while du Bus ran the museum and that Newton (*Ibis* 1870, p. 259) first mentioned it. Grieve does not link it to Israel or to 1844. How Israel obtained the skin is unknown. Fuller suggested either direct from Iceland or from Eschricht at Bremen.
- **DNA.** MK135, MF188886, toe pad. It has 0 differences from MK131 over 15,790 sites (Thomas 2017, Table 3). My own MAFFT re-alignment of the GenBank consensus sequences also gives 0 differences over 15,984 sites where both are called. No other published mitogenome matches.
- **Agreement.** The record and the DNA agree. Both the identity rests on is Fuller's reading of the Israel → Lintz → Frank chain. The 19th-century sources I read do not give it.

### Cincinnati Museum Center B34449, identified as the female

| Date | Event | Source |
|---|---|---|
| 1844–45 | Same route as the Brussels bird: Eldey, Hansen, Möller, Israel, Lintz, Frank of Amsterdam | 1934 Stevens catalogue via Cavill 2025 |
| 1846 | Frank sold it to Count von Westerholt-Glikenberg | 1934 catalogue via Cavill 2025 |
| 1863 | Altum recorded it in the Westerholt collection | Blasius in Grieve 1885, App. p. 8 |
| 1869 | Frank's business books show he bought it back from the Westerholt collection for 10 louis d'or and soon sold it to George Dawson Rowley | Grieve 1885, App. p. 8 and p. 92; Cavill 2025 |
| 1878 | Rowley died (21 Nov.). The skin passed to his son, G. Fydell Rowley, in Brighton | Grieve 1885; Parkin 1911 |
| 14 Nov. 1934 | Stevens's Auction Rooms, London, sold the skin as the female of Rowley's pair. Captain Vivian Hewitt bought it for 480 guineas; the male cost 500 guineas | Cavill 2025, Figs 5–6 |
| 1974 | After Hewitt's death his auks went to Jack Parry, and Spink & Son sold them in November. One skin and one egg went to the Cincinnati Museum of Natural History for $25,000 | Cavill 2025, Fig. 7 |
| 1974 | The buyer believed the skin was Rowley's male | CMC press release 2025; Cavill 2025 |
| 1976 | Displayed in a diorama | Cavill 2025, Fig. 8 |
| 1990 | Moved to the ornithology collection | CMC press release |
| 1993 | W. R. P. Bourne wrote to R. S. Kennedy that he presumed the Cincinnati bird was Hahn's no. 5, the female sold by Stevens | Cavill 2025, Fig. 9; CMC press release |
| Early 2020 | Toe-pad sample taken | CMC blog |

- **DNA.** Cavill 2025 reports 47× mitochondrial coverage (BioSample SAMN46966665, run SRR32453835). The sequence is identical to MF188889, the female heart, over 15,790 sites, and differs from every other tested specimen by at least 11 sites.
- **Limits.** No consensus sequence is in GenBank, so I could not repeat the comparison. The authors accept that an identical haplotype in another, untested bird is conceivable. They rely on the high haplotype diversity reported by Thomas 2019 and on the paper trail.
- **Agreement.** Once the 1934 catalogue is read correctly, the record and the DNA agree. Fuller's 1999 history had been attached to the wrong object (see the Los Angeles skin).

### LACM 76476, Dawson Rowley's Los Angeles skin, not one of the pair

- **Chain Fuller assigned in 1999.** Israel → Lintz → Frank → Westerholt → Rowley. That is the chain now given to the Cincinnati bird.
- **Chain the 1934 catalogue supports** (per Cavill 2025):
  - With Lefèvre of Paris until 1848, when Gardner of London acquired it.
  - Bought by Rowley from Gardner in 1868. Grieve 1885, App. p. 8 gives the same 1848 and 1868 dates.
  - Sold at Stevens's on 14 Nov. 1934 as Rowley's "male" and bought by Hewitt for 500 guineas.
  - Sold by Spink in 1974. The route to Los Angeles after the sale is not documented in what I read.
- **Gaps.** Nothing is known before Lefèvre (Paris, 1848). This skin's history does not reach Iceland at all.
- **DNA.** MK136, MF188887, feathers. It differs from the female heart at 18 sites and from the male oesophagus at 16 (Thomas 2017).
- **Sex.** Thomas 2017, Table 1 describes the bird as "said to be female". The sex label followed Fuller's provenance, not the object.

### Übersee-Museum Bremen RKNr. 2392, not one of the pair

- **Custody.** Hartlaub bought it in 1844 from Salmin, a Hamburg dealer, at the Bremen Congress of German Naturalists, for £6 (Blasius in Grieve 1885, App. p. 7; price also on p. 91).
- **Conflicting attributions.**
  - Blasius placed it among the three skins taken on Eldey in 1840 or 1841.
  - Steenstrup (letter of 15 March 1885, in Grieve) preferred a Copenhagen tradition that "the skin sold to Bremen in 1844" was one of the last two birds.
  - Thomas 2017, citing Fuller, notes the bird came from Salmin, not Eschricht.
- **DNA.** MK134, MF188885, toe pad, 289×. It differs from the female at 20 sites and the male at 18. Steenstrup's tradition is wrong. The 1840–41 attribution is untested but consistent: my re-alignment puts the closest published sequence at 2 differences, from MK50_Iceland, a bone sample.

### Landesmuseum Natur und Mensch Oldenburg AVE 8086, not one of the pair

- **Custody.** Bought from Salmin about 1840–41 (the director, Wiepken, quoted by Blasius in Grieve 1885, App. p. 19). Blasius assigns it to the "second last find", the 1840–41 lot.
- **Conflict.** Thomas 2017, citing Fuller, says 19th-century scholars once regarded it as one of the last birds. I did not find that claim in Grieve. The Grieve text links Salmin's 1844 sales to both Bremen and Oldenburg, which may be where the idea started.
- **DNA.** MK133, MF188884, body tissue, 23×. It differs from the female at 23 sites and the male at 17.

### Zoologisches Museum Kiel A0585, not one of the pair

- **Custody.** Blasius says it was "very probably bought in 1844" by Professor Behn with funds voted by the Schleswig-Holstein Prelates and Proprietors. He suggests it came from Mechlenburg of Flensburg's eight birds or from Salmin (Grieve 1885, App. p. 13).
- **Steenstrup's view** (letter of 15 March 1885, App. p. 13). If really bought in 1844, it might be the second 1844 bird, "but traditionally I never heard that mentioned".
- **DNA.** MK138, MF188888, toe pad, only 9.8× coverage. It failed the strict filter and was compared only under relaxed settings. It differs from the female at 20 sites and the male at 14. Steenstrup's doubt holds.

### NHMO-BI-77944, Oslo, not linked to 1844 but sequenced

- **Records.** GBIF lists a mounted bird dated 1831, Eldey, from the Nicolai Benjamin Aall collection, identified by Robert Collett in 1884. The toe pad was sequenced as SRR3178397 (BioSample SAMN04500724). It is the reference mitogenome KU158188 / NC_031347 used by Thomas 2017 and Cavill 2025.
- **Custody.**
  - Collett 1884, quoted by Blasius in Grieve 1885, App. p. 17: obtained from the Copenhagen museum in exchange for a bear skin some time between 1840 and 1850.
  - Steenstrup to Grieve, 16 March 1885: Reinhardt sent it to Aall in 1845.
  - Grieve's table lists it at Næs near Arendal, the Aall collection.
- **Tension.** The year 1831 presumably records when the bird reached Copenhagen, but I have not seen the basis for "1831" or "Eldey". The skin did leave the Copenhagen museum in 1845, soon after the 1844 birds arrived, though no source I read claimed it as one of them.
- **DNA.** My MAFFT re-alignment of the GenBank sequences gives 12 differences from the male oesophagus and 18 from the female heart, so it is neither bird. Cavill 2025 likewise says no published mitogenome matches the female.

## Tensions

1. **Fuller's Los Angeles and Cincinnati histories were swapped.**
   - The documentary chain from Israel to Frank to Westerholt to Rowley belongs to the Cincinnati skin, not the Los Angeles one (Cavill 2025, from the 1934 Stevens catalogue and Bourne's 1993 letter).
   - Fuller had relied on Rowley's 1871 photographs to separate the two after they were mixed up in Hewitt's estate.
   - Thomas 2017 therefore tested the wrong Rowley bird against the female and got a mismatch. They then correctly guessed a mix-up and named Cincinnati as the candidate.
   - Here the DNA corrected the documents, not the other way round.
2. **The Cincinnati bird's sex.**
   - In 1934 it was sold as the female.
   - In 1974 its buyer thought it was the male.
   - In 1993 Bourne presumed it was the female.
   - Thomas 2017 recorded the Los Angeles bird as "said to be female".
   - Every one of these labels comes from paperwork, and none from examining the skin. The DNA match is to organs whose sex also comes from labels (Steenstrup 1883; the jar labels). No genetic sex test has been published for any of the skins or organs. The unpublished heart genome (PRJNA1228327) could settle it for NHMD 153070.
3. **Rowley's "male and female" were not the Eldey pair.** The CMC press release says Rowley left "both the male and female specimen" to his son, and implies they were the pair. Rowley's "male" was the Lefèvre–Gardner bird, now in Los Angeles. The Eldey male is in Brussels. The release also says the female "traded hands multiple times in Denmark". The documented trades were in Copenhagen (Israel), Hamburg, Amsterdam and Westphalia.
4. **Who paid in 1974.** The CMC release says a donor bought the skin and gave it to the museum. The receipt reproduced in Cavill 2025, Fig. 7 records the purchase by the Cincinnati Museum of Natural History, $25,000 with an egg. A donor may have funded the museum's purchase, but the two accounts read differently.
5. **Catalogue numbers swapped inside Cavill 2025.** The text and Fig. 2 give male = NHMD 153069 and female = NHMD 153070. Table 1 row labels and the Fig. 4 caption give the female heart as NHMD 153069 and the male as NHMD 153070. GenBank, BioSample SAMN47047800 and Thomas 2017 all use 153070 for the female. Treat the Table 1 and Fig. 4 labels as an error.
6. **Steenstrup's Bremen tradition.** Steenstrup preferred a Copenhagen tradition that the Bremen skin was one of the 1844 birds. The DNA excludes it.
7. **Where the birds were skinned.** Newton says Möller had them skinned in Reykjavík. Blasius (in Grieve) says the two birds "came in spirits to Copenhagen". These can both be true if the skins and the bodies travelled separately, but it is not documented which way the skins went.
8. **Eschricht, Bremen and Israel.**
   - The Eschricht–Bremen story (Reinhardt via Newton's 1861 notes) is the only documentary bridge from Copenhagen to the dealer chain.
   - The Bremen skin bought at that congress turns out not to be an 1844 bird. That fits Fuller's suggestion that Israel, not Salmin, got the 1844 skins, but it does not prove it.
   - No source I read records how Israel obtained them.
9. **The provisional alias.** `link_specimens.py` treats MK131_LastGA1 = NHMD 153069 as provisional. Thomas 2017, Table 1 and Fig. 3a confirm it.
10. **Weak links in the identification.**
    - The female identification uses only mitochondrial DNA, from 47× coverage of 53-bp fragments, with no consensus sequence deposited.
    - The Kiel exclusion rests on 9.8× relaxed-filter data.
    - Both papers accept that a mitochondrial match is not proof of individual identity, and argue from haplotype diversity plus history.

## Other skins claimed as the 1844 birds, and leads not tested

- **Named candidates.** Every skin named as an 1844 candidate in the sources I could read has now been tested: Bremen, Kiel, Oldenburg, Los Angeles, Brussels and Cincinnati. Fuller's sentence quoted by Thomas 2017 lists Kiel, Bremen and Oldenburg as "notably" among "several" tentatively identified. Fuller's book could not be read, so it may name others that remain untested.
- **The painting.** Möller had Vivien paint one of the dead 1844 birds before skinning (Newton 1861, p. 391). It hung in Randrup's house in Reykjavík around 1858–61. Its current whereabouts are unknown to me. It is the only image made of either bird while the body was intact. Plumage and bill furrows could in principle be compared with the Brussels and Cincinnati mounts. Not attempted.
- **The male's heart** (NHMD 153069) has not been sequenced. Only the male's oesophagus was used.
- **The Oslo/Aall skin** left the Copenhagen museum in 1845 (Steenstrup) and is dated 1831 by the museum. No one I read claimed it as an 1844 bird. My own comparison of GenBank sequences shows it is neither bird. This is my check, not a published result.
- **The Edinburgh skin.** The Royal Scottish Museum's ex-Milner bird was sold by A. D. Bartlett to Shaw of Shrewsbury in September 1844, bought "of a stranger as a Northern Diver", according to Newton's letter of 1895 in Parkin 1911, p. 17. Newton believed it came from Eldey (Parkin, p. 16). The date makes it worth noting, but nobody I read claimed it was one of the last pair. It has not been compared with the organs, so far as I found.

## Next steps (internal)

- Get Fuller 1999 on the candidate skins (pp. 85 ff. per Thomas 2017) and on the Brussels, Los Angeles and Cincinnati entries (bird nos 3, 73 and the Cincinnati number).
- Check whether the PRJNA1228327 heart genome has been published with a sex check. If not, the W-chromosome read fraction could be computed from the public runs (about 75 GB).
- Ask whether the Cincinnati consensus mitogenome can be deposited, or build one from SRR32453835 (4.5 GB) to repeat the comparison.
