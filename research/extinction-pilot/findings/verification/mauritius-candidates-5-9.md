# Mauritius leads 5–9: scan checks and literature checks

Checked 2026-12-05 against Nationaal Archief page images (VOC, 1.04.02). Internal research record; not for the public site.

Leads checked: candidates 5–9 in `research/extinction-pilot/findings/2026-09-30-mauritius-embedding-run.md`.

Method: page images were downloaded from the Nationaal Archief IIIF server at 2,400 px width and saved under `research/extinction-pilot/data/raw/mauritius-verification/<inv>/` (Git-ignored). Full-resolution IIIF regions of difficult lines are in `crops/`. Each passage was transcribed from the image before the GLOBALISE machine text was opened (`globalise-drugs/data/voc.sqlite`, table `pages`). The machine text was then compared and every disputed word checked again on the image. Where the comparison changed my reading, the change is listed under "Differences from machine text".

Image URLs follow the pattern `<IIIF base>/full/2400,/0/default.jpg`. sha256 values are of the 2,400 px files.

Transcription conventions: original spelling; `[?]` after an uncertain word; `[...]` for an illegible word; `[struck: ...]` for a deletion; `[interlined: ...]` for an insertion. Numbers are given as written. Ellipses `...` mark text I did not transcribe.

All translations are machine translations by Claude Opus, unchecked by a historian.

Literature read for every candidate: Pitot, *T'Eylandt Mauritius: esquisses historiques (1598–1710)* (Port Louis, 1905), Internet Archive OCR (`data/raw/scholarship/pitot/`), chapters on 1638–1658, Wreede 1669–72, Col 1672, Hugo 1673–77 and Lamotius 1677–92, read in the passages found by keyword and the surrounding pages. Pitot's printed page headers are often garbled in the OCR; page numbers marked "inferred" were counted from the nearest legible headers. Also searched: Leibbrandt, *Journal 1662–1670* (`leibbrandt/j1662.txt`); Cheke & Parish, "The Dodo and the Red Hen", *Quaternary* 3 (2020), art. 4 (`cheke_parish_2020.pdf`); F. J. Pretorius's two *Historia* articles (`historia_2626.txt`, `historia_3093.txt`); J. C. Parish, *The Dodo and the Solitaire* (2013), from the local PDF. Two open web searches returned nothing relevant. I did not try Google Books for Cheke & Hume 2008 again, because it returned a CAPTCHA in the earlier session.

## Summary

| Lead | Document | Scan check | Literature verdict |
|---|---|---|---|
| 5a | Wreede to Batavia, 14 Dec 1671 (Cape copy), inv. 4008 scan 0845 | Confirmed: a proposal to move land tortoises from "vijff eijlanden" because pigs eat the eggs | Known and cited: Pitot p. 126, from "Correspondance de Wreeden, 14 Décembre 1671" |
| 5b | Hugo's verbael, Jan–Apr 1673 (copy), inv. 4010 scans 0931–0933 | Confirmed, with corrections. The lead runs together two documents | Known: Pitot pp. 133–134 quotes the 0931 passage in French; Focke Jansz's fat-rendering is in Pitot p. 144 from a different source |
| 6 | Mauritius council to Batavia, 23 May 1677 (copy), inv. 1330 scans 0756–0757 | Confirmed. "Thousands" most probably refers to cats, but the grammar allows rats | Not found in the literature read. It bears on Cheke & Parish 2020, p. 7, "feral cats introduced around 1680" |
| 7 | Wreede's day register, 16–17 Feb 1670, inv. 4006 scan 1054 | Confirmed, with corrections: "honderden ... duysenden" on one islet, shells of recently killed tortoises, French or English suspected | Not found in the literature read |
| 8 | Lamotius council resolution 19 Oct 1681 and placard 15 Nov 1681; Baldin–Hermansz inspection report, 20–27 Oct 1681 (copies), inv. 4018 scans 0109–0115, 0140–0142 | Placard and resolution confirmed. The lead's "on their backs in groups of 10–20" is wrong as worded | Partly known: Pitot pp. 219–221 has the 1681 English ships and the damage to palms; the placard, the inspection report and the turtle and tortoise details were not found |
| 9 | Maximiliaan de Jongh to Batavia, 22 May 1654, inv. 1203 scan 1192 | Confirmed | Known: Pitot p. 114 in paraphrase ("les tortues avaient à peu près disparu") |

---

## Candidate 5a. Wreede's letter of 14 December 1671 (inv. 4008, scan 0845)

### Source and scans

- Document: letter of the commander G. F. Wreede (signs "Wreeden") to Governor-General Joan Maetsuycker and the Council of the Indies. Address on scan 0841 (fol. 718). Ends on scan 0850 (fol. 726): "...dienaer en was geteeckent G: F: Wreeden, ter zijde stont Int Comptoir Mauritius adij 14en Decemb. Ao 1671". Below it: "Gecollationeert accordeert In 't fort d' goede Hoop 15 april 1673", with the secretary's signature, read as Crudop (uncertain). This is a Cape copy, not the Mauritius original.
- Passage: scan 0845, fol. 720v.
- Viewer: https://www.nationaalarchief.nl/onderzoeken/archief/1.04.02/invnr/4008/file/NL-HaNA_1.04.02_4008_0845
- Image: https://service.archief.nl/iip/iipsrv?IIIF=cb/fc/f3/41/6d/63/4d/c8/b1/eb/ba/a3/84/bf/54/8d/dee1119d-3585-40e1-9732-8b43182db259.jp2/full/2400,/0/default.jpg
- sha256: fbc281764e68eeefb692a9cd25d76904957aacdd832262201892213350017647
- Neighbours read: 0841 (address), 0850 (end, signature, collation).

### Transcription

