"""Check that the VOC scan ranges in an occasion file point at Mauritius documents.

For every primary VOC source with an inventory and a scan range, read the machine text
(GLOBALISE HTR) of those scans and count the pages with a Mauritius marker: the island's
name, its officials, its harbours or ebony. A range with no marked page is likely wrong.
The machine text is a screen, not proof: flagged ranges are then read on the images.

Usage: python3 scan_audit.py [dodo-occasions.json]   (output: results/scan-audit.json)
"""
import json
import re
import sqlite3
import sys
from pathlib import Path

from document_detection import DB, scan_numbers

HERE = Path(__file__).resolve().parent
MARKER = re.compile(
    r'maur[iy]t[iy]?[uo]?s|mauric|mauritz|lamot|momber|smient|\bebben|\beben\s?hout|deodati|wreede|'
    r'\bhugo\b|gooij?er|noord\s?wester|zuid\s?ooster|zuijd\s?ooster|n\.\s?w\.\s?haven|'
    r'frederik\s?hendrik|swarte\s?riv|warwijck|noordwijck|rodrigues|\bcerne\b', re.I)


def audit(path):
    con = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
    occ = json.loads(Path(path).read_text())['occasions']
    rows = []
    for o in occ:
        for i, s in enumerate(o['sources']):
            inv, spec = s.get('inventory'), s.get('scans')
            if not inv or not spec:
                continue
            pages = []
            for n in scan_numbers(spec):
                scan = f'NL-HaNA_1.04.02_{inv}_{n:04d}'
                r = con.execute('select text from pages where scan_id=?', (scan,)).fetchone()
                if r is None:
                    pages.append({'scan': n, 'in_db': False})
                    continue
                hits = sorted(set(m.group(0).lower() for m in MARKER.finditer(r[0])))
                pages.append({'scan': n, 'in_db': True, 'words': len(r[0].split()), 'markers': hits})
            in_db = [p for p in pages if p['in_db']]
            marked = [p for p in in_db if p['markers']]
            rows.append({'occasion': o['id'], 'source': i, 'inventory': inv, 'scans': spec,
                         'scan_location': s.get('scan_location'), 'pages': len(pages), 'in_db': len(in_db),
                         'marked': len(marked), 'flag': bool(in_db) and not marked, 'detail': pages})
    return rows


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else HERE / 'dodo-occasions.json'
    rows = audit(path)
    (HERE / 'results' / 'scan-audit.json').write_text(json.dumps(rows, indent=1, ensure_ascii=False) + '\n')
    flagged = [r for r in rows if r['flag']]
    print(f'{len(rows)} VOC sources with scan ranges; {sum(r["in_db"] == 0 for r in rows)} not in the database; '
          f'{len(flagged)} with no Mauritius marker on any page')
    for r in rows:
        mark = 'FLAG' if r['flag'] else ('    ' if r['in_db'] else 'n/a ')
        print(f"{mark} {r['occasion']:42s} src{r['source']} inv {r['inventory']:>5s} scans {r['scans']:>12s} "
              f"marked {r['marked']}/{r['in_db']}  ({r['scan_location']})")


if __name__ == '__main__':
    main()
