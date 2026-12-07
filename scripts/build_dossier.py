"""Build a species overview and chronological index from edited atlas records."""
from hashlib import sha256
from html import escape
import re
from string import Template

from atlas_data import ROOT, read, index_labels
import build_locator
import build_science
from dossier_evidence import (LANGUAGES, READER_HEAD, add_passage_line, comparison, event_table, full_text, line_crop,
                               line_viewer, passage_quote, page_label, scan_figure, source_links)


def related_editions(root_id, records):
    """Follow documented editions of this text within the species bibliography."""
    eligible = [r for r in records if (r.get('dossier_excerpt') or {}).get('quote')
                or (r.get('content') or {}).get('featured_line')]
    if root_id not in {r['id'] for r in eligible}:
        raise ValueError(f'Unknown or unquoted comparison root: {root_id}')
    found = {root_id}
    while True:
        linked = {r['id'] for r in eligible if any(
            rel['type'] in ('translation_of', 'copies', 'quotes') and rel['passage_id'] in found
            for rel in r['research']['relationships'])}
        if linked <= found:
            break
        found.update(linked)
    return [r for r in records if r['id'] in found]


def work_title(record):
    content = record.get('dossier_excerpt') or record.get('content') or {}
    return content.get('work') or content.get('title') or record['authority_work']['label']


def anchor_spans(ids):
    return ''.join(f'<span id="{escape(i)}" class="record-anchor"></span>' for i in dict.fromkeys(ids))


def panel_heading(author_html, work, number, total):
    position = f'<span class="panel-position">{number} of {total}</span>' if total > 1 else ''
    return f'<div class="source-heading"><h3>{author_html} <i>{escape(work)}</i></h3>{position}</div>'


