"""Scout OpenStreetMap for libraries that Wikidata and the wall do not have yet. Writes data/osm-libraries.json.

    python3 tools/osm_libraries.py data/world-libraries.json data/libraries.json [out]

Wikidata misses many libraries, above all in India (a university's library rarely has its own item).
OpenStreetMap maps them as amenity=library. A named OSM library joins the world layer unless a Wikidata
or wall library already sits within 150 m, or one with the same name within 2 km, or the OSM object
links to a Wikidata item already on the map. Runs weekly in GitHub Actions after the Wikidata refresh
(.github/workflows/world-libraries.yml). OpenStreetMap data is ODbL: the page credits it.
"""
import json, math, re, sys, time, urllib.parse, urllib.request
from datetime import date

UA = {'User-Agent': 'wall-of-libraries-data/1.0 (open data project)'}
SERVERS = ['https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter']
KINDS = [('digital', r'digital|e-?library|online'), ('national', r'national(?! law)'), ('religious', r'church|parish|mosque|temple|madrasa|monastery|theolog|seminary|mutt|math\b'),
         ('community', r'children|community|village|rural|panchayat|reading room|vachanalaya|granthalaya|little free'),
         ('academic', r'universit|college|school|institute|iit|iim|campus|faculty|vidyalaya|vishwavidyalaya'),
         ('public', r'public|municipal|city|county|town|district|branch|state|central library|regional'), ('research', r'research|archive|manuscript|oriental|law|medical|science')]
CELL = 0.02  # about 2 km: grid for the near-by checks


def kind_of(name):
    for kind, pattern in KINDS:
        if re.search(pattern, name, re.I):
            return kind
    return 'library'


def norm(name):
    return re.sub(r'[^a-z0-9]', '', name.lower())


def km(a, b, c, d):
    return math.hypot((c - a) * 111, (d - b) * 111 * math.cos(math.radians(a)))


def overpass(s, w, n, e, skipped, depth=0):
    """Libraries in one box; a box Overpass will not answer is split in four, down to 2.5 degrees, then listed in skipped."""
    q = f'[out:json][timeout:300];nwr["amenity"="library"]["name"]({s},{w},{n},{e});out center tags;'
    for attempt in range(3):
        try:
            url = SERVERS[attempt % len(SERVERS)]
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, urllib.parse.urlencode({'data': q}).encode(), UA), timeout=900).read())['elements']
        except Exception as error:  # 429 and 504 are common: back off and try the other server
            print('retry', (s, w), error, file=sys.stderr)
            time.sleep(30 * (attempt + 1))
    if depth == 3:
        skipped.append([s, w, n, e])
        return []
    ms, mw = (s + n) / 2, (w + e) / 2
    return [el for box in ((s, w, ms, mw), (s, mw, ms, e), (ms, w, n, mw), (ms, mw, n, e)) for el in overpass(*box, skipped, depth + 1)]


def grid(points):
    g = {}
    for p in points:
        g.setdefault((int(p[1] // CELL), int(p[2] // CELL)), []).append(p)
    return g


def near(g, lat, lon):
    i, j = int(lat // CELL), int(lon // CELL)
    return [p for a in (i - 1, i, i + 1) for b in (j - 1, j, j + 1) for p in g.get((a, b), [])]


def scout(elements, known, onmap):
    """known: [name, lat, lon, country, ...] rows already on the map; returns new rows in the world-layer column order."""
    g, rows, seen = grid(known), [], set()
    for el in elements:
        t = el.get('tags', {})
        lat, lon = (el['lat'], el['lon']) if 'lat' in el else (el.get('center', {}).get('lat'), el.get('center', {}).get('lon'))
        name = t.get('name:en') or t.get('name', '')
        oid = f"osm/{el['type']}/{el['id']}"
        if lat is None or not name.strip() or oid in seen or t.get('wikidata') in onmap:
            continue
        around = near(g, lat, lon)
        if any(km(lat, lon, p[1], p[2]) < 0.15 or (norm(p[0]) == norm(name) and km(lat, lon, p[1], p[2]) < 2) for p in around):
            continue
        # shortcut: country is the nearest Wikidata library's, within ~6 km; points with none stay blank. Use a borders file if blanks pile up.
        close = min(around, key=lambda p: km(lat, lon, p[1], p[2]), default=None)
        country = close[3] if close and close[3] else ''
        row = [name.strip(), round(lat, 4), round(lon, 4), country, oid, kind_of(name), t.get('addr:city', ''), '', '', t.get('website') or t.get('contact:website', '')]
        rows.append(row); seen.add(oid)
        g.setdefault((int(lat // CELL), int(lon // CELL)), []).append(row)  # so an OSM node and way for the same library count once
    return rows


def main(world_path, wall_path, out):
    world = json.load(open(world_path))
    wall = json.load(open(wall_path))['libraries']
    known = [r[:4] for r in world['libraries']] + [[a['name'], a['lat'], a['lon'], a['country']] for a in wall if a.get('lat') is not None]
    onmap = {r[4] for r in world['libraries']} | {a['wikidata'] for a in wall if a.get('wikidata')}
    elements, skipped = [], []
    for s in range(-60, 80, 20):
        for w in range(-180, 180, 30):
            elements += overpass(s, w, s + 20, w + 30, skipped)
            time.sleep(5)
    rows = scout(elements, known, onmap)
    print('skipped boxes', skipped, file=sys.stderr)
    assert len(elements) > 5000, f'only {len(elements)} OSM libraries: refusing to overwrite'
    json.dump({'source': 'OpenStreetMap contributors (ODbL)', 'link': 'https://www.openstreetmap.org/copyright', 'retrieved': date.today().isoformat(), 'count': len(rows), 'skipped': skipped,
               'fields': ['name', 'lat', 'lon', 'country', 'wikidata', 'kind', 'city', 'state', 'image', 'url'], 'libraries': sorted(rows)},
              open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(elements), 'OSM libraries,', len(rows), 'new,', len(skipped), 'boxes skipped')


if __name__ == '__main__':
    if len(sys.argv) < 3:  # self-check: a duplicate of a known library is dropped, a new one is kept with its neighbour's country
        known = [['Narayana Rao Melgiri National Law Library', 12.9531, 77.5142, 'India']]
        els = [{'type': 'way', 'id': 1, 'center': {'lat': 12.9532, 'lon': 77.5143}, 'tags': {'name': 'NLSIU Library'}},
               {'type': 'node', 'id': 2, 'lat': 12.96, 'lon': 77.52, 'tags': {'name': 'Nagarbhavi Public Library'}},
               {'type': 'node', 'id': 3, 'lat': 12.96, 'lon': 77.52, 'tags': {'name': 'Nagarbhavi Public Library'}},
               {'type': 'node', 'id': 4, 'lat': 1, 'lon': 1, 'tags': {'name': 'X', 'wikidata': 'Q1'}}]
        got = scout(els, known, {'Q1'})
        assert [r[4] for r in got] == ['osm/node/2'] and got[0][3] == 'India' and got[0][5] == 'public', got
        print('ok')
    else:
        main(*sys.argv[1:3], sys.argv[3] if len(sys.argv) > 3 else 'data/osm-libraries.json')
