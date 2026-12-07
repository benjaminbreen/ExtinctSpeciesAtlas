# Genomic data for the atlas species

Internal research material; nothing here feeds the public site.

- `fetch_ncbi.py` downloads GenBank records (with sequences), SRA run tables and BioSample records for nine taxa into `data/raw/` (Git-ignored, about 6 MB), and writes `manifest.json`: one row per sequence or sequencing run, with the voucher, isolate, place, date and study its submitters gave. Raw reads are not downloaded.
- `link_specimens.py` joins the manifest to the specimen lists in `data/science.json` and writes `specimen-links.json`. Catalogue numbers are matched after removing punctuation; a short alias table covers isolate names that do not reduce to a catalogue number (each with its reason and source).

```sh
python3 research/genomics/fetch_ncbi.py
python3 research/genomics/link_specimens.py
```

## What the manifest holds (built 7 Dec 2026)

| Species | GenBank sequences | Near-complete mitogenomes | Sequencing runs (size) |
|---|---|---|---|
| Dodo | 4 | 2 (one genome, two records) | none |
| Rodrigues solitaire | 3 | 1 | none |
| Great auk | 45 | 44 | 15 (80 GB): includes a 2025 nuclear-genome project from the female organs of the last Eldey pair (PRJNA1228327, 75 GB) |
| Steller's sea cow | 95 | 3 | 120 (2.3 TB): 12 genomes in ENA PRJEB43951, one in PRJNA484555 |
| Bluebuck | 11 | 10 | 47 (724 GB): high-coverage genome PRJNA950236 (448 GB) |
| Aurochs | 342 | 37 | 1,146 (2.3 TB) |
| Warrah | 10 | 0 | none |
| Cuban macaw | 3 | 3 | 2 (48 GB) |
| Mascarene tortoises | 31 | 10 | none |

Of the 41 specimens in the atlas's "Specimens studied" lists that belong to these species, 21 have sequence data under their catalogue number or a mapped isolate name.

## Found while building it

- BioProject PRJNA1226911 (University of Copenhagen, 2025) reports that the great auk skin in Cincinnati (Cincinnati Museum Center B34449, bought by G. D. Rowley in 1869) matches the organs of the last female killed on Eldey in 1844. The study is Cavill et al. 2025, *Zoological Journal of the Linnean Society* 205(1): zlaf097. The literature harvest missed it. It was added to the atlas on 7 Dec 2026; see `findings-2026-12-07.md`.
- BioProject PRJNA1228327 (University of Copenhagen, 2025) is a nuclear genome from the same female's heart (NHMD 153070), with heterozygosity, runs of homozygosity, PSMC and genetic-load analyses planned. No publication was found in this check.