def passage_row(record, lines, *, number=1, total=1, labels=None, portraits=(), group=None, editions=(), studies=''):
    """Render a reading panel, including the anchors used in earlier editions of the atlas."""
    labels = labels or {}
    content = record.get('content') or {}
    excerpt = record.get('dossier_excerpt')
    catalog = record['catalog']
    key = group['id'] if group else record['id']
    panel_id = escape(key)

    if group:
        heading = (f'<div class="source-heading"><h3>{escape(group["title"])}</h3>'
                   + (f'<span class="panel-position">{number} of {total}</span>' if total > 1 else '') + '</div>')
        byline = f'<p class="panel-byline">{escape(catalog["date_label"])} · {len(editions)} editions compared</p>'
        anchors = anchor_spans([key, key + '-title'])
        body = comparison(editions, lines) + studies
        return f'''<section id="dossier-panel-{panel_id}" class="source-panel source-panel-comparison" role="tabpanel" aria-labelledby="dossier-tab-{panel_id}" data-source-panel>
        {anchors}{heading}
        {byline}
        {body}
      </section>'''

    title = work_title(record)
    author_id = record['authority_id']
    words = excerpt or content
    author = words.get('author') or catalog['sort_author']
    avatar = ''
    if author_id in portraits:
        avatar = f'<img src="./assets/authorities/{escape(author_id)}.webp" width="34" height="34" alt="">'
    author_html = (f'<a class="panel-author" href="./authorities.html#{escape(author_id)}">'
                   f'{avatar}{escape(labels.get("author") or author)}</a>')
    heading = panel_heading(author_html, labels.get('work') or title, number, total)

    byline = [escape(catalog['date_label'])]
    parts, original = [], ''
    line = add_passage_line(record, lines)
    if line:
        page = line['pages'][0]
        parts.append(line_crop(record['id'], page['url'], page.get('shortLabel') or 'Scan'))
    if content.get('paragraphs'):
        text, credit, original = full_text(record)
        parts.append(text)
        if credit:
            byline.append(credit)
    elif quote := passage_quote(record):
        omission = ' […]' if quote['omission'] else ''
        parts.append(f'<blockquote class="source-quote" lang="{escape(quote["lang"])}">“{escape(quote["text"])}”{omission}</blockquote>')
        if excerpt and excerpt.get('translation'):
            byline.append(escape(excerpt.get('translation_credit') or ''))
            language = LANGUAGES.get(excerpt.get('language'), 'original language')
            original = (f'<details class="passage-original"><summary>Original text · {escape(language)}'
                        f'<span class="disclosure-mark" aria-hidden="true"></span></summary>'
                        f'<blockquote class="passage-words" lang="{escape(excerpt.get("language", "und"))}">'
                        f'“{escape(excerpt["quote"])}”{omission}</blockquote></details>')
        elif quote['credit']:
            byline.append(escape(quote['credit']))
    elif catalog.get('summary_html'):
        parts.append(f'<p class="source-reading">{catalog["summary_html"]}</p>')
    if record.get('record_qualification'):
        parts.append(f'<p class="record-qualification">{escape(record["record_qualification"])}</p>')
    note = record.get('record_note') or (excerpt or {}).get('note')
    if note:
        parts.append(f'<p class="passage-note">{escape(note)}</p>')

    passage = page_label(excerpt) if excerpt else (content.get('reader') or {}).get('passage_label')
    evidence = []
    place = content.get('place') or (excerpt or {}).get('place') or (record.get('research', {}).get('imported_evidence') or {}).get('place_verbatim')
    if place:
        evidence.append(('Place' if (content.get('place') or (excerpt or {}).get('place')) else 'Place in the text', place))
    if passage:
        evidence.append(('Passage', passage))
    metadata = ''
    if evidence:
        rows = ''.join(f'<tr><th scope="row">{label}</th><td>{escape(value)}</td></tr>' for label, value in evidence)
        metadata = f'<table class="source-metadata"><tbody>{rows}</tbody></table>'

    links = []
    if excerpt:
        links.append({'label': 'Digitized edition', 'url': excerpt['source_url']})
        links.extend(excerpt.get('additional_sources', []))
        citation = (f'{escape(excerpt["edition"])} {escape(excerpt["credit"])} · '
                    f'<a rel="bookmark" href="{escape(catalog["href"])}">Permalink</a>')
    elif content:
        links.append({'label': 'Full record', 'url': catalog['href']})
        citation = escape(content.get('edition') or '')
    else:
        links.append({'label': catalog['link_label'].rstrip(' ↗'), 'url': catalog['href']})
        citation = ''
    link_html = '<div class="passage-links">' + source_links(links) + '</div>'
    citation_html = f'<p class="record-citation">{citation}</p>' if citation else ''
    anchors = anchor_spans([record['id'], catalog['anchor'], *record.get('legacy_anchors', [])])
    body = '\n        '.join(part for part in (*parts, original, metadata, studies, link_html, citation_html) if part)
    return f'''<section id="dossier-panel-{panel_id}" class="source-panel" role="tabpanel" aria-labelledby="dossier-tab-{panel_id}" data-source-panel>
        {anchors}{heading}
        <p class="panel-byline">{' · '.join(b for b in byline if b)}</p>
        {body}
      </section>'''


def gap_label(years):
    if years < 25:
        return ''
    if years >= 1000:
        return f'{years:,} years'
    return f'{years} years'


def record_rows(config, records, lines, species_id=None):
    """Build the paired timeline, reading panels and page scans in publication order."""
    ordered = sorted(records, key=lambda record: record['catalog']['sort_year'])
    groups_by_root = {}
    grouped = set()
    for group in config.get('comparisons', []):
        editions = related_editions(group['root'], ordered)
        keys = {record['id'] for record in editions}
        if len(keys) < 2 or grouped & keys:
            raise ValueError(f"{group['id']}: comparison needs distinct related editions")
        grouped.update(keys)
        groups_by_root[group['root']] = (group, editions)

    portraits = {a['slug'] for a in read('authorities') if a.get('image_file')
                 and (ROOT / 'assets' / 'authorities' / (a['slug'] + '.webp')).is_file()}
    entries = [r for r in ordered if r['id'] not in grouped or r['id'] in groups_by_root]
    total = len(entries)
    tabs, panels, scans, keys = [], [], [], []
    previous = None
    for number, record in enumerate(entries, 1):
        record_id = record['id']
        group, editions = groups_by_root.get(record_id, (None, ()))
        labels = config.get('source_labels', {}).get(record_id, {})
        catalog = record['catalog']
        year = catalog['date_label']
        subject = group['title'] if group else record.get('record_label')
        key = group['id'] if group else record_id
        keys.append(key)
        author = labels.get('author') or catalog['sort_author']
        work = labels.get('work') or work_title(record)
        sort_year = catalog['sort_year']
        years = 0 if previous is None else round(sort_year - previous)
        if previous is not None and previous < 0 < sort_year:
            years -= 1  # There is no year zero between BCE and CE dates.
        gap = gap_label(years)
        previous = sort_year
        key = escape(key)
        topic = f'<small>{escape(subject)}</small>' if subject else ''
        gap_html = f'<span class="timeline-gap" aria-hidden="true">{escape(gap)}</span>' if gap else ''
        tabs.append(f'''<a class="source-tab{' has-gap' if gap else ''}" id="dossier-tab-{key}" href="#dossier-panel-{key}" role="tab" aria-controls="dossier-panel-{key}" data-source-tab>
          {gap_html}<span class="timeline-dot" aria-hidden="true"></span>
          <span class="tab-copy"><strong>{escape(author)}</strong><em>{escape(work)}, {escape(year)}</em>{topic}</span>
        </a>''')
        studies = build_science.passage_studies(species_id, [e['id'] for e in editions] or [record_id]) if species_id else ''
        panels.append(passage_row(record, lines, number=number, total=total, labels=labels, portraits=portraits,
                                  group=group, editions=editions, studies=studies))
        scans.append(scan_figure(record, 'dossier-panel-' + key))
    return '\n'.join(tabs), '\n'.join(panels), scans, keys


