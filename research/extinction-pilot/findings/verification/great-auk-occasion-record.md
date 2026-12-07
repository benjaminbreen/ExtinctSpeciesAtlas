# Great auk occasion record, 1780–1860: sources and notes

Internal research note, 7 December 2026. Companion data: `research/extinction-pilot/sightings/great-auk-occasions.json` (106 occasions, in the format of `occasions-schema.md`, with two added fields, `region` and `landed`).

The record is meant for extinction-date estimators that use observation effort. A visit that looked and found nothing is entered on the same footing as a find. A landing failure is entered, but marked `landed: false`, because it was not a search of the rock.

How the work was divided:
- I read the Icelandic sources directly.
- The Scottish, Faroese, Irish, western Atlantic, Greenland and Norwegian entries were compiled by two research subagents from the sources listed below. I checked them for consistency with Newton 1861 and Grieve 1885, but did not re-read them page by page.

## Sources read

Icelandic core, read in full or in the relevant sections:

- Newton, A. 1861. "Abstract of Mr. J. Wolley's researches in Iceland respecting the Gare-fowl or Great Auk." *Ibis* 3: 374–399. https://archive.org/details/ibis03brit (pp. 374–399, leaves 422–447). Also Reinhardt, *Ibis* 3: 15, on Disko 1821.
- Newton, A. (ed.) 1905–07. *Ootheca Wolleyana* vol. 2, pts 3–4, *Alca impennis*, pp. 364–382. https://archive.org/details/oothecawolleyana02wollfo. The egg histories here add the 1835, 1840 and 1841 Eldey dates.
- Newton, A. 1865. "The Gare-fowl and its historians." *Natural History Review* 5: 467–488. https://archive.org/details/naturalhistoryre65belf. Read pp. 469–487.
- Steenstrup, J. 1856. "Et Bidrag til Geirfuglens ... Naturhistorie." *Videnskabelige Meddelelser* for 1855, pp. 33–116. https://archive.org/details/mobot31753002559539. Read pp. 42, 63–65, 73–87, 94–95.
- Faber, F. 1822. *Prodromus der isländischen Ornithologie*, pp. 48–49. https://archive.org/details/10307137bsb
- Faber, F. 1827. *Isis von Oken* 1827, *Alca impennis* section, pp. 682–688, including the narrative of the 1821 voyage. https://archive.org/details/isisvonoken1827oken. This is the fuller account Newton had not seen; he cites it as "p. 633".
- Preyer, W. 1862. "Ueber Plautus impennis." *Journal für Ornithologie* 10: 110–124, 337–356. https://archive.org/details/journalfrornith101862deut. Read pp. 337–352; the Icelandic chronology is on pp. 344–350.
- Grieve, S. 1885. *The Great Auk, or Garefowl.* https://archive.org/details/cihm_06624. Read pp. 4–30 (distribution and habitats), p. 69 n., p. 97 (Blasius's yearly skin totals) and pp. 140–141.

Read by the subagents (full list and page links are in the JSON `sources`):

- Thomas, J. E. et al. 2019. *eLife* 8: e47509, with supplementary files. Read via https://api.elifesciences.org/articles/47509.
- Lucas, F. A. 1890, *Rep. U.S. Nat. Mus. for 1888*, pp. 493–529. Read from https://archive.org/details/cihm_29439, because the Smithsonian PDF was unavailable.
- Cartwright, *Journal* (1792), vols. 1–3.
- Jukes 1842; Bonnycastle 1842; Anspach 1819; Wilson 1866; Allen, *American Naturalist* 1876.
- Audubon, *Ornithological Biography* iv (1838) and *Audubon and his Journals* (1897).
- Bryant, *Proc. Boston Soc. Nat. Hist.* 8 (1861).
- Holbøll, *Naturhist. Tidsskr.* 4 (1843).
- Gurney, *Zoologist* 1872.
- Montagu, *Supplement* (1813); Latham x (1824); Fleming, *Edinburgh Phil. J.* 9–10 (1823–24) and *History of British Animals* (1828).
- Low, *Fauna Orcadensis* (1813); Dunn (1837).
- Atkinson (1838); J. MacGillivray (1842); W. MacGillivray, *History of British Birds* v (1852); Wilson, *Voyage* (1842); Milner, *Zoologist* 1848.
- Macculloch (1819); Buchanan (1793); Kennedy (1866) for J. MacDonald's journal.
- N. Mackenzie, ed. J. B. Mackenzie, *Ann. Scot. Nat. Hist.* 1905.
- Dixon, *Ibis* 1885; Harvie-Brown & Buckley (1888).
- Gray, *Birds of the West of Scotland* (1871).
- Mohr (1786); Landt (English translation 1810); Wolley in Jardine, *Contributions to Ornithology* 1850; Feilden, *Zoologist* 1872.
- Thompson, *Natural History of Ireland: Birds* iii (1851) and *PZS* 1835.

