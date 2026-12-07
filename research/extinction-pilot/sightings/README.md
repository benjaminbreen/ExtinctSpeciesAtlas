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
