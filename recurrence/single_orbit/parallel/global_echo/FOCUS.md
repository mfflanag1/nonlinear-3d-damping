# An odd-harmonic rigidity obstruction for a radial Kepler kick

This is a range theorem for a prescribed incident field, before imposing a Poisson source condition. The radial orbits here are **exact Kepler ellipses**, with central mass one, in an exterior annulus. A small change of the static potential is not covered. The kick is the first variation of frequency, as used when the inverse delay multiplies the incident field and the delay multiplies the frequency shift. We do not pass from this calculation to an exact nonlinear binary.

## Statement

Let \(b(t,r)\) be an integrable-in-time continuous radial acceleration on the compact annulus of a regular open two-action patch. Write \(a=\omega^{-2/3}\) for semimajor axis, \(e\in(0,1)\) for eccentricity, \(\rho=ae\) for radial half-width, and \(\theta\) for the mean anomaly from the inner turn. The patch is open in \((\omega,\rho)\). Set
\[
 K(\theta,\omega,\rho)=
 \int_{\mathbb R} w(\theta+\omega t)\, b(t,R(\theta+\omega t))\,dt .
\]
This is the first energy kick. Multiplication by a nowhere vanishing action factor, in particular the frequency derivative, makes no difference to vanishing of individual harmonics.

**Rigidity.** If every sufficiently high odd positive angular harmonic of \(K\) vanishes throughout the patch, then on every relatively compact subpatch **all** sufficiently high positive harmonics vanish. The threshold may depend on the margins. There is no time-band restriction. Smooth radial forces are more than sufficient.

Consequently no nonzero \(c\) in \(|c|<1\), even action-dependent, can give the exact phase modulation
\[
 z\exp(i A K)= z^{-1}\frac{z^2-c}{1-\bar c z^2},
 \qquad |z|=1,\quad z=e^{i\theta}
\]
on an open patch, where \(A\) is any real nonzero action factor. Indeed the continuous logarithm of the multiplier on the right after division by \(z\) is, modulo a constant,
\[
             \sum_{m\ge1}\frac{\bar c^m z^{2m}-c^m z^{-2m}}m .
\]
All odd harmonics vanish while every even harmonic is present at each action with \(c\ne0\). The same contradiction holds for an additional constant phase, for either sign of the kick, and for a nontrivial finite product of such even factors with roots inside the disk. In the last case the positive power sums cannot vanish eventually, by the poles of their rational generating function. No smallness assumption on the incident norm enters.

The essential issue is that at **one fixed temporal frequency** multiple different orbital harmonics sample the same radial primitive. Even a very narrow open band eventually has this property. Inverting individual Abel equations without this consistency condition would miss the obstruction.

## 1. A circular transform and its local inverse

Fix a positive temporal frequency \(\nu\). Let \(B(r)\) be any radial primitive of \(\int e^{i\nu t} b(t,r)\,dt\), and put \(f(r)=r B(r)\). For each positive integer \(n\) with \(\omega=\nu/n\) in the patch put
\[
 a=(n/\nu)^{2/3},\qquad \lambda=n/a,\qquad
 F_n(\rho)=\frac1{2\pi}\int_0^{2\pi} e^{inu-i\lambda\rho\sin u}
                      f(a-\rho\cos u)\,du .
\]
The \(n\)-th coefficient of \(K\), using \(e^{-in\theta}\) in the angular integral, is \(in\omega F_n/a\). In fact \(w=\omega\partial_\theta R\) and integration by parts on the circle gives the potential coefficient. Its two signs in the angular Fourier exponential agree by reversal, and \(\theta=u-e\sin u,\ d\theta=R\,du/a\). Thus a single \(f\) works for all these \(n\). We need only radii inside the orbit intervals being tested.