## Sources not read

- Fuller, E. 1999. *The Great Auk.* No open copy. Also not read: Gaskell 2000, and Montevecchi & Kirk 1996.
- Bengtson, S.-A. 1984. *Auk* 101: 1–12. The USF Digital Commons PDF is behind a Cloudflare challenge (403).
- Wolley's manuscript "Gare-fowl Books" (Cambridge). Known only through Newton 1861 and *Ootheca Wolleyana*.
- Reinhardt 1839, Kröyer's *Naturhist. Tidsskr.* 2: 533–535 (Icelandic captures 1823–1831). Known through Steenstrup, Newton and Preyer.
- Kjærbølling, *Naumannia* 1857 (the 1857 eggs claim); *Flyveposten* no. 273 (1860); Rasch, *Nyt Magazin* 1838.
- Icelandic periodicals on timarit.is. The search page returned a security check (HTTP 403), so I could not search them.
- Graba, *Reise nach Färö* (1830); Landt's Danish original (1800); Baikie & Heddle (1848); L. Maclean (1838); W. MacGillivray (1830); J. MacDonald (1811); Sampson (1802). None was on the Internet Archive. Google Books returned 429 and HathiTrust and BHL returned Cloudflare challenges.
- Aaron Thomas's Newfoundland journal (1794; edited 1968); the Bishop of Newfoundland's letter (*Trans. N.S. Inst.* 1 pt 3); the *Gloucester Telegraph*, 7 Aug 1839. The last is known through Lucas.
- R. Brown, *PZS* 1868; Hayes 1871 (the Disko reports).

## Icelandic expeditions and site visits, 1800–1860

"Landed" means someone set foot on the rock. Counts are as the sources give them.

| Year | Place | Party | Landed? | Great auks | Source |
|---|---|---|---|---|---|
| c.1801 | Vestmannaeyjar bird-cliff | local fowler | yes | 1 taken on egg | Faber 1827 p. 682 |
| 1808 (24 Jul–8 Aug) | Geirfuglasker, Reykjanes | privateer *Salamine* | yes | "many" killed, eggs and young trodden | Newton pp. 384–385 |
| 1813 (about 22 Jul) | Geirfuglasker or Geirfugladrangur | Faroese schooner *Færoe* | yes | 24 on board plus salted plus left dead; Faber about 20; Wolley 50–60 | Newton p. 385; Faber 1827 p. 682 |
| 1819? | Reykjanes skerries | French vessel (rumour) | unknown | unknown | Newton p. 387 |
| 1821 (Jul–Aug) | Geirfuglasker, Vestmannaeyjar | islanders, yearly fulmar trip | yes | none; "they ... never see this auk" | Faber 1827 p. 682 |
| 1821 (29 Jun–2 Jul) | Geirfugladrangur and Geirfuglasker proper; Eldey passed | Faber, Count Raben, Mörck, cutter *Villingar* | yes (Raben) | none; "saw every bird" | Faber 1827 p. 687; Faber 1822 p. 49; Newton p. 387 |
| 1830 (voyage 1) | Eldey | Brandur Guðmundsson | yes | 12–13 or 8 (Newton does not say which voyage) | Newton p. 389 |
| 1830 (voyage 2) | Eldey | Brandur Guðmundsson; 4 went up | yes | the other figure | Newton p. 389 |
| 1830s, before 1839 | Geirfuglasker "off Eldey" | decked vessel | unknown | "came to little" | Sivertsen 1839, in Steenstrup p. 79 n. |
| 1831 | Eldey | Brandur Guðmundsson | yes | 24 (Reinhardt: 20) | Newton p. 389 |
| 1833 | Eldey (Preyer: "Karlsklippe") | fishermen | yes | Newton about 13; Preyer 3 and 1 egg | Newton p. 389; Preyer p. 348 |
| 1834 | Eldey (Preyer: nothing on Karl) | merchant's boat | yes | 9 and 8 eggs | Newton p. 389; Preyer p. 348 |
| 1835 | Eldey (inferred) | — | inferred | eggs reached Brandt, sold 6 Sept 1835 | *Ootheca* pp. 366–367 |
| 1835–1839 | Eldey and Karl | boats from Reykjavík, yearly | not stated | "no trace", then voyages given up (contested) | Preyer p. 349 |
| 1840 | Eldey (inferred) | — | inferred | egg; Blasius 3 skins for 1840 | *Ootheca* p. 376; Grieve p. 97 |
| 1841 | Eldey | Stefán Sveinsson; Kirkjuvogur men did not go | yes | 2 and 1 egg | *Ootheca* p. 375; Newton p. 390 |
| c.1842–43 | "NE Iceland" (false; probably Eldey) | unknown | unknown | 2 and 2 eggs (Mechlenburg) | Newton pp. 392–393 |
| 1844 (2–5 Jun) | Eldey | Vilhjálmur Hákonarson, 14 men; 3 landed | yes | 2 seen, 2 killed; broken egg left | Newton pp. 390–392 |
| 1846 | Eldey | Vilhjálmur and party | probably | none found | Newton pp. 393–394 |
| 1858 (21 May–14 Jul) | Eldey and Geirfugladrangur (intended) | Wolley and Newton | no: "not a single opportunity" | — | Newton p. 394 |
| 1858 (June) | eastern Geirfuglasker (Hvalbakur) | Eiríkur Magnússon | no: rowed round | none seen | Newton pp. 378–379 |
| 1858 (reported) | Geirfuglasker, Vestmannaeyjar | islanders, yearly | yes | none "now"; young bird some 15 years before | Newton p. 379 |
| 1859 | — | — | no voyage attempted | — | Newton p. 394 |
| 1860 (13 Jun) | Eldey | Vilhjálmur | yes | "no trace"; outer rock not reached | Newton p. 394 |

