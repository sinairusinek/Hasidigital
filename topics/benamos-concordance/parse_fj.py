import json, csv, re, glob

rows, seen = [], set()
for fn in sorted(glob.glob('fj_*.json')):
    for d in json.load(open(fn)).get('docs', []):
        disp = d.get('pnx', {}).get('display', {})
        g = lambda k: ' | '.join(disp.get(k, []))
        ifa = g('lds61').strip()
        if not ifa or ifa in seen:
            continue
        seen.add(ifa)
        cite = ' '.join((g('lds11') + ' ' + g('lds80')).split())
        # volume + tale number from the citation
        vol = ''
        m = re.search(r'V\.\s*(\d)', cite)
        if m: vol = m.group(1)
        tale = ''
        m = re.search(r'Tale\s*#?\s*(\d+)', cite, re.I)
        if m: tale = m.group(1)
        pages = ''
        m = re.search(r'p+\.\s*([\d–\-, ]+)', cite)
        if m: pages = m.group(1).strip().rstrip('.')
        genre = g('genre')
        at = [t.strip() for t in re.split(r'\s*\|\s*', genre) if re.search(r'\bAT\b|\bATU\b', t)]
        rows.append({
            'ifa_number': ifa,
            'title_he': g('lds60').strip() or g('title').replace('<br>', ' ').strip(),
            'at_types': ' ;; '.join(at),
            'n_at_types': len(at),
            'genre_raw': genre,
            'benamos_volume': vol,
            'benamos_tale_no': tale,
            'benamos_pages': pages,
            'citation': cite,
            'narrator': g('lds62').split('$$Q')[0],
            'origin': g('lds51'),
            'year': g('creationdate'),
        })

rows.sort(key=lambda r: (r['benamos_volume'] or 'Z', int(r['benamos_tale_no'] or 0)))
cols = list(rows[0].keys())
with open('ifa_benamos_at_types.tsv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=cols, delimiter='\t')
    w.writeheader(); w.writerows(rows)

print('records:', len(rows))
from collections import Counter
print('by volume:', dict(sorted(Counter(r['benamos_volume'] or '?' for r in rows).items())))
print('with >=1 AT type:', sum(1 for r in rows if r['n_at_types']))
print('total AT type strings:', sum(r['n_at_types'] for r in rows))
