"""How many animal mentions does the machine-text search miss? Compares the blind readings of
sample pages from the images (results/recall-reading-A.json, -B.json) with the text
search on the same pages (results/recall-key.json, written before the reading and kept
out of the readers' reach until it was finished).

python3 research/extinction-pilot/sightings/recall.py

The sample: 23 documents drawn at random by type (results/recall-sample.json); in each,
every page if 12 or fewer, otherwise every page the search flagged plus 12 random others.
Unflagged pages are weighted by the inverse of their sampling fraction, so that recall
estimates refer to all pages of the sampled documents. Writes results/recall.json.
"""
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

import document_detection as dd

HERE = Path(__file__).resolve().parent
PAIRS = {  # search term -> reader field
    'deer': 'deer', 'pigs': 'pigs', 'goats': 'goats', 'tortoises': 'tortoises', 'geese': 'geese',
    'teal': 'teal_ducks', 'red_hen': 'red_hen_or_dodo', 'doves': 'doves', 'birds_generic': 'other_birds',
}


def main():
    key = {k['scan_id']: k for k in json.loads((HERE / 'results' / 'recall-key.json').read_text())}
    reading = {}
    for part in ('A', 'B'):
        for p in json.loads((HERE / 'results' / f'recall-reading-{part}.json').read_text())['pages']:
            reading[p['scan_id']] = p
    sample = json.loads((HERE / 'results' / 'recall-sample.json').read_text())['documents']
    con = sqlite3.connect(f'file:{dd.DB}?mode=ro', uri=True)
    # Sampling weights for unflagged pages: total unflagged pages / unflagged pages drawn.
    total_unflagged, drawn_unflagged = defaultdict(int), defaultdict(int)
    for d in sample:
        seen = set()
        for s in d['sources']:
            for n in dd.scan_numbers(s['scans']):
                if (s['inventory'], n) in seen:
                    continue
                seen.add((s['inventory'], n))
                r = con.execute('select text from pages where inventory=? and sequence=?', (s['inventory'], n)).fetchone()
                if r and not any(re.search(p, r[0].lower()) for p in dd.TERMS.values()):
                    total_unflagged[d['id']] += 1
    for k in key.values():
        if k['random_draw']:
            drawn_unflagged[k['document']] += 1
    weight = lambda k: (total_unflagged[k['document']] / drawn_unflagged[k['document']]) if k['random_draw'] else 1.0

    pages = [(key[s], r) for s, r in reading.items() if s in key and r.get('legible') != 'no']
    out = {'pages_read': len(reading), 'pages_legible': len(pages), 'by_animal': {}}
    print(f'{len(reading)} pages read, {len(pages)} legible or partly legible\n')
    print(f"{'animal':14s} {'reader+':>8s} {'search+':>8s} {'both':>6s} {'recall':>7s} {'precision':>9s}  (recall weighted to all pages)")
    for term, field in PAIRS.items():
        tp = fn = fp = 0.0
        n_reader = n_search = n_both = 0
        for k, r in pages:
            s, h = k['regex'][term], bool(r['mentions'].get(field))
            w = weight(k)
            n_reader += h; n_search += s; n_both += s and h
            if h and s:
                tp += w
            elif h:
                fn += w
            elif s:
                fp += w
        rec = tp / (tp + fn) if tp + fn else None
        prec = n_both / n_search if n_search else None
        out['by_animal'][term] = {'reader_pages': n_reader, 'search_pages': n_search, 'both': n_both,
                                  'recall_weighted': rec, 'precision': prec}
        print(f"{term:14s} {n_reader:8d} {n_search:8d} {n_both:6d} {rec if rec is None else round(rec, 2)!s:>7s} "
              f"{prec if prec is None else round(prec, 2)!s:>9s}")
    # Document level, for documents read in full (12 pages or fewer).
    full = [d['id'] for d in sample if sum(1 for k in key.values() if k['document'] == d['id']) and
            not any(k['random_draw'] and drawn_unflagged[d['id']] < total_unflagged[d['id']] for k in key.values() if k['document'] == d['id'])]
    doc = {}
    for term, field in PAIRS.items():
        hits = found = 0
        for d in full:
            ps = [(k, r) for k, r in pages if k['document'] == d]
            if any(r['mentions'].get(field) for _, r in ps):
                hits += 1
                found += any(k['regex'][term] for k, _ in ps)
        doc[term] = {'documents_mentioning': hits, 'found_by_search': found}
    out['documents_read_in_full'] = len(full)
    out['document_level'] = doc
    print(f'\nDocuments read in full: {len(full)}')
    for t, v in doc.items():
        print(f"   {t:14s} mentioned in {v['documents_mentioning']}, search found {v['found_by_search']}")
    (HERE / 'results' / 'recall.json').write_text(json.dumps(out, indent=1) + '\n')


if __name__ == '__main__':
    main()
