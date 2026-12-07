"""Fetch NCBI sequence and read metadata for the atlas species and build a manifest.

python3 research/genomics/fetch_ncbi.py [--refresh]

Downloads GenBank records (with sequences) and SRA run tables, plus the BioSample records
the runs point to, into research/genomics/data/raw/ (Git-ignored), then writes
research/genomics/manifest.json: one row per sequence or sequencing run, with the specimen
details its submitters gave (voucher, isolate, place, date) and the study it belongs to.
No account or API key is used; requests are spaced to stay under NCBI's public rate limit.
"""
import csv
import io
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / 'data' / 'raw'
EUTILS = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
TAXA = {
    'dodo': 'Raphus cucullatus',
    'solitaire': 'Pezophaps solitaria',
    'great-auk': 'Pinguinus impennis',
    'seacow': 'Hydrodamalis gigas',
    'bluebuck': 'Hippotragus leucophaeus',
    'aurochs': 'Bos primigenius',
    'warrah': 'Dusicyon australis',
    'macaw': 'Ara tricolor',
    'tortoises': 'Cylindraspis',
}
REFRESH = '--refresh' in sys.argv


def get(endpoint, **params):
    params['tool'] = 'atlas-research'
    url = EUTILS + endpoint + '?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            time.sleep(0.4)
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode('utf-8')
        except Exception:
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f'failed: {url}')


def ids(db, term):
    out = get('esearch.fcgi', db=db, term=term, retmax=5000)
    return re.findall(r'<Id>(\d+)</Id>', out)


def cached(path, fetch):
    if path.exists() and not REFRESH:
        return path.read_text(encoding='utf-8')
    text = fetch()
    path.write_text(text, encoding='utf-8')
    return text


def batched(seq, n=200):
    for i in range(0, len(seq), n):
        yield seq[i:i + n]


def parse_genbank(text):
    """Accession, definition, length, reference title and source qualifiers per record."""
    rows = []
    for block in text.split('\n//'):
        if 'LOCUS' not in block:
            continue
        acc = re.search(r'^VERSION\s+(\S+)', block, re.M)
        length = re.search(r'^LOCUS\s+\S+\s+(\d+) bp', block, re.M)
        definition = re.search(r'^DEFINITION\s+(.+?)\n(?=\S)', block, re.M | re.S)
        title = re.search(r'^  TITLE\s+(.+?)\n(?=  \S|\S)', block, re.M | re.S)
        source = re.search(r'^     source\s+.+?(?=^     \S|^ORIGIN|\Z)', block, re.M | re.S)
        quals = {}
        if source:
            for key, value in re.findall(r'/(\w+)="([^"]*)"', source.group(0).replace('\n                     ', ' ')):
                quals.setdefault(key, value)
        clean = lambda m: re.sub(r'\s+', ' ', m.group(1)).strip() if m else None
        rows.append({'accession': acc.group(1) if acc else None, 'length': int(length.group(1)) if length else None,
                     'definition': clean(definition), 'reference_title': clean(title),
                     'organism': quals.get('organism'), 'specimen_voucher': quals.get('specimen_voucher'),
                     'isolate': quals.get('isolate'), 'country': quals.get('country') or quals.get('geo_loc_name'),
                     'collection_date': quals.get('collection_date'), 'tissue': quals.get('tissue_type'),
                     'note': quals.get('note'), 'organelle': quals.get('organelle')})
    return rows


def biosample_attributes(accessions):
    out = {}
    for batch in batched(sorted(accessions), 100):
        xml = get('efetch.fcgi', db='biosample', id=','.join(batch))
        for sample in ET.fromstring(xml).iter('BioSample'):
            acc = sample.get('accession')
            attrs = {a.get('attribute_name') or a.get('harmonized_name'): (a.text or '').strip()
                     for a in sample.iter('Attribute')}
            title = sample.findtext('.//Description/Title')
            out[acc] = {'title': title, **attrs}
    return out


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    manifest = {'built': time.strftime('%Y-%m-%d'), 'source': 'NCBI nuccore, SRA and BioSample', 'species': {}}
    for species, organism in TAXA.items():
        term = f'"{organism}"[Organism]'
        gb_ids = ids('nuccore', term)
        gb = cached(RAW / f'{species}.gb', lambda: ''.join(
            get('efetch.fcgi', db='nuccore', id=','.join(b), rettype='gbwithparts', retmode='text') for b in batched(gb_ids)))
        sequences = parse_genbank(gb)
        sra_ids = ids('sra', term)
        runinfo = cached(RAW / f'{species}-sra.csv', lambda: ''.join(
            get('efetch.fcgi', db='sra', id=','.join(b), rettype='runinfo', retmode='text') for b in batched(sra_ids))) if sra_ids else ''
        runs = [r for r in csv.DictReader(io.StringIO(runinfo)) if r.get('Run') and r['Run'] != 'Run']
        samples = sorted({r['BioSample'] for r in runs if r.get('BioSample')})
        attrs_path = RAW / f'{species}-biosample.json'
        if attrs_path.exists() and not REFRESH:
            attrs = json.loads(attrs_path.read_text())
        else:
            attrs = biosample_attributes(samples) if samples else {}
            attrs_path.write_text(json.dumps(attrs, ensure_ascii=False, indent=1))
        run_rows = [{'run': r['Run'], 'bioproject': r.get('BioProject'), 'biosample': r.get('BioSample'),
                     'sample_name': r.get('SampleName'), 'strategy': r.get('LibraryStrategy'),
                     'platform': r.get('Platform'), 'size_mb': int(r['size_MB']) if r.get('size_MB', '').isdigit() else None,
                     'bases': int(r['bases']) if r.get('bases', '').isdigit() else None,
                     'released': r.get('ReleaseDate'), 'sample': attrs.get(r.get('BioSample'), {})} for r in runs]
        manifest['species'][species] = {'organism': organism, 'sequences': sequences, 'runs': run_rows}
        total = sum(r['size_mb'] or 0 for r in run_rows)
        print(f'{species}: {len(sequences)} sequences, {len(run_rows)} runs ({total / 1024:.1f} GB), {len(samples)} biosamples')
    (HERE / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
