"""Scientific studies of a species, from data/science.json, for the shared dossier page."""
from datetime import date
from html import escape
import re
from urllib.parse import urlsplit

from atlas_data import read

TOPICS = {
    'genetics': 'Genetics',
    'relationships': 'Relationships',
    'anatomy': 'Anatomy',
    'physiology': 'Physiology',
    'body-size': 'Body size',
    'life-history': 'Life history',
    'ecology': 'Ecology',
    'extinction': 'Extinction',
    'identification': 'Identification',
    'specimens': 'Specimens',
}
REQUIRED = ('id', 'authors', 'year', 'title', 'journal', 'url', 'topic', 'summary', 'findings', 'datasets')
# How later work on the page bears on a study's result, shown as a tag beside the topic.
LATER_WORK = {'disputed': 'Disputed', 'revised': 'Revised', 'confirmed': 'Confirmed'}
SPECIMEN_REQUIRED = ('id', 'name', 'holder', 'studies')
# Titles may italicize taxon names; nothing else in a title is markup.
TITLE_MARKUP = re.compile(r'</?i>')


def title_html(title):
    parts = TITLE_MARKUP.split(title)
    tags = TITLE_MARKUP.findall(title)
    out = escape(parts[0])
    for tag, text in zip(tags, parts[1:]):
        out += tag + escape(text)
    if out.count('<i>') != out.count('</i>'):
        raise ValueError(f'unbalanced italics in title: {title}')
    return out


STUDY_REF = re.compile(r'\{([a-z0-9-]+)\}')


def rich(text, names=None):
    """Plain text with italic taxon names and {study-id} references to other studies on the page."""
    html = title_html(text)
    if names is None:
        return html
    def link(match):
        key = match[1]
        if key not in names:
            raise ValueError(f'unknown study reference {{{key}}}')
        return f'<a href="#study-{key}">{escape(names[key])}</a>'
    return STUDY_REF.sub(link, html)


# Particles that belong to the surname ('Le Duc', 'van Heteren'), and compound surnames without one.
PARTICLES = {'van', 'Van', 'de', 'De', 'der', 'Der', 'den', 'Den', 'le', 'Le', 'von', 'du', 'Du', 'ten', 'Di'}
COMPOUND = ('Espregueira Themudo', 'Samaniego Castruita', 'Hoek Ostende', 'Rambaldi Migliore', 'Pereira Verdugo')


def surname(name):
    for compound in COMPOUND:
        if name.endswith(' ' + compound):
            name, last = name[:-len(compound)].split(), [compound]
            break
    else:
        *name, last = name.split()
        last = [last]
    while len(name) > 1 and name[-1] in PARTICLES:
        last.insert(0, name.pop())
    return ' '.join(last)


def short_authors(authors):
    names = [surname(a) for a in authors]
    if len(names) <= 2:
        return ' & '.join(names)
    if len(names) == 3:
        return f'{names[0]}, {names[1]} & {names[2]}'
    return f'{names[0]} et al.'


def full_authors(authors):
    return authors[0] if len(authors) == 1 else ', '.join(authors[:-1]) + ' & ' + authors[-1]


def citation(study):
    parts = [f'<i>{escape(study["journal"])}</i>']
    volume = study.get('volume') or ''
    if study.get('issue'):
        volume += f' ({study["issue"]})'
    pages = study.get('pages') or ''
    if volume and pages:
        parts[0] += f' {escape(volume)}: {escape(pages)}'
    elif volume or pages:
        parts[0] += f' {escape(volume or pages)}'
    return parts[0]


def external(url):
    if urlsplit(url).scheme not in ('http', 'https'):
        raise ValueError(f'study links must be http(s): {url}')
    return escape(url, quote=True)


