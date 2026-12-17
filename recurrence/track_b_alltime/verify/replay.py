"""Rebuild from source in an isolated folder. Default leaves all evidence intact."""
import hashlib
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile
import numpy
import scipy
import sympy
import flint

if not __debug__:
    sys.exit("Python assertions must be enabled")
args=sys.argv[1:]
if args not in ([],['--pdf'],['--save'],['--pdf','--save']):
    sys.exit("usage: sh verify/reproduce.sh [--pdf] [--save]")
pdf_only='--pdf' in args
save='--save' in args
root=Path.cwd()
def command(*args):
    proc=sp.run(args,stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
    if proc.returncode:
        print(proc.stdout)
        raise RuntimeError(args)
    return proc.stdout

def digest(data):
    return hashlib.sha256(data).hexdigest()

def record(dest,data,strict=True):
    dest=Path(dest)
    if save:
        dest.write_bytes(data)
    if dest.read_bytes()!=data:
        if strict:
            raise ValueError('changed bytes: '+str(dest))
        print("NOTE different output bytes, computations passed",dest)
    else:
        print("saved" if save else "matched",dest,digest(data))
    sys.stdout.flush()

def manifest():
    for line in Path("PACKAGE.sha256").read_text().splitlines():
        sha,name=line.split("  ",1)
        if digest(Path(name).read_bytes())!=sha:
            raise ValueError('manifest mismatch: '+name)
    print("PASS package digests")

with tempfile.TemporaryDirectory(prefix='.rebuild-',dir=root) as tmp:
    tmp=Path(tmp)
    os.environ.update(TMPDIR=str(tmp),SOURCE_DATE_EPOCH='1797465600',FORCE_SOURCE_DATE='1')
    if not save and Path('PACKAGE.sha256').exists():
        manifest()
    print('Python',sys.version.split()[0], 'numpy',numpy.__version__, 'scipy',scipy.__version__,
          'sympy',sympy.__version__, 'python-flint',flint.__version__)
    print(command(os.getenv('CXX','c++'),'--version').splitlines()[0])
    for _ in range(3):
        command("pdflatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode",
                "-output-directory="+str(tmp),"paper/main.tex")
    raw=(tmp/"main.log").read_text()
    issues=re.findall(r'(?im)^.*(?:warning:|overfull|underfull|missing character|undefined references|^!).*$',raw)
    if issues:
        raise ValueError(issues)
    pdf=tmp/"main.pdf"
    info=command("pdfinfo",pdf)
    pages=int(re.search(r'Pages:\s+(\d+)',info).group(1))
    body=command("pdftotext",pdf,"-")
    assert '??' not in body and 'References' in body and pages>10
    command('pdftoppm','-png','-scale-to','620',pdf,tmp/'page')
    assert len(list(tmp.glob('page-*.png')))==pages
    report=command("pdflatex","--version").splitlines()[0]+'\n'
    report+=f"Three passes with shell escape disabled. Final pass clean.\n{pages} pages. Text and all page renders passed.\n"
    report+='PDF SHA256 '+digest(pdf.read_bytes())+'\n'
    print(report,end='')
    record("paper/main.pdf",pdf.read_bytes(),False)
    record("verify/build.log",report.encode(),False)
    if not pdf_only:
        for job in ["controls","spectral"]:
            out=command(sys.executable,"-B","verify/"+job+".py")
            record("verify/"+job+".log",out.encode(),False)
        out=command("sh","verify/certify.sh",str(tmp))
        # Numeric proof bounds in the manuscript. A change here requires review.
        pairs=re.findall(r'period ceiling x 1e10 = (\d+).*?response lower x 1e10 = (\d+)\s+norm squared upper x 1e10 = (\d+)',out,re.S)
        assert len(pairs)==3 and out.count("PASS strict gap witness")==2
        for triple,cap,lo in zip(pairs[:2],[198895700000,200351000000],[10821800000,10815400000]):
            T,B,N=map(int,triple)
            assert T<=cap and B>=lo and N<10509400000
        assert "FAIL period comparison" in out and "FAIL lower sum" in out
        record("verify/certificate.log",out.encode())
        check=command(sys.executable,"-B","verify/crosscheck.py",tmp)
        record("verify/crosscheck.log",check.encode(),False)
        if not save and Path('PACKAGE.sha256').exists():
            manifest()
    print("PASS requested replay")