Write \(D=d/dr,\ P_n(D)=(\lambda-D)^n,\ Q_n(D)=(\lambda+D)^n,\ R_a f(r)=f(2a-r)\). The even function about \(a\)
\[
 G_n(r)=(P_n(D)+Q_n(D) R_a) f(r)
\]
can be interpreted distributionally. We claim that if \(F_n=0\) on \(b_0<\rho<b_1\), \(0<b_0<b_1<a\), then on \(a+b_0<r<a+b_1\) the function \(G_n\) has a real analytic continuation to \(r>a+b_0\). Either

* \(F_n=0\) throughout \(0<\rho<b_1\) and \(G_n=0\) on \(|r-a|<b_1\), or
* the continuation as \(r\to+\infty\) has an expansion
\[
            e^{\lambda r} r^{-b}(c_0+c_1/r+\cdots),\qquad
                    b>0,\quad c_0\ne0,                              \tag{1}
\]
to every order, differentiable termwise. In particular every nonzero constant-coefficient finite sum of shifts and derivatives applied to this continuation still has exponential rate \(\lambda\) and nonzero leading coefficient.

Here are details of the inverse. In \(s=\rho^2\) the forward convolution from \(s^{-1/2}G_n(a+\sqrt s)\) to \(s^{n/2}F_n(\sqrt s)\), with kernels supported on the positive half-line, has Laplace multiplier
\[
        (2^{n+1}\sqrt\pi)^{-1} p^{-n-1/2}\exp(-\lambda^2/(4p)).
                                                                    \tag{2}
\]
First take \(f(r)=e^{\mu r}\). The circular integral is the constant Fourier coefficient obtained by expanding
\(\exp[-(\mu+\lambda)\rho e^{iu}/2+(\lambda-\mu)\rho e^{-iu}/2]\)
times \(e^{inu+\mu a}\). After multiplication by \(s^{n/2}\), its Laplace transform is
\[
       2^{-n}e^{\mu a}(\lambda-\mu)^n p^{-n-1}
                        \exp((\mu^2-\lambda^2)/(4p)).
\]
The transform on the input side is
\(2\sqrt\pi e^{\mu a}(\lambda-\mu)^n p^{-1/2}\exp(\mu^2/(4p))\).
This proves (2) on exponentials and hence polynomials. The convolution kernel is locally integrable by expansion in \(1/p\). Polynomial approximation with \(n\) derivatives on the entire orbit interval gives the identity for smooth \(f\) locally up to \(s<b_1^2\). For continuous \(f\), the input distribution is defined by testing \(G_n(a+x)\) against \(\psi(x^2)\) over both signs of \(x\), which is exactly the indicated input for smooth functions. Approximation now gives the distributional identity. Conversely if this input vanishes below \(b_1^2\), the even distribution \(G_n(a+x)\) vanishes there in the \(x\)-interval, since smooth even tests are smooth functions of \(x^2\) up to zero.

Omitting the constant, the inverse kernel is the supported distribution with multiplier \(p^{n+1/2}\exp(\lambda^2/(4p))\). It can be defined by taking \(n+1\) derivatives of the kernel with multiplier \(p^{-1/2}\exp(\lambda^2/(4p))\), namely
\[
                  (\pi s)^{-1/2}\cosh(\lambda\sqrt s),\qquad s>0 ,
\]
extended by zero. This follows by the elementary Gaussian integral, and the convolution inverse identity also follows directly by multiplying the series and differentiating. On the gap its convolution uses only \(H(v)=v^{n/2} F_n(\sqrt v)\) on \(0\le v\le b_0^2\), an integrable function. Thus for \(x>b_0\) the analytic continuation is
\[
   2^{n+1}\sqrt\pi\, x
    \int_0^{b_0^2} H(v)\left[
      \partial_s^{n+1}\frac{\cosh(\lambda\sqrt s)}{\sqrt{\pi s}}
                             \right]_{s=x^2-v}\,dv .                 \tag{3}
\]
If \(H\) is zero we obtain the first alternative by local inversion. Otherwise let \(j\) be the first nonzero moment of \(H\), which exists by polynomial density. The positive exponential in (3) starts with a nonzero constant times \(e^{\lambda x} x^{-n-1}\). After factoring this out, the coefficient of \(x^{-i}\) is integrated against a polynomial of degree at most \(i\) in \(v\) whose leading coefficient, with the common constant normalized to one, is \((-\lambda/2)^i/i!\). Indeed only the linear term in \(\lambda(\sqrt{x^2-v}-x)\) produces this top degree. The expansions converge for sufficiently large \(x\) after factoring each exponential, uniformly in the bounded \(v\) range. This gives (1) with \(b=n+1+j\). For a shift-differential operator with nonzero entire symbol \(M(\mu)=\sum_h p_h(\mu)e^{h\mu}\), the first nonzero derivative of \(M\) at \(\lambda\), of order \(l\) say, multiplies the leading power by
\((-1)^l b(b+1)\cdots(b+l-1)/l!\)
and lowers it by \(l\). This proves the last assertion.

