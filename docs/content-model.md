# Atlas content and publishing

The site remains static HTML, CSS, and JavaScript. The build uses Python's standard library and requires no service, database, API key, or frontend framework. Deploy the generated files as before.

## Where to edit

| File | Responsibility |
| --- | --- |
| `data/species.json` | Twelve stable species IDs, names, page paths, tags, place associations, and homepage display fields. |
| `data/passages.json` | Edited passage records with species and authority references, catalog entries, texts, and source links. |
| `data/bibliography.json` | Further-reading citations grouped by dossier. |
| `data/science.json` | Scientific studies of each species: citation, summary, findings, material examined and dataset links. Shown on every species page. |
| `data/authorities.json` | Author names, dates, biographies, and portrait metadata. Work lists come from passage records. |
| `templates/index.html` | Homepage surrounding the generated species entries. |
| `data/dossiers/<species-id>.json` | Species overview, status citation, optional illustration, map, comparisons and tables. |
| `templates/species-overview.html` | Name, scientific name, optional illustration and browse links in the shared species header. |
| `templates/dossier.html`, `scripts/build_dossier.py` | Shared species page, chronological source list and passage panels. |
| `scripts/dossier_evidence.py` | Source excerpts, comparisons, cited tables, and scan highlights. |
| `templates/silphium.html`, `templates/great-auk.html` | Dossier layouts and authored featured excerpts; source indexes and their numerical counts are generated. |
| `templates/source-reader.html` | The expanded English source-reader layout currently used by Newton. |
| `scripts/build_sources.py`, `scripts/build_auk_sources.py` | Source renderers. Their old in-script text dictionaries now load from the shared data. |
| `scripts/build_authorities.py` | Authority-page renderer. |
| `scripts/build_site.py` | Build entry point and local-link validation. |

Fields ending in `_html` contain edited presentation markup. They are trusted repository content, not an input for raw OCR or externally supplied HTML. Original passages and translations remain plain strings escaped by the renderer. The migration preserves the existing text and source URLs; it does not certify a new historical verification.

## Passage records

`id` is a stable passage ID, not necessarily an author ID. Multiple passages by one author have separate IDs and share `authority_id`. Existing page URLs are preserved. `species_ids` permits a passage to concern more than one species without duplicating the text.

`catalog` supplies the source index's date label, sorting value, title, summary, genre/language label, anchor, and destination. `sort_year` is an ordering aid; it must not be treated as an observation date. Existing date wording remains unchanged, including approximate dates and event/publication pairs.

`authority_work` supplies the concise work label and link used on the Authorities page. It belongs to the passage, not to a separately maintained author work list.

A detailed record has a `page`, a renderer `format` (`bilingual`, `english`, or `reader`), and `content`. An indexed external reference has all three set to `null`; it remains a citation rather than gaining an empty source page. `content` retains the existing source-specific fields for text, edition links, translations, notes, reading, and neighboring records. English records can opt into the expanded reader with `content.reader`; its date rows distinguish event, interview, and publication dates without inferring dates for other records.

`research` is internal metadata. It has no reviewer or review-date fields; there is no review step before publication. `relationships` accepts explicit passage links with `translation_of`, `quotes`, `copies`, or `discusses`. Empty relationships mean not yet recorded, not proven independence. No badges or procedural commentary are generated from these fields.

## Add a passage to an existing dossier

1. Add a unique record to `data/passages.json`, referencing an existing species and authority. Add an authority biography and its credited image record when needed, following the existing authority-image requirements.
2. Supply its catalog and authority-work fields. For an external-only citation, leave `page`, `format`, and `content` null. For a detailed record, use `source-<id>.html` and supply the applicable text, edition, notes, and reading fields.
3. Check new or changed transcriptions and translations against their sources before publication. Keep work reports in the conversation/internal research records. Public labels remain compact.
4. Update source neighbors if needed. For a shared dossier, supply the edited quotation in `dossier_excerpt`, or select a passage from the full transcription with `content.featured_line`. The Great auk and Silphium templates maintain their own featured selections.
5. Run the build, checks, and tests below. Inspect the changed page in the browser.

