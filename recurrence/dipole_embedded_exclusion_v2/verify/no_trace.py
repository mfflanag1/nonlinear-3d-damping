"""Build a derivative of traces.cpp with the fitted trace coefficients set to zero."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from shutil import copyfile
import sys
from profile_arb import check, ctx
from total import consume
from check_sums import verify


def generate(run):
    code = Path('verify/traces.cpp').read_text()
    anchor = 'Mat b=regress(Z,lambda);'
    check(code.count(anchor) == 1, 'mutant anchor')
    (run/'no_trace.cpp').write_text(code.replace(
        anchor, anchor+' for(auto& row:b)fill(row.begin(),row.end(),0.0);'))


def test(run):
    src = run / str(ctx.prec)
    bad = run / 'mutant' / str(ctx.prec)
    for path in src.glob('*200.*'):
        if path.suffix in ('.txt', '.tsv') and path.name != 'rows200.txt':
            copyfile(path, bad / path.name)
    def read(p):
        return [list(map(int, r.split())) for r in (p/'rows200.txt').read_text().splitlines()]
    a, b = read(src), read(bad)
    check(len(a)==len(b)==81 and a[0]==b[0] and all(
        x[:3]==y[:3] and x[-1]!=y[-1] for x,y in zip(a[1:], b[1:])), 'live mutation')
    scale = 8 * 2**36
    low = [list(map(int,r.split())) for r in (src/'low200.txt').read_text().splitlines()[1:]]
    num, idx = max((min(4*v + c*y[3] for v,c in zip(z[1:],(9,10,12))), y[0])
                   for y,z in zip(b[1:],low) if y[0]>=90)
    check(num>scale,'control must cross one')
    print(ctx.prec, 'k=2 no subtraction, peak', num, '/', scale, 'cell', idx, 'of grid 1024')
    for func, reason in [(consume,'overlap'), (verify,'static')]:
        with redirect_stdout(StringIO()):
            func(src, 200)
        print('ACCEPT production',func.__name__)
        try:
            with redirect_stdout(StringIO()):
                func(bad, 200)
        except ArithmeticError as exc:
            check(str(exc)==reason, str(exc))
            print('REJECT no subtraction',func.__name__,reason)
        else:
            raise ArithmeticError('mutant accepted')


if __name__ == '__main__':
    {'test':test, 'generate':generate}[sys.argv[1]](Path(sys.argv[2]))
