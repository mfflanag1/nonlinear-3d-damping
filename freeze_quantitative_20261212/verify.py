"""Verify the audit packet, exact released snapshot and original file contents."""
from pathlib import Path
from hashlib import sha256
import datetime
import sys

packet = Path(__file__).resolve().parent
tree = packet.parent
snapshot = packet / "snapshot"


def verify(base, manifest, count, exact=False):
    names = set()
    for line in (packet / manifest).read_text(encoding="utf-8").splitlines():
        want, name = line.split("  ", 1)
        relative = Path(name)
        file = base / relative
        if (relative.is_absolute() or ".." in relative.parts or relative in names
                or file.is_symlink() or file.resolve() != file or not file.is_file()):
            sys.exit(f"FAIL unsafe, duplicate or missing file {file}")
        names.add(relative)
        if sha256(file.read_bytes()).hexdigest() != want:
            sys.exit(f"FAIL digest mismatch {file}")
    if len(names) != count:
        sys.exit(f"FAIL {manifest} expected {count} entries, got {len(names)}")
    if exact:
        for item in base.rglob("*"):
            if item.is_symlink() or (not item.is_dir() and item.relative_to(base) not in names):
                sys.exit(f"FAIL unexpected entry {item}")
    print(f"PASS {manifest} | {count} entries")


print(datetime.datetime.now(datetime.timezone.utc).isoformat())
verify(packet, "ROOT.sha256", 5)
verify(snapshot, "SNAPSHOT.sha256", 211, exact=True)
verify(tree, "ORIGINALS.sha256", 1091)
print("PASS released snapshot and all pinned original bytes")

