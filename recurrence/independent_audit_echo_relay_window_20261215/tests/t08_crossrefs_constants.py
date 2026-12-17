"""Cross-reference and small-constant audit.

  X1  Hard-coded citations of relay equation/theorem/section numbers in
      feedback_window (main.tex) resolve, in a fresh pdflatex build of relay.tex
      (made by the auditor in tmp/texbuild, -no-shell-escape), to the labels
      whose content main.tex uses.
  X2  Neumann constants: ||K^h||_1 <= 1/4 -> ||R-1|| <= 1/3 (pe);
      ||K^h||_1 < 1/102 -> ||R-1|| <= 1/101 <= 1/100 (relay (inverse));
      (pos) (R Y, Y) >= (1 - 1/3)||Y||^2 = 2/3 ||Y||^2.
  X3  relay polynomial flow bounds p = (3,10,17): p_j = p_1 + s_j + 1 with
      sources s_2 = 2 p_1 = 6, s_3 = p_2 + p_1 = 13.
  X4  Group bound from coercivity: ||h||^2 - ||Ch||^2 >= ||h||^2/4 -> ||G|| <= 2.
Negative controls: shifted equation numbers; constant 1/3 replaced by 1/2.
Usage: python3 -I t08_crossrefs_constants.py <relay.aux> <main.tex>
"""
import sys, re
from fractions import Fraction as F

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

import os
_A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
aux_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_A, "tmp", "texbuild", "relay.aux")
main_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(_A, "extract", "paper", "main.tex")
aux = open(aux_path, encoding="utf-8", errors="replace").read()
labels = {}
for m in re.finditer(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}\{([^}.]*)', aux):
    labels[m.group(1)] = (m.group(2), m.group(5))
main = open(main_path, encoding="utf-8", errors="replace").read()

expected = {               # number cited in main.tex -> relay label it must be
    "14": "pbound", "15": "pclose", "16": "terms", "17": "hitsize", "18": "hitfield",
    "19": "vtrans", "20": "veq", "21": "vest", "22": "qc", "34": "onesign",
    "35": "rig", "41": "height",
}
for num, lab in expected.items():
    got = labels.get(lab, ("?", ""))[0]
    check(f"X1 relay ({num}) is \\label{{{lab}}}", got == num, f"aux gives {got}")
thm_expected = {"10": "integrated", "4": "background", "5": "incoming", "6": "hit", "7": "res"}
for num, lab in thm_expected.items():
    check(f"X1 relay Theorem/Lemma {num} is \\label{{{lab}}}", labels.get(lab, ("?",))[0] == num,
          f"aux gives {labels.get(lab)}")
sec_expected = {"2": "inputs", "3": "annulus", "6": "test", "10": "phase"}
for num, lab in sec_expected.items():
    check(f"X1 relay Section {num} is \\label{{{lab}}}", labels.get(lab, ("?",))[0] == num)
check("X1 main.tex cites relay (14)-(21), (22), (34), (35), (41) explicitly",
      all(s in main for s in ["(14)--(21) of \\cite{relay}", "(22), (34) and \\S10 of \\cite{relay}",
                               "\\cite[(34), (41)]{relay}", "\\cite[(35)]{relay}", "after (21) in \\cite{relay}"]))
negctrl("X1 NEG off-by-one numbering ((34) = rig) consistent", labels.get("rig", ("?",))[0] == "34")

# X2 Neumann constants
def neumann(k): return k/(1 - k)
check("X2 pe: ||K^h||<=1/4 -> ||R-1|| <= 1/3", neumann(F(1, 4)) == F(1, 3))
check("X2 pe (pos): 1 - 1/3 = 2/3", 1 - neumann(F(1, 4)) == F(2, 3))
check("X2 relay: ||K^h|| < 1/102 -> ||R-1|| <= 1/101 <= 1/100",
      neumann(F(1, 102)) == F(1, 101) and F(1, 101) <= F(1, 100))
check("X2 pe: kappa_N >= 3kappa/4 and errors kappa/32 + kappa/16 -> M_N >= kappa/2",
      F(3, 4) - F(1, 32) - F(1, 16) >= F(1, 2))
negctrl("X2 NEG ||K^h||<=1/2 still gives ||R-1||<=1/3", neumann(F(1, 2)) <= F(1, 3))
# X3 polynomial flow bounds
p1 = 3; s2 = 2*p1; p2 = p1 + s2 + 1; s3 = p2 + p1; p3 = p1 + s3 + 1
check("X3 (p1,p2,p3) = (3,10,17) from Duhamel with first-variation propagator", (p1, p2, p3) == (3, 10, 17))
check("X3 p1 = 1 (twist) + 1 (propagator) + 1 (time)", 1 + 1 + 1 == p1)
# X4 group bound
check("X4 coercivity 3/4 -> ||G(t)|| <= 2", (1/(1 - F(3, 4))) == 4)

fails = [r for r in results if not r[2]]
for kind, name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det else ""))
print(f"t08 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
