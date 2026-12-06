"""Shared dossier components for passages, comparisons, and cited event tables."""
from html import escape
import json

from atlas_data import ROOT, read


READER_HEAD = ('<link rel="stylesheet" href="./line-reader.css" />\n'
               '  <script type="module" src="./line-reader.js?v=record-2"></script>')


def line_link(key, url, label='See this line', extra_class=''):
    classes = ('line-reader-trigger ' + extra_class).rstrip()
    return (f'<a class="{classes}" data-line-id="{escape(key)}" '
            f'href="{escape(url)}">{label}</a>')


def line_crop(key, url, label):
    """A link that the line reader fills with the cited lines of the scan."""
    return (f'<a class="line-reader-trigger line-crop" data-line-id="{escape(key)}" data-line-crop href="{escape(url)}">'
            f'<span class="line-crop-stage"></span>'
            f'<span class="line-crop-label">{escape(label)} · <span class="line-crop-action">Open scan</span></span></a>')


LANGUAGES = {'de': 'German', 'fr': 'French', 'la': 'Latin', 'grc': 'Greek', 'sv': 'Swedish', 'en': 'English',
             'nl': 'Dutch', 'pt': 'Portuguese', 'es': 'Spanish', 'it': 'Italian', 'ru': 'Russian'}


def marked_paragraphs(paragraphs, phrase):
    """Escape the paragraphs and mark the first occurrence of the quoted phrase."""
    parts, found = [], False
    target = escape(phrase) if phrase else ''
    for paragraph in paragraphs:
        text = escape(paragraph)
        if target and not found and target in text:
            text = text.replace(target, f'<mark>{target}</mark>', 1)
            found = True
        parts.append(f'<p>{text}</p>')
    return ''.join(parts)


def full_text(record):
    """The whole edited extract, with the quoted words marked, and the original when translated."""
    content = record['content']
    featured = content.get('featured_line') or content.get('highlight') or {}
    translation = content.get('translation')
    if translation:
        main = (f'<div class="passage-text" lang="en">'
                f'{marked_paragraphs(translation, featured.get("translation"))}</div>')
        language = LANGUAGES.get(content.get('language'), 'original language')
        credit = content.get('translation_credit_html') or escape(featured.get('translation_credit') or '')
        original = (f'<details class="passage-original"><summary>Original text · {escape(language)}'
                    f'<span class="disclosure-mark" aria-hidden="true"></span></summary>'
                    f'<div class="passage-text" lang="{escape(content.get("language", "und"))}">'
                    f'{marked_paragraphs(content["paragraphs"], featured.get("quote"))}</div></details>')
        return main, credit, original
    main = (f'<div class="passage-text" lang="{escape(content.get("language", "en"))}">'
            f'{marked_paragraphs(content["paragraphs"], featured.get("quote"))}</div>')
    return main, escape(featured.get('translation_credit') or ''), ''


def scan_figure(record, key):
    """The first page scan of a record, for the column beside the passage."""
    content = record.get('content') or {}
    excerpt = record.get('dossier_excerpt') or {}
    if content.get('scans'):
        scan = content['scans'][0]
        src, caption, url = scan['src'], scan['caption'], record['catalog']['href'] + '#passage'
        alt = scan.get('alt') or (content.get('reader') or {}).get('scan_alt') or caption
        title = scan['label']
    elif excerpt.get('scan'):
        src, url = excerpt['scan'], excerpt['source_url']
        caption = f'{excerpt["edition"]} {excerpt["credit"]}'
        alt, title = caption, page_label(excerpt)
    else:
        return ''
    if not (ROOT / src.removeprefix('./')).is_file():
        raise ValueError(f'{record["id"]}: missing scan {src}')
    return (f'<figure class="dossier-scan" data-scan-for="{escape(key)}">'
            f'<figcaption class="dossier-scan-head"><span>{escape(record["catalog"]["date_label"])}</span>'
            f'<span>{escape(title)}</span></figcaption>'
            f'<a href="{escape(url)}"><img src="{escape(src)}" alt="{escape(alt)}" loading="lazy"></a>'
            f'<p class="dossier-scan-caption">{escape(caption)} <a href="{escape(url)}">Open ↗</a></p></figure>')


