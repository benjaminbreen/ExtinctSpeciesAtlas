# Scientific studies: pipeline

Internal working files for the "Scientific studies" section of the species pages. Nothing in this folder is published.

1. `python3 scripts/harvest_science.py [species]` searches OpenAlex (titles and abstracts) and DataCite (datasets) with the terms in `queries.json` and writes `candidates/<species>.json`. Each candidate is marked `included` (its DOI is in `data/science.json`), `excluded: <reason>` (listed in `triage.json`), or `new`.
2. Triage new candidates. Keep research that examines the species itself: specimens, genomes, anatomy, ecology, chronology of extinction. History-of-science and cultural studies belong in further reading, not here. Record each rejection in `triage.json` with a short reason so it is not reconsidered.
3. Draft a record from the paper itself (full text where open, otherwise the abstract, and say which). Summaries and findings report what the authors claim; give each finding a page, section or figure reference in `evidence` in the draft. Dataset links come from the paper's data-availability statement or supplementary materials.
4. Check the draft against the paper and copy the published fields into `data/science.json`. The `evidence` notes stay in `drafts/`.
5. Run `python3 scripts/build_site.py`.
6. Headlines, further passage links and the specimen list are drafted to `enrich/<species>.json` following `enrich-brief.md`, checked, and merged with `python3 scripts/promote_science.py <species> --enrich`. Re-promoting a draft keeps existing `headline` and `later_work` fields.
