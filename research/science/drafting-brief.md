# Brief for drafting study records

Read `AGENTS.md` and `research/science/README.md` first. `research/science/drafts/dodo.json` is a finished example of the format; `data/science.json` shows what is published from it.

## Scope

Recent scientific research on the species itself: genetics, phylogenetic relationships, anatomy, physiology, body size, life history, ecology, extinction chronology and causes, identification, and studies of surviving specimens. Prefer work from 2000 onward; include an older study only when it is the result later papers respond to. Aim for the most substantive 6–15 studies per species; for a species with little literature, fewer is fine, and none is an acceptable answer.

Exclude cultural, literary and art-historical studies, histories of collecting that report no new analysis of specimens, popular articles, book reviews, encyclopedia and Red List entries, conference abstracts, and studies of other species that only mention this one. Theses without a DOI are excluded.

## Sources

Start from `research/science/candidates/<species>.json` (works and datasets marked "new"), then search the web for important studies the harvester missed: OpenAlex and DataCite search only titles and abstracts, and miss studies that use other names. Work autonomously; use only openly reachable sources (publisher OA pages, PMC/EuropePMC, bioRxiv, institutional repositories, previews). No sign-ins, no pirate sites. If a paper is paywalled, work from its abstract (`curl -s 'https://api.openalex.org/works/doi:<DOI>?select=abstract_inverted_index'`, Crossref, or the publisher landing page) and set `read` to "abstract only". Do not draft a study whose content you know only secondhand.

## Record format

Write `research/science/drafts/<species-id>.json`:

```
{"species_id": "...", "drafted": "2026-12-07", "studies": [ {
  "id": "<firstauthorsurname>-<year>-<keyword>",
  "doi": "10.xxxx/...",
  "authors": ["Given Surname", ...],            // full list as published
  "year": 2017,                                 // volume year
  "title": "exact title; taxon names in <i>…</i>",
  "journal": "...", "volume": "...", "issue": "...", "pages": "... or article number",
  "url": "https://doi.org/...",
  "open_access": true,
  "topic": "genetics" | "relationships" | "anatomy" | "physiology" | "body-size" | "life-history" | "ecology" | "extinction" | "identification" | "specimens",
  "material": "what was examined, concretely: which specimens or collections, how many, which sequence data or historical records",
  "summary": "2–3 plain sentences: the question and the approach. Academic but readable. No hype.",
  "findings": ["2–4 findings, one sentence each, stated as the authors' conclusions; key numbers with their uncertainty ranges"],
  "historical_sources": "optional: one sentence on how the study uses early accounts, images or historical specimens",
  "atlas_passages": ["optional: IDs from data/passages.json, only when the study explicitly uses that same account"],
  "datasets": [{"label": "...", "repository": "...", "url": "...", "doi": "if any"}],
  "qualification": "optional: one sentence if a later study on the list disputes or revises this result",
  "read": "full text" | "abstract only",
  "evidence": ["for each finding and dataset: section, page, figure, or a short quote of 20 words or fewer"]
} ]}
```

Inside text fields, refer to another study in the same file as `{study-id}`; it becomes a link. Italics `<i>…</i>` are the only markup.

## Rules

Report only what the paper says, and no more firmly than the authors do. Keep numbers exact. Dataset links come only from the paper's data-availability statement, its supplementary information, or a repository record that explicitly cites the paper; open each URL to confirm it resolves to the right item. Where the identification or the extinction of the species is disputed, say so plainly in the record. Order studies newest first.

Do not edit `data/`, `triage.json` or any file outside `research/science/drafts/`. When done, reply with: the IDs drafted, which were abstract-only, candidates you rejected with a short reason each (with DOIs, so they can go in triage.json), and anything uncertain.
