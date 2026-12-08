# Dodo or red hen: the names used after 1662. 8 December 2026

After 1662 the dodo-names (dodaers and its variants, dodo, walghvogel) occur in a handful of records. The question is whether they mean the dodo (*Raphus cucullatus*) or the red hen (*Aphanapteryx bonasia*). Earlier dodo runs handled the four disputed records in two ways. Reading F treated each as genuine with probability 0.5. Reading F1 treated all four as genuine. The four records are:
- the runaway's report in Hugo's journal, 1674;
- Hugo's letter of 16 August 1673 to the Cape;
- Benjamin Harry, 1681;
- Lamotius's hunting register, 1685–88.

This note checks the Dutch originals on the page images where the VOC archive holds them, and sets out how the names were used. The dodo runs are then repeated with a probability taken from that usage.

Files:
- `sightings/dodo-names.json` (the uses); `sightings/dodo_names.py`; `sightings/results/dodo-names.json`, `.txt`
- `findings/verification/dodo-red-hen-voc-readings.md` (transcriptions)
- `findings/verification/dodo-red-hen-literature.md` (what each study says; works not read)
- `findings/verification/dodo-red-hen-printed-passages.json` (printed passages with editions and pages)

## 1. What was read

**VOC archive (page images).**
- Pretorius's report: inv. 4005, scans 0600–0606.
- Hugo's 1673 day register and his letters of April and November 1673 to Batavia, the Heeren XVII, the Cape and the Amsterdam chamber: inv. 4010, scans 0880–1059; inv. 1295, scans 1039–1075 and 1725–1753. Inv. 1295 has no machine text, so it was read on the images.
- Hugo's 1674 journal extract: inv. 4011, scans 0408–0416.
- Hugo's other letters of 1674–75: inv. 4011, scans 0380–0407; inv. 1313, scans 1263–1292.

In the machine text of the whole VOC corpus, dodo-names for a bird occur only in 1615, 1629, 1647, 1669 (Pretorius) and 1674 (Hugo). "Veldhoen" occurs only as the name of a ship.

**Printed sources and literature.** The printed sources were read in the editions listed in the passages file. Cheke & Parish 2020, Parish 2013 and Mlíkovský 2004 were read in full. Several studies could be read only as abstracts, and some not at all, including Hume, Martill & Dewdney 2004, Cheke 2006, Cheke & Hume 2008 and den Hengst 2003 (list in the literature file). Lamotius's register (Cape Archives C2238–C2240) and Hugo's letter to the Cape are known here only through Parish's transcriptions and paraphrases.

## 2. The Dutch texts

**Pretorius, 15 December 1669** (inv. 4005, scan 0603, continuing on 0604). The list of land birds reads "duijven, dodaersen, papegaeijen, Indische Raevens, Vleermuijsen, Canarievogeltjes". The description follows:

> de dodaers, is een roode vogel, so groot als een haan, kort van vleugels zijnde kan niet vliegen, krabt met zijne scharpe klauwen in d' aerde als een hoen [...] zijn vet & speckagtig, hebben een Lange spitse snaevel, aan 't eijnde een weijnig krom.

"The dodaers is a red bird, as large as a cock; being short of wing it cannot fly; it scratches in the earth with its sharp claws like a hen [...] they are fat and lardy, with a long pointed bill, a little curved at the end." The bird comes running to a red cap waved at it.
- The machine text reads "kan met gp. vliegen"; the image has "kan niet vliegen".
- Only one flightless bird is named in the report; no hen-name appears in it.

**The runaway, January 1674** (inv. 4011, scan 0411, fol. 352r, in the entry for 1 January 1674). The man had first run away as a boy of 15 and had spent "elff Jaeren int Bos" (eleven years in the forest).

> verhaelden ons oock. dat soo lang. op lant was geweest. maer twee mael. dodeersen. hat gesien. sijnde vande grootte. als een casuaris. aparentlijck. sullen dit. de walg vogels wesen. waer van. ind' eerste beginselen. doet Zijlant. ontdeckt wiert. gewagh gemaeckt is. altijts sijnder. geen nederlanders. hoe lang. oock opt' lant. gehouden hebben. die met waerheijt. seggen connen. sodanige vogels. bij hun te sijn. gesien.

"He also told us that in all the time he had been on land he had seen dodeersen only twice, of the size of a cassowary. Apparently these will be the walg vogels mentioned when the island was first discovered. At any rate there are no Netherlanders, however long they have stayed on the island, who can truthfully say they have seen such birds in their time."
- The runaway gives the name and the size. The identification with the walg vogels is Hugo's, introduced with "aparentlijck".
- The extract does not name the man. The name Simon comes from the French of Pitot (1905) and Doyen.
- His two sightings fall between about 1663 and 1673. The earlier runs dated them to 1664.

