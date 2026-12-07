"""Join the NCBI manifest to the specimens listed in data/science.json.

python3 research/genomics/link_specimens.py

Matches catalogue numbers after removing spaces and punctuation, and lists each atlas
specimen with the sequences and sequencing runs that name it, plus vouchers in NCBI that
the atlas does not list. Writes research/genomics/specimen-links.json.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SPECIES_KEYS = {'saddle': 'tortoises', 'mauritius-tortoises': 'tortoises'}
# Vouchers and isolate names in NCBI that do not reduce to the atlas catalogue number,
# mapped by hand. Each needs the reason, and stays provisional until checked in the paper.
ALIASES = {
    'OUMNH 11605': ('oxford-dodo', 'OUMNH.ZC.11605 without the ZC prefix'),
    'DAU_NHM_37.3.15.47': ('nhmuk-1837-3-15-47', 'NHM register number with a two-digit year'),
    'MK135_Brussels': ('rbins-5355', 'Thomas et al. 2017 isolate name for the Brussels skin'),
    'LastGA2_Heart': ('nhmd-153070', 'isolate name for the female heart; NHMD 153070 holds the female organs'),
    'MK131_LastGA1': ('nhmd-153069', 'Thomas et al. 2017, Table 1 and Fig. 3a: MK131 is the male oesophagus NHMD 153069'),
}


def key(text):
    """Catalogue number reduced to letters and digits, without a leading BMNH/NHMUK."""
    k = re.sub(r'[^a-z0-9]', '', (text or '').lower())
    return re.sub(r'^(bmnh|nhmuk|nhm)', '', k)


def vouchers(manifest_species):
    out = []
    for s in manifest_species['sequences']:
        for field in ('specimen_voucher', 'isolate'):
            if s.get(field):
                out.append({'kind': 'sequence', 'id': s['accession'], 'voucher': s[field], 'length': s['length'],
                            'study': s['reference_title']})
    for r in manifest_species['runs']:
        sample = r['sample']
        v = sample.get('specimen_voucher') or sample.get('specimen voucher') or sample.get('isolate')
        if v:
            out.append({'kind': 'run', 'id': r['run'], 'voucher': v, 'bioproject': r['bioproject'],
                        'size_mb': r['size_mb'], 'strategy': r['strategy']})
    return out


def main():
    manifest = json.loads((HERE / 'manifest.json').read_text(encoding='utf-8'))['species']
    science = json.loads((ROOT / 'data/science.json').read_text(encoding='utf-8'))
    result = {}
    for species, block in science.items():
        mkey = SPECIES_KEYS.get(species, species)
        if mkey not in manifest:
            continue
        found = vouchers(manifest[mkey])
        linked, used = [], set()
        for item in block.get('specimens', []):
            # A catalogue field may hold two numbers separated by ';' or '('.
            keys = {key(part) for part in re.split(r'[;()]', item.get('catalogue') or '') if key(part)}
            hits = [dict(v, matched_by=ALIASES[v['voucher']][1]) if v['voucher'] in ALIASES else v for v in found
                    if (keys and key(v['voucher']) in keys) or ALIASES.get(v['voucher'], ('',))[0] == item['id']]
            used.update(v['voucher'] for v in hits)
            linked.append({'specimen': item['id'], 'name': item['name'], 'catalogue': item.get('catalogue'),
                           'sequence_data': hits})
        unlisted = sorted({v['voucher'] for v in found if v['voucher'] not in used})
        result[species] = {'atlas_specimens': linked, 'ncbi_vouchers_not_in_atlas': unlisted}
    (HERE / 'specimen-links.json').write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    for species, r in result.items():
        n = sum(1 for s in r['atlas_specimens'] if s['sequence_data'])
        print(f'{species}: {n}/{len(r["atlas_specimens"])} atlas specimens have sequence data; '
              f'{len(r["ncbi_vouchers_not_in_atlas"])} other vouchers in NCBI')
        for s in r['atlas_specimens']:
            if s['sequence_data']:
                print('   ', s['catalogue'], '->', ', '.join(sorted({d['id'] for d in s['sequence_data']}))[:120])


if __name__ == '__main__':
    main()
