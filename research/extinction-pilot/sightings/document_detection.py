"""How often does each kind of Mauritius document mention animals known to be present?

python3 research/extinction-pilot/sightings/document_detection.py

For each VOC document in dodo-occasions.json, reads the machine text (HTR) of its scans
from the GLOBALISE corpus, classes the document by type from its catalogue description,
and records whether it mentions control animals that were certainly on Mauritius at the
time: introduced deer, pigs and goats, giant tortoises, and two native birds hunted for
food, geese and the red hen. The share of each type that mentions a native food bird,
in years when those birds were present, estimates how well that type of document "searched"
for a bird like the dodo. Writes results/document-detection.json.

HTR is noisy and scan ranges are estimated from folio numbers, so the counts are
approximate; see the write-up.
"""
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = Path.home() / 'Code' / 'Historical Mysteries' / 'globalise-drugs' / 'data' / 'voc.sqlite'

TERMS = {
    # Bare "hart" usually means hard or heart, and "gans" usually means whole; both are left out.
    'deer': r'\b(har|her)t+e?\s?bee|\bherten?\b|\bharten\b|\bhart(e)?vlees',
    'pigs': r'\bv[ae]r(c?k|ck)ens?\b',
    'goats': r'\bbock(en)?\b|\bgei?j?t(t)?en\b|\bgeijt(je|ie)s\b',
    # Tortoise words, but not the place names Schildpaddenmeer / -baai.
    'tortoises': r'sch?il[dt]{0,2}\s?pa[dt]{1,2}(en|e|s)?\b(?!meer|bae)',
    'geese': r'\bgan(s|ss|z)en\b|\bgansz\b|wilde\s+gans\b',
    'teal': r'\bte(e|ij)lingen\b',
    'red_hen': r've[lt]d?t?\s?hoen|veldhoen|dod[ae]+r|dodeer|dodaar',
    'doves': r'tortel|\bdui?j?ven\b|\bduijuen\b',
    'birds_generic': r'\bvogel(s|en|tjes)?\b',
}
TYPES = [
    ('day register', r'dagh?regist|dachregist|journael|journaal|dagverhael'),
    ('letter', r'missive|brief|extract|copie.*(missive|brief)'),
    ('report or memorandum', r'rapport|verbael|memorie|vertoog|relaas|instructie|consideratie|beschrijving'),
    ('resolutions', r'resolut'),
    ('declaration or attestation', r'verklaring|attestat|getuigenis|depositie|interrogat'),
]
BIRDS_PRESENT_UNTIL = 1690  # geese said gone by 1698; red hen last reported in the 1690s


def doc_type(description):
    d = description.lower()
    for name, pattern in TYPES:
        if re.search(pattern, d):
            return name
    return 'other'


def scan_numbers(spec):
    spec = spec.replace('–', '-').replace('—', '-')
    nums = []
    for part in re.split(r'[,;]\s*', spec):
        m = re.match(r'\s*(\d+)\s*(?:-\s*(\d+))?', part)
        if m:
            a = int(m.group(1))
            b = int(m.group(2) or a)
            nums.extend(range(a, b + 1))
    return nums


def main():
    con = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
    occ = json.loads((HERE / 'dodo-occasions.json').read_text())['occasions']
    rows = []
    for o in occ:
        srcs = [s for s in o['sources'] if s.get('inventory') and s.get('scans')]
        if not srcs:
            continue
        text, desc = '', ''
        for s in srcs:
            for n in scan_numbers(s['scans']):
                r = con.execute('select text from pages where inventory=? and sequence=?', (s['inventory'], n)).fetchone()
                if r:
                    text += '\n' + r[0]
            if s.get('catalogue_id'):
                c = con.execute('select description from catalogue where id=?', (s['catalogue_id'],)).fetchone()
                if c:
                    desc += ' ' + c[0]
        if not text:
            continue
        low = text.lower()
        hits = {k: bool(re.search(p, low)) for k, p in TERMS.items()}
        rows.append({'id': o['id'], 'year': o['year'], 'type': doc_type(desc or o.get('party', '')),
                     'pages': text.count('\n'), 'words': len(low.split()), 'mentions': hits,
                     'agent_recorded_fauna': o['recorded_fauna'], 'agent_wild_birds': bool(o.get('wild_birds'))})
    # Rates by type
    by = defaultdict(list)
    for r in rows:
        by[r['type']].append(r)
    table = {}
    for t, rs in sorted(by.items()):
        present = [r for r in rs if r['year'] <= BIRDS_PRESENT_UNTIL]
        def rate(sub, key):
            return round(sum(r['mentions'][key] for r in sub) / len(sub), 3) if sub else None
        food_bird = [r['mentions']['geese'] or r['mentions']['red_hen'] or r['mentions']['teal'] for r in present]
        any_bird = [food_bird[i] or r['mentions']['doves'] or r['mentions']['birds_generic'] for i, r in enumerate(present)]
        table[t] = {'documents': len(rs), 'documents_to_1690': len(present),
                    'median_words': sorted(r['words'] for r in rs)[len(rs) // 2],
                    'native_food_bird_to_1690': round(sum(food_bird) / len(food_bird), 3) if food_bird else None,
                    'any_bird_to_1690': round(sum(any_bird) / len(any_bird), 3) if any_bird else None,
                    **{k: rate(rs if k in ('deer', 'pigs', 'goats', 'tortoises', 'birds_generic') else present, k) for k in TERMS}}
    out = {'documents': rows, 'by_type': table,
           'note': 'Introduced mammals and tortoises: all years. Geese, red hen, doves: documents to 1690.'}
    (HERE / 'results' / 'document-detection.json').write_text(json.dumps(out, indent=1) + '\n')
    print(f'{len(rows)} VOC documents with text\n')
    hdr = ['documents', 'documents_to_1690', 'median_words', 'native_food_bird_to_1690', 'any_bird_to_1690'] + list(TERMS)
    print('type'.ljust(28) + ''.join(h[:10].rjust(11) for h in hdr))
    for t, v in table.items():
        print(t.ljust(28) + ''.join(str(v[h]).rjust(11) for h in hdr))


if __name__ == '__main__':
    main()
