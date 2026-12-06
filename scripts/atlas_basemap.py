"""Offline map plates and their shared local equirectangular projection."""
import json
from html import escape
from math import ceil, cos, radians
from pathlib import Path

WIDTH, HEIGHT = 1000, 520

MAPS_DIR = Path(__file__).resolve().parents[1] / 'assets' / 'maps'
REGIONS = json.loads((MAPS_DIR / 'provenance.json').read_text(encoding='utf-8'))['regions']


def bounds(region):
    lon, lat = REGIONS[region]['center']
    height = REGIONS[region]['latitude_span']
    width = height * WIDTH / HEIGHT / cos(radians(lat))
    return lon - width / 2, lat - height / 2, lon + width / 2, lat + height / 2


def project(region, lon, lat):
    west, south, east, north = bounds(region)
    center = (east + west) / 2
    lon = center + ((lon - center + 180) % 360 - 180)
    return (lon - west) * WIDTH / (east - west), (north - lat) * HEIGHT / (north - south)


def degree_label(value, axis):
    if axis == 'lon':
        value = (value + 180) % 360 - 180
    degrees = int(abs(value))
    minutes = round(60 * (abs(value) - degrees))
    unit = f'{degrees}°{minutes:02d}′' if minutes else f'{degrees}°'
    if axis == 'lon' and degrees == 180:
        return unit
    if axis == 'lon':
        return unit + (' E' if value >= 0 else ' W')
    return unit + (' N' if value >= 0 else ' S')


def background(region, prefix):
    """SVG background only; use project() for overlaid source markers."""
    west, south, east, north = bounds(region)
    data = REGIONS[region]
    height, step, km = data['latitude_span'], data['grid_interval'], data['scale_km']
    clip = escape(prefix, quote=True) + '-basemap-frame'
    layers = [f'<defs><clipPath id="{clip}"><rect width="{WIDTH}" height="{HEIGHT}"/></clipPath></defs>',
              f'<g clip-path="url(#{clip})" aria-hidden="true" pointer-events="none">',
              f'<image href="./assets/maps/{region}.webp" x="0" y="0" width="{WIDTH}" height="{HEIGHT}"/>']
    ticks = []
    for axis, start, end in [('lon', west, east), ('lat', south, north)]:
        for i in range(ceil(start / step), ceil(end / step)):
            value = i * step
            if axis == 'lon':
                x, _ = project(region, value, south)
                if 25 < x < WIDTH - 45:
                    ticks.append(f'<text x="{x+5:.1f}" y="19">{degree_label(value, axis)}</text>')
                    layers.append(f'<path d="M{x:.1f} 0v{HEIGHT}" stroke="#465e58" opacity=".19" stroke-width=".85" stroke-dasharray="2 5"/>')
            else:
                _, y = project(region, west, value)
                if 38 < y < HEIGHT - 39:
                    ticks.append(f'<text x="8" y="{y-5:.1f}">{degree_label(value, axis)}</text>')
                    layers.append(f'<path d="M0 {y:.1f}h{WIDTH}" stroke="#465e58" opacity=".19" stroke-width=".85" stroke-dasharray="2 5"/>')
    layers.append('<g font-family="Georgia, serif" font-style="italic" font-size="13" fill="#55675f">' + ''.join(ticks) + '</g>')
    for label in data['labels']:
        name, kind = label['name'], label['kind']
        x, y = project(region, *label['coordinates'])
        color = '#43676b' if kind == 'water' else '#525342'
        size = 23 if kind == 'water' else 17
        layers.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" fill="{color}" font-family="Georgia, serif" font-style="italic" font-size="{size}" letter-spacing="1" stroke="#eeedda" stroke-width="2.8" stroke-opacity=".55" paint-order="stroke">{escape(name)}</text>')
    scale = km / (height * 111.195) * HEIGHT
    layers.append(f'<g fill="#3c514e" stroke="#3c514e" transform="translate(22 {HEIGHT-23})"><path d="M0 -5v5h{scale:.1f}v-5" fill="none" stroke-width="1.7"/><path d="M{scale/2:.1f} -3v3"/><text x="{scale/2:.1f}" y="-9" text-anchor="middle" stroke="none" font-family="Georgia,serif" font-size="14">{km} km</text></g>')
    layers.append('<g transform="translate(966 46)" fill="#415750"><text y="-12" text-anchor="middle" font-size="13" font-family="Georgia, serif">N</text><path d="M0 -6l-4.5 19L0 8z"/><path d="M0 -6l4.5 19L0 8z" fill="none" stroke="#415750" stroke-width="1"/></g></g>')
    return ''.join(layers)
