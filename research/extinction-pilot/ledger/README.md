# Findings ledger

Internal research material for the extinction pilot. It does not feed the public site. Every value is copied from the write-ups in `../findings/`; the ledger adds no new readings.

## Files

- `records.jsonl`: one JSON object per dated statement in a source. A passage that names two kinds of animal of different relevance is split into two records with suffixed ids (for example `-dodo` and `-tortoise`); each notes the other.
- `sources_read.jsonl`: every source and literature set read on 5 Dec 2026, with what was and was not read and the result, including negative results.
- `unread_works.json`: works that could change a literature verdict, with citation, why each was not read, and the ids of the records it bears on. Sorted by number of records.
- `ledger.py`: `check` validates the files; `digest` writes `digest.md`.
- `digest.md`: generated reading copy. Do not edit it by hand.

## Record fields

- `id`: `na-1.04.02-{inventory}-{scan}-{date}[-suffix]`; printed sources use `print-…`.
- `source`: archive, inventory, scans, folio, document, author, document_date, original_or_copy, viewer_url.
- `statement`: date (`YYYY-MM-DD`, `YYYY-MM`, `YYYY`, or `start/end`), date_precision (`day`, `month`, `year`, `range`, `unknown`), place_as_written, text_original (with the write-up's `[?]` marks), translation, translation_credit.
- `taxon_as_written`: the words used in the source.
- `relevance.category`: `extinct_species` (presence or counts of an extinct taxon), `extinction_cause` (killing, fat rendering, removal, pigs eating eggs and similar; also statements about introduced predators such as dogs, pigs and rats, or about hunting pressure, where the write-up places them under causes of extinction), or `context` (everything else, including sea turtles, sea cows, ambergris, goats, domestic birds, unidentified birds, and rats not placed under causes). `taxon` is null for context, and for an `extinction_cause` record whose passage names no extinct taxon. `identification` says how the source's word was assigned and what cannot be decided. `why_it_matters` is one or two sentences, or "Context only."
- `quantity`, `action`, `witness` (`first_hand`, `relayed`, `retrospective`, `unknown`).
- `reading`: method, spot_checked (true only where the lead session checked the scan), uncertain_readings.
- `literature`: verdict (`known`, `partly_known`, `not_found_in_literature_read`), found_in (work and pages), read_and_absent, unread (short names that must match `work` in `unread_works.json`).
- `write_up`: repo-relative path; `notes`: conflicts between write-ups, caveats, cross-references.

## Adding a record

1. Write up the scan check and literature check in `../findings/verification/` first.
2. Append one line to `records.jsonl` with every field above, copied from the write-up. Leave a translation null if the write-up has none.
3. For each work in `literature.unread`, add the record id to that work's `record_ids` in `unread_works.json`, or add a new entry; keep the list sorted by number of records.
4. Run `python3 research/extinction-pilot/ledger/ledger.py check`, then `digest`.