**Hugo's own reports of 1673.** None uses a dodo-name or a hen-name.
- The day register's monthly catch lists (February and March 1673) give deer, goats, pigs, sea turtles and sea cows.
- The one list of wild birds, in the letter to the XVII of 30 November 1673 (inv. 4010, scan 0893; Batavia copy inv. 1295, scan 1753), names "gansen Eijnden tortel„duijven spreeuwen bos mossen &:a" (geese, ducks, turtle doves, starlings, wood sparrows, etc.).

**Hugo's letter of 16 August 1673.** No document in inv. 1295, 4010, 4011 or 1313 has this date or refers to it. The letter that Hume, Martill & Dewdney (2004) and Parish (2013) cite is in the Cape Archives. Parish gives the reference as C296; Hume et al. give C293. It was not read here. It is now in the dodo record as `1673-hugo-cape-letter`, a contested record whose fauna coverage is unknown.

## 3. How the names were used

From `results/dodo-names.txt`. "Size" records only an explicit size statement.

| Year | Writer | Role | Dodo-name | Hen-name | Size | Read on |
|---|---|---|---|---|---|---|
| 1647 | Batavia council | official | doddaers vogel | – | none | second-hand |
| 1662 | Evertsz | shipwrecked | doddaerssen | velthoenders; berghoenders | dodo-sized (bigger than geese) | image |
| 1662 | Stokram | shipwrecked | – | Velt-hoenders | none | image |
| 1662 | van den Kerckhooven | shipwrecked | – | Velt-hoenders | none | second-hand |
| 1666 | Granaet | resident | – | – | none | print |
| 1668 | Marshall | visitor | Dodos | red hens (same bird) | hen-sized | print |
| 1669 | Pretorius | resident | dodaersen; dodaers | – | hen-sized | image |
| 1673 | Hugo, letter to the Cape | resident | dodaers | – | none | not seen |
| 1673 | Hugo and council, VOC reports | resident | – | – | none | image |
| 1673–75 | Hoffmann | resident | Toddärsche | – | hen-sized | image (facsimile) |
| 1674 | runaway, via Hugo | runaway | dodeersen | – | dodo-sized (cassowary) | image |
| 1681 | Harry | visitor | Dodos | – | none | second-hand |
| 1685–88 | Lamotius | resident | dod aars; dodaarsen | – | none | second-hand |
| 1693–96 | Leguat | resident | – | Gelinotes | none | image |

**Before 1638.** Thirteen accounts of 1598–1637 describe the island's animals, and all thirteen name the dodo. Five of them also name a hen-bird separately.

**1662.** Evertsz is the last writer to use both names, and he uses them for different birds: doddaerssen on an offshore islet, hen-names for birds on the mainland and the islet.

**After 1662.**
- No settler or visitor uses both names for different birds.
- Of the seven post-1662 uses of a dodo-name, four come with a size:
  - three writers describe a hen-sized bird: Marshall, Pretorius and Hoffmann. Two of them lived on the island.
  - one, the runaway reported by Hugo, gives a cassowary-sized bird.
