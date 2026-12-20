"""Check the inventory and local evidence, allowing a relocated copy of the package."""
from pathlib import Path
import hashlib
import json
import os
import re
import sys

base = Path.cwd()
args = sys.argv[1:]
if args not in ([], ['--with-inputs'], ['--built'], ['--built', '--with-inputs']):
    raise ValueError('unexpected verification options')
scratch = Path(os.environ['TMPDIR'])
if scratch.parent != base or not scratch.name.startswith('.replay.') or scratch.is_symlink():
    raise ValueError('run via verify/reproduce.sh')
fixed = {'paper/main.pdf', 'paper/main.tex', 'STATUS.md', 'HANDOFF.md',
         'milestone.json', 'verify/AUDIT.md', 'verify/reproduce.sh', 'verify/INPUTS.sha256'}
expected = fixed | {'verify/' + name + '.py' for name in
                    ('motion', 'levels', 'area', 'cascade', 'powers', 'orbits',
                     'modulus', 'integrity', 'transfer')}
actual = set()
for item in base.rglob('*'):
    if scratch in item.parents or item == scratch:
        continue
    if item.is_symlink():
        raise ValueError('symlink in package')
    rel = item.relative_to(base).as_posix()
    if item.is_dir() and rel in {'paper', 'verify'}:
        continue
    if not item.is_file():
        raise ValueError('unknown object ' + rel)
    actual.add(rel)
if actual != expected | {'PACKAGE.sha256'}:
    raise ValueError('unexpected inventory ' + str(actual ^ (expected | {'PACKAGE.sha256'})))
def verify(manifest, required):
    listed = {}
    for row in Path(manifest).read_text(encoding='ascii').splitlines():
        parsed = re.fullmatch('([0-9a-f]{64})  ([A-Za-z0-9_./-]+)', row)
        if not parsed or parsed[2] in listed or parsed[2] not in required:
            raise ValueError('invalid manifest entry')
        listed[parsed[2]] = parsed[1]
    if list(listed) != sorted(required):
        raise ValueError('missing or unordered entries')
    for name, digest in listed.items():
        if Path(name).is_symlink() or hashlib.sha256(Path(name).read_bytes()).hexdigest() != digest:
            raise ValueError('digest mismatch ' + name)
    return listed

listed = verify('PACKAGE.sha256',expected)
receipt = json.loads(Path('milestone.json').read_text(encoding='utf-8'))
old = Path(receipt['patch']['main_manuscript_path']).parents[1]
if (not old.is_absolute() or old.name != 'c1_nondini_exact_shell_construction_v2'
        or str(old/'paper/main.pdf') != receipt['patch']['main_manuscript_path']
        or receipt['review']['status'] != 'pending' or receipt['unfiled'] is not True):
    raise ValueError('receipt state')
bound = {Path(e['path']).relative_to(old).as_posix():e['sha256'] for e in receipt['evidence']}
if len(bound)!=len(receipt['evidence']) or bound!={k:listed[k] for k in expected-{'milestone.json'}}:
    raise ValueError('receipt evidence')
if any(Path(src['path']).relative_to(old).as_posix() not in bound for src in receipt['patch']['sources']):
    raise ValueError('unbound source')
print('PASS local hashes, complete inventory and evidence binding')

if '--with-inputs' in args:
    predecessor = expected - {'verify/transfer.py','verify/INPUTS.sha256'} | {'PACKAGE.sha256'}
    inputs = {'../c1_nondini_exact_shell_construction/' + name for name in predecessor}
    inputs |= {'../independent_audit_c1_nondini_exact_20261218/REVIEW_C1_NONDINI_EXACT.md',
               '../periodic_shell_c1_dichotomy/paper/main.tex',
               '../c1_periodic_integrability_obstruction/paper/main.tex'}
    verify('verify/INPUTS.sha256',inputs)
    print(f'PASS {len(inputs)} read-only context hashes')

if '--built' in args:
    # Frozen from the v1 auxiliary file. Names as well as numbers must match.
    results = 'local hyp equil main osc gap bounds divide traces field limitq two thin'.split()
    equations = ('physical', 'motion fieldid density',
                 'aperture cusp moments static graph neighborhood tuning',
                 'crossing HJ mass operators conv', 'Q rec pay canonical flat rem nu',
                 'sizes newgraph exactdivision vbound skew coercive compare smalltrace',
                 'qdef exactfield jointone jointtwo limq cat qlocal test finiteproblem',
                 '', '', 'thinlaw offdiag')
    aux = (scratch/'main.aux').read_text()
    def census(kind):
        return re.findall(r'\\newlabel\{([^}]+)\}\{\{([\d.]+)\}.*?\{'+kind+r'\.\2\}',aux)
    if census('theorem') != [(label,str(i)) for i,label in enumerate(results,1)]:
        raise ValueError('result numbering')
    if census('equation') != [(label,f'{i}.{j}') for i,row in enumerate(equations,1)
                              for j,label in enumerate(row.split(),1)]:
        raise ValueError('equation numbering')
    if r'\@abspage@last{24}' not in aux:
        raise ValueError('page count')
    print('PASS 24 pages, exact v1 numbering for 13 results and 42 equations')
    print('PDF SHA256', listed['paper/main.pdf'])
