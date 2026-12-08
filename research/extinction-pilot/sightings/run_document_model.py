"""Occasion model with detection measured by document type, for the dodo and two checks.

python3 research/extinction-pilot/sightings/run_document_model.py

Each VOC document's relative detection strength q is the mention rate of control animals
known to be present (deer, pigs, goats, tortoises) for its document type, relative to all
documents (from results/document-detection.json; small types are shrunk toward the
overall rate). Published ship and travel accounts, which are not in the VOC corpus, get
q = 1 (sensitivity: the highest VOC type). Runs:

- geese and the red hen as checks: both were present into the 1690s, and a document of
  1698 says the wild geese were gone;
- the dodo, on the full record and on 1638 onward only (the pre-1638 voyage list was
  compiled largely from accounts that mention the dodo, which inflates detection).
Writes results/document-model.json.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from effort_model import averaged, prob_extant  # noqa: E402
from estimators import ole  # noqa: E402

CONTROLS = ('deer', 'pigs', 'goats', 'tortoises')
SHRINK = 5  # pseudo-documents at the overall rate


def relative_strength():
    det = json.loads((HERE / 'results' / 'document-detection.json').read_text())
    docs = det['documents']
    overall = {k: sum(d['mentions'][k] for d in docs) / len(docs) for k in CONTROLS}
    base = sum(overall.values()) / len(CONTROLS)
    rel = {}
    for t in {d['type'] for d in docs}:
        sub = [d for d in docs if d['type'] == t]
        rates = [(sum(d['mentions'][k] for d in sub) + SHRINK * overall[k]) / (len(sub) + SHRINK) for k in CONTROLS]
        rel[t] = sum(rates) / len(CONTROLS) / base
    return {d['id']: d for d in docs}, rel


# Documents whose located scans the blind image reading showed to be another text
# (results/recall-reading-*.json): Ceylon letters, a Surat letter, the Cape day register.
# The runaway's report in Hugo's journal (VOC 4011, scan 0411): eleven years in the forest by
# January 1674, so his sightings are dated to 1663 at the earliest.
RUNAWAY = '1674-hugo-voc4011-171266'
SIMON = {RUNAWAY: 1663}
WILD = ('deer', 'pigs', 'goats', 'tortoises', 'geese', 'teal', 'red_hen', 'doves')


def strict(docs):
    """Stricter search rule: a VOC document counts only if the text search also finds a
    hunted or wild animal in it (not cattle, rats or fish alone). Since 2026-12-07 the
    scan ranges are checked on the images and recorded_fauna is set from reading them,
    so this rule is a check on that reading."""
    return lambda o: o['id'] not in docs or any(docs[o['id']]['mentions'][k] for k in WILD)


def trials(occ, docs, rel, detect_fn, voyage_q=1.0, start=None, include=lambda o: True, year_of=None):
    out = []
    for o in occ:
        if start and o['year'] < start or not include(o):
            continue
        y = (year_of or {}).get(o['id']) or o.get('year_to') or o['year']
        q = rel[docs[o['id']]['type']] if o['id'] in docs else voyage_q
        status = detect_fn(o)
        if status:
            out.append((y, 1.0, status, o['id'], q))
        elif o['recorded_fauna'] == 'yes' or o['target'] == 'absent_stated':
            out.append((y, 1.0, 'miss', o['id'], q))
    return sorted(out)


def run(name, tr, horizon, rows, genuine=0.5):
    post = averaged(tr, horizon=horizon, genuine=genuine)
    years = [t[0] for t in tr if t[2] == 'detect']
    try:  # OLE fails when the latest sightings share a year
        o = ole(years, k=min(10, len(years))) if len(years) >= 5 else None
    except (ValueError, ZeroDivisionError):
        o = None
    row = {'reading': name, 'detections': len(years), 'searches': sum(t[2] == 'miss' for t in tr),
           'last': post['last_certain'], 'median': post['median'], 'lower': post['lower'], 'upper': post['upper'],
           'b_weights': post['b_weights'], 'p_alive_10y_after_last': prob_extant(post, post['last_certain'] + 10),
           'ole': {k: round(o[k], 1) for k in ('estimate', 'lower', 'upper')} if o else None}
    rows.append(row)
    ole_txt = f"OLE {o['estimate']:.0f} ({o['lower']:.0f}-{o['upper']:.0f})" if o else 'OLE n/a'
    print(f"{name}\n   detections {row['detections']}, searches {row['searches']}, last {row['last']}: "
          f"{row['median']} ({row['lower']}-{row['upper']}), P(alive 10y after last) {row['p_alive_10y_after_last']:.2f} | {ole_txt}")


def main():
    occ = json.loads((HERE / 'dodo-occasions.json').read_text())['occasions']
    docs, rel = relative_strength()
    print('Relative detection strength by document type (controls: deer, pigs, goats, tortoises):')
    for t, v in sorted(rel.items(), key=lambda x: -x[1]):
        print(f'   {t:28s} {v:.2f}')
    print()
    rows = []
    names = json.loads((HERE / 'results' / 'dodo-names.json').read_text())['after_1662']['p_dodo_if_undescribed']

    # Checks: geese and the red hen. A document mentions them per the text search (VOC) or
    # the agent's reading (other accounts). Red hen includes "dodaersen" after 1664.
    def mentions(o, key):
        if any('gone' in w for w in (o.get('wild_birds') or [])):  # a statement of absence
            return False
        if key == 'geese' and o.get('geese_reading'):  # read on the images, 2026-12-07
            return o['geese_reading'] == 'wild'
        if o['id'] in docs:
            return docs[o['id']]['mentions'][key]
        return bool((o.get('birds_named') or {}).get('geese' if key == 'geese' else 'red_hen'))
    geese = lambda o: 'detect' if mentions(o, 'geese') else None
    # The runaway's cassowary-sized 'dodeersen' (1674) is not counted as the red hen.
    red_hen = lambda o: 'detect' if mentions(o, 'red_hen') or (o['year'] >= 1664 and o['target'] in ('named', 'relayed')
                                                               and o['id'] != RUNAWAY) else None
    for vq in (1.0, max(rel.values())):
        run(f'Geese, 1638 on; voyage accounts q={vq:.2f}', trials(occ, docs, rel, geese, vq, start=1638), 1760, rows)
        run(f'Red hen, 1638 on; voyage accounts q={vq:.2f}', trials(occ, docs, rel, red_hen, vq, start=1638), 1760, rows)

    # Dodo: as the pilot classifies the records (see run_occasions.py).
    red = ('1668-marshall', '1669-pretorius', '1673-hoffmann')
    undescribed = ('1673-hugo-cape', '1681-harry', '1685-lamotius')
    contested = undescribed + (RUNAWAY,)
    def dodo(o, islet=True, japan=True, contested_as=None):
        if o['id'].startswith(red) or o['target'] not in ('killed', 'seen', 'named', 'described', 'relayed'):
            return None
        if o['id'].startswith(contested):
            return contested_as
        if (o['id'] == '1662-arnhem' and not islet) or (o['id'] == '1647-japan' and not japan):
            return None
        return 'detect'
    for vq in (1.0, max(rel.values())):
        run(f'Dodo D, full record; voyage q={vq:.2f}', trials(occ, docs, rel, dodo, vq), 1800, rows)
        run(f'Dodo D, 1638 on; voyage q={vq:.2f}', trials(occ, docs, rel, dodo, vq, start=1638), 1800, rows)
        run(f'Dodo E (mainland), full record; voyage q={vq:.2f}',
            trials(occ, docs, rel, lambda o: dodo(o, islet=False, japan=False), vq), 1800, rows)
        run(f'Dodo F (contested records uncertain), full record; voyage q={vq:.2f}',
            trials(occ, docs, rel, lambda o: dodo(o, contested_as='uncertain'), vq, year_of=SIMON), 1800, rows)
        for key, label in (('settlers_and_visitors', 'F2'), ('all_described', 'F3')):
            g = {o['id']: names[key]['p'] for o in occ if o['id'].startswith(undescribed)}
            run(f"Dodo {label} (undescribed dodo-names genuine w.p. {names[key]['p']}, runaway 0.5), full record; voyage q={vq:.2f}",
                trials(occ, docs, rel, lambda o: dodo(o, contested_as='uncertain'), vq, year_of=SIMON), 1800, rows,
                genuine={**g, RUNAWAY: 0.5})
    # Borrowed detection: the share of fauna-recording documents of 1638-1682 (q-weighted)
    # that mention geese, while geese were certainly present. If the dodo had been mentioned
    # as often as geese, or half or a quarter as often, what does the later silence imply?
    tr = [t for t in trials(occ, docs, rel, geese, 1.0, start=1638) if t[0] <= 1682]
    p_geese = sum(t[2] == 'detect' for t in tr) / sum(t[4] for t in tr)
    print(f'\nGeese mentioned per unit of document strength, 1638-1682: {p_geese:.3f}')
    ratio_path = HERE / 'results' / 'dodo-geese-ratio.json'
    # Measured shares (early voyage accounts) are added from results/dodo-geese-ratio.json.
    extra = json.loads(ratio_path.read_text())['shares_to_run'] if ratio_path.exists() else []
    shares = sorted(set([1.0, 0.5, 0.25] + extra), reverse=True)
    for share in shares:
        for label, kw, rule in (('D', {}, None), ('E (mainland)', {'islet': False, 'japan': False}, None),
                                ('D, strict searches', {}, strict(docs)),
                                ('E (mainland), strict searches', {'islet': False, 'japan': False}, strict(docs))):
            inc = rule or (lambda o: True)
            gt = [t for t in trials(occ, docs, rel, geese, 1.0, start=1638, include=inc) if t[0] <= 1682]
            p_g = sum(t[2] == 'detect' for t in gt) / sum(t[4] for t in gt)
            tr = trials(occ, docs, rel, lambda o: dodo(o, **kw), 1.0, start=1638, include=inc)
            # The mainland reading has no detection after 1638; use the 1638 record itself.
            post = averaged(tr, horizon=1800, p_fixed=p_g * share, bs=(0.0, 1.0))
            row = {'reading': f'Dodo {label}, 1638 on, detection fixed at {share:.3g} x geese', 'p_geese': p_g, 'p_per_document': p_g * share,
                   'searches': sum(t[2] == 'miss' for t in tr),
                   'last': post['last_certain'], 'median': post['median'], 'lower': post['lower'], 'upper': post['upper'],
                   'p_alive_10y_after_last': prob_extant(post, post['last_certain'] + 10)}
            rows.append(row)
            print(f"{row['reading']} (geese rate {p_g:.3f}): last {row['last']}, {row['median']} ({row['lower']}-{row['upper']}), "
                  f"P(alive 10y after last) {row['p_alive_10y_after_last']:.2f}")
    (HERE / 'results' / 'document-model.json').write_text(json.dumps({'relative_strength': rel, 'runs': rows}, indent=1) + '\n')


if __name__ == '__main__':
    main()