- The other three uses (Hugo's Cape letter, Harry and Lamotius) are undescribed.
- No Dutch source after 1662 uses a hen-name for the red hen. The next hen-name is Leguat's "Gelinotes" of the 1690s, a French writer with no dodo-name.
- So in the settlement of the 1660s–70s, the dodo-name was the only name in use for a flightless bird.

**What a dodo-name meant when no size is given.** The described uses give a rule-of-succession probability, (k + 1)/(n + 2), that an undescribed use meant a dodo-sized bird:
- Settlers and visitors only: 0 dodo-sized of 3, so p = 0.20.
- All four described uses, the runaway included: 1 of 4, so p = 0.33.

This is a simple model, and its limits are listed below.

## 4. The dodo runs repeated

New readings:
- **F2:** Hugo's Cape letter, Harry and Lamotius are each genuine with p = 0.20. The runaway's report stays at 0.5, because it gives a dodo-sized bird; its reliability is a separate question.
- **F3:** as F2, with p = 0.33.

`effort_model.posterior` now accepts a probability for each record. Horizon 1800; b is averaged.

**Plain occasion model** (`results/dodo-occasions-results.json`). Searches are documents that record wild animals.

| Reading | Searches | Detections | Median (95%) | P(alive 10 y after last) | P(alive after 1688) |
|---|---|---|---|---|---|
| D | 79 | 18 | 1668 (1663–1716) | 0.28 | 0.08 |
| F (each 0.5) | 76 | 18 | 1669 (1663–1723) | 0.28 | 0.09 |
| F2 (0.20) | 76 | 18 | 1668 (1663–1718) | 0.28 | 0.08 |
| F3 (0.33) | 76 | 18 | 1668 (1663–1720) | 0.28 | 0.08 |
| F1 (all genuine) | 76 | 22 | 1724 (1692–1796) | 0.93 | – |

**Detection measured by document type** (`results/document-model.txt`, voyage accounts q = 1): D 1665 (1663–1678); F, F2 and F3 1665 (1663–1678/1679).

**Checks.**
- Red hen: 1728 (1699–1759). This no longer counts the runaway's bird as a red hen.
- Geese: 1714 (1684–1758).

**Runs with the rate borrowed from geese.** The geese rate is 0.138.
- D: 1668 (1663–1704) at share 1; 1670 (1663–1740) at share 0.72.

**Result.**
- The probability given to the undescribed records hardly matters once they are uncertain. At 0.5, 0.33 or 0.2, about 76 documents that record animals and name no dodo outweigh them. The posterior probability that the dodo lived past 1688 is 0.08–0.09 in each case.
- The late dates come only from reading F1, which takes all four records as genuine dodos.
- The names give F1 little support:
  - every settler or visitor who described a bird under a dodo-name after 1662 described the red hen;
  - Hugo, who wrote "dodaers" in August 1673, said in January 1674 that no Netherlander could truthfully claim to have seen the bird;
  - Hugo's own reports of 1673 name neither bird.
- The one dodo-sized description after 1662 is the runaway's. It is undated within 1663–1673, and it is second-hand through Hugo.

## 5. Corrections made

**Pretorius quotation.** The record quoted the machine text ("kan met gp. vliegen"). It now has the reading from the image, with a fuller passage.

**The runaway's record.**
- The quotation is now from the image.
- The note says the extract does not name him.
- His sightings are dated from 1663, on his eleven years in the forest; they were dated from 1664.

**Fault in `run_occasions.py`.**
- The contested set was built from id prefixes, so every 1674 occasion from Hugo's papers was counted as the runaway's sighting. That made 23 detections in F1, three of them placed at 1664, and removed two searches.
- The set is now limited to records that name the bird, and the runaway's occasion is named by id.
- F1 moves from 1721 (1691–1797) to 1724 (1692–1796). F and D change by a year or less.

**Hugo and council to Batavia, 24 April 1673** (inv. 1295, fol. 468–483). It was "unknown" in the record. Read on the images, it records deer, pigs and goats and names no bird. It is now a search, and the private letter of the same date is added to it.

**Batavia copies of the November 1673 letters.** Their scans in inv. 1295 were located (1725–1745; fol. 742r is scan 1753).

**Hugo's letter to the Cape, 16 August 1673.** It was missing from the record and is now in it, as a contested record that has not been read.

**Cauche.** `early-accounts-birds.json` now counts his "poules rouges" (1651, p. 132) as a red-hen mention. The passage covers Mauritius and Madagascar together. The 1598–1637 counts and the dodo:geese ratio do not change.

**Red-hen check.** It no longer counts the runaway's cassowary-sized "dodeersen" as a red hen.

**Errors in the literature** (recorded, not corrected at source):
- Parish 2013 (p. 50) says Lamotius's 1690 report named ten places where dodos could be found. Pitot's paraphrase of that report (1905, pp. 233–235) lists places for tapping palms and does not mention dodos.
- The Cape reference for Hugo's letter differs between Hume et al. 2004 (C293) and Parish 2013 (C296).
- Cheke & Parish 2020 and the earlier record gave Hugo's informant as "Simon"; the VOC extract does not name him.

## Limits

**The rule of succession treats each use as an independent draw.** The three described uses are not independent if Marshall and Hoffmann took the name from the settlers. Pretorius and Hoffmann were both residents; Marshall thought the island uninhabited (Khan 1927, pp. 47–48). Treating them as dependent would leave fewer effective cases and widen the uncertainty, but would not change its direction.

**The undescribed records were not read in the original.**
- Lamotius's register and Hugo's Cape letter are in the Cape Archives, which were not reachable here.
- Two Lamotius entries were seen only in facsimile.
- Harry is known through printed transcriptions.

**Lamotius is one occasion.** The register's nine or so entries (1–6 birds each, 1685–88) are treated as one occasion dated 1688. If they were dodos, the register would be a strong series of detections, and F1 already shows the effect of treating them so.

**Pretorius has no hen-name.** That fits a single name in use but does not prove it. A writer could have meant both birds by "dodaers" without saying so.

**The runaway's report.** Hugo's comment that no Netherlander had seen such birds could be read two ways:
- the settlers' "dodaers" was a different bird;
- the dodo was so rare that no settler had seen one.

The text does not settle which. Cheke & Parish (2020, p. 4) suggest the cassowary comparison may answer a leading question; the Dutch gives it as part of the runaway's report.