## 2. Three nearby vanishing indices remove the unknown inner data

Use three distinct indices \(i,j,k\) with centers \(a_i<a_j<a_k\) very close, each with the given zero interval \((b_0,b_1)\). The frequencies in (1) satisfy \(\lambda_i<\lambda_j<\lambda_k\) since \(\lambda_n=\nu^{2/3}n^{1/3}\). Denote translation by \(T_h f(r)=f(r+h)\). Eliminating the reflection of \(f\) between the equations for \(i,j\) gives
\[
 \begin{split}
 h_j&=2(a_j-a_i),\\
 L_j f&=H_j,\qquad L_j=Q_i P_j T_{h_j}-Q_j P_i,\qquad
 H_j=Q_i T_{h_j} G_j-Q_j G_i .
 \end{split}                                                        \tag{4}
\]
Indeed apply \(Q_i R_{a_i}\) to the equation for \(j\), subtract \(Q_j\) times the one for \(i\), and use evenness of \(G_j\) about \(a_j\). The same holds for \(k\). Hence \(L_k H_j-L_j H_k=0\) on a common open right-hand interval. All arguments are local: it suffices that \(10(a_k-a_i)<b_1-b_0\), taking the middle of the right-hand interval. The equality continues to the right by (3).

The coefficient of \(G_k\) is \(-L_j Q_i T_{h_k}\), that of \(G_j\) is \(L_k Q_i T_{h_j}\), and that of \(G_i\) is
\(Q_i(Q_k P_j T_{h_j}-Q_j P_k T_{h_k})\).
Each has nonzero symbol, since distinct real shifts with nonzero polynomial factors cannot cancel identically. The largest exponential rate present would contradict the identity by (1). Therefore all three inner data vanish, and
\[
                 (P_n+Q_n R_{a_n}) f=0,\quad
                        |r-a_n|<b_1,\quad n=i,j,k .                  \tag{5}
\]
This step is important on an eccentric patch bounded away from the circular orbits. Assuming the vanishing interval extended to those orbits at the outset would be an extra hypothesis.

## 3. Commensurate centers and the short closed path

We now choose \(i,j,k\) to be three consecutive **odd cubes**, say \(q^3,(q+2)^3,(q+4)^3\) with \(q\) odd. Then \(h_j,h_k\) are commensurate since the centers are the corresponding squares times \(\nu^{-2/3}\). Write \(u h_j=v h_k\) with positive integers \(u,v\). Put \(A_j=Q_iP_j,\ B_j=Q_jP_i\), similarly for \(k\). Equations (4) now read
\[
            A_j T_{h_j}f=B_j f,\qquad A_k T_{h_k} f=B_k f .
\]
A closed path with \(u\) steps of \(+h_j\) and \(v\) steps of \(-h_k\) can stay in \([-h_k,h_j]\): take a positive step at nonpositive displacement and a negative one otherwise, ending when the counts are exhausted. The remaining net displacement ensures each chosen sign is available. Multiply the differential identities at successive points, meaning successively apply the commuting polynomial factors and substitute the preceding relations. This gives
\[
            (A_j^u B_k^v-B_j^u A_k^v) f=0                           \tag{6}
\]
on every fixed smaller central interval for sufficiently close centers. No inverse differential operator is used. In particular the loss of domain is independent of the length of the path. The polynomial in (6) is nonzero, for instance by testing at \(\lambda_j\). Its distributional solutions on a connected interval are exponential polynomials, by factoring the polynomial and integrating first-order equations.