> ...als mede onse eijgene montkosten van d' andere zijde vant Lant: voor d' E: Comp[agni]es dienaers aen te voeren en de buijten gelegene vijff eijlanden te besoecken om d' overvloedige Lantschilpadden die hun daer onthouden van daer te haalen ende op de vaste wal te setten: alsoo de Lantschilpadden op de vaste walle haer eijers leggende niet en connen voortteelen, gemerckt d' overvloedicheijt der verckens: die deselve geleijt zijnde opslurpen, ende alsoo 't voort teelen van dit kostelijck gedierte beletten: gelijck zij oocq doen: wanneer een geijt in baerens noot bevonden wert ende voornoemde varckens sulcx door den reuck gewaer wordende: weten daer op te passen, en zoo haest van de moeder scheijdet: het jongetje opvatten: daermede heenen loopen ende hun hongerige magen daermede stillen 't welck seker een oorsaeck is dat het eijlant van geijten, bocken: ende jonghe hert[en] niet en krielt en wrielt, oocq zoo isser geen remedie toe om de varckens uijt te rooijen: alsoo 't overvloedigh en noch dagelijx meer en meer vermenighvuldigen, soo brenghense oocq menigte van de beste jacht honden te schanden alsoo seer stout zijn, en swaere slachtanden hebben...

The letter then turns to cows and butter ("de Caapse botter al wat overtreffende").

### Differences from machine text

The machine text gave readings I accepted after checking the image: "geleijt", "weten", "stillen", "beste", "toe". None changes the meaning of the tortoise sentence. No disagreement remains on the animal words.

### Translation

> ...as well as to bring our own provisions from the other side of the island for the Honourable Company's servants, and to visit the five islands lying outside, in order to fetch from there the abundant land tortoises that live there and set them on the mainland. For the land tortoises that lay their eggs on the mainland cannot breed, because of the abundance of pigs, which gobble the eggs up once laid and so prevent the breeding of this valuable animal. They do the same when a goat is found in labour: the pigs, noticing it by smell, know to watch for it, and as soon as the kid parts from its mother they seize it, run off with it and still their hungry stomachs with it. This is certainly one reason why the island does not teem with goats, bucks and young deer. Nor is there any remedy for rooting out the pigs, since they are abundant and multiply more every day. They also ruin many of the best hunting dogs, being very bold and having heavy tusks...

### What the text says

- Animals: land tortoises ("Lantschilpadden"), named explicitly; pigs; goats, bucks, young deer; hunting dogs.
- Place: "de buijten gelegene vijff eijlanden", five islands lying off the coast. None is named.
- What it reports: a plan to use the new sloop to fetch tortoises. It does not say any were moved.
- First-hand or relayed: Wreede's own claim about pigs eating eggs and kids. He gives no instance or count.
- No numbers.

### Literature verdict

**Known and cited.** Pitot 1905, p. 126, paraphrases this passage and cites "Correspondance de Wreeden, 14 Décembre 1671": tortoises to be fetched "sur les cinq îles environnantes" because their eggs are "dévorés par les porcs sauvages". Pitot's note 4 identifies the five islands as "Les Iles aux Cerfs"; the letter gives no names, so that identification is Pitot's.

---

## Candidate 5b. Hugo's verbael, January–April 1673 (inv. 4010, scans 0931–0933)

### Source and scans

- Document: "Copia Verbael uyt de dagelijcxe aenteeckeningh van den commandeur Hubert Hugo, noopende syn reyse van de Caep en bevindingh op Mauritius beginnende primo January en eyndigh 17 April 1673" (endorsement on scan 0955, "Patria No 4"). It begins on scan 0919 (fol. 789), "Sondagh primo Januarij Ao 1673", with a drawing of Mauritius. It is written in the first person ("Ick"). Hugo arrived on 13 February 1673. It is a copy, sent with the council's letter of 30 November 1673 (signatures on the left page of scan 0919: Hubert Hugo, Jacob Claesen, Jan Zachariasz, Jan Westphalen, "ulto November Ao 1673").
- Passages: scan 0931 (Wreede's death), scan 0932 (rats on arrival), scan 0933 (settlers' certificate on Focke Jansz). Fol. 800v–803.
- Viewers: https://www.nationaalarchief.nl/onderzoeken/archief/1.04.02/invnr/4010/file/NL-HaNA_1.04.02_4010_0931 (and _0932, _0933)
- Images:
  - 0931: https://service.archief.nl/iip/iipsrv?IIIF=5b/f3/08/73/e9/f8/4c/fc/b4/ab/ff/08/14/15/b9/39/3a55a930-4cff-42e6-a2e2-9f02c9efef32.jp2/full/2400,/0/default.jpg
  - 0932: https://service.archief.nl/iip/iipsrv?IIIF=5b/f3/08/73/e9/f8/4c/fc/b4/ab/ff/08/14/15/b9/39/4d726af8-304c-400d-a1b1-79ad5cb03379.jp2/full/2400,/0/default.jpg
  - 0933: https://service.archief.nl/iip/iipsrv?IIIF=5b/f3/08/73/e9/f8/4c/fc/b4/ab/ff/08/14/15/b9/39/5136c104-9fa4-4ea3-8d28-f15ea89278e4.jp2/full/2400,/0/default.jpg
- sha256: 0931 72a3f651fee444702cf3e0d99da33f15dee6de5d5d1f2702ac1065b09921cd88; 0933 ad3a21a34995a1075064815e5bf2567fff46acc7841a4dcfa8d4b209b397f3b9
- Neighbours read: 0919 (start and covering letter), 0955 (endorsement).
- The hand is distinctive: g resembles "tj" and e resembles "s".

### Transcription

Scan 0931, on Wreede's last voyage (he drowned in 1672):

> ...hoe ditto Wreede eenigen tijt voor zijn doot als versuft liep... van zijn aengenomen reijs. wert dickwils gesproken. eenige seggen. dat d' omleggende Eijlanden wilde gaen visiteren. en in passant vant slangen Eijlant schiltpadden halen. om aen dit Eijlant. waer zoo te seggen door de schilpat smeer soeckers als vrijluijden van uijtgeroeijt zijn tot weder voortteelinge te brengen. andre derven [seggen]...

Scan 0932 (right page), on arrival: rats "bij duijsenden" at the lodge and in the Company's garden, together with "sprinckhanen" (locusts) and "rupsen" (caterpillars). I did not make a full transcription of this page.

Scan 0933, settlers' certificate:

> Wij ondergeschreven besettelingen certificeren en verclaren voor waeraghtigh hoe dat den vrij lantbouwer Focke Jansz. ... g'arriveert nu omtrent de negentien maenden geleden met fluijt scheepie Bunschooten ... dagelijcx op soeckende de lant schiltpadden en daer uijt vergaderende 't smeer, heeft oock geruineert een groote partij palmijt boomen, daer uijt tapperende de vrucht of 't sap, waer van hij siroop heeft gebrant ... Actum Mauritius desen 10en april 1673. ende was geteeckent

### Differences from machine text

- Scan 0931: I first read "als verslinden[?]". The machine has "als vrijluijden", which fits the image. **The machine text changed my reading.** The sense becomes "by the fat-seekers as well as the freemen", not a verb about devouring. Pitot's French ("tant par les colons libres que par les chasseurs de graisse") supports "vrijluijden".
- Scan 0931: the machine has "houckers"; the image has "soeckers" ("smeer soeckers", fat-seekers).
- Scan 0933: no disagreement affecting the animal words.

### Translation

Scan 0931:

> ...how the said Wreede for some time before his death went about as if dazed... His intended voyage is often talked about. Some say that he meant to visit the surrounding islands and on the way fetch tortoises from the Snake Island, in order to bring them back to breed on this island, from which they have been, so to speak, rooted out by the tortoise-fat-seekers as well as the freemen. Others dare [say]...

Scan 0933:

> We, the undersigned settlers, certify and declare as true that the free farmer Focke Jansz., who arrived about nineteen months ago with the small flute Bunschooten, ... [went] daily seeking out the land tortoises and collecting the fat from them; he has also ruined a great number of palm trees, tapping the fruit or sap from them, from which he has boiled syrup ... Done at Mauritius this 10th April 1673. And was signed.

### What the text says

- Animals: tortoises ("schiltpadden", and in 0933 explicitly "lant schiltpadden"); rats, locusts, caterpillars (0932).
- Place: "slangen Eijlant" (Snake Island), as written. Pitot identifies it as Ile Plate.
- Scan 0931 is hearsay ("eenige seggen", "wert dickwils gesproken"). The near-extermination on the main island is stated as part of that talk, qualified by "zoo te seggen" (so to speak).
- Scan 0933 is a certificate by settlers about another settler's conduct. It is a statement made against him, not a neutral observation.
- No counts of tortoises.
- The lead's description ("tortoises abundant on five islets but unable to breed on the mainland because pigs eat the eggs; proposal to move islet tortoises") belongs to 5a. Scans 0931–0933 do not mention pigs or five islets.

### Literature verdict

**Known and cited.** Pitot 1905, pp. 133–134 (the second page inferred), quotes the 0931 passage in French in quotation marks, citing the Hague archives: "presque complètement exterminés tant par les colons libres que par les chasseurs de graisse". Pitot p. 144 (inferred) describes Focke Jansz hunting tortoises for fat and destroying palms for syrup, but in connection with Philip Col's reproaches of 1672; the April 1673 certificate itself was not found. Rats at the lodge "par myriades" are in Pitot p. 161 (inferred), under Hugo.

---

## Candidate 6. Letter of 23 May 1677: rats and cats (inv. 1330, scans 0756–0757)

### Source and scans

- Document: copy letter, running head "Van Mauritius den 23 maij Ao 1677", to Governor-General Joan Maetsuycker and the Council of the Indies (address on scan 0753). It ends on scan 0760: "...ued. seer getrouwe, en dienstschuldige dienaren (was geteeckent) hubert hugo, Jacob Claesz. haijmans, gestelt bij S[ieu]r Swen Tellenson ter sijde Mauritius Eijlant den 23 maij 1677". Checked on the image. "Was geteeckent" shows the copy. The letter speaks of "den Command. Hugo" in the third person and says he was ill with gout, so it is a council letter, not Hugo's own composition.
- Passage: scans 0756–0757, fol. 979v–980.
- Viewer: https://www.nationaalarchief.nl/onderzoeken/archief/1.04.02/invnr/1330/file/NL-HaNA_1.04.02_1330_0756
- Images:
  - 0756: https://service.archief.nl/iip/iipsrv?IIIF=cc/27/7e/3a/6e/47/49/54/b3/68/79/f6/07/7f/3a/b4/bdc136f0-19d9-4865-82bf-f3de223f1b01.jp2/full/2400,/0/default.jpg
  - 0757: https://service.archief.nl/iip/iipsrv?IIIF=cc/27/7e/3a/6e/47/49/54/b3/68/79/f6/07/7f/3a/b4/3a13907a-24a8-4d11-81fd-20a0b29b5aca.jp2/full/2400,/0/default.jpg
- sha256: 0756 8924c62ab1c856907998a46223b86e15ed0fdbf50b2cf70b901456be142eb0ee; 0757 2170e6a909db2d5556863d090fd65eb61a6ba4af8b74b898e6fd63a6327bb5ab
- Neighbours read: 0753 (address), 0760 (end and signatures).

### Transcription

> met uEd. permitie soo en werter aende schadelijckheijt der ratten niet te swaer getilt, dewijl dagelijx experimenteeren, sooder eenige remarcabele hinderingh op 't Eijlant inde voortsettingh der graenen sal vallen, soo sullent de ratten doen, die niet wel soo menighvuldigh als malitieus zijn, want dickwils tot ons ongenuchte hebben gesien, dat sonder het graen uijt de halmen te eeten, deselve aende stammen bij de gront soo glat af bijten off 't gemaijt was, doch ons gevoelen is oock datse bij aengroeij van menschen maer bijsonder op de ruijminge der landen wel minderen zullen, katten zijn hier op 't lant geen vijanden van ratten, dewijl kleene vogeltjes en hagadissen eeten, anders soo haer aentasten soo soudender geen op 't lant konnen dueren, naedemael mender bij duijsenden inde bossen vint

Shortly after: "de turxe boontjes op dit lant vijanden hebben, dat sijn ratten en rijspen".

### Differences from machine text

The machine text helped with several words on this page; I read the passage with it open and checked each word on the image. No reading that affects the animals is in dispute.