Undated: Newton (p. 392) says that "several other expeditions" to Eldey took place between 1830 and 1844 "but I cannot at present give either the dates or the results". Estimates of the total killed on Eldey in 1830–44:
- Newton: about 60 (60–87 if all stories are believed).
- Siemsen: 21 birds and 9 eggs.
- Blasius (Grieve p. 97): 51–70 skins for 1830–40, plus the two of 1844.

Captures away from the skerries 1800–1844:
- Selvogur, c.1802–04.
- Hellisknípa, 1808–10 (2 birds), a third a few years later, and July 1821 (2 birds).
- Látrabjarg 1814: 7 killed, 8 seen.
- South Iceland 1818: unconfirmed.
- Eyrarbakki 1823: 2. Newton thinks these are the 1821 skins.
- A skin of 1828.
- Grímsey c.1831: 20 (contested).
- 1832: 3 skins (Preyer only).

Geirfugladrangur: no one is recorded landing on it after 1821. Preyer (p. 349) says it had not been visited since 1831. It was never searched in the period, and Newton (1861, 1865) kept it as the one place a remnant might survive.

## Funk Island and the western Atlantic

Breeding sites:
- 1785: Cartwright reports a Fogo boat "laden with birds, chiefly penguins" from Funk Island, "now the only island they have left to breed upon" (vol. 3, p. 55).
- 1783: Cartwright set course for Funk Island but did not see it.
- No naturalist recorded a living bird at any western breeding site between 1785 and 1860.

When the Funk Island killing ended. The sources do not agree:
- Stuvitz, on Funk Island in 1841, estimated from the soil that the heavy slaughter was 40–50 years past, i.e. c.1791–1801. Steenstrup thought this "far too recent".
- Anspach 1819: "now utterly extinct" on the coast.
- Bonnycastle 1842: a Banks sea-mark "not fifty years ago".
- Jukes 1840, passing Cape Freels: "none have been seen for many years".
- Carroll, through Allen 1876: feather hunting 45–50 years before 1876 (c.1826–31), then extermination. This is the latest dating and conflicts with the others.
- Lucas 1890 gives no end date. He does not mention Aaron Thomas, and he misdates Stuvitz to 1844 on pp. 509–510.

Visits that found nothing, or recorded birds without the great auk:
- Stuvitz on Funk Island, 1841: bones and pounds only.
- Audubon, 1833: could not land on the Bird Rocks; his journal is silent on the great auk.
- Bryant, 1860: landed on the Bird Rocks; his breeding list has no great auk.

