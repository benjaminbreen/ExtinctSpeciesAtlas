"""Find recent scientific studies and datasets for the species in research/science/queries.json.

python3 scripts/harvest_science.py [SPECIES_ID ...] [--since YYYY-MM-DD]

Writes research/science/candidates/<species>.json for triage. Nothing here is published:
a study reaches the site only when an edited record is added to data/science.json.
Works are found through OpenAlex (title and abstract search) and Crossref (bibliographic
search, which catches works missing from OpenAlex's search index), and datasets through DataCite.
Set OPENALEX_API_KEY to use a personal OpenAlex key instead of the shared anonymous budget.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date

from atlas_data import ROOT

RESEARCH = ROOT / 'research' / 'science'
AGENT = 'ExtinctSpeciesAtlas-science-harvest/0.1'
WORK_FIELDS = ('id,doi,title,publication_year,publication_date,type,primary_location,open_access,'
               'authorships,abstract_inverted_index,cited_by_count')
# OpenAlex types that are not research reports in their own right.
SKIP_TYPES = {'paratext', 'erratum', 'retraction', 'editorial', 'letter', 'peer-review'}
# GBIF occurrence downloads are per-user query exports; DiSSCo issues one DOI per specimen.
NOISE_PREFIXES = ('10.15468/dl.',)
SPECIMEN_PREFIXES = ('10.3535/',)
# ResearchHub posts that advertise downloads of other works.
SPAM_PREFIXES = ('10.55277/researchhub',)


def get(url):
    request = urllib.request.Request(url, headers={'User-Agent': AGENT, 'Accept': 'application/json'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=40) as response:
                return json.load(response)
        except OSError as error:
            if attempt == 2:
                raise
            print(f'  retrying after {error}', file=sys.stderr)
            time.sleep(10 * (attempt + 1))


def doi_key(doi):
    return (doi or '').lower().removeprefix('https://doi.org/').strip() or None


def abstract(inverted):
    if not inverted:
        return ''
    words = sorted((position, word) for word, positions in inverted.items() for position in positions)
    return ' '.join(word for _, word in words)


def openalex(term, since, max_pages=5):
    params = {'filter': f'title_and_abstract.search:{term},from_publication_date:{since}',
              'select': WORK_FIELDS, 'per_page': 100, 'page': 1}
    if key := os.environ.get('OPENALEX_API_KEY'):
        params['api_key'] = key
    # Numbered pages: OpenAlex allows cursor paging only with a key.
    while True:
        page = get('https://api.openalex.org/works?' + urllib.parse.urlencode(params))
        for work in page['results']:
            if work.get('type') in SKIP_TYPES or work.get('type') == 'dataset':
                continue  # datasets come from DataCite
            location = work.get('primary_location') or {}
            source = location.get('source') or {}
            yield {
                'doi': doi_key(work.get('doi')),
                'openalex': work['id'],
                'title': work.get('title') or '',
                'year': work.get('publication_year'),
                'date': work.get('publication_date'),
                'type': work.get('type'),
                'venue': source.get('display_name'),
                'authors': [a['author']['display_name'] for a in work.get('authorships', [])],
                'open_access_url': (work.get('open_access') or {}).get('oa_url'),
                'cited_by': work.get('cited_by_count'),
                'abstract': abstract(work.get('abstract_inverted_index')),
                'found_by': [f'openalex: {term}'],
            }
        if params['page'] * params['per_page'] >= page['meta']['count'] or params['page'] >= max_pages:
            if params['page'] >= max_pages and page['meta']['count'] > params['page'] * params['per_page']:
                print(f"  {term}: stopped at {max_pages} pages of {page['meta']['count']} results", file=sys.stderr)
            break
        params['page'] += 1


# Crossref record types that are research publications.
CROSSREF_TYPES = {'journal-article', 'posted-content', 'book-chapter', 'proceedings-article', 'monograph', 'report'}


def crossref(term, since, rows=200):
    """Crossref title search, kept only when every word of the term appears in the title or
    abstract, since Crossref ranks loosely related records. Crossref does not stem, so a
    common name is also searched in the plural ('great auks')."""
    phrase = term.strip('"')
    words = re.findall(r'\w+', phrase.lower())
    seen = set()
    for query in dict.fromkeys((phrase, phrase + 's')):
        params = {'query.title': query, 'filter': f'from-pub-date:{since}', 'rows': rows,
                  'select': 'DOI,title,type,issued,container-title,author,abstract'}
        page = get('https://api.crossref.org/works?' + urllib.parse.urlencode(params))
        for item in page['message']['items']:
            doi = doi_key(item.get('DOI'))
            if item.get('type') not in CROSSREF_TYPES or doi in seen or (doi or '').startswith(SPAM_PREFIXES):
                continue
            seen.add(doi)
            title = re.sub(r'<[^>]+>', '', ' '.join(item.get('title') or []))
            summary = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', item.get('abstract') or '')).strip()
            if not all(re.search(r'\b' + re.escape(w), (title + ' ' + summary).lower()) for w in words):
                continue
            parts = (item.get('issued') or {}).get('date-parts') or [[None]]
            yield {
                'doi': doi,
                'openalex': None,
                'title': title,
                'year': parts[0][0],
                'date': '-'.join(str(x) for x in parts[0] if x),
                'type': item.get('type'),
                'venue': ' '.join(item.get('container-title') or []) or None,
                'authors': [' '.join(filter(None, (a.get('given'), a.get('family')))) for a in item.get('author', [])],
                'open_access_url': None,
                'cited_by': None,
                'abstract': summary,
                'found_by': [f'crossref: {term}'],
            }


def datacite(term, since):
    params = {'query': term, 'resource-type-id': 'dataset', 'page[size]': 100,
              'query-fields': 'titles.title,descriptions.description,subjects.subject'}
    page = get('https://api.datacite.org/dois?' + urllib.parse.urlencode(params))
    for item in page.get('data', []):
        a = item['attributes']
        if (a.get('doi') or '').lower().startswith(NOISE_PREFIXES):
            continue
        year = a.get('publicationYear')
        if year and str(year) < since[:4]:
            continue
        related = [r for r in a.get('relatedIdentifiers') or []
                   if r.get('relationType') in ('IsSupplementTo', 'IsCitedBy', 'IsReferencedBy', 'IsDerivedFrom')]
        yield {
            'doi': doi_key(a.get('doi')),
            'title': (a.get('titles') or [{}])[0].get('title', ''),
            'year': year,
            'repository': a.get('publisher') if isinstance(a.get('publisher'), str) else (a.get('publisher') or {}).get('name'),
            'url': a.get('url'),
            'related': [f"{r.get('relationType')}: {r.get('relatedIdentifier')}" for r in related],
            'found_by': [f'datacite: {term}'],
        }


def merge(rows):
    merged = {}
    for row in rows:
        key = re.sub(r'\.v\d+$', '', row['doi'] or '') or row.get('openalex') or row['title'].lower()
        if key in merged:
            merged[key]['found_by'] = sorted(set(merged[key]['found_by']) | set(row['found_by']))
            for field, value in row.items():  # fill gaps in a Crossref row from OpenAlex, and the reverse
                if not merged[key].get(field) and value:
                    merged[key][field] = value
        else:
            merged[key] = row
    return merged


def harvest(species_id, config, since):
    since = since or config['since']
    curated = json.loads((ROOT / 'data' / 'science.json').read_text(encoding='utf-8')).get(species_id, {})
    included = {doi_key(s['doi']) for s in curated.get('studies', []) if s.get('doi')}
    included |= {doi_key(d['doi']) for s in curated.get('studies', []) for d in s.get('datasets', []) if d.get('doi')}
    triage_path = RESEARCH / 'triage.json'
    triage = json.loads(triage_path.read_text(encoding='utf-8')).get(species_id, {}) if triage_path.exists() else {}

    works, datasets = [], []
    for term in config['terms']:
        print(f'{species_id}: {term}', file=sys.stderr)
        works.extend(openalex(term, since, config.get('max_pages', 5)))
        works.extend(crossref(term, since))
        datasets.extend(datacite(term, since))

    def status(row):
        if row['doi'] in included:
            return 'included'
        if row['doi'] in triage:
            return 'excluded: ' + triage[row['doi']]
        return 'new'

    works = sorted(merge(works).values(), key=lambda w: (-(w['year'] or 0), w['title']))
    datasets = sorted(merge(datasets).values(), key=lambda d: (-(int(d['year'] or 0)), d['title']))
    specimens = [d for d in datasets if d['doi'] and d['doi'].startswith(SPECIMEN_PREFIXES)]
    datasets = [d for d in datasets if d not in specimens]
    for row in (*works, *datasets):
        row['status'] = status(row)
    out = {'species_id': species_id, 'harvested': date.today().isoformat(), 'since': since,
           'terms': config['terms'], 'works': works, 'datasets': datasets,
           'specimen_records': [{'doi': d['doi'], 'url': d['url']} for d in specimens]}
    path = RESEARCH / 'candidates' / f'{species_id}.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    new = [w for w in works if w['status'] == 'new']
    new_data = [d for d in datasets if d['status'] == 'new']
    print(f'{species_id}: {len(works)} works ({len(new)} new), {len(datasets)} datasets ({len(new_data)} new), '
          f'{len(specimens)} specimen records -> {path.relative_to(ROOT)}')
    for w in new:
        print(f"  work  {w['year']}  {w['doi'] or w['openalex']}  {w['title'][:90]}")
    for d in new_data:
        print(f"  data  {d['year']}  {d['doi']}  {d['repository']}: {d['title'][:80]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('species', nargs='*', help='species IDs (default: all in queries.json)')
    parser.add_argument('--since', help='override the publication-date floor')
    args = parser.parse_args()
    queries = json.loads((RESEARCH / 'queries.json').read_text(encoding='utf-8'))
    for species_id in args.species or queries:
        if species_id not in queries:
            parser.error(f'no queries for {species_id}')
        harvest(species_id, queries[species_id], args.since)


if __name__ == '__main__':
    main()