The source index, its numerical count, authority work lists, and generated source pages update together. Homepage passage counts use detailed records and inline excerpts. Place counts use their distinct place keys. The silphium status remains “Identity unresolved.”

## Add a dossier

Start with `data/dossiers/bluepigeon.json`. Set `page` and `"dossier": true` on the species in `data/species.json`, and save its dossier as `data/dossiers/<species-id>.json`. Supply a sentence describing the species, a place and a status linked to its supporting passage. The species name, scientific name and browse links come from the species entry. For an illustration, add a `figure` with its image path, alt text, dated credit and edition URL. Keep its acquisition details with the asset.

Use `folio` for the headings beside the entry number, for example `["Bird", "Indian Ocean"]`. It defaults to the species’ place label. Browse links use the tags in the species entry. A new tag works in the index as soon as a species uses it. Add a preferred spelling or plural to `data/index-labels.json` when needed.

The desktop page places the source list beside the selected passage and a side column. Selecting a source changes the passage in place. The source list is spaced by date; an interval of 25 years or more gets extra space and a label. On phones the list scrolls horizontally and each passage shows its position, for example “2 of 7”. The “Map” link beside “The record” jumps to the inset on narrower screens. A dossier can start with one source and no illustration or map.

The side column shows the map when the dossier has one. Without a map, or with `"aside": "scan"`, it shows the first page scan of the selected source, taken from `content.scans` or the excerpt’s `scan`. A scan can carry `alt` text. `default_source` names the passage, or comparison ID, that opens first. `meta_description` replaces `description` in the page metadata; omit `description` when the page should show no descriptive sentence. A `gallery` with `title`, optional `intro` and `items` (`src`, `alt`, `href`, `title`, `caption`) adds a dated, credited image section with the ID `images`. A `status` without `href` is shown as plain text; an external `href` is marked ↗.

A passage panel shows the whole edited extract for a record with a transcription. Its scan crop, when the record has marked lines, sits above the text and opens the scan viewer. `content.featured_line` or, for a phrase with no marked lines, `content.highlight` marks the quoted words in the extract: `quote` in the original, `translation` in an English translation. A translated record shows the English and discloses the original. Use `record_label` for the short subject in the source list and `record_qualification` for a qualification printed beside the passage. Comparisons open directly in their panel. Cited tables are open on arrival; further reading stays closed.

The dossier build adds a hash of each local stylesheet and script to its URL. A CSS or JavaScript change therefore requires a rebuild, and `--check` reports the affected pages as stale until then.

The source list uses each passage’s catalog date and `sort_year`. The first passage opens on arrival. Its panel shows the edited quotation or translation, with a direct link to the source and a “See this line” link when the scan has marked lines. Source details disclose the original wording of translated excerpts, translation credit and fuller citation. A reference without a quotation can show the title and link to the external text. Use `record_qualification` for a short qualification readers need beside the passage, such as a disputed sighting. Preserve the passage ID when correcting a text. Keep older bookmarks in `legacy_anchors`.

When a bibliographic title is too long for the source list, add a short work title under `source_labels` in the dossier. Each entry uses the passage ID as its key and can supply `work` and `author`. The full citation stays with the passage.

For a comparison, follow `data/dossiers/seacow.json`. Give the comparison an ID, root passage and title. The builder groups related editions that translate, copy or quote the root under a single source-list entry. Each edition keeps its own citation, scan link when available and bookmark. An optional table names its dataset in `data/`. The dataset specifies its row collection, columns and source links. Further reading comes from the species bibliography. New species using these elements need only data and assets.

Silphium and the great auk still use their own templates for galleries, maps and source indexes. All other species pages use the shared dossier. Standalone source pages can use `format: "reader"` with `language`, an optional translation and its credit, and scan metadata.

### Two species on one page