def tables(config, lines):
    parts = []
    for table in config.get('tables', []):
        dataset = read(table['dataset'])
        count = len(dataset[dataset['table']['rows']])
        if not count:
            continue
        key = table['id']
        title_id = key + '-title'
        content = event_table(table['dataset'], lines, title_id=title_id)
        parts.append(f'''<details id="{escape(key)}" class="dossier-table" open>
          <summary><span id="{escape(title_id)}" class="table-title">{escape(dataset['title'])}</span>
            <span class="record-count">{count} {'entry' if count == 1 else 'entries'}</span><span class="disclosure-mark" aria-hidden="true"></span></summary>
          {content}</details>''')
    return '\n'.join(parts)


def further_reading(species_id):
    works = read('bibliography').get(species_id, {})
    if not works:
        return ''
    citations = ''.join(f'<li><a href="{escape(url)}">{escape(citation)} ↗</a></li>'
                        for citation, _, url in works.values())
    return f'''<details id="reading" class="dossier-table">
        <summary><span class="table-title">Further reading</span>
          <span class="record-count">{len(works)} {"work" if len(works) == 1 else "works"}</span>
          <span class="disclosure-mark" aria-hidden="true"></span></summary>
        <ul class="dossier-reading">{citations}</ul></details>'''


def species_overview(species, config):
    labels = index_labels([species])
    links = ' '.join(
        f'<a href="./index.html?tag={escape(tag)}#index">{escape(labels[tag])} ↗</a>'
        for tag in species['tags'])
    browse = (f'<nav class="detail-tags" aria-label="Browse the atlas by subject"><span>Browse by</span>{links}</nav>'
              if links else '')
    folio = ' / '.join(escape(term) for term in [species['number'], *config.get('folio', [species['place_label']])] if term)
    image = ''
    if figure := config.get('figure'):
        url = escape(figure['url'])
        caption = escape(figure['caption'])
        if url.startswith('#'):
            caption += f' <a href="{url}">image source ↘</a>'
        else:
            caption = f'<a href="{url}">{caption} ↗</a>'
        image = (f'<figure class="detail-hero-figure"><img src="{escape(figure["src"])}" alt="{escape(figure["alt"])}">'
                 f'<figcaption>{caption}</figcaption></figure>')
    description = ''
    if config.get('description'):
        description = f'<p class="species-description">{escape(config["description"])}</p>'
    overview = Template((ROOT / 'templates/species-overview.html').read_text(encoding='utf-8'))
    return overview.substitute(name=escape(species['name']), subtitle_html=species['subtitle_html'],
                               folio=folio, description=description, figure=image, browse=browse)


