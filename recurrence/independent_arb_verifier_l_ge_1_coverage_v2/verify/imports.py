"""Fail closed on any unrecognized direct undefined symbol."""
from pathlib import Path
import sys

runtime = set("""
DefaultRuneLocale chkstk_darwin error maskrune memmove_chk stack_chk_fail stack_chk_guard
stderrp bzero exit fclose ferror fgetc fgets fopen fprintf fread free fscanf fseek ftell fwrite malloc
memmove perror printf puts rewind sscanf strcmp strlen strstr strtol strtoll ungetc vsnprintf
""".split())
imports = []
for line in Path(sys.argv[1]).read_text().splitlines():
    s = line.split()[-1].lstrip("_").split("@")[0]
    if not s.startswith(("flint_", "fmpz_", "arb_", "arf_", "mag_")) and s not in runtime:
        raise ValueError("unclassified direct import: " + s)
    imports.append(s)
if not {"flint_set_num_threads", "flint_get_num_threads", "arb_sqrt", "fmpz_mul"} <= set(imports):
    raise ValueError("missing FLINT symbols")
libs = [Path(line.split()[0]).name for line in Path(sys.argv[2]).read_text().splitlines()]
if len(libs)!=2 or "libSystem.B.dylib" not in libs or not any(s.startswith("libflint.") for s in libs):
    raise ValueError(("unexpected direct dependency", libs))
print("PASS C verifier nm -u and otool -L, direct libm imports=0")