Every exponent \(\mu\) which actually occurs must satisfy the two symbol equations
\[
        A_j(\mu)e^{h_j\mu}=B_j(\mu),\qquad
        A_k(\mu)e^{h_k\mu}=B_k(\mu)
\]
by independence of exponential polynomials, on a slightly smaller interval. Neither side of the first equation can vanish because \(A_j,B_j\) have disjoint roots. Now \(\mu/\nu^{2/3}\) is algebraic by (6), after removing the common homogeneous factor, since \(\lambda_n/\nu^{2/3}\) is an integer for our three indices. The first equation would give an algebraic exponential of a nonzero algebraic number if \(\mu\ne0\), impossible by the classical Hermite–Lindemann theorem. Thus only polynomials occur.

The multiplicity of zero in the first translation symbol is exactly five. In fact put
\[
 C_n(\mu)=e^{2a_n\mu}
              \left(\frac{\lambda_n-\mu}{\lambda_n+\mu}\right)^n .
\]
Then \(A_j e^{h_j\mu}/B_j=C_j/C_i\), and near zero
\[
       \log C_n(\mu)=-\frac{2\mu^3}{3\nu^2}
                     -\frac{2n\mu^5}{5\lambda_n^5}+O(\mu^7).
\]
The fifth-order coefficients differ. Thus \(f\) has degree at most four on that interval. On polynomials of this degree the normalized reflection condition
\[
             f+P_n(D)^{-1}Q_n(D) R_{a_n}f=0
\]
is **independent of \(n\)** at fixed \(\nu\): the second operator sends \(e^{\mu r}\) to \(C_n(\mu)e^{-\mu r}\), whose derivatives through degree four at zero are independent of \(n\). Here \(P_n^{-1}\) is just the inverse on polynomials of degree at most four. Condition (5) for \(i\) therefore implies the same condition for every positive index whose whole orbit is inside the polynomial interval. Formula (2) gives \(F_n=0\) on all those orbits.

## 4. Application to the patch

Fix an interior \((\omega_c,\rho_c)\). Choose \(0<b_0<\rho_c<b_1\) and an open frequency interval about \(\omega_c\) on whose product with \((b_0,b_1)\) the odd vanishing holds, leaving all orbital margins. At every sufficiently large real \(\nu\) choose \(q\) odd within two of \((\nu/\omega_c)^{1/3}\). All three odd cubes meet the hypotheses, and their centers converge to \(a_c=\omega_c^{-2/3}\). Steps 2 and 3 give the polynomial on any fixed interval \(|r-a_c|<b_2\) with \(\rho_c<b_2<b_1\), for all sufficiently large \(\nu\). Choose a smaller neighborhood of the tested action whose orbits are strictly inside this interval. For every sufficiently large angular \(n\) there, take \(\nu=n\omega\). The last conclusion of Step 3 gives vanishing. A finite cover proves the stated compact version.

## 5. Alternative and cost of taking a limit

There is a sharp distinction between exact and approximate radial control here. On a sufficiently narrow fixed **closed** patch \(J\times[b_0,b_1]\) with nonempty interior, \(0<b_0<b_1\), the nonzero harmonics of prescribed real kicks are dense in the continuous real zero-angular-mean functions, in uniform norm. The incident fields can be taken smooth and rapidly decreasing in time. Narrowness means simply that there is a fixed open radial interval \(I\) strictly inside every \((a-b_0,a+b_0)\). This claim concerns prescribed forces. It gives no synthesis of those forces by Vlasov matter.

