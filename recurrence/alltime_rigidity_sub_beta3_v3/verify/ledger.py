"""Exact exponents. Nonnegative means admissible, strict rows must be positive.
This checks algebra in the displayed proof, not analytic implications.
"""
from fractions import Fraction as Q
from pathlib import Path


def require(ok, name):
    if not ok:
        raise ValueError(name)


def ledger(width=Q(1), residual=Q(1, 2), gain=Q(1, 4), cut=Q(3, 2),
           split=Q(3, 5), floor=Q(9, 50), diam=Q(2, 3), circle=Q(1, 2),
           abel=Q(1, 2), nest=Q(1, 2), marked=Q(1, 2),
           smooth=Q(1), even=Q(3, 2), small_mean=True, tail_decay=Q(1,2),
           loss=20000, regularity=100000, depth_growth=1, high_modes=44,
           top=120, narrow=40, shift=8, root_count=Q(0), conjugation=Q(1,2)):
    half = Q(1, 2)
    # Price of a full octave on d=T^-x.  Only exponents enter this file.
    out = {}

    def check(k, x, strict=False):
        require(isinstance(x, (int, Q)), "inexact " + k)
        require(x > 0 if strict else x >= 0, k)
        out[k] = (Q(x), strict)

    check("old pole", width-1)
    check("averaged residual", nest-width*residual)
    check("Abel factors", abel-half)
    check("translated window floor", floor-diam*gain, True)
    check("tail", gain+half-cut/2)
    check("marked derivative", gain-1+cut*marked)
    check("cutoff minimum", 1-diam*cut)
    check("endpoint cutoff", 2-cut)
    check("pointwise small circles", Q(3,2)*circle-half-floor, True)
    check("upper direct input", split-half, True)
    check("first derivatives", (1-split)/2-floor, True)
    check("density cutoff", half-circle/2-floor, True)
    check("discarded pole", (1-split)/2-floor, True)
    check("observation derivative", half-(1-nest)*split-floor, True)
    check("suppressed mean", half-floor, True)
    check("near pole sup diameter", 2-(1+cut/2), True)
    check("near pole translation", Q(5,2)-(1+cut/2)-gain, True)
    check("low jump", half-Q(1,4)-gain)
    check("high jump", Q(1,4)-gain)
    check("width square summation", conjugation-half)
    check("angular separation", -root_count)
    check("field tail", tail_decay-half)
    check("raw bottom mass", Q(3,2)*diam-1 if small_mean else diam/2-half)
    check("bottom derivative", 0 if small_mean else half-diam)
    # Let h=T^-1 D^(-smooth), D=T^-x. Cost of error, second derivative,
    # and relative length of h. Extremes suffice since each row is affine.
    for x in (Q(0), circle):
        suffix = " at x=" + str(x)
        check("observation error" + suffix, x*(2-even)+even*(1-smooth*x)-1)
        check("observation second derivative" + suffix, (smooth-1)*x/2)
        check("upper relative length" + suffix, 1-(1+smooth)*x)
    # In the bottom bin the integrated error costs A*d_c*h.
    check("bottom smoothing", circle*(1-smooth))
    check("mean extrapolation", 2*circle-1)
    check("fixed depth", depth_growth-1)  # L^a log L must dominate L
    # Direct group M=T^m, H=T^h. Relative loss 1/2-m for H<=M,
    # better by (m-h)(1/2-gain); for H>=M, better by (h-m)/2.
    for m, h in ((split, Q(0)), (split, split), (split, Q(1)),
                 (Q(1), Q(0)), (Q(1), Q(1))):
        power = half-h/2+h-3*m/2+min(0,m-h)+max(0,m-h)*gain
        check(f"direct group m={m},h={h}", -power, True)
        check(f"direct envelope m={m},h={h}", half-m-power)
    # Worst log surpluses, after powers cancel.
    logrows = {
        "log derivative": regularity-loss-10-200,
        "frequency translation": regularity-loss-110-1-100,
        "per step allowance": 220-(170+27+1+1),
        "depth contraction": loss-220-19000,
        "outer ratio": 170-top-narrow,
        "terminal cut": 80-54-2,
        "low sup polar term": loss-1002-Q(top,2)-narrow-100,
        "mass bottom": Q(loss,2)-26-180,
        "mass test": loss-1001-180,
        "mass derivative": Q(3*loss,2)-1201-180,
        "mass smoothing error": 200-180,
        "upper shift": 110-26-40,
        "large corrections": 26*half-2-10,
        "low alignment": 35-Q(high_modes,2)-10,
        "high alignment": Q(high_modes,2)-8-10,
        "common narrow residual": narrow-2-35,
        "phase smearing": shift-2-6,
        "shifted bumps": 30-shift-4,
        "endpoint source": loss-1000-shift-100,
        "shear after averaging": 10-6,
        "Cauchy far": narrow-2-6,
        "Cauchy square sum": (6-1-2)*half-half,
    }
    for key, x in logrows.items():
        check(key, x, key != "phase smearing")
    return out