def validate(species_id, block, passage_ids):
    seen = set()
    for study in block['studies']:
        missing = [key for key in REQUIRED if study.get(key) in (None, '', [])
                   and not (key == 'datasets' and study.get(key) == [])]
        if missing:
            raise ValueError(f'{species_id}/{study.get("id")}: missing {", ".join(missing)}')
        if study['id'] in seen:
            raise ValueError(f'{species_id}: duplicate study {study["id"]}')
        seen.add(study['id'])
        if study['topic'] not in TOPICS:
            raise ValueError(f'{study["id"]}: unknown topic {study["topic"]}')
        if not 1 <= len(study['findings']) <= 5:
            raise ValueError(f'{study["id"]}: give one to five findings')
        for ref in study.get('atlas_passages', []):
            if passage_ids is not None and ref not in passage_ids:
                raise ValueError(f'{study["id"]}: unknown atlas passage {ref}')
        for item in study['datasets']:
            if not item.get('label') or not item.get('url'):
                raise ValueError(f'{study["id"]}: dataset needs a label and URL')
            external(item['url'])
        external(study['url'])
        title_html(study['title'])
        names = {s['id']: s['id'] for s in block['studies']}
        later = study.get('later_work')
        if later and (later not in LATER_WORK or not study.get('qualification')):
            raise ValueError(f'{study["id"]}: later_work must be one of {", ".join(LATER_WORK)} and needs a qualification')
        for text in (study['summary'], study.get('headline', ''), study.get('material', ''), study.get('historical_sources', ''),
                     study.get('qualification', ''), *study['findings']):
            rich(text, names)
    specimen_ids = set()
    for item in block.get('specimens', []):
        missing = [key for key in SPECIMEN_REQUIRED if not item.get(key)]
        if missing:
            raise ValueError(f'{species_id}/specimen {item.get("id")}: missing {", ".join(missing)}')
        if item['id'] in specimen_ids:
            raise ValueError(f'{species_id}: duplicate specimen {item["id"]}')
        specimen_ids.add(item['id'])
        unknown = [ref for ref in item['studies'] if ref not in seen]
        if unknown:
            raise ValueError(f'{species_id}/specimen {item["id"]}: unknown studies {", ".join(unknown)}')
        title_html(item['name'])
        if item.get('url'):
            external(item['url'])
    date.fromisoformat(block['searched'])


def study_item(study, passage_labels, names, specimens=()):
    sid = escape(study['id'])
    topic = study['topic']
    findings = ''.join(f'<li>{rich(f, names)}</li>' for f in study['findings'])
    facts = []
    if study.get('material'):
        facts.append(('Material', rich(study['material'], names)))
    if study.get('historical_sources'):
        text = rich(study['historical_sources'], names)
        shown = [r for r in study.get('atlas_passages', []) if r in passage_labels]
        if shown:
            text += ' <span class="study-sources">' + ''.join(
                f'<a href="#{escape(passage_labels[r][1])}">{escape(passage_labels[r][0])}</a>' for r in shown) + '</span>'
        facts.append(('Historical sources', text))
    if specimens:
        facts.append(('Specimens', '<span class="study-sources">' + ''.join(
            f'<a href="#specimen-{escape(item["id"])}">{specimen_label(item)}</a>' for item in specimens) + '</span>'))
    facts.append(('Authors', escape(full_authors(study['authors']))))
    fact_html = ''.join(f'<div><dt>{label}</dt><dd>{value}</dd></div>' for label, value in facts)
    links = [f'<a class="study-link study-link-paper" href="{external(study["url"])}">Read the paper <span aria-hidden="true">↗</span></a>']
    for d in study['datasets']:
        repo = f'<small>{escape(d["repository"])}</small>' if d.get('repository') else ''
        links.append(f'<a class="study-link" href="{external(d["url"])}">{repo}{escape(d["label"])} <span aria-hidden="true">↗</span></a>')
    doi = (f'<p class="study-doi">doi:<a href="https://doi.org/{escape(study["doi"], quote=True)}">{escape(study["doi"])}</a></p>'
           if study.get('doi') else '')
    later = study.get('later_work')
    qualification = (f'<p class="study-qualification"><strong>{"Later work" if later else "Note"}</strong> '
                     f'{rich(study["qualification"], names)}</p>' if study.get('qualification') else '')
    tags = [f'<span class="study-tag study-tag-topic">{TOPICS[topic]}</span>']
    if later:
        tags.append(f'<span class="study-tag study-tag-later study-tag-{later}">{LATER_WORK[later]}</span>')
    if study.get('open_access'):
        tags.append('<span class="study-tag">Open access</span>')
    if study['datasets']:
        n = len(study['datasets'])
        tags.append(f'<span class="study-tag">{n} {"dataset" if n == 1 else "datasets"}</span>')
    headline = study.get('headline')
    lede = rich(headline or study['summary'], names)
    summary = f'<p class="study-summary">{rich(study["summary"], names)}</p>' if headline else ''
    return f'''<li class="study" id="study-{sid}" data-topic="{escape(topic)}" data-year="{study['year']}">
          <details class="study-card">
            <summary>
              <span class="study-year">{study['year']}</span>
              <span class="study-head">
                <h3 class="study-title">{title_html(study['title'])}</h3>
                <span class="study-meta">{escape(short_authors(study['authors']))} · {citation(study)}</span>
                <span class="study-lede{' study-lede-headline' if headline else ''}">{lede}</span>
                <span class="study-tags">{''.join(tags)}</span>
              </span>
              <span class="study-toggle" aria-hidden="true"></span>
            </summary>
            <div class="study-body">
              {summary}
              <div class="study-findings"><h4>Key findings</h4><ul>{findings}</ul>{qualification}</div>
              <dl class="study-facts">{fact_html}</dl>
              <div class="study-links">{''.join(links)}</div>
              {doi}
            </div>
          </details>
        </li>'''


