"""Copy checked study drafts into data/science.json.

python3 scripts/promote_science.py SPECIES_ID [--only ID ...] [--exclude ID ...] [--searched YYYY-MM-DD]
python3 scripts/promote_science.py SPECIES_ID --enrich

Reads research/science/drafts/<species>.json. Working fields (evidence, read) stay in the draft.
Studies already in data/science.json are replaced by their draft; others are kept, and so are
fields added after drafting (headline, later_work) when the draft lacks them.

With --enrich, reads research/science/enrich/<species>.json instead and adds its headlines,
passage links and specimen list to the published studies.
"""
import argparse
import json
from datetime import date

from atlas_data import ROOT
import build_science

INTERNAL = ('evidence', 'read', 'notes')
KEPT = ('headline', 'later_work')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('species')
    parser.add_argument('--only', nargs='+', help='study IDs to copy (default: all drafts)')
    parser.add_argument('--exclude', nargs='+', default=[], help='draft IDs to hold back')
    parser.add_argument('--searched', default=None, help='date of the literature search (default: the candidates file)')
    parser.add_argument('--enrich', action='store_true', help='merge headlines, passage links and specimens')
    args = parser.parse_args()
    if args.enrich:
        return enrich(args.species)
    draft = json.loads((ROOT / 'research/science/drafts' / f'{args.species}.json').read_text(encoding='utf-8'))
    candidates = ROOT / 'research/science/candidates' / f'{args.species}.json'
    searched = args.searched or (json.loads(candidates.read_text(encoding='utf-8'))['harvested']
                                 if candidates.exists() else date.today().isoformat())
    path = ROOT / 'data/science.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    block = data.setdefault(args.species, {'searched': searched, 'studies': []})
    block['searched'] = searched
    drafted = {s['id'] for s in draft['studies']}
    if not set(args.only or []) | set(args.exclude) <= drafted:
        parser.error('unknown draft ID in --only or --exclude')
    chosen = [s for s in draft['studies'] if (not args.only or s['id'] in args.only) and s['id'] not in args.exclude]
    published = {s['id']: s for s in block['studies']}
    for study in chosen:
        study = {k: v for k, v in study.items() if k not in INTERNAL and v not in (None, '')}
        study['topic'] = study['topic'].replace(' ', '-')
        study.setdefault('datasets', [])
        earlier = published.get(study['id'], {})
        study.update({k: earlier[k] for k in KEPT if k in earlier and k not in study})
        published[study['id']] = study
    block['studies'] = sorted(published.values(), key=lambda s: (-s['year'], s['id']))
    build_science.validate(args.species, block, None)  # passage links are checked by the site build
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{args.species}: {len(chosen)} studies copied; {len(block["studies"])} published')


def enrich(species):
    extra = json.loads((ROOT / 'research/science/enrich' / f'{species}.json').read_text(encoding='utf-8'))
    path = ROOT / 'data/science.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    block = data[species]
    studies = {s['id']: s for s in block['studies']}
    unknown = (set(extra.get('headlines', {})) | set(extra.get('atlas_passages', {}))) - set(studies)
    if unknown:
        raise SystemExit(f'{species}: unknown studies {", ".join(sorted(unknown))}')
    for sid, text in extra.get('headlines', {}).items():
        study = studies[sid]
        ordered = {}
        for key, value in study.items():  # place the headline after the summary
            if key != 'headline':
                ordered[key] = value
            if key == 'summary':
                ordered['headline'] = text
        study.clear()
        study.update(ordered)
    for sid, item in extra.get('atlas_passages', {}).items():
        refs = studies[sid].setdefault('atlas_passages', [])
        refs.extend(r for r in item['add'] if r not in refs)
    specimens = [{k: v for k, v in item.items() if k not in INTERNAL and v is not None}
                 for item in extra.get('specimens', [])]
    if specimens:
        block['specimens'] = specimens
    else:
        block.pop('specimens', None)
    build_science.validate(species, block, None)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{species}: {len(extra.get("headlines", {}))} headlines, '
          f'{sum(len(i["add"]) for i in extra.get("atlas_passages", {}).values())} passage links, {len(specimens)} specimens')


if __name__ == '__main__':
    main()