def bound(a, b):
    # For b>0, t=log(1/h) makes h^b(1+t)^a bounded.
    require(a > 0 and b > 0, "no power embedding")
    x = max(Q(0), a/b-1)
    require(a/(1+x) <= b, "critical point")


def source(tex):
    fragments = [
        r"\md(h)=[\log(\mathrm e+1/h)]^{-100000}",
        r"T=A^{-1}L^{-20000}", r"r_\circ=T^{-1}L^{-40}",
        r"(H|h|)^{1/4}+T^{-9/50}", r"|\omega|\ge 4",
        r"w_n=(J+|n|)^{1/2}", r"\rho_n=w_n^2/T",
        r"P_D=\max(1,T D^{3/2}/L^3)", r"k_*=\lfloor L\rfloor",
        r"\sqrt{T P_D}", r"L^{-19000j}", r"h_D=L^{-200}/(T D)",
        r"d_c=T^{-1/2}", r"\mu_d=\min(1,d/\sqrt A)",
        r"r_m=H/T", r"H>T^{3/5}", r"H\le L^{120}",
        r"W=Td/(C_d K)", r"\varrho_*=(Td L^8)^{-1}",
        r"K\le L^{44}", r"|\vartheta|\le L^{110}/T",
        r"0<\mu<\beta\le1", r"arbitrary Dini gradients",
        r"\mathrm e^{\ii m\alpha}S_m", r"\tau=\omega+zH/T",
        r"\frac{d}{\an m}\partial_\eta C^\xi_m(F)",
        r"\frac{\sin(m\psi)}m A_\eta F_{h_m}(Q)", r"\le 3R_N",
        r"I_l=I_j\cap[v_l,W]", r"\nm{(X^\#_n/w_n^\alpha)_n}_{\ell^2}",
        r"\big((p+\delta_*)!/(\delta_*)!\big)^2", r"(2j+1)!!", r"27+1+170+1=199",
        r"\lambda_T>220+19000=19220", r"L^{-19000\lfloor L\rfloor}\sqrt T",
        r"\frac{w_{n_{\ell_*}}}{w_{m_0}}\prod_{s=1}^{l} k_s",
        r"Section~\ref{sec:double}, equation~\eqref{eq:double}",
        r"the unique feasible corner is $\kappa=3/2$",
        r"(1-u)/2-9/50=1/50", r"9/50-1/6=1/75",
        r"lower semicontinuous", r"\Re z>0$ and $\Re z<0",
        r"\nm{\Delta_{\rm measure}}", r"\nm{\Delta_{\rm phase}}",
        r"\nm{\Delta_{\rm coefficient}}", r"\sup_{\mathcal U_j}|F|^2\le\int",
        r"Y_s=\mathcal L_{\xi_s,I_s(\mathbf v)}Y_{s+1}",
        r"\int\sup_{|\tau_s+n_s y|\le2}Y_s", r"k^{j-s}X^\#(\mathbf v)",
        r"\nm{g_m(t^\prime)}_K", r"\rho T/|m|", r"\an{\omega+R\cos\theta}/\rho",
        r"\lambda_H=1", r"|dy|/|\rho+\ii(\omega-y)|\le2\,d\theta",
    ]
    for f in fragments:
        require(f in tex, "source " + f)
    return fragments


