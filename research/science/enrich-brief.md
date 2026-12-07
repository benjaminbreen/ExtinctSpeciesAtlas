# Brief for headlines, passage links and specimens

Read `AGENTS.md`, `research/science/drafting-brief.md` (source and access rules apply unchanged) and the published records in `data/science.json` for your species. Work autonomously from open sources only; no sign-ins, no pirate sites.

Write `research/science/enrich/<species-id>.json`. Do not edit any other file.

```
{"species_id": "...",
 "headlines": {"<study-id>": "one sentence", ...},
 "atlas_passages": {"<study-id>": {"add": ["<passage-id>"], "evidence": "where the study uses it"}},
 "specimens": [ {
   "id": "<short-kebab-id>",
   "name": "what the object is, e.g. 'Head and foot' or 'Mounted skin'",
   "holder": "institution, city",
   "catalogue": "catalogue number as the holder gives it, or null",
   "url": "the holder's own online record for this object, or null",
   "studies": ["<study-id>", ...],
   "evidence": "for each study: where it names this specimen (section, table, figure)"
 } ]}
```

## Headlines

One per study, for every study of your species in `data/science.json`. A single sentence of about 12–25 words that states the study's main result, as the collapsed list row shows it. Base it on the record's findings and summary; check against the paper where the record is unclear. State the result no more firmly than the authors do, and keep key numbers with their ranges. Do not describe the method ("This study asks…"), add evaluation, or use promotional words. Italics `<i>…</i>` are the only markup; `{study-id}` references are allowed but rarely needed.

## Passage links

`data/passages.json` lists the historical passages the atlas holds for your species (entries whose `species_ids` include it). For each study, check whether it explicitly uses one of those same accounts (the same author and work, cited or quoted) and is not already linked in its `atlas_passages`. Propose only links you can show from the paper's text or references, with the evidence. An empty object is a fine answer.

## Specimens

List individual museum or herbarium objects that two or more studies on your species examine, or that one study examines and names as a central object (for example a type specimen, the only soft tissue, or a specimen whose identity the study settles). Leave out bulk samples (a box of femora, 40 sampled bones) unless an individual item is discussed by name or number. Give the holder's catalogue number exactly. Only give a URL after opening it and confirming that it is the holder's record for that object; otherwise null. Keep the list short: usually 0–8 objects per species. If the studies disagree about an object's identity or catalogue number, say so in `evidence`.

When done, reply with: the number of headlines written, the passage links proposed, the specimens listed, and anything uncertain.