def specimen_label(item):
    """Short HTML label for a specimen link: its name and catalogue number."""
    name = title_html(item['name'])
    return f'{name}, {escape(item["catalogue"])}' if item.get('catalogue') else name


def year_strip(studies):
    """Bars for the spread of publication years; each bar filters the list to its years.
    Single years for a span of up to 30 years, five-year periods beyond that."""
    years = [s['year'] for s in studies]
    first, last = min(years), max(years)
    width = 1 if last - first < 30 else 5
    start = first - first % width
    bins = []
    for low in range(start, last + 1, width):
        high = min(low + width - 1, last)
        bins.append((low, high, sum(low <= y <= high for y in years)))
    top = max(count for _, _, count in bins)
    bars = []
    for low, high, count in bins:
        label = str(low) if low == high else f'{low}–{high}'
        noun = 'study' if count == 1 else 'studies'
        if count:
            bars.append(f'<button type="button" class="science-bar" style="--h:{count / top:.2f}" data-from="{low}" data-to="{high}" '
                        f'aria-pressed="false" aria-label="{label}: {count} {noun}" data-tip="{label} · {count} {noun}"></button>')
        else:
            bars.append('<span class="science-bar science-bar-empty"></span>')
    first_label = start if width > 1 else first
    return (f'<div class="science-years"><div class="science-bars" role="group" aria-label="Show studies by year of publication">'
            f'{"".join(bars)}</div><div class="science-axis" aria-hidden="true"><span>{first_label}</span>'
            f'<span>{"5-year periods" if width > 1 else "by year"}</span><span>{last}</span></div></div>')


def specimen_list(specimens, names):
    if not specimens:
        return ''
    rows = []
    for item in specimens:
        name = title_html(item['name'])
        if item.get('url'):
            name = f'<a href="{external(item["url"])}">{name} <span aria-hidden="true">↗</span></a>'
        catalogue = f'<span class="specimen-number">{escape(item["catalogue"])}</span>' if item.get('catalogue') else ''
        studies = ''.join(f'<a href="#study-{escape(ref)}">{escape(names[ref])}</a>' for ref in item['studies'])
        rows.append(f'<li id="specimen-{escape(item["id"])}"><div class="specimen-object"><strong>{name}</strong>'
                    f'<span>{escape(item["holder"])}</span>{catalogue}</div><div class="study-sources">{studies}</div></li>')
    return (f'<section class="science-specimens" aria-labelledby="science-specimens-title">'
            f'<h3 id="science-specimens-title">Specimens studied</h3><ul>{"".join(rows)}</ul></section>')


