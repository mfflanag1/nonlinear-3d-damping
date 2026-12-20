"""Compare the numbered statements against digests computed on the audited v1 source.

Each top-level environment is taken once, including any numbered equations
inside a theorem. Collapse whitespace. Only v2 needs the substitutions below.
No sibling file is read by this test.
"""
from hashlib import sha256
from pathlib import Path
import re

TEX = (Path(__file__).resolve().parents[1]/"paper/main.tex").read_text()
GROUP = r"\\begin\{(equation|align|theorem|proposition|lemma)\}(.*?)\\end\{\1\}"
LABEL = r"\\label\{(.+?)\}"
OLD_GROUPS = "bbd221d83f9dbad3caf49302336ea4b0381781de0f87b73c18677a103799335b"
OLD_LABELS = "2d9929bef7e3680bdadf720782d3e202bf6eff481c4b85bcd0d5b97bfd31f0ce"
# First label of each touched group. Keep the explicit exponent choices
# separate from the notation changes. No general deletion of math tokens.
REVERT = {
    "input": [(r"\varphi", "b")],
    "unique": [(r"\bar A", "m"), (r"\kappa_{\rm tail}", r"\kappa")],
    "det": [(r"\psi_3", "c")],
    "classify": [(r"\bar A", "m")],
    "mod": [(r"\mathcal L", "L")],
    "modcoer": [(r"\mathcal L", "L")],
    "err": [(r"\mathcal L", "L"), (r"^{\beta_{\rm out}}", r"^\beta")],
    "costprim": [(r"m_{\rm pr}", "m")],
    "block": [(r"L_{\rm b}", "L")],
    "commcost": [(r"L_{\rm b}", "L")],
    "inv": [("with $m_0'=13$.", "for some finite exponent.")],
    "sub": [(r", \qquad \kappa=1/q_*=1 .", "")],
    "twoextra": [(r"\delta^\alpha", r"\delta^c")],
    "clipfield": [(r"\delta^{2r_{\rm clip}/3}",r"\delta^c")],
    "band": [(r"\delta^{r_B/2}",r"\delta^c")],
}

def signature(doc):
    rows, changed = [], set()
    for kind, text in re.findall(GROUP, doc, re.S):
        key = re.search(LABEL,text)[1]
        body = " ".join(text.split())
        for source, target in REVERT.get(key, []):
            assert source in body, (key,source)
            body = body.replace(source,target)
            changed.add(key)
        rows.append(kind+" "+body)
    assert len(rows)==66 and changed==set(REVERT)
    return sha256("\n".join(rows).encode()).hexdigest()

assert sha256(" ".join(re.findall(LABEL,TEX)).encode()).hexdigest()==OLD_LABELS
assert signature(TEX)==OLD_GROUPS
assert signature(TEX.replace("-24B_3","+24B_3",1))!=OLD_GROUPS
print("PASS v1 label order and all 66 numbered statement groups after 15 local normalizations")
print("REJECTED sign reversal of -24 B3 in (19)")