### Translation

> With Your Honours' permission, the harmfulness of the rats is not taken too seriously, since we experiment daily. If any notable hindrance to the growing of grain falls on the island, it will be caused by the rats, which are not so much numerous as malicious: we have often seen, to our displeasure, that without eating the grain out of the ears they bite the stalks off near the ground as cleanly as if they had been mown. But our opinion is also that they will decrease as people increase, and especially as land is cleared. Cats here on the island are no enemies of rats, since they eat small birds and lizards; otherwise, if they attacked them, none could last on the island, since one finds them by the thousands in the woods.

And: "the Turkish beans on this island have enemies, namely rats and caterpillars".

### What the text says

- Animals: rats; cats; "kleene vogeltjes" (small birds, unnamed); "hagadissen" (lizards, unnamed); caterpillars.
- "bij duijsenden inde bossen": the most natural reading is that cats are found by thousands in the woods, which explains why rats would not last if the cats hunted them. The pronoun could also refer to rats. Either reading is possible from the grammar.
- The claim that cats eat small birds and lizards is stated as the council's general observation. No incident or count is given.
- First-hand in the sense of the council's own opinion; not a report of a particular observation.
- Place: the island in general, "inde bossen" (in the woods).

### Literature verdict

**Not found in the literature read.** Pitot mentions rats under Hugo several times (p. 161; about p. 177, inferred, in a conversation with English visitors of 1676 on whether rats would retreat as land was cleared), but not this letter and not cats. Cheke & Parish 2020, p. 7, say red hens "probably succumbed to feral cats introduced around 1680". If "bij duijsenden" refers to cats, this letter puts many feral cats in the woods by May 1677. Unread works that could change the verdict: Cheke & Hume 2008 (discussion of the introduction of cats); Moree 1998; Hume's rail papers cited by Cheke & Parish (their ref. 11).

---

## Candidate 7. Wreede's day register, 16–17 February 1670 (inv. 4006, scan 1054)

### Source and scans

- Document: "Journaal off dag[register gehouden] bij den onder Coopman Fredrick Wreede, gesaghebber [...] d' E. Generale Nederlantse Oost [Indische] Comp[agnie] over 't Eylandt Mauritius, beginnende dato 10e November [1669]" (title on scan 1042). The register runs from 10 November 1669 to about November 1670 (ends on scan 1069). It is in a clerk's fair hand, unsigned, and in the first person ("ick", "bij mij"). Running head: "Int Comptoir Mauritius, Februarius, Anno 1670". Scan 1053 gives the context: a sloop tour of the north-west, with "Mr Smient" mentioned in the third person.
- Passage: scan 1054, fol. 883v–884.
- Viewer: https://www.nationaalarchief.nl/onderzoeken/archief/1.04.02/invnr/4006/file/NL-HaNA_1.04.02_4006_1054
- Image: https://service.archief.nl/iip/iipsrv?IIIF=7c/12/dd/b9/8c/95/40/39/bf/2b/93/b2/2d/21/21/70/62631dbd-0db5-491d-855b-353c3df7c1ec.jp2/full/2400,/0/default.jpg
- sha256: 34b02fd852cd8bb9e1fa113d506af2a4bf4cd0cf53d8613db12abbf60396347c
- Neighbours read: 1041–1042 (title), 1048–1053, 1055–1058.

### Transcription

End of 15 February: "...met den avont met den avont in schiltpadden baey t' ancker"

> Sondagh 16: ...sont oock de Chergiant met noch 4 mannen wederom naer Noorwegen om int ebbenhout cappen te progresseren, de rest nam bij mij int vaertuijgh om naer de logie te zeylen; maar om dat 't seer en den stroom seer sterck, wierden geheel naar de Hoy-berghs gedreven, alwaar 5. Eylantiës int ront leggen, te weten den grooten Hoy-bergh, den cleynen Hoybergh, de leest[?], 't groote slangen Eylant, en 't cleyne slangen Eylant, (a[l]soo 't daar vol adders en slangen op is) en quamen in den nacht in een santbaeytien 't welck bij daage van verre gesien, op een vuyle kraalsteenige gront te ancker, den dagh verwaghtende

> Maandagh 17: den voorleden nagt travatich weer, twelck met 't opgaen van de zon cesseerde, waar om aen lant gyngen om te sien wat daer op moghte te doen wesen, en vonden daar anders geen geboomte op als een kostelycke palmyt boom, niet alleen honderden maar duysenden van jonge en oude schiltpadden, dogh mager uyt oorsaeck dat voor jegenwoordigh te veel vars water hebben, daar waren oock schiltpadden geslagen niet langh geleden, gelyck men conde aan [de] schilden bekennen, off dit nu door fransen ofte Engelse gedaan sy, cunnen niet weten, gyngen 't Eylant ront twelck ontrent een uyr min of meer in sigh begrypt, maar [struck: one word] vernamen anders niet als schiltpadden en schiltpadden, daar naer staken 't lant deur, dogh vonden anders niet als schiltpad[den] en mede dat venynnige gedierte, ratten, adders en slangen niet weynigh, aan de Z.O. syde sagen een schoon sant baeytien bequaem om een fraeye Chialoup daar in te bergen, 't welck soo apparent schiltpad-smelter aldaer te soeck[?] be-noodicht waren, wy 't selve sullen gebruicken, gyngen 's middaeghs van daar t' zeyl, mede nemende eenige jonge schiltpadden, na dat ontrent een uyr onder zeyl waren geweest

Catchword: "wierden". The entry for 18 February records a storm and shelter in "'t amber de grijs gat"; no animals.

### Differences from machine text

- "cesseerde": I first read "besedaerde". The machine has "Cesseerde", which fits the image and the sense (the weather ceased at sunrise). **The machine text changed my reading.**
- "vernamen": accepted from the machine after checking.
- "de leest" (machine) against my "reest": unresolved. This is the name of the third islet, so it matters for identification.
- "(a[l]soo 't": the machine has "Casoo't". My reading gives the sense "because it is full of adders and snakes there".
- "schiltpad-smelter": the machine has "schiltpad-smler". My reading gives "tortoise-renderer".
- "te soeck be-noodicht": both readings agree on the letters; the sense is unclear.