For the proof take one positive temporal frequency \(\nu\). Only finitely many \(n\ge1\) have \(\nu/n\in J\). For those \(n\) use a common arbitrary smooth radial primitive supported in \(I\). We claim that the resulting list of \(F_n\)'s is dense in the finite product of complex \(C([b_0,b_1])\)'s. A continuous linear annihilator gives finite complex measures \(d\mu_n(\rho)\). Changing from anomaly to radius on the two legs shows that the following sum vanishes on \(I\), omitting common nonzero constants:
\[
 \sum_n\int
   \frac{\cos(n\arccos(x_n/\rho)-\lambda_n\sqrt{\rho^2-x_n^2})}
        {\sqrt{\rho^2-x_n^2}}\,d\mu_n(\rho),\qquad x_n=a_n-r .
\]
The factor \(r\) from \(f=rB\) is common and harmless. This is an analytic identity. Write the cosine as half the sum of
\[
       ((x_n+i y_n)/\rho)^n e^{-i\lambda_n y_n},
       \qquad ((x_n-i y_n)/\rho)^n e^{i\lambda_n y_n},
       \quad y_n=\sqrt{\rho^2-x_n^2}.
\]
Continue from \(I\) into the upper half \(r\)-plane, then take real \(r\) to the right of all turns. There \(X=r-a_n>0\), \(y_n=-i\sqrt{X^2-\rho^2}\). In the growing exponential term the numerator power is
\(((-X-\sqrt{X^2-\rho^2})/\rho)^n\).
After division by \(y_n\), the integrand thus has growing part equal to a nonzero constant times
\[
              e^{\lambda_n X} X^{n-1}\rho^{-n}
                    \sum_{j\ge0} X^{-j}p_j(\rho^2)
\]
where \(p_j\) has degree \(j\) and leading coefficient \((-\lambda_n/2)^j/j!\), by expansion of the exponential as in (3). The series converges uniformly for large \(X\). Any nonzero measure has a first nonzero moment against \(\rho^{-n}\rho^{2j}\), by density since \(b_0>0\). The largest \(\lambda_n\) present would therefore contradict the identity. This proves the density by duality.

For a continuous zero-mean target first approximate uniformly by a finite angular Fejér sum. The temporal frequencies required for the positive indices are contained in a compact subinterval of \((0,\infty)\). On a slightly larger compact interval the number of potentially active indices is uniformly bounded. At each \(\nu\) approximate all active target coefficients, including prescribed zeros, using the density just proved and the known nonzero factors \(in\omega/a\). By continuity the same radial primitive works within twice the tolerance on a small frequency neighborhood, since an inactive index at the center stays inactive locally by closedness of \(J\). Near the ends where all targets vanish choose zero. A finite smooth partition of unity in \(\nu\) combines the primitives with smooth compact frequency support, and assigning the complex conjugate at negative frequencies gives a real inverse transform. Radially differentiate to obtain \(b\). The zero harmonic vanishes since \(w b(t,R)\) is an angular derivative. Uniform angular error follows by choosing the coefficient tolerance small compared with the finite number of active indices.

**Unbounded cost.** On the same fixed patch, approximating the prescribed even logarithm with \(c\ne0\) somewhere in the interior forces
\[
              \sup_{\nu>0}\left\|\int e^{i\nu t}b(t,\cdot)\,dt\right\|_\infty
                      \longrightarrow\infty
\]
and hence forces divergence of the integrated spatial sup norm. Indeed choose one sufficiently large even \(n\) through that interior action and \(\nu=n\omega\), with the neighboring triple of odd cubes as in Step 4. Already at this **single fixed \(\nu\)** a bounded subsequence of Fourier forces would give uniformly Lipschitz radial primitives normalized at a fixed radius. Pass to a uniformly convergent subsequence on the common compact annulus. The transform formulas give the three exact odd zeros and the nonzero even value, contradicting Steps 1–4. This applies to convergence of the kicks themselves, or to uniform convergence of their phase multipliers when the continuous phases have zero angular mean: for each action the phase difference after subtracting a continuous target logarithm lies uniformly near one constant multiple of \(2\pi\) by connectedness of the circle, so the nonzero Fourier coefficients converge.

