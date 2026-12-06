"""Render a geographic index into a dossier's existing sources and events."""
from html import escape
from math import isfinite
from urllib.parse import urlsplit

from atlas_basemap import WIDTH, HEIGHT, background, project


def entry_link(entry):
    return (f'<a href="#{escape(entry["target"])}" data-locator-entry>'
            f'<span class="locator-entry-label">{escape(entry["label"])}</span>'
            f'<span class="locator-entry-summary">{escape(entry["summary"])}</span></a>')


def render(config):
    if not config:
        return ''
    places = config['places']
    views = [config, *config.get('other_regions', [])]
    regions = [v['region'] for v in views]
    if not places or len(regions) != len(set(regions)):
        raise ValueError('A locator needs places and distinct regions')
    sheets, directory = [], []
    ids = set()
    for place in places:
        key = place['id']
        coordinates = place['coordinates']
        if (key in ids or not place['entries'] or len(coordinates) != 2 or
                not all(isfinite(n) for n in coordinates) or
                not (-180 <= coordinates[0] <= 180 and -90 <= coordinates[1] <= 90) or
                place.get('region', regions[0]) not in regions):
            raise ValueError(f'{key}: invalid mapped place')
        ids.add(key)
        targets = [entry['target'] for entry in place['entries']]
        if len(targets) != len(set(targets)):
            raise ValueError(f'{key}: repeated map entry')
        source = place['coordinate_source']
        if urlsplit(source).scheme not in ('http', 'https') or not place['precision']:
            raise ValueError(f'{key}: missing location reference')
        links = ''.join('<li>' + entry_link(entry) + '</li>' for entry in place['entries'])
        references = f'<a href="{escape(source)}">Location reference ↗</a>'
        if place.get('historical_source'):
            references += f' · <a href="{escape(place["historical_source"])}">Historical site ↗</a>'
        directory.append(f'''<section id="map-place-{escape(key)}" class="locator-place" data-summary="{escape(place.get('summary', ''))}">
          <h3>{escape(place['name'])}</h3><p class="locator-precision">{escape(place['precision'])}</p>
          <ul>{links}</ul><p class="locator-citation">{references}</p></section>''')

    for index, view in enumerate(views):
        region = view['region']
        prefix = 'locator-' + region
        pins, leaders = [], []
        for place in places:
            if place.get('region', regions[0]) != region:
                continue
            x, y = project(region, *place['coordinates'])
            if not (0 <= x <= WIDTH and 0 <= y <= HEIGHT):
                raise ValueError(f'{place["id"]}: place lies outside {region}')
            key = escape(place['id'])
            entries = place['entries']
            single = len(entries) == 1
            href = entries[0]['target'] if single else 'map-place-' + place['id']
            action = escape(entries[0]['label']) if single else f'{len(entries)} entries'
            attr = 'data-locator-entry' if single else 'data-locator-group'
            pins.append(f'''<a class="locator-pin" href="#{escape(href)}" data-place="{key}" {attr}
              data-x="{x:.3f}" data-y="{y:.3f}" style="left:{100*x/WIDTH:.4f}%;top:{100*y/HEIGHT:.4f}%"
              aria-label="{escape(place['name'])} · {action}"><span class="locator-dot" aria-hidden="true"></span>
              <span class="locator-pin-caption" aria-hidden="true">{escape(place['name'])}</span></a>''')
            leaders.append(f'<g data-leader="{key}" visibility="hidden"><line x1="{x:.3f}" y1="{y:.3f}" x2="{x:.3f}" y2="{y:.3f}"/><circle cx="{x:.3f}" cy="{y:.3f}" r="2.3"/></g>')
        if not pins:
            raise ValueError(f'{region}: map has no linked places')
        sheets.append(f'''<div class="locator-sheet" id="{escape(prefix)}" data-region="{escape(region)}" {'hidden' if index else ''}>
          <svg class="locator-art" viewBox="0 0 {WIDTH} {HEIGHT}" aria-hidden="true" focusable="false">
            {background(region, prefix)}<g class="locator-leaders">{''.join(leaders)}</g></svg>
          {''.join(pins)}</div>''')
    switcher = ''
    if len(views) > 1:
        options = ''.join(f'<option value="{escape(v["region"])}">{escape(v["title"])}</option>' for v in views)
        switcher = f'<select class="locator-regions" aria-label="Map region" hidden>{options}</select>'
    credits = ''.join(f' · <a href="{escape(c["url"])}">{escape(c["label"])}</a>' for c in config.get('credits', []))
    return f'''<section class="atlas-locator" id="places-map" aria-labelledby="locator-heading">
      <header class="locator-head"><h2 id="locator-heading">{escape(config['title'])}</h2>{switcher}
        <button class="locator-resize" type="button" aria-expanded="false" aria-controls="locator-sheets" hidden><span><span class="locator-verb">Expand</span><span class="locator-object"> map</span></span> <b aria-hidden="true">⤢</b></button></header>
      <div id="locator-sheets">{''.join(sheets)}</div>
      <div class="locator-popover" id="locator-popover" role="region" aria-label="Map entry" hidden></div>
      <details class="locator-directory"><summary>Places and sources</summary><div class="locator-place-list">{''.join(directory)}</div>
        <p class="locator-imprint"><a href="https://www.naturalearthdata.com/">Natural Earth</a> · <a href="https://doi.org/10.25921/fd45-gt74">NOAA ETOPO 2022</a>{credits} · <a href="./assets/maps/provenance.json">Map data</a></p></details>
    </section>'''