def passage_studies(species_id, passage_ids):
    """Links from a historical passage to the studies on the page that use it."""
    block = read('science').get(species_id)
    if not block:
        return ''
    wanted = set(passage_ids)
    users = sorted((s for s in block['studies'] if wanted & set(s.get('atlas_passages', []))),
                   key=lambda s: (-s['year'], s['id']))
    if not users:
        return ''
    links = ''.join(f'<a href="#study-{escape(s["id"])}">{escape(short_authors(s["authors"]))} {s["year"]}</a>' for s in users)
    return f'<p class="passage-studies"><span>Used in recent studies</span>{links}</p>'


def link_panels(html, species_id, records):
    """Add study links to the hand-written source panels of the older page templates,
    placed before each panel's link to its source record."""
    for record in records:
        links = passage_studies(species_id, [record['id']])
        marker = f'<a class="source-link" href="{record["catalog"]["href"]}"'
        if links and html.count(marker) == 1:
            html = html.replace(marker, links + marker)
    return html


def render(species_id, records):
    block = read('science').get(species_id)
    if not block or not block['studies']:
        return ''
    # Link to the catalog anchor, which both the shared dossier and the older templates define.
    passage_labels = {r['id']: (r['catalog']['sort_author'], r['catalog']['anchor']) for r in records}
    known = {r['id'] for r in read('passages') if species_id in r['species_ids']} | set(passage_labels)
    validate(species_id, block, known)
    studies = sorted(block['studies'], key=lambda s: (-s['year'], s['id']))
    names = {s['id']: f'{short_authors(s["authors"])} {s["year"]}' for s in studies}
    specimens = block.get('specimens', [])
    examined = {s['id']: [item for item in specimens if s['id'] in item['studies']] for s in studies}
    counts = {}
    for s in studies:
        counts[s['topic']] = counts.get(s['topic'], 0) + 1
    buttons = [f'<button type="button" aria-pressed="true" data-topic="">All <span>{len(studies)}</span></button>']
    buttons += [f'<button type="button" aria-pressed="false" data-topic="{t}">{label} <span>{counts[t]}</span></button>'
                for t, label in TOPICS.items() if t in counts]
    years = sorted({s['year'] for s in studies})
    span = str(years[0]) if len(years) == 1 else f'{years[0]}–{years[-1]}'
    searched = date.fromisoformat(block['searched'])
    searched_label = f'{searched.day} {searched.strftime("%b %Y")}'
    noun = 'study' if len(studies) == 1 else 'studies'
    open_count = sum(1 for s in studies if s.get('open_access'))
    data_count = sum(len(s['datasets']) for s in studies)
    stats = [(str(len(studies)), noun), (span, 'published'), (str(open_count), 'open access'),
             (str(data_count), 'linked datasets' if data_count != 1 else 'linked dataset'), (searched_label, 'last searched')]
    stats = [(v, k) for v, k in stats if v != '0']
    stat_html = ''.join(f'<div><dd>{escape(v)}</dd><dt>{escape(k)}</dt></div>' for v, k in stats)
    intro = f'<p class="science-intro">{escape(block["intro"])}</p>' if block.get('intro') else ''
    strip = year_strip(studies) if len(studies) > 2 else ''
    filters = (f'<div class="science-filter" role="group" aria-label="Show studies by topic" hidden>{"".join(buttons)}</div>'
               if len(counts) > 1 else '')
    controls = (f'<div class="science-controls">{filters}<button type="button" class="science-expand" hidden>Expand all</button></div>'
                f'<p class="science-status" aria-live="polite" hidden></p>'
                if len(studies) > 1 else '')
    return f'''<section id="science" class="science-section" aria-labelledby="science-title">
        <div class="science-panel">
        <header class="science-head">
          <div><p class="science-kicker">Current research</p><h2 id="science-title">Scientific studies</h2></div>
          <dl class="science-stats">{stat_html}</dl>
          {strip}
        </header>
        {intro}
        {controls}
        <ol class="science-list">
        {''.join(study_item(s, passage_labels, names, examined[s['id']]) for s in studies)}
        </ol>
        {specimen_list(specimens, names)}</div></section>'''