Thus arbitrary accuracy is possible if one first fixes the error and then makes the physical incident pulse small by dividing by a sufficiently large delay. The required scaled norm cannot stay bounded as the accuracy increases. There is no estimate here relating the necessary accuracy to the delay or proving that a self-consistent packet realizes the prescribed control.

## Scope of the parity argument

A degree-one unimodular angular map with only the single negative index \(-1\) need not be the even-factor example. Multiplying by \(z\) gives a holomorphic disk function continuous up to the boundary, unimodular there and of winding two. It is a constant times a two-zero Blaschke product: remove its finitely many interior zeros with their disk factors and apply the maximum principle to the quotient and its reciprocal. The zeros need not be opposite. For two general zeros \(\alpha,\beta\), the positive logarithmic coefficients are \((\bar\alpha^m+\bar\beta^m)/m\). The proof above excludes the opposite pair and any case with sufficiently many exact missing harmonics to give the triple in Step 3. It does not exclude general pairs. In particular the rigidity theorem should not be read as excluding all one-negative-mode mechanisms. The commensurate-center step also uses the exact Kepler law; the same conclusion is not proved for a halo-corrected static potential or for interior stellar actions.

## 6. A single future pulse after projection by oscillating in angular momentum

Here is an alternative that avoids approximating the Blaschke function in phase sup. Its incident field is the Poisson force of a freely moving signed wave. All trajectories used in this construction for the kick and the subsequent projection are free Kepler orbits.

Use \(x=R_+=a+\rho\) for the second action, \(R_-=2a-x\), and phase volume \(J(\omega,x)d\omega\,dx\,d\theta/(2\pi)\). Use a small fixed rectangle with disjoint inner and outer turn ranges and with \(2J_\omega\) disjoint from \(nJ_\omega\) for \(n\ne2\) positive, where \(J_\omega\) is the enlarged frequency interval. Fix a smooth nonzero real action factor \(A\) bounded away from zero, a smooth nonnegative nonzero bump \(H\) strictly inside the rectangle, and a small positive \(\delta\). Write \(S\) for free motion and \(\mathcal P\) for the radial force.

For large \(N\) there are smooth signed waves \(q_N\) on this patch with only angular modes \(\pm2\) and
\[
 \|q_N\|_{C^k}\le C_k\delta N^{3+k},\qquad
 \int_{\mathbb R}\|\mathcal P S(t)q_N\|_\infty\,dt\le C\delta N^{5/2}.
                                                                    \tag{7}
\]
Let \(K_N\) be the kick of this force. For the immediate post-collision law
\[
 g_{N,T}=2\operatorname{Re}\{H e^{i(\theta-\omega T)}\exp(i A K_N)\}
\]
there is a fixed nonzero rapidly decreasing force packet \(\Psi\) with
\[
 \|\mathcal P S(t)g_{N,T}-\Psi(t-T)\|_{L^1(t\ge0;L^2_r)}
            \le C N^{-1}+C_b(1+T)^{-b}                               \tag{8}
\]
for every fixed \(b\). In uniform time \(L^2_r\) the bound is \(C N^{-3/2}+C_b(1+T)^{-b}\). Here time zero denotes collision, and \(T\) is both the incoming winding delay and time to the focus. Dividing the incident law by \(T\) and multiplying its kick by \(T\) preserves these formulas.

### A zero-mean complex amplitude with biased phase

On the two-torus of uniform angles \(u,v\) put \(R=2+\cos v\) and
\[
 b(v)=\kappa\left(R^2-\frac{\langle R^3\rangle}{\langle R\rangle}\right),
 \qquad u=\chi+2b(v)\sin\chi,\qquad C(u,v)=\delta R e^{i\chi}
\]
with \(\kappa>0\) small so \(|b|<1/4\). The conditional density of \(\chi\) is \((1+2b\cos\chi)/(2\pi)\). Thus \(\langle C\rangle=0\) since \(\langle R b\rangle=0\), while
\[
 \left\langle e^{i\operatorname{Re}(C e^{2i\theta})}\right\rangle
          =d_0+d_1(e^{2i\theta}+e^{-2i\theta}),\qquad
 d_1=-\frac{i\delta^3}{16}\langle b R^3\rangle+O(\delta^5)\ne0 .
\]
The conditional density removes all higher harmonics; Taylor expansion gives the coefficient. Positivity of \(\langle bR^3\rangle\) follows by strict variance of \(R^2\) with weight \(R\).