### Translation

> Sunday 16: ...the sergeant also went back to Noorwegen with 4 more men to get on with cutting ebony. I took the rest with me in the vessel to sail to the lodge, but because the [sea] and the current were very strong we were driven right to the Hoy-berghs, where 5 islets lie round about, namely the Great Hoy-bergh, the Little Hoybergh, de leest[?], the Great Snake Island and the Little Snake Island (because it is full of adders and snakes there). In the night we came into a small sandy bay, which we had seen from far off by day, and anchored on a foul coral-stony bottom, waiting for day.

> Monday 17: Last night stormy weather, which ceased with the rising of the sun. So we went ashore to see what might be done there, and found no trees on it except a fine palm tree, and not only hundreds but thousands of young and old tortoises, but lean, because at present they have too much fresh water. There were also tortoises killed not long ago, as could be seen from the shells; whether this was done by French or English we cannot know. We went round the island, which takes about an hour more or less, but saw nothing but tortoises and tortoises. Then we crossed the island but found nothing but tortoises, and also that venomous vermin, rats, adders and snakes, in no small numbers. On the south-east side we saw a fine small sandy bay, suitable for sheltering a good sloop, which, if tortoise-renderers should need [it] there, we shall use. At midday we set sail from there, taking some young tortoises with us. After we had been under sail about an hour...

### What the text says

- Animals: "schiltpadden" (tortoises), young and old; rats; "adders en slangen" (adders and snakes). The Dutch does not say "land tortoises". Land tortoises are implied by the walk across the island, "jonge en oude", and the remark that they were lean from too much fresh water.
- Numbers: "niet alleen honderden maar duysenden" (not only hundreds but thousands). This is an impression, not a count.
- Place: the group round the "Hoy-berghs", with five named islets. The text does not say which of the five they landed on; it says only "Eylant", about an hour's walk round, with one palm tree. The names as written: "den grooten Hoy-bergh", "den cleynen Hoybergh", "de leest[?]", "'t groote slangen Eylant", "'t cleyne slangen Eylant". Identifying these with the modern Round Island, Serpent Island, Gunner's Quoin, Flat Island and Gabriel Island is my guess, not the text's.
- Recent killing: inferred by the writers from shells; they say they cannot know whether French or English did it.
- First-hand: yes, the writer's own party landed and walked the islet.
- They took "eenige jonge schiltpadden" away. They noted the south-east bay as a possible base for "schiltpad-smelter" (tortoise-fat renderers).
- The lead's "thousands of tortoises on an islet, with signs of recent slaughter attributed to French or English crews" overstates the attribution: the text leaves it open.

### Literature verdict

**Not found in the literature read.** Pitot's account of Wreede's first year (pp. 123–126) does not mention this trip. Pitot p. 131 has Wreede's 1672 plan for the "Ile aux Serpents", with "des tortues et des vaches de mer en grande quantité". Cheke & Hume 2008, p. 205 (snippet seen in the earlier session), say Flat Island was "called Snake Island by the Dutch in 1672". This register uses "slangen Eylant" (two of them) in February 1670. Parish 2013, p. 51, cites a Wreede and Klingenbergh letter of 20 December 1670 in VOC 4006 (via Cheke 2001), so the volume is known to Cheke, but this entry was not found. Unread works that could change the verdict: Cheke & Hume 2008 (full text); Cheke 2001; Cheke & Bour 2014; Bour et al. 2014; Moree 1998; *Papiers Doyen* 2013.

---

## Candidate 8. Lamotius's council, October–November 1681 (inv. 4018)

### Source and scans

All items are copies ("was onderteeckent", "was geteeckent") sent via the Cape. The 1681–82 items on scans 0138–0143 were collated at the Cape on 27 May 1683.

1. **Council resolutions, session "Sol 19en october 1681"** (header on scan 0107, fol. 92), continuing to scan 0112 (fol. 96v–97).
   - Scan 0109 (fol. 94), read at overview size only: Corporal Jacob Baldin, the head hunter Abram Harmensen and a Company slave are to be sent "op morgen synde maendagh den 20en deses" to inspect the north-west harbour, the Molucxe reede, the Swarte revier and other places where "de 4 engelse scheepen jonghst onbehoorlijcker wijse gedomineert hebben", and to record the damage.
2. **Placard** of "Het opperhooft en den raad des eijlandts Mauritius", scans 0113–0115. Scan 0115 (fol. 100): "aldus gedaen en geresolveert Int Comptoir Mauritius op den 15 9br 1681 mitsgrs gepronuncieert op den 16e daeraen volgende, was geteeckent Isaacq Johannes Lamotius, Abram Jacobsz, Hans Brugner, Jacob Baldin". The next session is headed "Luna Den 2en Februarij 1682".
3. **Inspection report** by Jacob Baldin (provisional corporal and council member) and Abraham Hermansz (head hunter), scans 0140–0142 (fol. 121–123). It covers 20–27 October 1681 and later days. It is dated "actum int comptoir mouritius den 10. november 1681", signed Jacob Baldijn and Abraham Hermantse, witnessed by Lamotius and Abraham Jacobsz. On 23, 24 and 25 December 1682 the two men confirmed it before the council three times. Scan 0143 then begins Baldin's separate declaration about the English ship President, Captain Jonathan Hidde, at the Kills baaij on 1–3 November 1682.

