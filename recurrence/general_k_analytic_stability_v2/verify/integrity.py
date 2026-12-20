"""Check SHA-256 and all regular files. Replay scratch is local and ephemeral."""
import hashlib
from pathlib import Path
import sys

root = Path(__file__).resolve().parent.parent
def entries():
    for file in sorted(root.rglob("*")):
        relative = file.relative_to(root)
        if relative.parts[0].startswith(".replay."):
            continue
        if file.is_symlink():
            raise ValueError("symlink in package")
        if file.is_file() and relative != Path("PACKAGE.sha256"):
            yield f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {relative.as_posix()}\n"


lines = list(entries())
if sys.argv[1:] == ["--print"]:
    print("".join(lines), end="")
elif "".join(lines) != (root / "PACKAGE.sha256").read_text():
    raise ValueError("manifest mismatch or unexpected file")
else:
    print(f"PASS SHA-256 and complete inventory, {len(lines)} files")
