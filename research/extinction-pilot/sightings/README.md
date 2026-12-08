# Sighting records and extinction-date estimates

Internal research material; nothing here feeds the public site.

- `dodo.json`: typed dodo sighting record, 1598–1691. Each entry names its sources in `../harness/baselines/dodo.json` or `../ledger/records.jsonl`.
- `estimators.py`: optimal linear estimation (Roberts & Solow 2003) and Solow's 1993 test.
- `run_dodo.py`: runs the estimators on several readings of the record; `--json` writes the full output (saved as `dodo-results.json`).
- Write-up: `../findings/2026-12-07-dodo-extinction-date-pilot.md`. Tests: `../tests/test_sightings.py`.

```sh
python3 research/extinction-pilot/sightings/run_dodo.py
python3 -m unittest discover -s research/extinction-pilot/tests -p 'test_sightings.py'
```

## Occasion records (7 Dec 2026)

- `occasions-schema.md`: format for records of every documented opportunity to observe a species, including searches that found nothing.
- `dodo-occasions.json`, `great-auk-occasions.json`, `seacow-occasions.json`, `aurochs-occasions.json`: compiled by Opus subagents; notes in `../findings/verification/`.
- `effort_model.py`: occasion model (records and unsuccessful searches, detection that may fall as the population declines, uncertain records); `run_occasions.py dodo|great-auk` runs it beside OLE.
- `simulate.py`: tests OLE, Solow 1993 and the occasion model on simulated records (`--misspecified` for conditions the model does not assume). Output in `results/`.
- The Steller's sea cow population model is in `../seacow/`.
- Write-up: `../findings/2026-12-07-occasion-records-and-seacow.md`. Tests: `../tests/test_occasions.py`.

## Document detection and the Snyderman et al. 2026 comparison (7 Dec 2026)

- `document_detection.py`: mention rates of control animals (deer, pigs, goats, tortoises, geese, teal, red hen) by VOC document type; output `results/document-detection.*`.
- `run_document_model.py`: occasion model with detection weighted by document type; checks on geese and the red hen; dodo runs, including detection borrowed from geese. Output `results/document-model.*`.
- `solow_beet.py`: port of the Solow & Beet Model 2 R code used by Snyderman et al. 2026 (reproduces their curves). `snyderman_compare.py`: their sightings with and without our documented searches; output `results/snyderman-compare.*`. Their data are in `../data/raw/snyderman2026/` (Git-ignored); `si_003.json` is their sighting workbook converted from xlsx.
- Write-up: `../findings/2026-12-07-document-detection-and-snyderman.md`.

## Text-search recall and the dodo:geese ratio (7 Dec 2026)

- `recall.py`: compares blind readings of 276 page images (`results/recall-reading-*.json`; sample in `results/recall-sample.json`, search hits in `results/recall-key.json`) with the text search; output `results/recall.*`.
- `early-accounts-birds.json`: 35 accounts of calls at Mauritius, 1598–1639, from Commelin, Purchas, the VOC machine text and the existing record, with dodo and geese mentions and quotations. Notes in `../findings/verification/early-accounts-dodo-geese.md`.
- `results/dodo-geese-ratio.json`: counts and the shares run by `run_document_model.py` (which also has a strict search rule).
- `dodo-names.json`, `dodo_names.py`: every observation-based use of a dodo-name or hen-name for a Mauritius flightless bird, 1638–1696, with role, size statement and reading basis; output `results/dodo-names.*`, used for the dodo readings F2 and F3. Notes in `../findings/2026-12-08-dodo-red-hen-names.md`.
- `scan_audit.py`: machine-text screen of each VOC scan range for Mauritius markers; output `results/scan-audit.json`. All ranges in `dodo-occasions.json` were checked on the images on 7 Dec 2026.
- Write-up: `../findings/2026-12-07-recall-and-dodo-geese.md`.