- Viewers: https://www.nationaalarchief.nl/onderzoeken/archief/1.04.02/invnr/4018/file/NL-HaNA_1.04.02_4018_0112 (and _0114, _0141, _0142)
- Images:
  - 0112: https://service.archief.nl/iip/iipsrv?IIIF=3e/85/63/b7/fa/54/4e/f0/95/02/ee/96/05/70/a1/f7/6f77416b-1cc4-491f-8eb0-646e3258e21b.jp2/full/2400,/0/default.jpg
  - 0114: https://service.archief.nl/iip/iipsrv?IIIF=3e/85/63/b7/fa/54/4e/f0/95/02/ee/96/05/70/a1/f7/785d8302-2efd-4054-9523-70384fdf5011.jp2/full/2400,/0/default.jpg
  - 0140: https://service.archief.nl/iip/iipsrv?IIIF=3e/85/63/b7/fa/54/4e/f0/95/02/ee/96/05/70/a1/f7/f6458f05-e8ea-4044-86a5-e602ef3d4e66.jp2/full/2400,/0/default.jpg
  - 0141: https://service.archief.nl/iip/iipsrv?IIIF=3e/85/63/b7/fa/54/4e/f0/95/02/ee/96/05/70/a1/f7/29d9a5c6-3ce7-4ac6-99f0-afc8f0cc3867.jp2/full/2400,/0/default.jpg
  - 0142: https://service.archief.nl/iip/iipsrv?IIIF=3e/85/63/b7/fa/54/4e/f0/95/02/ee/96/05/70/a1/f7/3ca5534b-c55e-47c2-b851-30a0e5443934.jp2/full/2400,/0/default.jpg
- sha256:
  - 0112 d155fd7a9153ca24e6ebf9833dea4161e360b4620da86222047f3212c8e6dfc3
  - 0114 025a36dda43649860dbd70db39fdf2767dbaa5af8fdaaed335c28c68faf13267
  - 0141 2c2e0599ae034b1827ece4e1e3a7622c757d53c231a6bc3513d4b9434b8106fc
  - 0142 3b2377d28408f6da1ace05cc1cafcac92f473870cb03f9a8305cb8905a64aae0
- Neighbours read: 0107–0111, 0113, 0115–0116, 0138–0139, 0143.

### Transcription

**Resolution, scan 0112.** The proposal: "Item mede door gemelte opperhooft in raade geproponeert off men ... geen middel souden konnen uijtvinden om het nodeloos vernielen en doot slaen vande zee schiltpadden te beletten". The resolution:

> Is verstaen en geresolveert dat de vrijluijden dewelcke met onse kennis [...]en ter landt op het vangen van zee schiltpadden sullen uijtgaen, niet sullen vermogen deselve om het smeer doot te slaen maer blijven gehouden oock te gelijck het vlees mede te nemen op de verbeurte van een halve rx[daelder] voor ijder schiltpadde die bevonden wert nodeloos om 't leven gebracht te sijn

> Item is oock mede voorgestelt en affgevraaght off de vrijluijden deses eijlands welcke voordesen om den lantbouw te beter voortgangh te doen nemen belast is niet meer dan 2 mael ter weecke te mogen jagen oock te gelijck sullen geprivilegeert sijn naer haer wel gevallen op zee koeijen en zee schiltpadden te kruijsen gelijck eenige der voorn. vrijluijden dagelijcx komen te doen, selffs op den sabbath des Heeren

Resolved: freemen may not hunt on land and at sea in the same week; they must keep to one or the other.

**Placard, scan 0114** (fol. 98v–99):

> Voorts hebben wij goet gedacht om niet meer soo onordentelijck met het verielen van gods gaaven te leeven; aen de voorn. vrijluijden te verbieden dat niemant sall vermogen naer dato eenige zee schiltpadden te vermoorden en doot te slaen, om het smeer daer aff te trecken, maer blijven die geene welcke met onse ordre en toestandt gepermitteert sijn, deselve te vangen, houden oock te gelijck het vleijs met haer te neemen, alsoo ditto vrijluijden altans soo rijckelijck van booter versien sijn, dat eenige deselve voor nachtlicht in haere lampen koomen te branden op de verbeurte van ½ rx[daelde]r ijder schiltpadde die bevonden wert noodeloos om 't leven gebracht te sijn

> Oock mede is verstaen dat nademael eenige vrijluijden buijten de gepriviligeerde jaagh dagen hun niet ontsien oock te gelijck op see koeijen en schiltpadden gestadigh te cruijsen 't welck tot merckelijck nadeel vanden lantbouw is streckende ... dat niemant sall vermogen weeckelijcx te lande en ter see te gelijck te jaagen maer blijven gehouden een van beijden te observeeren sij twee daagen te lande off 2 daagen ter zee

The placard also orders that dogs wear clogs ("kneppels"), because loose dogs had gone wild.

**Inspection report, scan 0140** (fol. 121):

> Wij ondergeschreven Jacob baldijn provisioneel corporaal, en raatspersoon, en abraham hermantse baas Jaager in dienst der E: nederlantse oostindische comp[agni]e bescheijden op het eijlant mauritius verclaaren waar en waaraghtigh te wesen, dat wij op den 20en octob[e]r deses Jaars 1681 en volgende dagen door ordre van 't opperhooft en den raats des voorn[oem]t eijlant sijn geweest aande onder genoemde plaatse en omtrent de selve soodanighe vernielinge bevonden als ...

Woensdagh den 22en, continued on scan 0141 (fol. 121v):

> ...sondagh baaij en van daar tot aende noort wester haaven, off inde schiltpadde baaij revier tusschen welcke desstantie veel schaaden doorde voors[ee]: engeltse was gedaen wij vonden 10. lantschiltpadden opgeslaagen en 100 P[s] palmiet boomen, die wij gesteld hebben om verre gekapt ...

Saturdagh den 25en (scan 0141, right page):

> ...vande moluxe rivier gingen nae de anckergats rivier en staacken doort bosch onderweegen vonden wij 20. lant schiltpadden op geslaagen inde distantie van een uur gaans en inde baaij van voors[ee]: rivier koomende bevonden inde 40. P[s] palmiet boomen geruïnieert...

Last day, at the Swarte rivier (scan 0142, fol. 122v):

> ...veel schaade doorde engeltse gedaan is sijnde naar gissingh wel 300. palmiet boomen onder de voet gecapt en veel timmerhoudt alhier sijn door de voors[ee]: engeltse booten een seer groote quantiteijt zee schiltpadden van daan gehaalt eijndelijck zijn wij van voors[ee]: swarte rivier naade logie vertrocken sonder eenighe schaade te hebben gevonden

Other entries on 0141 record palm trees ruined in hundreds, black ebony trees cut, the Company's arms removed at two rivers, and on 26 October "het ingewant en den cop van een koe beeste bul doorde engelsche geschooten".

