"""Minimal text amendments on earlier arguments, only ever generated in a successor."""
import difflib,hashlib
from pathlib import Path
D=Path(__file__).resolve().parents[1]
rec=D.parent
root=D/'repairs'/'context'
if not __debug__ or (root/'notes.patch').exists():
    raise RuntimeError('provenance generator requires an empty successor with assertions on')
patch,refs=[],[]
pins={line[66:]:line[:64] for line in (D/'notes/INPUT.sha256').read_text().splitlines()}
def edit(name,pairs,aliases=()):
    src=(rec/name).read_bytes()
    digest=hashlib.sha256(src).hexdigest()
    for n in (name,)+aliases:
        assert pins['recurrence/'+n]==digest
        assert (rec/n).read_bytes()==src
        refs.append(digest+'  '+n+'\n')
    original=src.decode()
    adjusted=original
    for before,after in pairs:
        assert adjusted.count(before)==1,before
        adjusted=adjusted.replace(before,after)
    out=root/name
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(adjusted)
    patch.extend(difflib.unified_diff(original.splitlines(True),adjusted.splitlines(True),'a/'+name,'b/'+name))

edit('clockwork/rate/main.tex',[
(r'''The latter proof needs only a smooth mean-free angular packet
on compact patches with $\Om_\ell|_{r,w}\ne0$, precisely
\eqref{q} times $\eps P$. In particular its fixed-frequency
derivative, time sublevel estimate and integration by parts
use no equation for the equilibrium correction. End intervals
may be shortened.''',r'''Here is the specialization of the latter proof. A smooth packet
supported on a compact regular patch with
$\Om_\ell|_{r,w}\ne0$ and zero angular mean suffices. In our case
$\eps Pq$ in \eqref{q} has just two modes with smooth interior
amplitudes. Put $\tau=s-t$, $Y=|\pi_x\Phi_{-\tau}z|$ and
$D=\partial_w-(\Om_w/\Om_\ell)\partial_\ell$ at fixed $r$.
In the test pairing after velocity integration by parts the factors
are the packet, $B(r)$, the output test at $Y$, and $\partial_wY$.
As $D\Om=0$, $J=DY$ is periodic in $\tau$ and
\[
 J''=(-3\ell/Y^4-U_*''(Y))J+(D\ell)/Y^3,\quad J(0)=0,\quad J'(0)=-1.
\]
Vanishing of $J,J',J''$ at once would force $D\ell=0$ and contradict
uniqueness. Compactness over one period and bounded third derivatives
give length $O(\sqrt d)$ for $|J|<2d$ in each interval of length two
by subdivision and second divided differences. Write $L=1+m-n_1$.
In Cauchy--Schwarz put this restriction on the input integral
and use volume preservation on the output. The removed part costs
$C\eps Ld^{1/4}$. With a smooth transition on $d<|J|<2d$, integrate the
other part against either exponential using
$\partial_\ell-(Y_\ell/J)D$. It fixes $r,Y$ and differentiates $\Om$
to $\Om_\ell$. First and second derivatives of $Y$ cost $CL,CL^2$.
The vector costs $CL/d$, its derivative $CL^3/d^2$ and the cutoff
derivative $CL^2/d$. Including $\partial_wY$ and the inverse temporal
phase derivative gives $C\eps L^4/(md^2)$ for $m\ge1$.
Take $d$ a small fixed multiple of $(1+m)^{-1/5}$ and use the rough
estimate at $m=0$. Restriction to subintervals preserves these bounds.'''),
(r'''$C(1+s)^6\|B(s)\|_{C^1}$ by \cite[Lemma 7]{traces}.''',r'''$C(1+s)^6\|B(s)\|_{C^1}$ by \cite[Lemma 7]{traces}.
Indeed the first and second derivatives of either stationary
flow cost $C(1+s)$ and $C(1+s)^4$. Differentiating the product
of $D\Phi_{-s}$ with the perturbation, evaluated at $\Phi_s$,
therefore costs at most $C[(1+s)^5+(1+s)^2]\|B(s)\|_{C^1}$.
Here the Cartesian radial field has this bound since $B(0)=0$.'''),
(r'''The derivative estimate of Lemma~\ref{extension} gives''',r'''In the first integral of \eqref{modder} split $B=\eps b+b_1$.
For $a=b,b_1$, Cauchy--Schwarz in the fixed phase box gives
$\int |a|\,|f-f^a|\dd z\le C\|a\|_X\|f-f^a\|_2\le C\|a\|_X Z_1$.
Use the derivative estimate of Lemma~\ref{extension}, the
current bound for the second integral and divide by $2 Z_1$
to obtain'''),
(r'''Reversing
$v$ proves that the density and kinetic energy are unchanged.''',r'''At fixed $x\ne0$ rotate $v$ by $\pi$ around the axis of $x$.
This keeps $w$ and $|v|$ fixed and reverses $\mathbf J$, so the
odd cubic contributes zero to density and kinetic energy. At the
origin $\mathbf J=0$.''')
],('braids/inputs/rate/main.tex',))

