"""Deterministic offline checks. This is not a verifier for the analytic proofs."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SHOT = '14A'
CONTRACT = '../angle_time/notes/CONTRACT.md'
FILES = set("""../angle_time/inputs/levels/main.tex
../angle_time/notes/CONTRACT.md
../angle_time/paper/main.tex
../frontier_c_connected_oscillation/paper/main.tex
../frontier_c_fgr_and_crossing_v2/STATUS.md
../frontier_c_fgr_and_crossing_v2/paper/main.tex
../frontier_c_outgoing_and_fgr_v2/STATUS.md
../frontier_c_outgoing_and_fgr_v2/paper/main.tex
../frontier_c_resonant_layer_trapping_vs_fgr/HANDOFF.md
../frontier_c_resonant_layer_trapping_vs_fgr/STATUS.md
../frontier_c_resonant_layer_trapping_vs_fgr/paper/confinement.tex
../frontier_c_resonant_layer_trapping_vs_fgr/paper/frame.tex
../frontier_c_resonant_layer_trapping_vs_fgr/paper/horizon.tex
../frontier_c_resonant_layer_trapping_vs_fgr/paper/main.tex
../frontier_c_resonant_layer_trapping_vs_fgr/paper/pendulum.tex
../frontier_c_resonant_layer_trapping_vs_fgr/paper/returns.tex
../frontier_c_resonant_layer_trapping_vs_fgr/paper/wave.tex
../frontier_c_resonant_layer_trapping_vs_fgr/verify/INPUTS.sha256
../pure_star_nonlinear_fgr_damping/HANDOFF.md
../pure_star_nonlinear_fgr_damping/STATUS.md
../pure_star_nonlinear_fgr_damping/paper/amplitude.tex
../pure_star_nonlinear_fgr_damping/paper/layer.tex
../pure_star_nonlinear_fgr_damping/paper/main.tex
../pure_star_nonlinear_fgr_damping/paper/spectrum.tex
../pure_star_nonlinear_fgr_damping/paper/tracking.tex
../pure_star_nonlinear_fgr_damping/verify/INPUTS.sha256""".split())
PARTS = """abel bounce breather coefficients cusp main match moments observable orbit power primitive rate steady twist""".split()
CONTENTS = set("""STATUS.md HANDOFF.md milestone.json paper/main.pdf
verify/reproduce.sh verify/replay.py verify/AUDIT.md verify/build.log
verify/INPUTS.sha256 diagnostics/exact.py diagnostics/exact.log
diagnostics/numerical.py diagnostics/numerical.log""".split())
CONTENTS.update('paper/' + x + '.tex' for x in PARTS)


def require(ok, detail):
    if not ok:
        raise SystemExit('FAIL ' + detail)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def table(name):
    records = {}
    for line in Path(name).read_text(encoding='utf-8').splitlines():
        m = re.fullmatch(r'([0-9a-f]{64})  ([-a-zA-Z_0-9./]+)', line)
        require(m and m[2] not in records, 'invalid manifest row in ' + name)
        records[m[2]] = m[1]
    return records


def inventory(with_inputs):
    actual = set()
    for f in ROOT.rglob('*'):
        name = f.relative_to(ROOT).as_posix()
        require(not f.is_symlink(), 'symlink ' + name)
        if f.is_dir():
            require(name in {'paper', 'diagnostics', 'verify'}, 'unknown directory ' + name)
        else:
            require(f.is_file(), 'special file ' + name)
            actual.add(name)
    require(actual == CONTENTS | {'PACKAGE.sha256'}, 'unexpected or missing files ' +
            repr(actual ^ (CONTENTS | {'PACKAGE.sha256'})))
    local = table('PACKAGE.sha256')
    require(set(local) == CONTENTS, 'package membership')
    for f, h in local.items():
        require(digest(f) == h, 'package bytes ' + f)
    ext = table('verify/INPUTS.sha256')
    require(set(ext) == FILES, 'external membership')
    if with_inputs:
        for f, h in ext.items():
            require(digest(f) == h, 'read-only input ' + f)
        contract = Path(CONTRACT).read_text(encoding='utf-8').splitlines()[2]
        for f in ['STATUS.md', 'HANDOFF.md']:
            require(contract in Path(f).read_text(encoding='utf-8').splitlines(), 'contract line 3 in ' + f)
    r = json.loads(Path('milestone.json').read_text(encoding='utf-8'))
    require(r['review'] == {'status': 'pending'} and r['unfiled'] is True
            and r['lane_id'] == 'astrophysics-nonlinear-3d-damping'
            and r['base_revision'] == 0 and not r.get('add_to_publication_queue'), 'receipt state')
    archive = Path(r['patch']['main_manuscript_path'])
    require(archive.is_absolute() and archive.parts[-3:] ==
            ('frontier_c_gap_mode_multiharmonic_closure', 'paper', 'main.pdf'), 'receipt location')
    expected = {str(archive.parents[1]/f): local[f] for f in CONTENTS - {'milestone.json'}}
    require(len(r['evidence']) == len(expected)
            and {row['path']: row['sha256'] for row in r['evidence']} == expected, 'receipt hashes')
    print(f'{SHOT} | {len(local)} package entries, {len(expected)} receipt hashes, '
          f'{len(ext)} inputs ' + ('verified' if with_inputs else 'listed only'), flush=True)


def command(argv, env=None):
    result = subprocess.run(argv, capture_output=True, env=env)
    if result.returncode or result.stderr:
        sys.stderr.buffer.write(result.stderr + result.stdout[-3000:])
        raise SystemExit('FAIL ' + argv[0])
    return result.stdout


def build(folder):
    env = dict(os.environ, LC_ALL='C', TZ='UTC', SOURCE_DATE_EPOCH='1797681600',
               FORCE_SOURCE_DATE='1', HOME=str(folder), TMPDIR=str(folder), TMP=str(folder),
               TEMP=str(folder), XDG_CACHE_HOME=str(folder/'cache'),
               TEXMFVAR=str(folder/'tex-var'), TEXMFCONFIG=str(folder/'tex-cfg'),
               TEXMFHOME=str(folder/'tex-home'), VARTEXFONTS=str(folder/'tex-fonts'))
    for i in range(3):
        command(['pdflatex', '-no-shell-escape', '-interaction=nonstopmode', '-halt-on-error',
                 '-file-line-error', '-output-directory=' + str(folder), 'paper/main.tex'], env)
    log = (folder/'main.log').read_text(encoding='utf-8', errors='replace')
    bad = re.findall(r'^.*(?:(?:^|\s)warning(?:\s|:|$)|underfull|overfull|missing character|undefined references|^!).*$',
                     log, re.I | re.M)
    require(not bad, 'final TeX log\n' + '\n'.join(bad))
    pdf = folder/'main.pdf'
    meta = command(['pdfinfo', str(pdf)], env).decode()
    count = int(re.search(r'^Pages:\s+(\d+)', meta, re.M)[1])
    content = command(['pdftotext', '-layout', str(pdf), '-'], env).decode()
    pages = [p.strip() for p in content.split('\f') if p.strip()]
    require(len(pages) == count and '??' not in content, 'text extraction or unresolved citations')
    require('Rung 7' in ' '.join(content.split()), 'contract decision')
    aux = (folder/'main.aux').read_text(encoding='utf-8')
    labels = re.findall(r'^\\newlabel\{([^}]+)\}', aux, re.M)
    require(len(labels) == len(set(labels)) > 0, 'label set')
    command(['pdftoppm', '-gray', '-scale-to', '512', str(pdf), str(folder/'sheet')], env)
    renders = list(folder.glob('sheet-*.pgm'))
    require(len(renders) == count, 'page rendering')
    for f in renders:
        data = f.read_bytes()
        require(data.startswith(b'P5') and sum(v < 200 for v in data[50:]) > 400, 'blank ' + f.name)
    return (f'{SHOT} | ' + command(['pdflatex', '--version'], env).decode().splitlines()[0] +
            f'\nThree passes, zero final warnings. {count} pages rendered. {len(labels)} labels.\n'
            'SHA256 ' + digest(pdf) + '  paper/main.pdf\n').encode()


def main():
    require(Path.cwd() == ROOT and sys.argv[1:] in ([], ['--with-inputs']), 'usage')
    inventory(bool(sys.argv[1:]))
    for test in ['exact', 'numerical']:
        out = command([sys.executable, '-I', '-B', '-W', 'error', 'diagnostics/' + test + '.py'])
        require(out == Path('diagnostics/' + test + '.log').read_bytes(), 'log mismatch ' + test)
        print(out.decode().splitlines()[-1], flush=True)
    with TemporaryDirectory(prefix='.replay.', dir=ROOT) as tmp:
        for name in ['one', 'two']:
            dst = Path(tmp)/name
            dst.mkdir()
            report = build(dst)
            require((dst/'main.pdf').read_bytes() == Path('paper/main.pdf').read_bytes(),
                    'byte comparison ' + name)
            require(report == Path('verify/build.log').read_bytes(), 'build record ' + name)
        print(report.decode().strip(), flush=True)
    inventory(bool(sys.argv[1:]))
    print('PASS two fresh serial builds match the archived PDF. Independent proof review pending.')


if __name__ == '__main__':
    main()