def gallery(config):
    """Historical images listed in the dossier, each with its date and credit."""
    section = config.get('gallery')
    if not section:
        return ''
    items = []
    for item in section['items']:
        if not (ROOT / item['src'].removeprefix('./')).is_file():
            raise ValueError(f'missing gallery image {item["src"]}')
        items.append(f'''<figure class="gallery-item"><a href="{escape(item['href'])}"><img src="{escape(item['src'])}" alt="{escape(item['alt'])}" loading="lazy"></a>
          <figcaption><strong><i>{escape(item['title'])}</i></strong><span>{escape(item['caption'])}</span></figcaption></figure>''')
    intro = f'<p>{escape(section["intro"])}</p>' if section.get('intro') else ''
    return f'''<section id="images" class="gallery-section dossier-gallery" aria-labelledby="image-title">
        <div class="section-intro"><div><h2 id="image-title">{escape(section.get('title', 'Images'))}</h2></div>{intro}</div>
        <div class="gallery-grid">{''.join(items)}</div></section>'''


def side_column(config, scans, keys, default_key):
    """The map, or the page scan of the selected source."""
    mode = config.get('aside') or ('map' if config.get('map') else 'scan')
    if mode == 'map':
        locator = build_locator.render(config.get('map'))
        if not locator:
            raise ValueError('aside "map" needs a map')
        return f'<aside class="record-map dossier-map" aria-labelledby="locator-heading">{locator}</aside>', True
    if mode != 'scan':
        raise ValueError(f'unknown aside {mode!r}')
    figures = []
    for key, figure in zip(keys, scans):
        if figure:
            hidden = '' if key == default_key else ' hidden'
            figures.append(figure.replace('<figure ', f'<figure{hidden} ', 1))
    if not figures:
        return '', False
    return ('<aside class="record-map dossier-scans" aria-label="Page scan of the selected source">'
            + '\n'.join(figures) + '</aside>'), False


def versioned(html):
    """Tag each local stylesheet and script with a hash of its contents, so a deploy replaces cached copies."""
    def tag(match):
        path = ROOT / match['path']
        if not path.is_file():
            return match[0]
        digest = sha256(path.read_bytes()).hexdigest()[:10]
        return f'{match["attr"]}="./{match["path"]}?v={digest}"'
    return re.sub(r'(?P<attr>href|src)="\./(?P<path>[\w-]+\.(?:css|js))(?:\?v=[^"]*)?"', tag, html)


def render(species, records):
    config = read('dossiers/' + species['id'])
    # A page shared by two species gives its own heading in place of the first species' name.
    species = {**species, **config.get('heading', {})}
    if not records:
        raise ValueError(f'{species["id"]}: a dossier needs at least one passage')
    lines = {}
    source_tabs, source_panels, scans, keys = record_rows(config, records, lines, species['id'])
    default = config.get('default_source')
    if default and default not in keys:
        raise ValueError(f'{species["id"]}: default_source {default!r} is not a source-list entry')
    default_index = keys.index(default) if default else 0
    aside, has_map = side_column(config, scans, keys, keys[default_index])
    table_html = tables(config, lines)
    notes = (f'<a class="dossier-notes" href="./{escape(species["notes_page"])}">Research notes ↗</a>'
             if species.get('notes_page') else '')
    ordered = sorted(records, key=lambda r: r['catalog']['sort_year'])
    dates = list(dict.fromkeys(r['catalog']['date_label'] for r in (ordered[0], ordered[-1])))
    span = f'{len(records)} {"passage" if len(records) == 1 else "passages"} · {escape("–".join(dates))}'
    if status := config.get('status'):
        if status.get('href'):
            external = ' ↗' if not status['href'].startswith('#') else ''
            span += f' <a class="record-status" href="{escape(status["href"])}">{escape(status["label"])}{external}</a>'
        else:
            span += f' <span class="record-status">{escape(status["label"])}</span>'
    template = Template((ROOT / 'templates/dossier.html').read_text(encoding='utf-8'))
    return versioned(template.substitute(
        name=escape(species['name']), ui_key=escape(species['ui_key']), description=escape(config.get('meta_description') or config['description']),
        species_overview=species_overview(species, config), atlas_map=aside, record_span=span,
        map_jump='<a class="record-map-jump" href="#places-map">Map ↓</a>' if has_map else '',
        default_source=default_index,
        source_tabs=source_tabs, source_panels=source_panels, gallery=gallery(config),
        science=build_science.render(species['id'], records),
        tables=table_html, reading=further_reading(species['id']), notes=notes,
        reader_head=READER_HEAD if lines else '', reader_dialog=line_viewer(lines)))
