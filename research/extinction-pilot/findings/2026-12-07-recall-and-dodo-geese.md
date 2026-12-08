# Text-search recall, and how often early accounts name the dodo and geese. 7 December 2026

This follows `2026-12-07-document-detection-and-snyderman.md`, sections 1–3. That note had two weak points:

1. The VOC document counts rest on a regular-expression search of machine-read (HTR) text, whose recall was unknown.
2. The dodo run that borrowed the geese detection rate had to assume a share (1, ½, ¼) for how often the dodo would be named compared with geese.

Both are now measured. Checking them also turned up errors in the dodo occasion record; all of them have been corrected (sections 3 and 4), and the dodo runs repeated on the corrected record (section 5).

Files:
- `sightings/recall.py`; `sightings/results/recall*.json`, `recall.txt`
- `sightings/early-accounts-birds.json`; `findings/verification/early-accounts-dodo-geese.md`
- `sightings/results/dodo-geese-ratio.json`; `sightings/results/document-model.txt`

## 1. Recall of the text search

**Sample.** The sample was 23 documents from the dodo occasion record, drawn with seed 20261207 and stratified by document type. It came to 276 page images from the Nationaal Archief, of which 270 were legible. Two Opus readers each read about half the pages on the images. They recorded every mention of the control animals without seeing the search results, which were held separately as `recall-key.json`. Pages were weighted back to all pages of their documents.

| Animal | Reader found | Search found | Both | Recall | Precision |
|---|---|---|---|---|---|
| deer | 58 | 58 | 52 | 0.90 | 0.90 |
| pigs | 21 | 20 | 20 | 0.95 | 1.00 |
| goats | 35 | 31 | 27 | 0.72 | 0.87 |
| tortoises | 20 | 18 | 18 | 0.90 | 1.00 |
| geese | 4 | 6 | 4 | 1.00 | 0.67 |
| red hen | 2 | 2 | 2 | 1.00 | 1.00 |
| doves | 4 | 3 | 3 | 0.75 | 1.00 |

These are page counts; recall is weighted to all pages.

**Results by animal.**
- For most animals the search finds about nine mentions in ten.
- Goats are weaker (0.72), mainly because of spellings the pattern does not cover.
- The two false geese hits (VOC 4000 scan 1538, VOC 4018 scan 0170) are HTR misreadings.
- The categories for teal and generic birds do not match how the clerks wrote, so they are not used in the model.
- At the document level, 15 documents were read in full. The search missed one of four documents mentioning pigs, one of four mentioning goats and one of three mentioning tortoises. It found every document mentioning geese or the red hen.

**Correction.** The dodo runs use detection rates relative to geese. A recall near 0.9, if shared by the dodo search, mostly cancels. False geese hits were a larger problem than missed ones. They are removed by reading each document's geese mentions on the images (section 4), not by a correction factor.

**Scan ranges.** For 3 of the 23 sampled documents the range pointed at a different document, and others were partly wrong. All ranges were then checked (section 4).

## 2. Dodo and geese in early accounts

**Frame.** The question is how often an account of a call at Mauritius named each bird while both were present. The existing list of pre-1638 accounts was compiled for the dodo, so it cannot answer this. An Opus agent therefore used two frames that were not chosen on the dodo:
- Commelin's *Begin ende Voortgangh* (1645 issue; all 1,943 page images OCR'd and searched; call passages read on the images);
- Purchas, *Hakluytus Posthumus* (1625).

It also read the existing record's accounts to 1640 and searched the VOC machine text. In all it found 35 accounts of 28 calls, 1598–1639, and read 32. I checked two of its quotations on the Commelin scans:
- vol. 1, Heemskerck 1602, p. 30: "Schilt-padden/ Wallichvogels/ Flamencos/ Gansen/ Eendt-vogels/ Velt-hoenders";
- vol. 2, van der Hagen 1607, p. 88: "Dodaersen/ Duyven/ Tortel-duyven" and "wilde Gansen".

I made one correction to the data. Mundy 1638 was flagged as naming the dodo, though his text says his party met with none. It is now false, in line with the counting rule.

| Set | Accounts read | Dodo | Geese | Both |
|---|---|---|---|---|
| All read | 32 | 14 | 11 | 9 |
| Before 1620 | 22 | 9 | 8 | 8 |
| Commelin frame | 10 | 4 | 4 | 4 |
| Not selected for the dodo | 18 | 1 | 2 | 1 |
| 1620–1639 | 10 | 5 | 3 | 1 |

**Results.**
- Most accounts name neither bird. They are refreshment notes, letters about wrecks or illness, and inventories.
- Before 1620, every account that lists the island's birds names the dodo, and all but one also name geese. The exception is Almeida, read only in French translation, who names ducks.
- In the Commelin frame, all four bird lists name both.
- The ratio is about 1:1, measured as 4:4 in Commelin and 9:8 before 1620.
- The quantity the model needs is the chance that a document naming geese would also have named the dodo. Before 1620 that is 8 of 8: median 0.93, lower 5% bound 0.72 (uniform prior).

