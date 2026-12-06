"""Refresh atlas map WebPs from the Natural Earth GeoJSON and NOAA NetCDF subsets.

Usage: python3 scripts/paint_basemap.py ne_10m_land.geojson subset_directory
Requires Pillow (WebP), NumPy and SciPy only when refreshing the map art.
Download the inputs listed in assets/maps/provenance.json.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy.io import netcdf_file
from scipy.ndimage import distance_transform_edt, gaussian_filter, map_coordinates

from atlas_basemap import bounds, REGIONS
from build_map import clip

W, H = 1500, 780


def land_mask(region, features):
    west, south, east, north = bounds(region)
    mask = Image.new('L', (W, H))
    draw = ImageDraw.Draw(mask)
    for feature in features:
        geometry = feature['geometry']
        polygons = [geometry['coordinates']] if geometry['type'] == 'Polygon' else geometry['coordinates']
        for rings in polygons:
            outer = np.asarray(rings[0])
            if outer[:, 1].max() < south or outer[:, 1].min() > north:
                continue
            for shift in ([0, 360] if east > 180 else [0]):
                if outer[:, 0].max()+shift < west or outer[:, 0].min()+shift > east:
                    continue
                for j, ring in enumerate(rings):
                    points = ring
                    for axis, edge, greater in ((0, west-shift, True), (0, east-shift, False), (1, south, True), (1, north, False)):
                        points = clip(points, axis, edge, greater)
                    if len(points) > 2:
                        xy = [((lon + shift-west)*W/(east-west), (north-lat)*H/(north-south)) for lon, lat in points]
                        draw.polygon(xy, fill=0 if j else 255)
    return np.asarray(mask) > 0


def relief_grid(region, path):
    with netcdf_file(path, mmap=False) as ds:
        lon = ds.variables['longitude'].data.copy()
        lat = ds.variables['latitude'].data.copy()
        z = ds.variables['z'].data.astype('float32')
    if np.any(~np.isfinite(z)) or np.max(np.abs(z)) > 12000:
        raise ValueError(f'Unexpected relief values in {path}')
    west, south, east, north = bounds(region)
    # The NOAA grid counts longitude from 0 to 360; bring it to the region's own range.
    lon = (west+east)/2 + ((lon - (west+east)/2 + 180) % 360 - 180)
    xs = np.linspace(west, east, W, endpoint=False) + (east-west)/(2*W)
    ys = np.linspace(north, south, H, endpoint=False) - (north-south)/(2*H)
    if lat[0] > lat[-1]:
        z, lat = z[::-1], lat[::-1]
    yi = np.interp(ys, lat, np.arange(len(lat)))
    xi = np.interp(xs, lon, np.arange(len(lon)))
    return map_coordinates(z, np.meshgrid(yi, xi, indexing='ij'), order=1)


def paint(region, mask, z):
    rng = np.random.default_rng(14)
    def grain(cell):
        patch = rng.normal(0, 1, (max(3, H//cell), max(3, W//cell))).astype('float32')
        return np.asarray(Image.fromarray(patch).resize((W, H), Image.Resampling.BICUBIC))
    def mix(first, last, amount):
        return np.asarray(first)+(np.asarray(last)-first)*np.clip(amount,0,1)[...,None]

    # Broad pigment washes and fine paper grain, independent of geographic meaning.
    fine = grain(1)
    bloom = .45*grain(147) + .30*grain(47) + .15*grain(13)
    pigment = 3.2*fine + 3.5*grain(3) + 2.7*grain(8) + 5*bloom

    depth = np.maximum(-z, 0)
    water = mix([218, 227, 211], [132, 168, 171], np.sqrt(depth/5600)*.92 + .04*bloom)
    land = mix([225, 218, 184], [190, 186, 146], np.log1p(np.maximum(z,0))/9)
    relief = gaussian_filter(z, 2.4)
    dy, dx = np.gradient(relief)
    cell_m = (bounds(region)[3]-bounds(region)[1])*111195/H
    light = np.clip((-dx-dy)*32/(cell_m*.27), -26, 29)
    land += light[...,None]
    water += (.24*light)[...,None]
    # Thin diluted lines follow actual submarine contours.
    slope = np.maximum(1, np.hypot(dx,dy))
    for level in (100, 500, 1000, 2000, 4000):
        line = np.exp(-.5*((depth-level)/slope/1.4)**2)
        water -= line[...,None]*np.array([5.0, 5.4, 4.6])
    inside = distance_transform_edt(mask)
    outside = distance_transform_edt(~mask)
    shore = np.where(mask, inside-0.5, outside-0.5)
    base = np.where(mask[...,None], land, water)
    # Pool a little warm tint along the coast and leave a fine, continuous ink edge.
    pool = np.exp(-shore/6.5)
    ink = np.exp(-.5*(shore/1.0)**2)
    base -= pool[...,None]*np.array([12.,15.,12.])
    base -= ink[...,None]*np.array([51.,52.,41.])
    base += pigment[...,None]*np.array([1.0,.91,.79])
    return Image.fromarray(np.rint(np.clip(base, 0, 255)).astype('uint8'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('land', type=Path)
    parser.add_argument('subsets', type=Path)
    parser.add_argument('--only', nargs='*', help='Regions to repaint (default: all)')
    args = parser.parse_args()
    features = json.loads(args.land.read_text())['features']
    out = Path(__file__).resolve().parents[1] / 'assets/maps'
    for region in args.only or REGIONS:
        z = relief_grid(region, args.subsets / f'{region}.nc')
        # Natural Earth draws a very small island with a handful of points; such a region names its own coastline file.
        coast = REGIONS[region].get('coast_file')
        outline = json.loads((out / coast).read_text())['features'] if coast else features
        mask = land_mask(region, outline)
        image = paint(region, mask, z)
        image.save(out / f'{region}.webp', quality=83, method=6)
        print(region, image.size)


if __name__ == '__main__':
    main()
