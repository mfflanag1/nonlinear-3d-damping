"""Check the scope of this proof-only revision against the original."""
from pathlib import Path
import re
import sys

before, after = [Path(f).read_bytes() for f in sys.argv[1:]]
pattern = rb'\\begin\{(theorem|lemma|proposition|corollary)\}.*?\\end\{\1\}'


def statements(text):
    return [m.group() for m in re.finditer(pattern, text, re.S)]


assert len(statements(before)) == 15
assert statements(before) == statements(after)
assert re.findall(rb'\\label\{[^}]*\}', before) == re.findall(rb'\\label\{[^}]*\}', after)
for n, expected in [(1, b'minimum'), (11, b'full'), (14, b'wind'), (15, b'slow')]:
    assert b'\\label{'+expected+b'}' in statements(after)[n-1]
assert after.count(b'\\section{') == before.count(b'\\section{') == 14
for fragment in (b'\\dd B_J', b'Periods vanish by the area formula',
                 b'is exact there,', b'regardless of exits by intervening paths'):
    assert fragment in before and fragment not in after
# Check all unchanged ranges including the entire proof of Corollary 15.
for first, last in [(b'\\begin{abstract}', b'Use a finite cover with'),
                    (b'advected label $J(t,', b'by strict slope. Consider'),
                    (b'Integrate over heights and', b'\\paragraph{Bounding the winding.}'),
                    (b'\\begin{corollary}\\label{slow}', b'\\end{document}')]:
    def section(text):
        assert text.count(first) == text.count(last) == 1
        assert text.index(first) < text.index(last)
        return text[text.index(first):text.index(last)]
    assert section(before) == section(after)
print("PASS all 15 statements, label order, unchanged ranges and removal of the false primitive")