def line_viewer(records):
    if not records:
        return ''
    for key, record in records.items():
        if not record['quote'].strip() or not record['pages']:
            raise ValueError(f'{key}: a passage and at least one scan are required')
        if record.get('translation') and not record.get('translation_credit'):
            raise ValueError(f'{key}: a translation credit is required')
        for page in record['pages']:
            if not (ROOT / page['src'].removeprefix('./')).is_file() or not page['regions']:
                raise ValueError(f'{key}: missing scan or line positions')
            for x, y, w, h in page['regions']:
                if not (0 <= x < x + w <= 1.00001 and 0 <= y < y + h <= 1.00001):
                    raise ValueError(f'{key}: line outside the scan')
    payload = json.dumps(records, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    return (f'<script id="line-reader-data" type="application/json">{payload}</script>\n'
            '<dialog id="line-reader-dialog" aria-labelledby="line-reader-title"></dialog>')


def featured_line(content):
    featured = content['featured_line']
    quote = featured['quote']
    if not any(quote in paragraph for paragraph in content['paragraphs']):
        raise ValueError(f'{quote!r} does not match the source transcription')
    scans = {s['label']: s for s in content['scans']}
    pages = []
    for anchor in featured['pages']:
        scan = scans[anchor['label']]
        pages.append(dict(src=scan['src'], label=scan['caption'], shortLabel=scan['label'],
                          url=scan['url'], regions=anchor['regions']))
    return dict(title=content['author'], quote=quote, lang=content.get('language', 'en'), pages=pages,
                translation=featured.get('translation'), translation_credit=featured.get('translation_credit'))


def page_label(item):
    return item.get('page_label') or f'p. {item["page"]}'


def passage_quote(record):
    """Select the edited reading excerpt independently of its facsimile."""
    content = record.get('content') or {}
    words = record.get('dossier_excerpt') or content.get('featured_line') or {}
    if not words.get('quote'):
        return None
    translation = words.get('translation')
    language = words.get('language') or content.get('language', 'en')
    credit = words.get('translation_credit') or ''
    if translation:
        credit = f'From {LANGUAGES[language]}' if language in LANGUAGES and language != 'en' else 'In translation'
    return {
        'text': translation or words['quote'],
        'lang': 'en' if translation else language,
        'credit': credit,
        'omission': bool(words.get('trailing_omission')),
    }


def add_passage_line(record, lines):
    """Register the exact scan target when the edited record has one."""
    key = record['id']
    if key in lines:
        return lines[key]
    item = record.get('dossier_excerpt')
    if item and item.get('scan') and item.get('regions'):
        page = dict(src=item['scan'], url=item['source_url'], regions=item['regions'],
                    label=f'{item["edition"]} {item["credit"]}', shortLabel=page_label(item))
        line = dict(title=item['author'], quote=item['quote'], lang=item['language'], pages=[page],
                    translation=item.get('translation'), translation_credit=item.get('translation_credit'))
    elif ((record.get('content') or {}).get('featured_line') or {}).get('pages'):
        line = featured_line(record['content'])
    else:
        return None
    lines[key] = line
    return line


def source_links(sources):
    return ' '.join(f'<a href="{escape(s["url"])}">{escape(s["label"])} <span aria-hidden="true">↗</span></a>'
                    for s in sources)


def compared_edition(record, lines):
    item = record.get('dossier_excerpt') or record['content']
    line = add_passage_line(record, lines)
    text = record.get('dossier_excerpt') or (record.get('content') or {}).get('featured_line') or {}
    parts = []
    if line:
        page = line['pages'][0]
        parts.append(line_crop(record['id'], page['url'], page.get('shortLabel') or 'Scan'))
    if text.get('quote'):
        omission = ' […]' if text.get('trailing_omission') else ''
        lang = escape(text.get('language') or (record.get('content') or {}).get('language', 'en'))
        parts.append(f'<blockquote class="passage-words" lang="{lang}">“{escape(text["quote"])}”{omission}</blockquote>')
        if text.get('translation'):
            parts.append(f'<p class="passage-translation" lang="en">{escape(text["translation"])}</p>')
        if text.get('translation_credit'):
            parts.append(f'<p class="passage-credit">{escape(text["translation_credit"])}</p>')
    note = record.get('record_note') or text.get('note')
    if note:
        parts.append(f'<p class="passage-note">{escape(note)}</p>')
    links = []
    if record.get('dossier_excerpt'):
        links.append({'label': 'Digitized edition', 'url': item['source_url']})
        links.extend(item.get('additional_sources', []))
        parts.append(f'<p class="passage-credit">{escape(item["edition"])} {escape(item["credit"])}</p>')
    else:
        links.append({'label': 'Full record', 'url': record['catalog']['href']})
    parts.append('<div class="passage-links">' + source_links(links) + '</div>')
    return item, '\n'.join(parts)


def comparison(records, lines):
    editions = []
    for record in records:
        item, body = compared_edition(record, lines)
        key = escape(record['id'])
        anchor = escape(record['catalog']['anchor'])
        aliases = ''.join(f'<span id="{escape(alias)}" class="record-anchor"></span>'
                          for alias in record.get('legacy_anchors', []))
        author_href = './authorities.html#' + escape(record['authority_id'])
        work = escape(item.get('title') or item['work'])
        if record.get('dossier_excerpt'):
            work += ' · ' + escape(page_label(item))
        editions.append(f'''<article id="{key}" class="compared-passage" aria-labelledby="title-{key}">
          {aliases}<span id="{anchor}" class="passage-date"><a rel="bookmark" href="{escape(record['catalog']['href'])}">{escape(record['catalog']['date_label'])}</a></span>
          <h4 id="title-{key}"><a href="{author_href}">{escape(item['author'])}</a></h4>
          <p class="passage-work"><cite>{work}</cite></p>
          {body}
        </article>''')
    return '<div class="passage-comparison">' + '\n'.join(editions) + '</div>'


def event_table(dataset, lines, *, title_id):
    """Render the columns and cited rows specified in an edited dataset."""
    data = read(dataset)
    display = data['table']
    columns = display['columns']
    headers = [c['label'] for c in columns] + ['Passages']
    rows = []
    for event in data[display['rows']]:
        key = display['id_prefix'] + event['id']
        cells = []
        for i, column in enumerate(columns):
            values = [f'<span class="event-field">{escape(str(event[field]))}</span>'
                      for field in column['fields'] if event.get(field) is not None]
            if i == 0:
                cells.append('<th scope="row" role="rowheader">' + ''.join(values) + '</th>')
            else:
                label = f'<span class="event-column-label">{escape(column["label"])}</span>'
                cells.append('<td role="cell">' + label + ''.join(values) + '</td>')
        links = []
        if 'line' in event:
            if key in lines:
                raise ValueError(f'{key}: duplicate event line')
            lines[key] = {**event['line'], 'title': event[display['line_title_field']]}
        line_key = key if 'line' in event else event.get('line_id')
        if line_key:
            links.append(line_link(line_key, lines[line_key]['pages'][0]['url']))
        links.append(source_links(event['sources']))
        cells.append('<td role="cell" class="event-links">' + ' '.join(links) + '</td>')
        rows.append(f'<tr id="{escape(key)}" role="row">' + ''.join(cells) + '</tr>')
    parts = []
    if data.get('scope_note'):
        parts.append(f'<p class="event-scope">{escape(data["scope_note"])}</p>')
    parts.append(f'<table class="event-table" role="table" aria-labelledby="{escape(title_id)}"><thead role="rowgroup"><tr role="row">'
                 + ''.join(f'<th scope="col" role="columnheader">{escape(h)}</th>' for h in headers)
                 + '</tr></thead><tbody role="rowgroup">' + '\n'.join(rows) + '</tbody></table>')
    if display.get('note'):
        note = data[display['note']['field']]
        parts.append(f'<aside class="event-note"><h3>{escape(display["note"]["label"])}</h3><p>{escape(note["text"])}</p>'
                     f'<div class="event-links">{source_links(note["sources"])}</div></aside>')
    parts.append(f'<a class="event-download" href="./data/{escape(dataset)}.json" download>Download data (JSON)</a>')
    return '\n'.join(parts)