def negative(target, changes):
    try:
        ledger(**changes)
    except ValueError as err:
        require(str(err) == target, f"control {target} failed at {err}")
        print("reject", target, changes)
        return
    raise ValueError("missed control " + target)


if __name__ == "__main__":
    rows = ledger()
    for key, (v, strict) in rows.items():
        print(f"{key}: {v} " + ("> 0" if strict else ">= 0"))
    # Eliminate kappa from 2-2nu <= kappa <= 1+2nu.
    lower, upper = (2, -2), (1, 2)
    d0, d1 = [x-y for x,y in zip(lower, upper)]
    nu = Q(-d0,d1)
    require(d1<0 and nu==Q(1,4) and 2-2*nu==1+2*nu==Q(3,2), "cut elimination")
    # Predecessor elimination, in the polynomial ring Q[b] by interpolation.
    # Both sides have degree <=2. Test three distinct points and the bracket.
    old = lambda b: 6*b*b+26*b-3
    for b in map(Q, (0, 1, 2)):
        z=(Q(1,2)-(1+b)*b)/2-b
        require(3*b-9*z/2==Q(3,8)*old(b), "old barrier identity")
    require(old(Q(1124,10000))<0<old(Q(1125,10000)), "old root")
    require(old(Q(1,10**100))<0, "old failure below root")
    print("Old quadratic eliminated exactly, rational bracket and subcritical failure confirmed.")
    for b in (Q(1), Q(1124,10000), Q(1,100), Q(1,10**9), Q(1,10**100)):
        bound(Q(100000), b)
    for b in (Q(0), Q(-1,10**30)):
        try:
            bound(Q(100000), b)
        except ValueError as e:
            require(str(e)=="no power embedding", "endpoint control")
        else:
            raise ValueError("endpoint embedded by mistake")
    print("Power embedding tests pass. Zero and negative power do not give this embedding.")
    cases = [
        ("old pole", dict(width=Q(99,100))),
        ("averaged residual", dict(width=Q(101,100))),
        ("averaged residual", dict(residual=Q(1))),
        ("averaged residual", dict(nest=Q(0))),
        ("Abel factors", dict(abel=Q(49,100))),
        ("translated window floor", dict(floor=Q(1,7))),
        ("tail", dict(cut=Q(151,100))),
        ("marked derivative", dict(cut=Q(149,100))),
        ("tail", dict(gain=Q(0))),
        ("marked derivative", dict(marked=Q(0))),
        ("upper direct input", dict(split=Q(1,2))),
        ("first derivatives", dict(split=Q(2,3))),
        ("width square summation", dict(conjugation=Q(0))),
        ("angular separation", dict(root_count=Q(1,2))),
        ("field tail", dict(tail_decay=Q(0))),
        ("raw bottom mass", dict(small_mean=False)),
        ("raw bottom mass", dict(diam=Q(3,5))),
        ("observation error at x=0", dict(even=Q(1,2))),
        ("observation second derivative at x=1/2", dict(smooth=Q(0))),
        ("fixed depth", dict(depth_growth=0)),
        ("log derivative", dict(regularity=20000)),
        ("depth contraction", dict(loss=1000)),
        ("outer ratio", dict(top=140)),
        ("phase smearing", dict(shift=6)),
        ("low alignment", dict(high_modes=60)),
        ("high alignment", dict(high_modes=30)),
        ("common narrow residual", dict(narrow=30)),
    ]
    for name, changes in cases:
        negative(name, changes)
    tex = Path("paper/main.tex").read_text()
    fragments = source(tex)
    for f in fragments:
        try:
            source(tex.replace(f, ""))
        except ValueError as err:
            require(str(err)=="source "+f, "source control")
        else:
            raise ValueError("missed source control")
    print(f"{len(rows)} rational checks, {len(cases)} budget rejections, "
          f"2 embedding rejections, {len(fragments)} source anchors and deletion checks.")
