# Dodo on Mauritius: observation-effort series, 1598–1710

Compiled 7 Dec 2026. Internal research record; not for the public site. Data: `research/extinction-pilot/sightings/dodo-occasions.json` (159 occasions, format of `sightings/occasions-schema.md`, with the extra keys listed in its `scope`).

## What was counted

An occasion is one documented opportunity to observe the island's animals: one voyage account, one ship call, or one VOC dispatch or document series written on Mauritius. Copies of the same letter in several inventories (Cape, Batavia and Amsterdam copies) are one occasion. A day register is one occasion even when it covers two calendar years; it is counted in its first year.

- 1598–1637: a compact list. It holds the voyage accounts already in the pilot (`sightings/dodo.json`, from Cheke & Parish 2020, Table A1, and the pilot ledger) and the VOC papers of 1609–1617 read for this pilot. It does not list every ship that watered at Mauritius in these years.
- 1638–1710: every VOC document from Mauritius found in the GLOBALISE catalogue and machine text, plus the non-VOC accounts in `dodo.json` and Cheke & Parish 2020 (Mundy, Cauche, the Dolphin, the Arnhem survivors, Marshall, Hoffmann, Harry, Lamotius's hunting records, Leguat).
- Not counted as occasions: 51 purely administrative items (requisitions, invoices, muster rolls, bills of lading, registers of papers sent). They are shown per year in the last column of the table. Letters sent to Mauritius from the Cape or Batavia and items about other places were also left out.

## Method

Database: GLOBALISE VOC catalogue and HTR machine text (`voc.sqlite`, opened read-only). Images: Nationaal Archief viewer and IIIF service, open access.

1. Catalogue selection. All catalogue rows dated 1595–1712 whose description matches `m[ao]u?rit[iu]` (500 rows). Many Mauritius letters are described without the island's name, so the catalogue was also searched for the commanders' and heads' names: Gooijer/Goijer, Adriaen van der Stel, van der Meersch, Por, de Jongh, Wreede/Wreeden, Hugo, Lamotius, Diodati/Deodati, Momber. After removing duplicates and non-Mauritius items, 265 documents remained.
2. Locating the scans. Folio numbers in the first lines of each HTR page were used as anchors, and the catalogue folios were converted to scan numbers by interpolation. Volumes with double foliation (the 1100-series inventories) and long registers were located by hand (25 documents). The JSON records for each source whether the scan range was checked or estimated.
3. Term search in the located scans (machine text, case-insensitive Python regular expressions, as run):
   - dodo names: `\bd[oa]d[oae]{1,2}[ar]{1,2}[sc]\w*|\bdod[ae]e?rs\w*|\bdodo\w*|\bdronten\b|walg?c?h?\s?vogel\w*|\bdod\s?eers\w*`
   - red hen: `ve[lt]+d?t?h?oen\w*|berg\s?hoen\w*|bos(ch)?\s?hoen\w*|wilde\s+hoen\w*`
   - geese, plural forms only, because `gans`/`gansch` is usually the adverb "wholly": `\bg[ae]n[sz]{1,2}en\b|\bgansse\b|\bganss\b|\bganz\b|\bgansz\b|\bganß\w*`
   - other birds: `\w*vogel\w*`, `gevogelt\w*`, `duij?ven`, `tortel`, `eendvogel`, `entvogel`, `eijnden`, `eenden`, `teeling`, `teijling`, `papega`, `flamin`, `reijger`, `spreeuw`, `raven`, `uijlen`, `hoender(s|en)`, `kiekens`, `snippen`
   - tortoises: `schi?l[dt]?\s?pad\w*` and variants
   - game and other animals: `harte?\s?beest`, `herten`, `hert`, `bocken`, `geijten`, `varc?kens?`, `verc?kens?`, `swijnen`, `honden`, `zeekoe`, `vleer\s?mui`, `rotten`, `ratten`, `katten`, `apen`, `koebeesten`, `wilde koe/beesten`, `kleijn vee`; generic `vee`, `jagen`, `jagers`
   - fish: `visch`, `vis`, `visschen`, `vissen`, `visser(s)`, `paling`, `kreeft`, `oesters`

   The dodo names were also searched through the whole corpus (all inventories and years, full-text index) with prefix queries including `dodaer*`, `dodaar*`, `dodeer*`, `dodders*`, `dronte*` and the `walg`/`walch`/`walghvogel` forms, to catch mentions outside the selected documents.
4. Every bird hit was read in context to remove false hits: ship names (Reijgersdaal, Craenvogel, Duijff), "eijnden" meaning ends, "struijsvogels" (ostriches at the Cape), "Vogelen des hemels", "vogelvrij", "raven" for "haven", "Spreeuws" as a surname.
5. Most bird passages had already been read from the images in earlier pilot files (cited in the JSON notes). The Gooyer letter of 20 Dec 1638 was read from the image for this report. The Lamotius letter of 7 Sep 1681, the 1682 attestations and the inv. 4008 papers rest on machine text only.
6. Classification. `recorded_fauna: yes` needs at least one specific animal (a game species, tortoises, rats, cats, fish or birds). Documents whose only animal words are the generic `vee` ("livestock") or `jagen` ("hunting") count as `no`. Documents in inventories missing from the machine-text corpus (1295, 1684, 4022) are `unknown` unless a copy elsewhere could be read. For the dodo, `target` is `not_mentioned` unless the document uses a dodo name.

## Pattern after 1662

| Period | Occasions | Recording fauna | Naming any wild bird | Dodo name | Red hen | Geese |
|---|---|---|---|---|---|---|
| 1638–1658 | 20 | 16 | 4 | 2 | 3 | 1 |
| 1662 | 1 | 1 | 1 | 1 | 1 | 0 |
| 1663–1669 | 12 | 11 | 2 | 2 | 2 | 1 |
| 1670–1679 | 35 | 26 | 5 | 2 | 1 | 2 |
| 1680–1689 | 29 | 19 | 4 | 2 | 0 | 2 |
| 1690–1699 | 17 | 11 | 2 | 0 | 1 | 1 |
| 1700–1710 | 24 | 14 | 0 | 0 | 0 | 0 |

"Dodo name" counts any use of a dodo name (dodaers, dodo, toddärsche and so on), whatever bird it refers to. After 1662 every such use comes from a non-VOC account or a report written for a reader outside the island (Marshall 1668, Pretorius c. 1669, Hoffmann 1673–75, Hugo's relay of Simon 1674, Harry 1681, Lamotius's hunting records 1685–88). None of these describes a dodo. Pretorius, Marshall and Hoffmann describe the red hen under the name.

The number of fauna-recording documents stays at roughly 10–26 per decade from 1663 to 1710. Wild birds are named in 2–5 occasions per decade from 1663 to 1699, and in none from 1700 to 1710. The VOC documents that name wild birds after 1662 are Pretorius (c. 1669), Hugo 30 Nov 1673, Hugo's extract of Jan 1674, the Lamotius register of 1677–78, Hugo's council letter of 23 May 1677 (unnamed "small birds"), Lamotius 7 Sep 1681, the attestations of 1682, and Diodati 10 Feb 1698. Apart from Pretorius and Hugo's relay of Simon, none names a dodo or a red hen.

## Per-year table, 1598–1710

Years 1598–1637 with no occasion are omitted from the table; they are listed below. "Naming any wild bird" counts occasions with at least one named wild bird of any kind. Geese were not checked in the published accounts before 1638 (shown as 0). "Admin. items" are the administrative documents left out of the count, by catalogue year.

| Year | Occasions | of which VOC | Recording fauna | Fauna unknown | Naming any wild bird | Dodo name | Red hen | Geese | Admin. items not counted |
|---|---|---|---|---|---|---|---|---|---|
| 1598 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |  |
| 1601 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |  |
| 1602 | 2 | 0 | 2 | 0 | 2 | 2 | 1 | 0 |  |
| 1606 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 |  |
| 1607 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 |  |
| 1609 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1610 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1611 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |  |
| 1615 | 2 | 2 | 1 | 0 | 1 | 1 | 0 | 0 |  |
| 1616 | 2 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |  |
| 1617 | 2 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |  |
| 1625 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |  |
| 1628 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 |  |
| 1629 | 2 | 1 | 2 | 0 | 2 | 2 | 2 | 0 |  |
| 1632 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |  |
| 1638 | 5 | 3 | 4 | 0 | 3 | 1 | 3 | 1 | 2 |
| 1639 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1640 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1641 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1642 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1643 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1644 | 4 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |  |
| 1645 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1646 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1647 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |
| 1648 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1649 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1650 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1651 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1652 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1653 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1654 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1655 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1656 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1657 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1658 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1659 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1660 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1661 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1662 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |  |
| 1663 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1664 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1665 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1666 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1667 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |  |
| 1668 | 4 | 3 | 3 | 0 | 1 | 1 | 1 | 0 |  |
| 1669 | 2 | 2 | 2 | 0 | 1 | 1 | 1 | 1 |  |
| 1670 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1671 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |  |
| 1672 | 3 | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 2 |
| 1673 | 5 | 4 | 4 | 1 | 2 | 1 | 1 | 1 | 3 |
| 1674 | 3 | 3 | 3 | 0 | 1 | 1 | 0 | 0 | 1 |
| 1675 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1676 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1677 | 6 | 6 | 5 | 0 | 2 | 0 | 0 | 1 | 3 |
| 1678 | 5 | 5 | 4 | 0 | 0 | 0 | 0 | 0 | 5 |
| 1679 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1680 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1681 | 5 | 4 | 5 | 0 | 2 | 1 | 0 | 1 |  |
| 1682 | 4 | 4 | 2 | 0 | 1 | 0 | 0 | 1 | 3 |
| 1683 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |  |
| 1684 | 7 | 7 | 4 | 1 | 0 | 0 | 0 | 0 | 4 |
| 1685 | 2 | 1 | 2 | 0 | 1 | 1 | 0 | 0 | 1 |
| 1686 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |  |
| 1687 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1688 | 4 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1689 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1690 | 4 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 3 |
| 1691 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1692 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1693 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |  |
| 1694 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1695 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1696 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1697 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 4 |
| 1698 | 2 | 2 | 1 | 0 | 1 | 0 | 0 | 1 |  |
| 1699 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1700 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1701 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 1702 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1703 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 3 |
| 1704 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1705 | 4 | 4 | 1 | 2 | 0 | 0 | 0 | 0 |  |
| 1706 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |  |
| 1707 | 4 | 4 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1708 | 3 | 3 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1709 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |
| 1710 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |

## Years with no occasion

- 1598–1637 (compact list only): 1599, 1600, 1603–1605, 1608, 1612–1614, 1618–1624, 1626, 1627, 1630, 1631, 1633–1637. These gaps reflect the compact list. Many VOC ships called in these years whose papers were not searched.
- 1638–1710: 1640, 1642, 1643, 1645, 1648, 1649, 1656, 1663, 1700. No non-administrative document from Mauritius was found for these years. 1655 and 1689 have only administrative items (a muster roll and requisitions).
- Abandonment: 1658–1664, except the Arnhem survivors of 1662. Their accounts are the only record of those years. The second settlement begins with the Waterhoen journal of 1664–65. The island was abandoned by the VOC in 1710.

## New mentions found

No new dodo mention was found. A corpus-wide search for dodo names found only records already in the pilot: 't Wapen van Amsterdam 1615 (inv. 1059), Le Febvre 1629 (inv. 1095, scan 0922), the Deshima registers of 1647 (inv. 1164 scan 0738, inv. 1165 scan 0143), Pretorius (inv. 4005, scan 0603) and Hugo's extract of 1674 (inv. 4011, scan 0411).

Two bird records were found that are not in the literature read for this pilot:

1. **Cornelis Gooyer to the Amsterdam directors, 20 Dec 1638** (inv. 1128, fol. 251–252, scans 0359–0361; the passage is on scan 0360, underlined, with "Nota" in the margin). Read from the image:
   > den 3 dito ginck selve in persoon met den opper en onder stuerman / en onder coopman vande fluijt de roch nevens 14 man met het / iacht onder seijl om het aijlant rontom te gaen besichtigen / twelck wij over al vol vees vonden soo van bocken varkens[?] / koebeesten ganss velthoenderen eenden duijuen als ander vees / en over al vis rijck

   Translation (Claude): "On the 3rd [November 1638] I went in person, with the upper and under mate and the under-merchant of the flute de Roch and 14 men, with the yacht under sail to inspect the island all round. We found it everywhere full of game: bucks, pigs, cattle, geese, field-hens, ducks, doves and other game, and everywhere rich in fish."

   What the source says: geese, "velthoenderen", ducks and doves were present along the coast in November 1638, and no dodo is named. Inference: "velthoenderen" is the usual Dutch name of the red hen before the 1660s, so this is probably the red hen. Feral domestic fowl cannot be ruled out, because chickens had been left on the island earlier (Pitot 1905). Pitot (c. pp. 72–74) paraphrases the circumnavigation but not this sentence. Cheke & Parish 2020 state that no faunal lists including birds are known for the first settlement (1638–1658). If that is right, this is the only one, and it lists birds without the dodo. It is one sentence listing game, not a survey, so the dodo's absence from it is weak evidence.
2. **Lamotius and council to the XVII, 7 Sep 1681** (inv. 4016, scans 0412–0417; passage on scan 0416). Machine text only, not checked on the image: the English ships of 1681 took "meer dan 200 zee Schild-padden ... behalven de Land-Schild-padden, en de menigte gansen, Teelingen, &:a". This is the visit at which Benjamin Harry wrote of "dodos". The VOC letter names geese and teal but no dodo or red hen. The attestations of 1682 on the same ships (inv. 4018, scan 0158, machine text) give the same list.

Also added from a page check: inv. 4008 (catalogue item 171147, "verscheijde Mauritius papieren") holds Wreede's letters of late 1671, a Mauritius day register from late 1671 to autumn 1672, and letters of 1672 written after Wreede's death. The catalogue selection had first excluded this item. The machine text names deer, pigs, goats, tortoises and rats, and birds only as "rotten en vogelen" eating the crops. It names no dodo, red hen or geese. Wreede's letter of 14 Dec 1671 says that hens and ducks breed well and that geese would too "if we were supplied with some". These are domestic birds.

## Source statements and inferences

- Source statements: the quoted passages above. The bird names in `wild_birds` are given as written. Hugo's 1674 report that no current resident had seen a dodo, and Diodati's 1698 statement that wild geese were no longer to be found, are the writers' own claims.
- Inferences: that "velthoenderen" means the red hen; that "gansen" means the Mauritius sheldgoose and "teelingen" the Mauritius duck; and that a fauna-recording document which does not name the dodo is informative silence. Most VOC letters record animals only as food (game, tortoises, fish) or as pests (rats). Their silence on the dodo is weaker evidence than silence in a description of the island. The descriptions in this series are Pretorius c. 1669, Lamotius 1690 (inv. 1500 and 4028: game only, no birds) and, in part, Hugo 1673.
- `recorded_fauna` for most VOC occasions rests on machine text. HTR errors can hide a word ("Gansen" was read "mansen" in the 1698 letter) or create one. A `no` therefore means no animal word was found in the machine text of the located scans. It does not mean the page was read.

## Limits

- Inventories 1295, 1684 and 4022 are not in the machine-text corpus. The affected documents include the Batavia and XVII copies of Hugo's letters of 1673 (inv. 1295), Lamotius's letter of 24 Jan 1686 and other 1685–86 items (inv. 4022), and Momber's reports of 1705 (inv. 1684). Six occasions are `unknown`. The Cheke & Parish baseline says Hugo used "dodaers" in 1673. That use was not found in the 1673 documents that could be searched and may be in inv. 1295.
- Scan ranges of most documents are estimated from folio numbers and may be off by one or two scans. Documents located wrongly could have hits missed or wrongly assigned.
- Lamotius's hunting records of 1685–88 are in the Cape Archives (C 2238), not the VOC series. They are counted from Cheke & Parish 2020 and Sleigh 2000 and were not read.
- 1598–1637 is not complete. Only the pilot's records and the 1609–1617 VOC papers checked for the pilot are included. Most early ship journals and letters were not searched.
- Non-VOC accounts (Marshall, Hoffmann, Harry, Leguat and others) were taken from Cheke & Parish 2020 and the pilot. They were not reread, and geese in them were not checked.
- Grouping into occasions involves judgement. Letters of different dates in one year are separate occasions; enclosures sent with a letter are usually merged with it.
- The 1647 Deshima record is counted in 1647, but the bird was seen in Japan, not on Mauritius.