Relayed and contested reports:
- Audubon's fishermen (1833): breeding on a low island SE of Newfoundland. Newton 1865 identifies it with the Virgin Rocks.
- Drummond-Hay, Grand Banks, December 1852.
- Trinity Bay, 1853: a dead bird.

## Scotland, Faroe and Ireland

St Kilda:
- The last accepted capture is the Maclellan bird of 1821. Fleming (*Edinburgh Phil. J.* 10: 96–97) saw it alive, and Grieve fixes the year as 1821 against Fleming's later "1822".
- The c.1840 Stac an Armin bird was killed as a witch. It is known only from Henry Evans's interviews of the 1880s, printed by Harvie-Brown & Buckley (1888, p. 159). Dixon (1885) thought it a great northern diver. Grieve 1885 does not mention it.
- Testimony in the 1830s–40s conflicts:
  - M'Neill (before 1830): the bird occurred every two or three years.
  - J. MacGillivray (1840): islanders said it was "of not unfrequent occurrence"; three or four had been procured in living memory.
  - N. Mackenzie (resident 1829–43, recalled by his son in 1905): no living native had seen it.
- Naturalists' visits that list birds without it: Milner 1847; Maclean 1838, read only through Gray. Atkinson 1831 lists the name without comment.

Orkney and Shetland:
- Papa Westray, 1812 (Bullock): female killed before he arrived; male chased, then killed later. Montagu's 1813 Supplement calls it Bullock's "late tour"; Latham gives 1813.
- Dunn (1831–35) was told none had been seen since then, and found no one in Shetland who knew the bird.
- Fair Isle, June 1798: one seen (Baikie & Heddle, through Gray).

Skye, c.1840 or 1844: two shot. Grieve doubts both the date and the identification.

Faroe:
- c.1799: one seen (Joensen, told to Wolley in 1849).
- 1 July 1808: one captured on Stóra Dímun (oral testimony of 1872, through Feilden).
- An undated bird killed on its egg at Vestmanna.
- Graba (1828) and Wolley (1849) searched and inquired, and found the bird all but unknown.

Ireland:
- Waterford, May 1834: one taken alive, plus a second not kept.
- Castle Freke: undated, before 1844.
- Belfast Bay, 23 Sept 1845: two seen (contested).

## Claims after 1844

| Date | Place | Evidence | Who doubted it |
|---|---|---|---|
| 1845 or 1846 | Vestmannaeyjar harbour | Preyer p. 349, from Siemsen: an old bird shot | Only source; Newton (1865 pp. 477–478) gives Preyer's Reykjavík information little credence |
| 23 Sept 1845 | Belfast Bay | Thompson 1851 iii.239: two seen by the wildfowler H. Bell | Grieve p. 7 rejects all post-1844 reports; Thompson and Newton 1865 were inclined to accept it |
| 1848 | Vardø, Norway | Brodtkorb shot "a large diving-bird" | Newton 1861 p. 377 (bill narrow and pointed); Steenstrup 1885: "Certainly not a Garefowl"; Wolley searched the colony in 1855 and saw none |
| Dec 1852 | Grand Banks, at sea | Drummond-Hay saw one from a steamer (Newton 1861 p. 397) | Grieve p. 7. Thomas et al. 2019 and BirdLife use 1852 as the last sighting while noting doubt |
| 1853 | Trinity Bay | dead bird picked up (MacGregor letter 1854) | Newton could get no further information; no specimen; Grieve p. 7 |
| 1857 | SW Iceland skerries | Kjærbølling, *Naumannia*: 4 eggs found | Preyer: "not confirmed" |
| 1859 | Godhavn, Disko | Propert shot one in winter (R. Brown via Gurney 1872) | Brown: Propert told "wonderful tales"; no specimen |
| 1860 | Icelandic skerry | *Flyveposten*: 2 eggs sold in England | Newton 1861 p. 394: "utterly false" |
| after 1844 | Icelandic seas | Newton 1865 p. 486: "rumours, which are more than vague" | Unspecified |

Outside the period, not entered: St Augustin, Labrador, 1870 (Deane 1872; doubted by Lucas); Whale-fish Islands c.1867 (Hayes). Undated, not entered: a Sukkertoppen sighting (doubted by Holbøll himself) and Audubon's Havell bird.

## Where Newton, Grieve, Preyer and Thomas et al. 2019 disagree