### Differences from machine text

- Scan 0141: the machine places the "Vrijdagh den 24" heading first and runs the left and right pages together. The order on the page is Wednesday 22 (end), Thursday 23, Friday 24, Saturday 25, Sunday 26, Monday 27.
- "opgeslaagen" and "op geslaagen": the machine and I agree on the letters.
- "gesteld hebben om verre gekapt": the machine has "gestelt hebben om verre gekapt"; the sense is "which we put down as felled". Not in dispute.
- Scan 0142: machine "schilvadden" is "schiltpadden" on the image.
- Scan 0140: machine "vermelinge" is "vernielinge" (destruction).
- No difference changed my reading of the animal content.

### Translation

Resolution (0112):

> It is understood and resolved that the freemen who, with our knowledge, go out by water and by land to catch sea turtles may not kill them for the fat, but are obliged to take the meat with them as well, on pain of forfeiting half a rixdollar for each turtle found to have been needlessly killed.

> Item, it was also proposed and asked whether the freemen of this island, who were formerly ordered, to further agriculture, to hunt no more than twice a week, should also be privileged to cruise for sea cows and sea turtles as they please, as some of the said freemen do daily, even on the Lord's sabbath.

Placard (0114):

> Further we have thought good, in order no longer to live so disorderly with the destruction of God's gifts, to forbid the said freemen: no one may from this date murder and kill any sea turtles to draw off the fat, but those permitted by our order and consent to catch them must take the meat with them as well, since the said freemen are now so richly provided with butter that some burn it in their lamps for night-light; on pain of forfeiting ½ rixdollar for each turtle found to have been needlessly killed.

> It is also understood that, since some freemen do not scruple, outside the privileged hunting days, to cruise constantly for sea cows and turtles as well, which tends to the marked detriment of agriculture, ... no one may hunt on land and at sea in the same week, but must keep to one of the two: two days on land or two days at sea.

Inspection report (0140–0142):

> We, the undersigned Jacob Baldijn, provisional corporal and council member, and Abraham Hermantse, head hunter, in the service of the Netherlands East India Company, stationed on the island of Mauritius, declare as true that on 20 October of this year 1681 and following days, by order of the chief and council of the said island, we were at the places named below and found there such destruction as ...

> ...[from the] Sondagh bay and from there to the North-west harbour, or the Schiltpadde bay river, over which distance much damage had been done by the aforesaid English. We found 10 land tortoises "opgeslaagen" and 100 palm trees, which we put down as felled...

> ...from the Molucxe river we went to the Anckergat river and struck through the wood; on the way, over a distance of an hour's walk, we found 20 land tortoises "op geslaagen", and coming into the bay of the said river found some 40 palm trees ruined...

> ...much damage was done by the English, about 300 palm trees by estimate cut down, and much timber. Here a very great quantity of sea turtles were taken away from there by the aforesaid English boats. Finally we left the said Swarte river for the lodge without having found any [further] damage.

### What the text says

- Animals: sea turtles ("zee schiltpadden") in the resolution and placard; sea cows ("zee koeijen", dugongs) as a freemen's quarry; land tortoises ("lantschiltpadden") in the inspection report; sea turtles taken by English boats; a bull shot by the English; dogs.
- The placard fines needless killing of sea turtles for fat at ½ rixdollar each and says some freemen had so much butter they burned it in lamps. It limits freemen to two days of hunting a week, on land or at sea.
- The inspection report counts 10 land tortoises at one stretch (22 October) and 20 at another (25 October), "opgeslagen". The word is not explained. It most probably means struck or broken open (compare "geslagen" for killed tortoises in candidate 7); "turned over" is possible. The text does not say "on their backs" and does not describe "groups". The lead's "English crews leaving tortoises on their backs in groups of 10–20" is not supported as worded. The report also does not say directly that the English killed these particular tortoises, though it is a survey of damage done by "de voorsz. engeltse" and the 22 October entry places them in a stretch where the English had done much damage.
- "Een seer groote quantiteijt zee schiltpadden" taken by the English boats at the Swarte rivier: no number.
- Who the English were: scan 0109 refers to "de 4 engelse scheepen jonghst". The report gives no ship names.
- First-hand: the inspection report is the two men's sworn account of what they saw. The placard and resolution are legislation and say nothing about numbers.

### Literature verdict

**Partly known.** Pitot 1905, pp. 219–221, describes the English ships at the north-west port in July–September 1681 (Berkeley Castle, Peter, Society, Eagle), Benjamin Harris's account, and the "dépradations accoutumées". He says Lamotius reported only vaguely, saying he would first need an on-site inspection; the inspection report shows that one was made from 20 October. Pitot also reports damage to palms and earlier fines (under Hugo) for felling palms and taking tortoises. Pitot does not mention the October resolution, the November 1681 placard on sea turtles, freemen cruising for sea cows, the two-day hunting rule, or the Baldin–Hermansz counts. Pitot p. 221 also has the President, Captain Jonathan Hyde, at Mauritius 1–11 November 1682, which matches scan 0143. Unread works that could change the verdict: Cheke & Hume 2008; Moree 1998; Cheke & Bour 2014; *Papiers Doyen* 2013 (French translations of the Lamotius-period papers).

---

## Candidate 9. Maximiliaan de Jongh, 22 May 1654 (inv. 1203, scan 1192)

### Source and scans

