"""Run the finite tests or a specified broken version. No proof by sampling."""
import sys
from pathlib import Path
import runpy
import subprocess

HERE=Path(__file__).resolve().parent
tests={}
for mod in ("spectrum.py","flow.py"):
    entries=runpy.run_path(str(HERE/mod))["tests"]
    if tests.keys() & entries.keys():
        raise SystemExit("duplicate test")
    tests.update(entries)
if len(sys.argv)==3 and sys.argv[1]=="--fault":
    key=sys.argv[2]
    if not tests[key][0](True):
        print("REJECT",key)
        sys.exit(3)
    print("SURVIVED",key)
    sys.exit(0)
if len(sys.argv)!=1:
    raise SystemExit("supply --fault NAME or no arguments")
for key,(test,mutation) in tests.items():
    if not test(False):
        raise SystemExit(f"baseline failed {key}")
    p=subprocess.run([sys.executable,"-I","-B","-W","error",str(HERE/"check.py"),"--fault",key],
                     text=True,capture_output=True,timeout=30)
    if (p.returncode,p.stdout,p.stderr)!=(3,"REJECT "+key+"\n",""):
        raise SystemExit(f"control failed {key} {p.returncode} {p.stdout} {p.stderr}")
    print(f"PASS {key} | rejected with exit 3 | {mutation}")
print(f"{len(tests)} baselines passed, {len(tests)} broken variants rejected.")
print("Finite diagnostics only. No estimate of an infinite time limit.")