- **Last sighting.**
  - Newton 1861: the 1844 birds are "the last Gare-fowls known to have occurred in Iceland". He still treats 1852 and 1853 as possible.
  - Newton 1865: he hopes a colony survives on Geirfugladrangur or the Virgin Rocks.
  - Grieve 1885: "almost certain that all reported observations of the Great Auk since 1844 are mistakes" (p. 7), yet he dates the end "1844, or possibly 1845" (p. 8, citing Thompson).
  - Thomas et al. 2019 accept "no confirmed sightings ... later than 1852" from BirdLife and Fuller, list Vardø 1848 and 1852 as uncertain, and omit Trinity Bay 1853.
- **Preyer against Newton on 1833–1846.**
  - Preyer's informant was Siemsen, whom Newton calls inaccurate. Preyer's account differs on several points:
    - the Karl rock as a site;
    - only three birds in 1833;
    - fruitless yearly searches in 1835–39;
    - two birds from Karl in 1843 (probably the 1844 birds misdated);
    - a bird shot at Vestmannaeyjar in 1845/46.
  - Newton (1865 pp. 477–478) rejects the Karl rock and the Reykjavík information generally.
  - The *Ootheca* egg histories (1835, 1840, 1841) contradict Preyer's 1835–39 "no trace".
- **The 1813 count.** Newton (24 plus salted), Faber (about 20), Löbner via Steenstrup ("twenty-odd") and Wolley 1850 ("fifty or sixty") differ. Which rock it was is uncertain.
- **The 1844 kill.** Steenstrup says "shot"; Newton's informants say the birds were caught by hand and strangled. Steenstrup calls them male and female.
- **Funk Island end date.** Stuvitz c.1791–1801; Carroll c.1826–31. Grieve and Newton give no year. Lucas also gives no year and misdates Stuvitz.
- **Thomas et al. 2019.** They did not compile historical hunting records. Their PVA harvest rates are percentages of a hypothetical 2 or 6 million birds. The historical data they cite are secondary (Bengtson, Fuller, Gaskell, Grieve), so they offer no independent cross-check on the occasion counts. Their sample table lists an NHMD bird "Iceland – Killed 1821" and a Greenland bird "Killed 1815". This bears on the doubted Disko 1821 record.
- **Disko 1821.** Reinhardt (*Ibis* 1861 p. 15) accepts it. Newton suspects it is the 1815 Fiskenæsset bird.

## What the sources state and what I infer

Stated in the sources:
- The last birds known to have been killed on a breeding rock were the two taken on Eldey in early June 1844.
- Eldey was landed on and searched without result in 1846 and on 13 June 1860.
- No one landed on Geirfugladrangur after 1821.
- Searches and inquiries that found nothing after 1844:
  - Eldey: 1846, 1860.
  - Eastern Geirfuglasker: 1858, inspected from a boat.
  - Westman Islands: regular visits.
  - Faroe: Wolley 1849.
  - Vardø: Wolley 1855.
  - Bird Rocks: Bryant 1860, a silence rather than a stated absence.
  - Greenland waters: M'Clintock and Young 1860.

My inferences:
- **Counts for 1830–1860.**
  - Finds certain or probable: 14 occasions. Of these:
    - 10 are Icelandic skerry occasions: Eldey 1830 (two voyages), 1831, 1833, 1834, 1835, 1840, 1841, c.1842–43 and 1844. The 1835 and 1840 entries are inferred from egg histories.
    - 1 is the 1832 Reykjavík skins.
    - 3 are Irish strandings and captures (Waterford ×2 in 1834, and the undated Castle Freke bird).
  - Contested occasions: 19.
  - Occasions with a stated absence or an informative silence: 20.
  - Landings or explicit searches of a breeding rock that found nothing after 1844: Eldey 1846 and 1860. The 1858 eastern-skerry inspection did not land.
  - Non-landings or zero-effort years: 1858 at Kirkjuvogur and 1859.
- **Estimator inputs.** Effort on the last Icelandic rock after 1844 is thin: two landings in sixteen years, and none on the outer rock. An estimator should treat 1847–1859 as largely unobserved at the site, not as repeated absences.
- **Search effort.** Inquiry-based effort (Proctor, Steenstrup, Wolley, Rae, Holbøll) is spread widely but did not land on the critical rocks.
- **Duplicates.** The 1823 Eyrarbakki entry may duplicate July 1821 Hellisknípa. The MacQueen boat story probably duplicates the 1821 St Kilda capture. The Gourock bird may be the escaped 1821 bird. These are flagged in the notes; drop them in sensitivity runs.
