"""Verify the source inventory, reference ranges and scan arithmetic."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import json
import re


def require(ok, item):
    if not ok:
        raise ValueError(item)


def manifest(f):
    out = {}
    for row in Path(f).read_text().splitlines():
        digest, name = row.split("  ",1)
        p = Path(name)
        require(p not in out and len(digest)==64, row)
        out[p] = digest
    return out


roots = dict(zip('RDQHOV',map(Path,[
    '../radial_embedded_exclusion', '../dipole_embedded_exclusion_v2',
    '../quadrupole_embedded_exclusion', '../high_degree_cutoff_sharpening',
    '../independent_arb_orbit_verifier_20261218', '.'])))
ext = manifest('verify/INPUTS.sha256')
references = {}
for key in 'RDQHO':
    root = roots[key]
    index = root/'PACKAGE.sha256'
    references[index] = ext[index]
    references.update({root/name:v for name,v in manifest(index).items()})
for p,digest in ext.items():
    require(references.get(p)==digest,p)

local = manifest('PACKAGE.sha256')
files = {f for f in Path('.').rglob('*') if f.is_file()
         and not f.parts[0].startswith('.replay.') and f.name!='PACKAGE.sha256'}
require(set(local)==files, set(local)^files)
ms = json.loads(Path('milestone.json').read_text())
require(ms['unfiled'] is True,'local receipt')
for item in ms['evidence']:
    p = Path(*Path(item['path']).parts[Path(item['path']).parts.index('independent_arb_verifier_l_ge_1_coverage')+1:])
    require(local[p]==item['sha256'],p)

starts = set()
index = Path('LEMMA_TO_CODE_MAP.md').read_text()
anchors = re.findall(r'\b([RDQHOV])/([\w./-]+):(\d+)-(\d+)',index)
for key,name,a,b in anchors:
    root = roots[key]
    if key in 'RDQH':
        root /= 'paper' if name.endswith('.tex') else 'verify'
    p = root/name
    require(p in (local if key=='V' else ext),p)
    require(1<=int(a)<=int(b)<=len(p.read_text().splitlines()),(p,a,b))
    starts.add((p,int(a)))
statements = set()
for key in 'RDQH':
    for p in (roots[key]/'paper').glob('*.tex'):
        require(p in ext,p)
        for n,line in enumerate(p.read_text().splitlines(),1):
            if re.search(r'\\begin\{(thm|lem|prop|cor)\}',line):
                statements.add((p,n))
require(len(statements)==9 and not statements-starts,statements-starts)
print('PASS',len(ext),'pinned inputs,',len(anchors),'line ranges, all 9 numbered results')

scan = roots['O']/'unblind/p2'
log = (scan/'scan_run.log').read_text().splitlines()
counts = {}
checks = []
for p in sorted((scan/'scan').glob('*.scan.txt')):
    with p.open() as f:
        line = f.readline().partition(' omlo=')[0].strip()
    checks.append(line.replace('config ','scan ').replace(' bits=160',''))
    _,cfg,key = p.name.split('.')[0].split('_')
    rows,boxes=[int(w.split('=')[1]) for w in line.split()[-2:]]
    counts[int(key),cfg] = (rows,boxes)
require(Counter(checks)==Counter(log[:20]),'scan log')
groups = defaultdict(list)
with Path('results/strips.tsv').open() as f:
    for row in csv.reader(list(f)[1:], delimiter='\t'):
        key,bits,cfg = row[:3]
        groups[int(key),int(bits),cfg].append(row[3:])
require(len(groups)==40 and len(counts)==20,'config count')
totals=Counter()
for (star,cfg),(nr,nb) in counts.items():
    seq = groups[star,160,cfg]
    require(seq==groups[star,224,cfg] and len(seq)==nr,(star,cfg))
    require(sum(int(r[6]) for r in seq)==nb,(star,cfg,nb))
    totals[star]+=nb
require(totals=={150:999728,200:1810410},totals)
print('PASS Release 35 scan headers and log, corrected total',sum(totals.values()))

stops = Counter()
for (key, bits, cfg), rows in groups.items():
    if bits == 160:
        for row in rows:
            require(row[7] in ('R', 'h<0'), row)
            stops[key,row[7]] += 1
require(stops == {(150,'h<0'):2714,(150,'R'):94,(200,'h<0'):3682,(200,'R'):72},stops)
require(sum(totals.values()) + stops[150,'h<0'] + stops[200,'h<0'] == 2816534,'attempt count')
print('PASS 6,396 sign stops distinguished from retained boxes')