edit('relay/paper/main.tex',[
(r'''of finite order is nonzero by analyticity, so a finite cover
suffices.''',r'''of finite order is nonzero by analyticity. The radius and its
fixed-frequency derivative are jointly analytic in the initial chart
variables and the delay. Use the compact closed patch times the
bounded reduced delay range. A finite cover thus supplies a uniform
finite maximum order and positive lower derivative bounds.'''),
(r'''Velocity reversal gives
zero density correction at each $x$.''',r'''At fixed $x\ne0$ rotate $v$ through $\pi$ about $x$.
This preserves $r,w,|\mathbf L|$ and reverses $\mathbf L$, so
the density correction is zero even for laws with radial current.
At $x=0$ the multiplier is one.''')
],('feedback_window/inputs/relay.tex','observation/inputs/relay.tex','passage_work/inputs/relay.tex'))

edit('feedback_window/DEPENDENCIES.md',[('estimates (14)–(15) and (19)–(21)','estimates (14)–(22)')])

edit('stability/paper/main.tex',[(r'By global classical existence \cite[Theorem 1.1]{BBC}, solve',
r'''By Pfaffelmoser's global classical existence theorem as stated
in \cite[Theorem 1.1]{BBC}, solve''')])
edit('lift_revision/folds/main.tex',[
(r'''differ modulo a turn by $O(\eps^{2/3})$. Their radii''',r'''differ modulo a turn by $O(\eps^{2/3})$ by
\eqref{shiftbound} and bounded $\theta_w$ on the chart,
independently of derivatives of the shift. Their radii'''),
(r'''First take the launch thresholds small and then choose
$\alpha$ small enough for a strict uniform margin within
the tube, including between nodes by Lemma~\ref{steps}.''',r'''Since $L$ is comparable to $\mu^{-1/2}$, the right sides tend to
zero uniformly for $0<\alpha\le a_2$. Reduce the launch thresholds
for a strict uniform margin within the tube, including between
nodes by Lemma~\ref{steps}.''')])
edit('return_cost/drift/main.tex',[
(r'''higher power in \eqref{strict}.''',r'''higher power in \eqref{strict}. Indeed the field at every time
and its quiet limit are both uniformly close to the same stellar
field by the box and stability, so their distance is small.''')])
edit('square/twist/paper/main.tex',[
(r'\documentclass[11pt]{article}',r'''\newcommand{\DoNotLoadEpstopdf}{}
\documentclass[11pt]{article}'''),
(r'''power of $d$.

The product rule for rank-one forms''',r'''power of $d$.

For explicit exponents take $A_2=5$. Indeed
$\sqrt a$ costs $Ch^{-1}d^{1/2}$ in differences and
$j/\sqrt a$ at most $Ch^{-3}d^{1/2}$. The flow on bounded
times changes the constant only, including the change of period.
The unit direction costs one further inverse power of $h$,
since the instantaneous radius is at least $c_2 h$.
The pointwise bound on $V$ is $C h^{-1/2}$ and its difference
costs $Ch^{-5/2}d^{1/4}$ by the preceding radial inequality.
Multiplication by $\sqrt j$ and the angular factor is thus covered
by the stated exponent. With $h=d^{1/48}$ the smaller of the two
resulting exponents is $1/192$. Consequently one may take
$\beta=\min(1/192,\sigma,k-1)$ in \eqref{holder}, with constants
depending on the fixed star and polynomially on $H+|p|$.

The product rule for rank-one forms'''),
(r'''Uniform convergence proves the theorem.''',r'''Uniform convergence proves the theorem.

For clarity, on any closed upper half-disk $|\zeta|\le R_0$
and at fixed $l$ the extension is even $\beta/2$-H\"older
in trace norm with a constant depending on $l,R_0$ and the
star. For $|p|>C(1+l+R_0)$ the denominators are uniformly
bounded below by $c|p|$, since $\Omega_r$ has a positive
minimum. The multiplier is Lipschitz with cost $C/|p|$,
summable against the integrated bound \eqref{sup}.
For each of the finitely many remaining nonzero channels
it suffices to treat $\int D(y)/(y-z)\dd y$ for a compactly
supported trace-valued $C^\beta$ density and $z=x+i b$ in a
bounded region, $b\ge0$. Use $u=y-x$ on a fixed symmetric
interval containing all translated supports with room.
Subtract $D(x)$. The constant part has multiplier
$2i\arctan(A/b)$ with $A$ the interval radius and the upper
limit at zero. This multiplier is Lipschitz in $b$. If two
arguments are distance $d<1/4$ apart, the two remainders on
$|u|\le\sqrt d$ cost $C d^{\beta/2}$. On the rest, changing
the numerator costs $C d^\beta\log(1/d)$ and changing the
denominator costs at most $C d/\sqrt d$. This proves the
assertion, including the physical height limit.'''),
(r'''bounded. The zero channel costs only $1/|\zeta|$.''',r'''bounded. More explicitly, the support has positive distance
from the three edges, so the coefficient times the operator
density extends by zero with a fixed H\"older exponent, for
each of these finitely many channels and matrix entries.
Parallel translation in the full plane preserves this estimate
under line integration on a uniformly bounded support.
The symmetric subtraction argument just given then bounds
the integrals, with constants allowed to depend on $l$,
the annulus and the stream. The zero channel costs only $1/|\zeta|$.''')])

(root/'notes.patch').write_text(''.join(patch))
(root/'SOURCES.sha256').write_text(''.join(refs))
print('PASS 7 text files, four inherited aliases and source pins')