When the sources do not tell two species apart, both index entries can open one dossier. Give the first species the `page` and the second a `shared_page` with the same file name. The page lists the passages of both. Its `heading` in `data/dossiers/<first id>.json` (`name`, `subtitle_html`, `number`) replaces the first species' own name. The two Rodrigues tortoises share `rodrigues-tortoises.html` this way.

### Map a source or event

Use the `map` object in the Mauritius blue pigeon dossier as a small example. For an older page with its own template, the same object can live in `data/dossiers/<species-id>-map.json`. The inset shows the first region. Use `other_regions` for records that need a wider view.

Each place has coordinates in longitude, latitude order, a geographic reference, and a short description of how closely the account locates it. For an island or district, use a representative point and identify the precision. A place can link to several entries, and one entry can mention several places. Give each link the destination’s existing HTML ID, a brief label, and a sentence explaining what the source says about that place. Distinguish collection, trade, interviews and later custody in these summaries.

The map bounds, terrain sources, and image checksums are in `assets/maps/provenance.json`. Markers and terrain share the projection in `scripts/atlas_basemap.py`.

A region too small for the Natural Earth outline can name its own `coast_file` in `assets/maps/provenance.json`, with the source and rights recorded beside it; the Rodrigues plate uses an OpenStreetMap outline and its map carries that credit. `python3 scripts/paint_basemap.py <land.geojson> <subset directory> --only <region>` repaints one plate.

## Scientific studies

