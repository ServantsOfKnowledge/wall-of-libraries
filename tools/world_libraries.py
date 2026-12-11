"""Build data/world-libraries.json: every library on Wikidata that has coordinates.

    python3 tools/world_libraries.py [out]

Libraries are items that are an instance of "library" (Q7075) or any of its subclasses. Wikidata is CC0.
Runs weekly in GitHub Actions (.github/workflows/world-libraries.yml); the sandbox this was written in
could not reach Wikidata, so the first run there is the first real test.
"""
import json, re, sys, time, urllib.parse, urllib.request
from datetime import date

# Closed, or no longer a place you can visit, though Wikidata does not say so yet (Om, 2026-12-10). Same list in all four walls.
CLOSED = {'Q7433553',    # Science Gallery Dublin, closed 2022
          'Q124618436'}  # Science Gallery Atlanta, now pop-ups only, no gallery

UA = {'User-Agent': 'wall-of-libraries-data/1.0 (open data project)', 'Accept': 'application/sparql-results+json'}
KINDS = [('digital', r'digital|online|virtual|electronic'), ('national', r'national'), ('religious', r'church|diocesan|parish|religious|monastic|ecclesiastical|abbey|mosque|temple|theolog'),
         ('community', r'mobile|bookmobile|little free|children|community|popular|people|village|rural|prison|hospital'), ('academic', r'universit|academic|college|school|student|faculty'),
         ('public', r'public|municipal|city|county|town|district|branch|lending|state|provincial|regional'), ('research', r'research|special|manuscript|rare|reference|scien|law|medical|\bart\b|music|\bmaps?\b')]
PAGE = 40000


def sparql(query, tries=6):
    for attempt in range(tries):
        try:
            body = urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql', urllib.parse.urlencode({'query': query}).encode(), UA), timeout=120).read()
            return json.loads(body)['results']['bindings']
        except Exception as error:  # 429s and timeouts: back off
            print('retry', error, file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    raise SystemExit('Wikidata did not answer')


def borrowed(query):
    try:
        return sparql(query, tries=2)
    except SystemExit:  # an extra: a timeout here must not lose the weekly refresh
        return []


def qid(uri):
    return uri.rsplit('/', 1)[1]


def kind_of(label):
    for kind, pattern in KINDS:
        if re.search(pattern, label or '', re.I):
            return kind
    return 'library'


def main(out):
    classes = {qid(b['c']['value']): b.get('cLabel', {}).get('value', '') for b in sparql(
        'SELECT ?c ?cLabel WHERE { ?c wdt:P279* wd:Q7075 . SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }')}
    seen = {}
    for c, label in classes.items():
        # shortcut: OFFSET paging without ORDER BY can skip or repeat rows between pages (repeats are deduped); add ORDER BY ?a if counts look short.
        rows, offset = [], 0
        while True:
            page = sparql(f'''SELECT ?a ?aLabel ?coord ?countryLabel WHERE {{ ?a wdt:P31 wd:{c} ; wdt:P625 ?coord .
              FILTER NOT EXISTS {{ ?a wdt:P576|wdt:P3999 [] }} OPTIONAL {{ ?a wdt:P17 ?country }}
              SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en,mul,fr,es,de,it,pt,ru,ja,zh,hi". }} }} LIMIT {PAGE} OFFSET {offset}''')
            rows += page; offset += PAGE
            if len(page) < PAGE: break
        # Libraries with no coordinates of their own (often a university's library) take the point of the place they are in or part of.
        rows += borrowed(f'''SELECT ?a ?aLabel ?coord ?countryLabel WHERE {{ ?a wdt:P31 wd:{c} . FILTER NOT EXISTS {{ ?a wdt:P625 [] }}
          ?a wdt:P276|wdt:P361|wdt:P749 ?p . ?p wdt:P625 ?coord .
          FILTER NOT EXISTS {{ ?a wdt:P576|wdt:P3999 [] }} OPTIONAL {{ ?a wdt:P17 ?country }}
          SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en,mul,fr,es,de,it,pt,ru,ja,zh,hi". }} }} LIMIT {PAGE}''')
        for b in rows:
            point = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', b['coord']['value'])
            key = qid(b['a']['value'])
            name = b.get('aLabel', {}).get('value', key)
            if not point or key in seen or key in CLOSED or re.fullmatch(r'Q\d+', name):
                continue
            seen[key] = [name, round(float(point[2]), 4), round(float(point[1]), 4), b.get('countryLabel', {}).get('value', ''), key, kind_of(label)]
        time.sleep(0.3)
    assert len(seen) > 5000, f'only {len(seen)} libraries: refusing to overwrite'
    json.dump({'source': 'Wikidata (CC0)', 'retrieved': date.today().isoformat(), 'count': len(seen), 'fields': ['name', 'lat', 'lon', 'country', 'wikidata', 'kind'],
               'libraries': sorted(seen.values())}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(seen), 'libraries from', len(classes), 'classes')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'data/world-libraries.json')