Use \((u,v)=(Nx,\sqrt2 Nx)\). The nonconstant Fourier terms have frequencies \(N\xi_h\), \(\xi_h=h_1+\sqrt2 h_2\), \(0\ne h\in\mathbb Z^2\), with \(|\xi_h|\ge c/(1+|h|)\) by the integer norm \(h_1^2-2h_2^2\). All fixed inverse-frequency powers are therefore summable against smooth Fourier coefficients.

### Realization by the two-turn operator

Write \(q_N=2\operatorname{Re}(q e^{2i\theta})\), and \(P_m(\omega,x,r)=\sin(m\vartheta)/(\pi m)\) for \(m\ne0\) inside the turns, zero outside, using the outward mean anomaly \(\vartheta\). This is the angular coefficient of the enclosed-radius indicator. Fourier transformation of the force at \(2\omega\) gives \(-\pi r^{-2}\int P_2(\omega,y,r)q(\omega,y)J(\omega,y)\,dy\). Pairing the two legs of \(w b\) now gives
\[
  A K_N=\operatorname{Re}\{(\mathcal G q)e^{2i\theta}\},\qquad
 \mathcal G q=4\pi i A\omega\int \frac{P_2(\omega,x,r)}{r^2}
                     \int P_2(\omega,y,r)q(\omega,y)J(\omega,y)\,dy\,dr .
                                                                    \tag{9}
\]
Temporal separation excludes other modes on the patch. We realize \(C(Nx,\sqrt2 Nx)\) in (9) on the support of \(H\) to any fixed accuracy \(O(N^{-L})\) in \(C^2\).

The elementary endpoint expansion used twice is
\[
 \int_0^\infty u^{1/2}p(u)e^{i\zeta u}\,du
 =\sum_{j<M}\frac{p^{(j)}(0)}{j!}
    \Gamma(j+3/2)e^{i\,\operatorname{sgn}(\zeta)\pi(j+3/2)/2}
       |\zeta|^{-j-3/2}+O_M(|\zeta|^{-M-3/2})
\]
for smooth compact amplitudes. For each cutoff Taylor monomial insert \(e^{-\epsilon u}\), use the gamma integral and integrate by parts off zero to arbitrary order before removing the regulator. Bound the remainder directly below \(1/|\zeta|\) and by integration by parts on larger dyadic pieces. The argument preserves any fixed smooth parameter derivatives.

At the turns put \(X_+(r)=r,\ X_-(r)=2a-r\). Locally \(P_2(\omega,y,r)=(y-X_\pm(r))_+^{1/2} c_\pm(\omega,y,r)\) with smooth factors nonzero at the respective turns. For \(q=p(\omega,y)e^{i\zeta y}\) the inner integral gives two waves \(e^{i\zeta X_\pm(r)}\) with expansions starting at \(|\zeta|^{-3/2}\). Away from the turns the integral is rapidly decreasing. In the outer integral use \(X_\pm\) as variable with unit absolute Jacobian. The new square root \((x-X_\pm)^{1/2}\) has opposite endpoint phase, and the turn ranges are disjoint. Hence
\[
 \mathcal G[p e^{i\zeta x}]
  \sim e^{i\zeta x}|\zeta|^{-3}
       \left[D_0 p+\sum_{j\ge1} |\zeta|^{-j}D_{j,\operatorname{sgn}\zeta}p\right],
\quad
 D_0=4\pi i A\omega\,\Gamma(3/2)^2 J
             \sum_{\pm} c_\pm(\omega,x,R_\pm)^2/R_\pm^2 .             \tag{10}
\]
The \(D_j\) are finite differential operators in the second action with smooth coefficients, and \(D_0\) is bounded away from zero. The expansion admits arbitrary fixed accuracy after any fixed number of derivatives by using more terms. For the inner remainder use arbitrarily many extra terms first, bounding the remainder in the required smooth norms, and use \(r=R(\theta,\omega,x)\) on the two legs for the outer integral to avoid differentiating a moving square-root edge.

