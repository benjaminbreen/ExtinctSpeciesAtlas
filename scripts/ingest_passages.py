"""Import single-page extracts from the research pilot into the atlas."""
import argparse
from contextlib import contextmanager
import fcntl
from hashlib import sha256
from html import escape
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit

from atlas_data import ROOT, read, validate


INPUT_DIR = ROOT / 'research/extinction-pilot/data/curated/atlas-passages'


def make_passage(evidence, species, root=ROOT):
    """Map the pilot's evidence fields to the public passage schema."""
    key = evidence['record_id']
    if not isinstance(key, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', key):
        raise ValueError(f'{key}: invalid passage ID')
    novelty = evidence.get('novelty_status', 'not_assessed')
    if novelty not in ('known', 'not_assessed', 'possible_new'):
        raise ValueError(f'{key}: requires an accepted passage')
    required = ('author', 'authority_id', 'title', 'edition', 'credit', 'source_id',
                'original_passage', 'language', 'printed_page', 'identification_argument',
                'evidence_type', 'summary', 'place_key')
    for field in required:
        if not isinstance(evidence.get(field), str) or not evidence[field].strip():
            raise ValueError(f'{key}: missing {field}')
    if evidence.get('translation') and not (evidence.get('translation_credit') or '').strip():
        raise ValueError(f'{key}: translation credit is required')
    url = urlsplit(evidence['scan_url'])
    if url.scheme not in ('https', 'http') or not url.hostname:
        raise ValueError(f'{key}: invalid scan URL')
    scan = root / evidence['scan']
    if not scan.resolve().is_relative_to((root / 'assets').resolve()) or not scan.is_file():
        raise ValueError(f'{key}: expected a local scan in assets/')
    if sha256(scan.read_bytes()).hexdigest() != evidence['scan_sha256']:
        raise ValueError(f'{key}: scan differs from the recorded image')
    regions = evidence['regions']
    if not regions:
        raise ValueError(f'{key}: missing line positions')
    for x, y, width, height in regions:
        if not (0 <= x < x + width <= 1.00001 and 0 <= y < y + height <= 1.00001):
            raise ValueError(f'{key}: line outside the scan')
    taxa = evidence['taxon_ids']
    if not isinstance(taxa, list) or not taxa or any(s not in species for s in taxa):
        raise ValueError(f'{key}: unknown or missing taxon')
    atlas_ids = [species[taxon]['id'] for taxon in taxa]
    dossier = species[taxa[0]]['page'] or species[taxa[0]].get('shared_page')
    if not dossier:
        raise ValueError(f'{key}: the species needs a dossier URL')
    year = evidence['publication_date']
    if type(year) is not int:
        raise ValueError(f'{key}: publication_date must be a print year')
    # A text printed long after it was written is listed under the year it was written.
    sort_year = evidence.get('sort_year', year)
    if type(sort_year) not in (int, float):
        raise ValueError(f'{key}: sort_year must be a year')
    href = f'./{dossier}#{key}'
    author, title, page = (evidence[k] for k in ('author', 'title', 'printed_page'))
    authority = evidence['authority_id']
    # Manuscripts are cited by folio and day; printed books keep the page and year.
    page_label = evidence.get('page_label') or f'p. {page}'
    date_label = evidence.get('date_label') or str(year)
    heading = (f'<a class="catalog-author" href="./authorities.html#{escape(authority)}">{escape(author)}</a> '
               f'<em>{escape(title)}</em>, {escape(page_label)}')
    relationships = evidence.get('relationships', [])
    if set(evidence.get('related_record_ids', [])) - {r['passage_id'] for r in relationships}:
        raise ValueError(f'{key}: specify the relationship to each related passage')

    excerpt = {k: evidence[k] for k in ('author', 'title', 'language', 'edition', 'credit',
                                        'place_key', 'regions')}
    excerpt.update(year=year, page=page, quote=evidence['original_passage'],
                   translation=evidence.get('translation'), translation_credit=evidence.get('translation_credit'),
                   scan='./' + scan.resolve().relative_to(root.resolve()).as_posix(),
                   source_url=evidence['scan_url'], note=evidence.get('note', ''))
    if evidence.get('page_label'):
        excerpt['page_label'] = page_label
    # Keep the seed page and the published edition distinct when a citation led to an earlier book.
    history = {k: evidence[k] for k in ('source_id', 'scan_sha256', 'identification_argument',
               'discovery_page_ids', 'observation_date', 'place_verbatim', 'place_interpretation',
               'wild_captive_traded', 'dependency_family', 'scholarship_check') if evidence.get(k)}
    record = dict(id=key, species_ids=atlas_ids, authority_id=authority, page=None, format=None,
        catalog=dict(anchor='ref-' + key, sort_year=sort_year, sort_author=author, date_label=date_label,
                     heading_html=heading, kind=evidence['evidence_type'], href=href,
                     link_label='Read passage ↗', aria_label=None, summary_html=escape(evidence['summary'])),
        authority_work=dict(label=f'{title} ({year}), {page_label}', href=href),
        content=None, dossier_excerpt=excerpt,
        research=dict(novelty_status=novelty, relationships=relationships, imported_evidence=history))
    if evidence.get('record_label'):
        record['record_label'] = evidence['record_label']
    return record


def merge_passages(current, incoming, replacements):
    """Keep existing order and reject collisions before any file is written."""
    merged = {r['id']: r for r in current}
    if len(merged) != len(current):
        raise ValueError('duplicate ID in published passages')
    selected = set()
    for record in incoming:
        key = record['id']
        if key in selected:
            raise ValueError(f'{key}: duplicate ID in import inputs')
        selected.add(key)
        old = merged.get(key)
        if old and old != record:
            if 'imported_evidence' not in old['research']:
                raise ValueError(f'{key}: ID belongs to a separately edited passage')
            if key not in replacements:
                raise ValueError(f'{key}: differs from published record. Pass --replace {key} to apply the change')
        merged[key] = record
    if replacements - selected:
        raise ValueError('replacement ID missing from the input')
    excerpts = {}
    for key, record in merged.items():
        excerpt = record.get('dossier_excerpt')
        if excerpt:
            identity = (excerpt['source_url'], ' '.join(excerpt['quote'].split()))
            if identity in excerpts:
                raise ValueError(f'{key}: same passage on the same page as {excerpts[identity]}')
            excerpts[identity] = key
    return list(merged.values())


@contextmanager
def catalog_lock(directory):
    # Replacing passages.json changes its inode. Lock the stable directory instead.
    fd = os.open(directory, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def ingest(inputs, check=False, replacements=()):
    atlas = {s['id']: s for s in read('species')}
    taxa = json.loads((INPUT_DIR.parent / 'taxa.json').read_text(encoding='utf-8'))
    species = {}
    for taxon in taxa:
        atlas_id = taxon.get('atlas_species_id', taxon['taxon_id'])
        if atlas_id in atlas:
            species[taxon['taxon_id']] = atlas[atlas_id]
    incoming = []
    for path in inputs:
        for entry in json.loads(path.read_text(encoding='utf-8')):
            incoming.append(make_passage(entry, species))
    if not incoming:
        raise ValueError('no passages in the input')
    path = ROOT / 'data/passages.json'
    with catalog_lock(path.parent):
        current = read('passages')
        merged = merge_passages(current, incoming, set(replacements))
        validate(passages=merged)
        if merged != current:
            if check:
                raise ValueError('passages have not been imported')
            fd, name = tempfile.mkstemp(dir=path.parent)
            temporary = Path(name)
            try:
                with os.fdopen(fd, 'w', encoding='utf-8') as out:
                    os.fchmod(out.fileno(), path.stat().st_mode & 0o777)
                    json.dump(merged, out, ensure_ascii=False, indent=2)
                    out.write('\n')
                temporary.replace(path)
            finally:
                temporary.unlink(missing_ok=True)
    return len(incoming)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', nargs='*', type=Path, help='Evidence JSON files (default: all in atlas-passages/)')
    parser.add_argument('--check', action='store_true', help='Validate evidence and compare with published records without writing')
    parser.add_argument('--replace', action='append', default=[], metavar='ID', help='Apply a changed input to an earlier import')
    args = parser.parse_args()
    try:
        count = ingest(args.inputs or sorted(INPUT_DIR.glob('*.json')), args.check, args.replace)
    except (OSError, KeyError, ValueError, TypeError) as error:
        parser.exit(1, f'Ingestion failed: {error}\n')
    print(f'{count} imported {"passage matches" if count == 1 else "passages match"} the atlas records.')


if __name__ == '__main__':
    main()