Each species page lists recent scientific work on the species near the end of the page (`science.css`, `science.js`): a summary, the authors' main findings, the material examined and links to published datasets, filterable by topic. Records live in `data/science.json` under the species ID, with the date of the literature search in `searched`. Text fields allow `<i>` for taxon names, and `{study-id}` links to another study on the page. `headline` is the one-sentence result shown in the collapsed row; the `summary` then opens with the study. `atlas_passages` links a study's use of historical sources to passages in the dossier, and each linked passage panel links back to the study. `qualification` notes later work on the page; `later_work` (`disputed`, `revised` or `confirmed`) adds a tag to the row. A block may list `specimens` (name, holder, catalogue number, the holder's record URL, and the studies that examine it). `topic` is one of the keys in `scripts/build_science.py`. The bars in the section header filter the list by year, or by five-year period when the studies span thirty years or more.

`scripts/harvest_science.py` finds candidates through OpenAlex and DataCite; drafts are checked and copied in with `scripts/promote_science.py`. The working files are in `research/science/` (see its README).

## Build and checks

```sh
python3 scripts/build_site.py
python3 scripts/build_site.py --check
python3 -m unittest discover -s tests -v
```

`--check` writes nothing. It rejects invalid references, duplicate IDs, broken note targets, stale generated pages, and missing local links, assets, or fragments. It does not check remote availability, factual truth, copyright, or translation quality. The build is deterministic and only rewrites changed outputs.

## Import passages from the research pilot

The research pilot indexes OCR and the atlas publishes extracts taken from the printed page. For the Mauritius blue pigeon, this query of the local pilot corpus retrieves Rothschild’s bibliography on printed p. 163. It gives the work, page, and plate for Sonnerat’s earlier description. The same query retrieves a passage on a Rodrigues pigeon on p. 164.

```sh
python3 research/extinction-pilot/scripts/pilot.py search '"Alectroenas nitidissima" OR "pigeon hollandais" OR "Columba nitidissima"' --limit 12
```

Open the cited edition. Transcribe the words from the printed page, record who made the translation, and identify the lines on the saved scan. Put the selected evidence into a JSON array under `research/extinction-pilot/data/curated/atlas-passages/`. The blue pigeon file is a worked example based on the pilot’s `evidence_template.json`. Each row has a permanent passage ID, the reason for the species identification, a page URL, and the SHA-256 of the local scan. A `discovery_page_ids` entry points to the pilot page that led to the edition. Keep a reported observation date separate from the publication year. Record references to earlier accounts in `relationships`.

Use the research IDs in `taxon_ids`. The pilot’s `taxa.json` records the corresponding `atlas_species_id` wherever the names differ.

```sh
python3 scripts/ingest_passages.py
python3 scripts/ingest_passages.py --check
python3 scripts/build_site.py
python3 scripts/build_site.py --check
```

The importer reads all evidence files in that folder by default. Pass a file path to select one. It generates the catalog entry, authority link, cited extract and import provenance (`research.imported_evidence`) in `data/passages.json`. A second import leaves matching records untouched. To correct an imported extract, edit its input and run the importer with `--replace PASSAGE-ID`. The import validates the full batch before writing. A changed scan, unresolved authority, missing field or conflicting ID stops the import. Input fields such as `review_status` from the pilot template are ignored. This path supports a quotation on one printed page; longer transcriptions can use the existing full source-reader format.

Manuscript records may add `page_label` (for example `fol. 141r`, shown in place of `p. N`) and `date_label` (for example `17 Apr 1615`, shown in place of the year). A text printed long after it was written may add `sort_year`, the year it is listed under; `publication_date` stays the year of the edition quoted.

## Page scans

Shared-reader records can supply `scans`, an ordered list of `{src, label, caption, url}`. The first entry must match `facsimile_path`. The reader shows page buttons, updates the archive link and caption, and enlarges the selected scan. Store local image files with an image manifest recording the edition, printed page, archive download URL, holding institution, and rights. Check the printed page itself: Internet Archive image numbers can differ from scandata leaf numbers and can skip plates.

The dodo records use original editions for Clusius (1605), Herbert (1634), and Cauche (1651). L’Estrange uses the printed transcription in Strickland and Melville (1848), p. 22; it is not a manuscript image. Latin and French extracts use the English text printed in that volume’s appendix. The source record, edition date, and caption distinguish these editions.

## Public research notes

`data/research-notes.json` selects edited passage IDs by species and supplies a brief historical context for each group. It contains no second copy of the transcription. `scripts/build_research_notes.py` renders `research-notes.html` and a stable `research-notes-<species-id>.html` page using the shared passage records, scans, citations and authority links. Each passage has an anchor for citation; its full source record remains available separately.

Set `notes_page` on the corresponding species entry. A species with a dossier links to its notes from that dossier; an entry without a dossier can link directly to its notes from the homepage. Create pages only when there is substantive material, rather than empty placeholders. The build rejects notes referencing another species, repeated passages, passages without a transcription, or missing scans.

To preserve a research foray, move selected passages into `data/passages.json`, preserve facsimile provenance and rights in the relevant asset manifest, and select them in `data/research-notes.json`. Keep search logs, OCR, failed searches and unfinished archival leads under `research/extinction-pilot/`; the public build does not read them. Public context should describe the historical testimony and its particular uncertainties, without reporting the agent's progress or claiming a discovery. Retain stable passage IDs and page URLs when correcting text.

The initial warrah records reproduce Tyssen's statement and rescue report from the parliamentary paper (1843), and the July inquiry and October letters in the Falkland Islands Magazine (1894). The Tyssen extract excludes the preceding covering letter and final signature; the magazine letters include Smith's coin postscript and the editor's reply. Line-end hyphenation is joined; paragraphing, typographical quotation marks and spacing are normalized. The scans show the complete printed pages. The magazine edition links use the Internet Archive's archived copy of the Jane Cameron National Archives PDF.


## Sea-cow passages and voyages

The three Korovin editions are indexed records in `data/passages.json`. Their `dossier_excerpt` objects hold the words printed in each edition, the translation credit and the scan. Each has a permanent anchor in the comparison. The voyage table and its JSON download use `data/seacow-voyages.json`. Keep documentary quantities and hunting estimates separate when adding a voyage.

A `featured_line` on a standalone source selects an exact substring of its transcription. Its page labels refer to the source’s existing scans. Each rectangle is `[x, y, width, height]` as fractions of the uncropped image, measured from the upper left. List rectangles in reading order. A quotation across a page break has one entry per printed page. Check the highlights on the final WebP images before building.
