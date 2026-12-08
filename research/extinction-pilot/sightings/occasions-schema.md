# Occasion records: sightings with observation effort

Internal research format. An occasion record lists every documented opportunity to observe a species in a defined area, not only the occasions on which it was seen. A silence then counts as evidence only where someone was there and recording.

One JSON file per species: `sightings/<species>-occasions.json`.

```json
{
  "species": "seacow",
  "area": "Commander Islands (Bering and Copper Islands)",
  "compiled": "2026-12-07",
  "scope": "what is and is not included, and why",
  "occasions": [
    {
      "id": "1754-yakovlev",
      "year": 1754,
      "year_to": null,
      "place": "Bering Island",
      "party": "voyage, expedition, settlement or document series; ship and leader if known",
      "kind": "wintering | visit | residence | hunting_expedition | document | inspection",
      "duration_months": 9,
      "party_size": 40,
      "recorded_fauna": "yes | no | unknown",
      "target": "killed | seen | named | relayed | absent_stated | not_mentioned | unknown",
      "count": {"killed": null, "seen": null, "note": "as the source gives it"},
      "identification": "certain | probable | contested",
      "sources": [
        {"citation": "author, short title, year", "page": "p. 123", "url": "link to an open scan or edition",
         "quote": "short passage in the original language, transcribed from the scan (no more than about 60 words)",
         "translation": "English, with translator (\"Claude\" if yours)", "kind": "primary | secondary"}
      ],
      "notes": "dating, doubts, other readings"
    }
  ]
}
```

Rules:

- `recorded_fauna` says whether the source records animals at all. A journal that lists no animals is not evidence of absence; one that lists seals, foxes and birds but no sea cows is.
- `target` describes what the source says about this species. `not_mentioned` with `recorded_fauna: yes` is the informative silence.
- A secondary source may stand in for a primary one only where the primary could not be read; say so in `notes` and give the secondary's page.
- Do not infer a kill or sighting that the source does not state. A party that wintered and is merely assumed to have eaten sea cows is `target: unknown` with the assumption in `notes`.
- Records from one voyage or stay form one occasion, even if several documents describe it.
- Dodo record (since 7 Dec 2026): for VOC documents, `recorded_fauna` is "yes" only if the document names a wild animal of the island or game (including feral cattle caught or hunted); rats, insects, dogs, kept livestock, fish, sea turtles and bare mentions of hunting do not count. Each VOC source carries `scans` checked on the images (`scan_location` says how), `previous_scans` where the range was corrected, `first_page`, `last_page` and `wild_animals_named`. `geese_reading` (wild, kept, unclear, none, absent_stated) records how a document's geese mentions were read.