For each \(0<|h|\le N^{1/2}\) put \(\zeta=N\xi_h\), and multiply its Fourier coefficient in \(C\) by the incident wave
\[
  e^{i\zeta x}|\zeta|^3\sum_{j=0}^M|\zeta|^{-j}p_{j,\operatorname{sgn}\zeta}.
\]
Take \(p_0\) a compact cutoff equal to one near \(\operatorname{supp}H\) divided by \(D_0\); successively cancel the previously determined coefficient of order \(j\) by division by \(D_0\). All coefficients stay inside the support margin. Sum these waves. The retained frequencies are uniformly large, and the discarded smooth Fourier tail is negligible even after derivatives. Equation (10) and the small-divisor bound give the asserted accuracy at fixed sufficiently large \(M\). The same summation proves the phase bound (7). For the force, the inner expansion gives temporal Fourier amplitude bounded by \(C\delta N^{3/2}\), with its first two frequency derivatives costing \(C N^j\) extra for order \(j\) because of \(X_\pm\). Direct integration for \(|t|\le N\) and two integrations by parts otherwise give (7).

### Projecting the split law

Replace \(A K_N\) by \(\operatorname{Re}(C(Nx,\sqrt2 Nx)e^{2i\theta})\). The amplitude error before multiplication by \(e^{-i\omega T}\) is arbitrarily small to fixed polynomial order in two action and four additional angular derivatives, by starting with sufficiently many extra orders of accuracy in (9). Only odd indices occur after multiplication by \(e^{i\theta}\). The time phase for each index \(m\) is \(-\omega(T+mt)\). In the velocity projection change squared angular momentum to \(\omega\) at fixed \(r,w\), using the Kepler energy formula. Two integrations by parts bound the result by \(C(1+|m|)^2(1+|T+mt|)^{-2}\) times the coefficient's two-derivative bound. The extra angular derivatives pay the sum, giving negligible error in both norms independently of \(T\).

The torus average contributes only \(m=1,3,-1\) before conjugation. The positive indices are rapidly decreasing for \(t\ge0\) with argument \(T+mt\). Index \(-1\) and its conjugate give \(\Psi(t-T)\), nonzero by frequency separation of the conjugates and strict positivity of \(P_1\) in the allowed interval.

The other terms have coefficients rapidly decreasing in \((m,h)\), \(h\ne0\). Their radial amplitudes before integration in frequency involve
\[
             \int P_m(\omega,y,r)H(\omega,y)J(\omega,y)
                                        e^{iN\xi_h y}\,dy .
\]
By the first turn expansion the sup and \(L^2(d\omega\,dr)\) bounds are \(C_m(1+|N\xi_h|)^{-3/2}\), and one frequency derivative costs an extra \(C_m(1+|N\xi_h|)\). Constants grow polynomially in \(|m|\): any fixed number of derivatives of the smooth sine divided by the square root at the turn costs a fixed power by Taylor expansion in the square-root coordinate. For \(|N\xi_h|<1\) use the same turn coordinates at bounded frequency. The uniform time bound follows directly. For the time integral use Plancherel in \(T+mt\) and Cauchy–Schwarz with weight \(1+|T+mt|^2/(1+|N\xi_h|)^2\). This gives \(C_m(1+|N\xi_h|)^{-1}\) in \(L^1_t L^2_r\). Summation proves (8).

These are estimates at the collision and for its subsequent **free projection**. Pulling the incident packet back through time \(T\) costs an extra factor of order \(T\) in the first derivative, erasing the small divisor \(1/T\). Also the leakage in (8) is not controlled on the \(o(T^{-1})\) scale needed by a naive long-flight comparison when \(T\gg N^3\). Thus this provides a projected alternative and quantifies two remaining obstacles, without establishing a nonlinear all-time witness.