- Document: letter to Governor-General Joan Maetsuycker and the Council of the Indies, beginning on scan 1187 (fol. 908), acknowledging their letter of 8 March received by the yacht Haas. It is written in the first person ("ben ick", "hebbe"). The writer says he has run the post since the junior merchant Joost van der Woutbeeq died in July of the previous year (scan 1188). It ends on scan 1201 (fol. 915): "Mauritius ady 22e May ao: 1654 / uwe Ed: dienstschuldige ende getrouwe Dienaer / Max[imili]an de Jongh". The signature has a large flourish and looks autograph. I have not settled whether this is the original or a signed duplicate.
- Passage: scan 1192.
- Viewer: https://www.nationaalarchief.nl/onderzoeken/archief/1.04.02/invnr/1203/file/NL-HaNA_1.04.02_1203_1192
- Image: https://service.archief.nl/iip/iipsrv?IIIF=c7/a4/1c/cf/6c/a4/4f/38/ae/29/84/1b/8e/67/0e/fc/3cc8bcd2-537d-48c9-b902-2357df0de477.jp2/full/2400,/0/default.jpg
- sha256: f29c2b03bf768b9d8f304eadc939eeb7630564a0e6e6434efdd68e1b610f4e29
- Neighbours read: 1187–1188 (opening), 1191, 1193–1195 (machine text, with 1191 and 1193 checked against the images at overview size), 1201 (end and signature, on the image).

### Transcription

> een kancker voor t' landt syn, en[de] was te wenschen geen huysgesinnen ofte vryluyden in aenstaende herwaert wierden gesonden, gelyck alsnu nogh is geschied maer dat ter contrarie alle getrouwde buyten dienst vande Comp[agni]e soo gebanne all vrye van hier te senden gemaghtight wierden, sijnde de beste blocken op Mauritius all gepluct, en[de] voorden vryluyden qualyk (soo niet onderstut worden) den kost te bekomen; Ja hebbe het quaadt genough voor Comp[agni]es dienaaren, doordien t' vee hier omtrent geheel opgevangen wordt, en[de] jegenwoordigh in meer dan 10 mylen weeghs niet een stuck te bekomen; soo dat om ses stuckjens vee dagel[ijcx] te vangen 12 man en[de] 2 Chaloupen gehouden moeten worden; en[de] connen d'selve naeulijcx voor middaghmael onder soo veel eters verstrecken, weshalven nogh dagelijcx een sloup met volcq tot visschen moet gebruijcken om s'avondts te eten; so dat om wat te werken weynigh volcq overschiedt; ook sijn de schilpadden op t' geheele landt all vernielt, en[de] geen smeer meer te bekoomen; om welcke redenen den vryluyden de Jaght en[de] t' landt te ontseggen mede genoodtsaect ben, latende de Zee gemeen

### Differences from machine text

- Machine "opgevan gen" (line break) and "geheele" agree with the image.
- Machine "zue", "dee a", "2io r" are marginal or interlinear marks misread as text; they are not part of the passage.
- Machine "blocku" is "blocken" (or "blocke[n]") on the image; the sense ("the best blocks [of ebony?] already plucked") is uncertain either way.
- No difference affects the tortoise sentence.

### Translation

> ...are a canker for the land, and it would be desirable that no households or freemen be sent here in future, as has now again happened, but on the contrary that [we] be authorised to send away from here all married people outside the Company's service, banished as well as free, since the best blocks on Mauritius have already been picked, and the freemen can hardly get their living (if not supported). Indeed, I have trouble enough for the Company's servants, because the livestock round about here is entirely caught out, and at present not one head is to be had within more than 10 miles' distance, so that to catch six head daily 12 men and 2 sloops must be kept, and these can hardly provide for so many eaters at midday, wherefore a sloop with men must also be used daily for fishing in order to eat in the evening; so that few men are left over to do any work. Also the tortoises on the whole island are already destroyed, and no more fat is to be had. For these reasons I have also been compelled to forbid the freemen the hunt and the land, leaving the sea common...

### What the text says

- Animals: "schilpadden" (tortoises), not specified as land or sea, but "op t' geheele landt" and "smeer" point to land tortoises; "vee" (livestock, here feral goats, deer and cattle, not named individually).
- The tortoise claim is one clause: "ook sijn de schilpadden op t' geheele landt all vernielt, ende geen smeer meer te bekoomen".
- "Vernielt" means destroyed or wrecked, not "extinct". The claim is a general statement by the commander, in a letter arguing for fewer freemen and households. No count or place is given.
- The letter is first-hand in that de Jongh speaks of his own post, but the tortoise statement is a summary judgment, not an observation of a particular occasion.
- Consequence stated: he has forbidden the freemen to hunt on land, leaving the sea open to them.
- The lead's "probably Maximiliaan de Jongh" is confirmed by the signature.

### Literature verdict

**Known.** Pitot 1905, p. 114, summarises the state of the post when the Haas called in 1654: the livestock had fled inland, "les tortues avaient à peu près disparu", and two sloops a day carried hunters and fishermen. He also reports that de Jongh forbade hunting on the coast (p. 114). Pitot cites Heeringa for this chapter rather than the letter by date. Pitot softens "all vernielt" to "à peu près disparu" and turns "opgevangen" (caught out) into "enfui dans l'intérieur" (fled inland). The candidate's "probably exaggerated" is an interpretation; the letter gives no evidence either way. Unread works that could change the verdict: Cheke & Hume 2008 (they may cite the 1654 statement); Moree 1998; Barnwell 1948.

---

## Uncertain readings

- 4006_1054: "de leest" or "reest" (name of the third islet); "(a[l]soo 't" against the machine's "Casoo't"; "schiltpad-smelter" against "smler"; "te soeck[?] be-noodicht" (sense unclear); the struck word before "vernamen".
- 4008_0850: the Cape secretary's signature (read as Crudop) and the collation date "15 april 1673".
- 4010_0931: "vrijluijden" (taken from the machine; fits the image, and Pitot's "colons libres" supports it); "versuft".
- 4010_0932: the rats passage was read but not fully transcribed.
- 1330_0757: whether "mender bij duijsenden inde bossen vint" refers to cats or rats.
- 4018_0112: the first word of "[...]en ter landt" (probably "te water"); the surname "Willem Pietersz vander Heijde[?]" of the freeman fined on the same page.
- 4018_0141: "opgeslaagen" (struck or broken open, against turned over); "gesteld hebben om verre gekapt".
- 4018_0109: read at overview size only; "jonghst" and "gedomineert" not checked at full resolution.
- 1203_1192: "blocken" (sense uncertain); whether the letter on scans 1187–1201 is the original or a signed duplicate.
- Pitot page numbers marked "inferred" (pp. 134, 144, 161, about 177) should be checked against the page images on the Internet Archive.