**After 1620 the two diverge.** Geese are named in 1 of 4 bird-naming accounts of the 1620s. The 1607 journal already says the birds were declining, and that the roadstead was "gantsch kael van Gevogelte" (quite bare of birds). The pre-1620 figure is therefore used as the comparison.

## 3. Corrections to the dodo record

**Geese fields.** In `dodo-occasions.json`, nine accounts had geese recorded as not checked, although their text names geese. The quotations are in `verification/early-accounts-dodo-geese.md`, and each is now added to the occasion as a primary source. These accounts are now marked as naming geese:
- van Neck 1598;
- the Swarte Leeuw call of 1602 (Commelin's Heemskerck account);
- West-Zanen;
- Matelief;
- van der Hagen 1607;
- Verken;
- Wapen van Amsterdam 1615;
- Herbert;
- Mundy.

Almeida and Cauche list the island's birds without geese, and are now marked as not naming them.

**Other fixes.**
- Gelderland 1601 is now assigned to Wolphert Harmensz's fleet; it had been given to van Heemskerck's.
- In `early-accounts-birds.json`, Mundy 1638 no longer counts as naming the dodo.

## 4. Every VOC scan range checked on the images

**How the check was done.** 156 of the record's 192 VOC scan ranges had been estimated from folio numbers, and section 1 found some of them wrong. Six Opus readers checked all 189 sources that have a range. For each, the reader:
- found the first and last page of the cited document on the images;
- recorded what the old range held;
- listed the animals the document names, with the words and scan.

Their results are recorded on each source as `scans`, `previous_scans`, `first_page`, `last_page`, `scan_location` and `wild_animals_named`.
- **Inv. 8584:** the third copy of the 1683 Lamotius letter had a malformed range. I located it in the machine text and checked its first and last pages on the images (scans 0035–0064).
- **Not checked on the images:** six ranges lay outside the readers' windows and were located in the machine text only. Their `scan_location` says so.

`sightings/scan_audit.py` is a machine-text screen for ranges that contain no Mauritius marker.

**What was wrong.**
- 167 of 189 ranges changed. Most changes add or drop a few scans at either end.
- About 30 old ranges held a different document altogether: Cape day registers and letters; letters from Surat, Persia, Malabar and Makassar; account books; or wrapper leaves.
- Many errors come from volumes with several separately numbered sections. In inv. 8174, 1626 and 1694, the cited folios belong to the Cape section, not the first section of the volume.
- Every cited document was found.

**Which documents record wild animals.** `recorded_fauna` is now "yes" only if the document names a wild animal of the island, or game. These do not count: rats, insects, dogs, livestock, fish, sea turtles, and bare mentions of hunting.
- 37 documents changed: 31 from yes to no, and 6 from no to yes.
- 86 of the 160 occasions then recorded wild animals (96 of 188 after the additions below).
- The earlier notes drawn from the machine text described the wrong pages, so they have been removed.

**Geese.** The text search counted any "gansen" as geese. Reading each document separates wild geese from kept ones.
- **Wild geese:**
  - Gooyer 1638;
  - Wreede 1667 (inv. 4002 scan 1352), with 50 to 60 wild geese eating the beans and kept off with guns;
  - Pretorius 1669;
  - Hugo 1673;
  - the 1677–78 day register, where hunters shoot geese and bring them in;
  - Lamotius 1681 and the 1682 letter, both on English ships taking geese and teal.
- **Kept or imported geese:**
  - Wreede 1665 and 1671;
  - an account of 1676;
  - live geese sent from Batavia in 1677.
- **Unclear:** one figure of speech in 1664 ("voor de gansen smeten").
- **Misread:** VOC 4018 scan 0170 is a misreading in the machine text.

`geese_reading` records the outcome for each VOC document, and the geese check now uses it. The text search had found geese in 13 documents after 1638; 8 remain.

**The 1697 and 1698 Diodati letters.** The passage saying the wild geese were gone (inv. 4039, scan 0032) belongs to Diodati's letter of 10 Feb 1698. That letter (fol. 885–911, scans 0022–0049) has no entry of its own in the catalogue. The record had filed it under the catalogue entry for the letter of 8 Aug 1697 (fol. 879–884, scans 0016–0021).
- The 1698 occasion keeps its range and quotation, with a corrected citation.
- The 1697 letter is now its own occasion. It names no wild animal.

**Documents added (8 Dec 2026).** The old ranges and their surroundings held Mauritius documents that the catalogue-based record had missed. An Opus reader went through all 67 reader notes that mention Mauritius. For each missing document it confirmed the first and last page on the images, read it for animals, and drafted the record entry.
- 27 documents were added, and 5 further copies attached to existing occasions. Four of these had partial checks, labelled in `scan_location`.
- I added one catalogued document myself: Jacob Baldijn's protest to the four English ships, 13 Sept 1681 (inv. 4018, scans 0162–0165).
- In all, 28 occasions were added; the record now has 188.
- None of the added documents names the dodo, the red hen or wild geese.
- Seven name wild animals or game, among them:
  - Hugo and Nieuhoff's ban of 1672 on killing deer, cows or goats "die int wilt loopen";
  - Hugo's letter to Goske of 1674, on "countless" deer and wild cattle;
  - Lamotius's letter to the Cape of 10 Nov 1690, on deer ruining the plantings.
- The 1677 Hasenberg letter names geese and ducks shipped from Batavia for breeding.

Not added:
- Gerrit Schuur's report (catalogue 20576), which concerns a voyage to Madagascar;
- journal and ledger pages not about Mauritius;
- a few further Baren papers of 1684, which are invoices and bills of lading.

**Game and feral cattle.** The added copies showed that the classification rule needed one clarification: game, and feral cattle caught or hunted, count as wild animals. Four occasions changed to "yes" on that basis: 1668, 1675 Hugo, 1704 Momber and 1707. A 1683 requisition for powder "for shooting game and fowl" is a bare mention of hunting and does not count. 96 of the 188 occasions now record wild animals.

## 5. The dodo with corrected ranges and the measured share

**Detection by document type.** Relative strengths on the corrected and enlarged record: day register 1.85, report 1.28, letter 0.97, other 0.90, declaration 0.84, resolutions 0.46.

**Wild-geese rate.** For 1638–1682 it falls from 0.202 to 0.141. The earlier rate counted kept geese, misread words, and documents that were not about Mauritius. The added documents also enlarge the denominator.

**Checks.**
- Geese: 1714 (1684–1758). This contains the 1698 statement that they were gone, but the interval is wide.
- Red hen: 1729 (1699–1759).

**Runs with the rate borrowed from geese.** Horizon 1800; b averaged over 0 and 1.

| Reading | Share of geese rate | Searches | Median | 95% interval | P(alive 10 y after last) |
|---|---|---|---|---|---|
| D (last 1662) | 1.0 | 77 | 1668 | 1663–1704 | 0.32 |
| D | 0.72 | 77 | 1670 | 1663–1739 | 0.43 |
| D | 0.25 (earlier assumption) | 77 | 1701 | 1664–1794 | 0.80 |
| E, mainland (last 1638) | 1.0 | 79 | 1651 | 1639–1682 | 0.58 |
| E, mainland | 0.72 | 79 | 1654 | 1639–1695 | 0.64 |

The stricter rule also requires a text-search hit for a wild control animal. It moves these medians by at most a year and the upper bounds by up to ten years (`results/document-model.txt`).

**Runs that estimate dodo detection from the record itself:**
- D, full record: 1665 (1663–1679).
- E, mainland: 1642 (1639–1666).
- Plain occasion model, with every document recording wild animals as a search (`results/dodo-occasions-results.json`): D 1669 (1663–1719), against OLE 1683 (1667–1762).

*Updated 8 Dec 2026* (`2026-12-08-dodo-red-hen-names.md`): with Hugo's letters of 1673 to Batavia read and a fault in the contested set fixed, the geese rate is 0.138; borrowed D is 1668 (1663–1704) at share 1 and 1670 (1663–1740) at 0.72; borrowed E 1651 (1639–1683) and 1654 (1639–1696); the plain occasion model gives D 1668 (1663–1716); the red hen check 1728 (1699–1759).

**What changes.** The early accounts give a dodo-to-geese share close to 1. On the corrected record, that places the dodo's end in the 1660s or 1670s. The upper bound lies between about 1704 (share 1) and 1739 (share 0.72). The first version of this note gave 1687–1697, but those figures rested on the inflated geese rate.

## Limits

- **Small unbiased sample.** Only Commelin's four lists and Gooyer's December 1638 letter name birds in accounts not chosen for the dodo. The 1:1 ratio rests mainly on accounts that are in the record because they mention the dodo. Those are not a fair sample of how often the dodo was named, but they are a fair test of whether geese were named alongside it.
- **Different kinds of text.** The early accounts are printed voyage journals. The post-1638 documents are VOC letters and registers written by residents. The share is carried from one kind of text to the other on the assumption that a writer who lists geese would also list the dodo if it were there. Gooyer's December 1638 circuit of the island (geese and field-hens, no dodo) is the first resident document in the series.
- **Dependent texts.** Some texts depend on others: Soeteboom 1648 repeats Commelin's wording, and Herbert and Cauche wrote years later.
- **Reading basis.** West-Zanen, Wassenaer and Altham were read only in excerpt. Four VOC items rest on machine text only.
- **Blindness of the recall readers.** Reader B kept working files in the scratchpad where the key was stored, so the blindness cannot be fully confirmed. Reader A's lead agent saw a few lines of the existing note on Hugo's 1673 letter before a separate subagent read those pages. A shared brief file was overwritten partway through; both versions gave the same rules.
- **The range check.**
  - In long documents, the readers confirmed the boundaries on the images. They read the animal mentions partly from the machine text, and checked each passage they reported on the image.
  - Wild and kept geese were told apart from context; one 1664 mention remains unclear.
  - The recall figures in section 1 were measured on pages, so they are not affected by the range corrections.
