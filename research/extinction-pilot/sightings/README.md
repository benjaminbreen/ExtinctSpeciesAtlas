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
