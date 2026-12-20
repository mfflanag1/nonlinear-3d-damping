"""Fail closed on any unrecognized direct undefined symbol."""
from pathlib import Path
import sys

runtime = set("""
DefaultRuneLocale chkstk_darwin error maskrune memmove_chk stack_chk_fail stack_chk_guard
stderrp bzero exit fclose ferror fgetc fopen fprintf fread free fscanf fseek ftell fwrite malloc
memmove perror printf puts rewind sscanf strcmp strlen strstr strtol strtoll ungetc vsnprintf
""".split())
imports = []
for line in Path(sys.argv[1]).read_text().splitlines():
    s = line.split()[-1].lstrip("_").split("@")[0]
    if not s.startswith(("flint_", "fmpz_", "arb_", "arf_", "mag_")) and s not in runtime:
        raise ValueError("unclassified direct import: " + s)
    imports.append(s)
if not {"flint_set_num_threads", "arb_sqrt", "fmpz_mul"} <= set(imports):
    raise ValueError("missing FLINT symbols")
print("PASS nm -u, direct libm imports=0")
