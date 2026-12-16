"""Validate the generated portfolio and optionally recheck primary evidence."""
import csv
import io
import json
import re
import sys
from urllib.request import urlopen
from xml.etree import ElementTree

from build import m, projects, root

for path in root.glob('assets/**/*.svg'):
    svg = ElementTree.parse(path)
    assert svg.getroot().get('viewBox'), path
    assert not svg.findall('.//{*}script'), path

# Inspect the active desktop graphics, including the stroke around every node.
for filename, expected in [('edge-studies.svg',4), ('cache.svg',3)]:
    svg = ElementTree.parse(root/'assets/projects'/filename)
    _, _, width, height = map(float,svg.getroot().get('viewBox').split())
    nodes = svg.findall('.//{*}rect')[1:]  # Exclude the background.
    assert len(nodes)==expected and not svg.findall('.//*[@transform]'), filename
    for node in nodes:
        x,y,w,h = (float(node.get(k)) for k in ('x','y','width','height'))
        radius = float(node.get('stroke-width','1'))/2
        assert 16 <= x-radius and x+w+radius <= width-16, (filename,x,w)
        assert 0 <= y-radius and y+h+radius <= height, (filename,y,h)

for path in [root/'README.md', *root.glob('docs/*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)|(?:srcset|src)="([^"]+)"',path.read_text()):
        url = ''.join(link)
        if not url.startswith('https://'):
            assert (path.parent/url).is_file(), (path,url)
for p in projects.values():
    assert re.fullmatch('[0-9a-f]{40}',p['revision'])
print('Local references, revisions and SVG documents passed')
if '--reports' not in sys.argv:
    sys.exit()


def read(key, field='report', path=None):
    p = projects[key]
    relative = path or p[field]
    url = f"https://raw.githubusercontent.com/Nitishkumar-eng/{p['repo']}/{p['revision']}/{relative}"
    with urlopen(url,timeout=30) as response:
        return response.read().decode()


def rows(key):
    return list(csv.DictReader(io.StringIO(read(key))))


runs = rows('quad')
assert [int(r['cycles']) for r in runs if r['workload']=='reduce'
        and r['routing']=='XY' and r['seed']=='0' and r['workers'] in ('1','4')] == m['reduction']
scores = re.search(r'PASS scores=(\d+)/(\d+)',read('edge'))
assert list(map(int,scores.groups())) == m['iris']
cache = rows('cache')
assert [sum(int(r['requests']) for r in cache),len(cache)] == m['cache']
assert len({v['repo'] for v in json.loads(read('lens')).values()}) == m['sources']
assert json.loads(read('lens','trace'))['compare'][0]['limits']['power_mw'] == m['budget']
pairs = re.findall(r'^\| \d+ \| (\d+) \| (\d+) \|',read('dma'),re.M)
assert len(pairs)==4 and all(int(a)>int(b) for a,b in pairs)
assert [sum(map(int,c)) for c in zip(*pairs)] == m['dma']
for label,expected in zip(('baseline','isolated'),m['int8']):
    report = read('int8',path=f'ppa/routed-{label}.txt')
    watts = float(report.strip().splitlines()[-1].split()[-2])
    assert abs(watts*1000-expected)<1e-8
noc = rows('noc')
assert len(noc)==64
assert [sum(int(r[k]) for r in noc) for k in
        ('packets','loss','duplicate','flit_order_errors','flow_overtakes')] == [122632,0,0,0,112]
faults = rows('dft')
assert len(faults)==248 and sum(int(r['detecting_vectors'])>0 for r in faults)==245
print('Pinned report calculations passed')
