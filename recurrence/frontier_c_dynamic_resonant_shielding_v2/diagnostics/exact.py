"""Finite algebra checks for 21B. No stellar constants are inferred."""
from fractions import Fraction as F
from math import comb, factorial

checks = controls = 0


def check(condition, name):
    global checks
    if not condition:
        raise SystemExit("FAIL " + name)
    checks += 1


def paired(good, bad, name):
    global controls
    check(good, name)
    if bad:
        raise SystemExit("control escaped " + name)
    controls += 1


def beta_pi(n, m):
    # B(n+1/2,m+1/2)/pi from the half-integer gamma formula
    return F(factorial(2*n)*factorial(2*m),
             4**(n+m)*factorial(n)*factorial(m)*factorial(n+m))


# Forward Abel test. Use signed data g(x)=x^(2n) on one side,
# K(x,z)=1+z, and normalize the beta factor by pi.
for n in range(15):
    b = beta_pi(n, 1)
    def abel(m):
        integral = sum(F((-1)**j*comb(m,j)*2, 2*j+1) for j in range(m+1))
        return (m+1)*b*integral*(2*m+1)
    lead = abel(n)
    upper = abel(n+1)
    # K_1=pi/2+pi*(3z-u)/4. Its z derivative contributes 3t integral.
    expected = 1+F(3, 2*n+1)
    check(lead == 1, "diagonal")
    paired(upper == expected, upper == 1+F(2, 2*n+1), "Volterra coefficient")

# Reverse inversion Q(u)=(1-u)^(n+3/2), y/(pi sqrt z)=C(1-z)^n.
for n in range(16):
    p = F(2*n+3, 2)
    c = -2*p*(p-1)*beta_pi(n, 0)
    # Pair the inferred multiplier with the original kernel on each monomial.
    back = -c*sum(F((-1)**j*comb(n,j)*2, 2*j+3) for j in range(n+1))
    paired(back == 1, -back == 1, "reverse Abel orientation")
    check(c < 0, "real sign")
print("Abel | 15 forward moments, 16 reverse moments, including both diagonal factors")

# P00 is negative, T=(0,2), b=3; verify the full real/imaginary system.
# P=[[-2,1],[1,5]], c=[2,7], W_inf=(-7/4,-3/2).
p00, p01, p11 = F(-2), F(1), F(5)
w1 = F(-3, 2)
w0 = (2-p01*w1)/p00
y0 = (7-p01*w0-p11*w1)/2
schur = p11-p01*p01/p00
check(2*w1+3 == 0 and p00*w0+p01*w1 == 2, "constrained lift")
for g in [F(0), F(1,3), F(1), F(5), F(50), F(10**8)]:
    x = schur+4*g
    den = x*x+16
    # Solve the compressed 2 by 2 real system exactly.
    v1, i1 = 2*y0*x/den, 8*y0/den
    v0, i0 = -p01*v1/p00, -p01*i1/p00
    R, I = 2*v1, 2*i1
    check(p00*(w0+v0)+p01*(w1+v1) == 2 and p00*i0+p01*i1 == 0,
          "kernel equation")
    paired(p01*(w0+v0)+p11*(w1+v1)+2*(g*R+I) == 7,
           p01*(w0+v0)+p11*(w1+v1)+2*(g*R-I) == 7, "upper sign")
    check(p01*i0+p11*i1+2*(g*I-R) == 0, "imaginary equation")
    G = R*R+I*I
    check(G == y0*y0/((g+schur/4)**2+1), "trace norm")
paired(abs(g*g*G-y0*y0)<F(1,10000), abs(g*G-y0*y0)<F(1,10000), "asymptotic")
print(f"Schur | negative compression, multiplier={y0}, asymptotic constant={y0*y0}")

# Hermite cancellation at an exact period, checked by binomial differences.
for m in range(4):
    full = sum((-1)**j * comb(4,j)*j**m for j in range(5))
    paired(full == 0, full-(-1)**1*4 == 0, "period derivative "+str(m))

# Width powers and the boundary of the sufficient parameter condition.
for n in range(1,17):
    a, b = F(n,8), F(1)
    factor = a*a/min(a,b)**2
    check(factor == max(1, a*a), "static/observed ratio")
paired(factor == 4, factor == 1, "over-resolved prediction")
for p in [F(1,10), F(19,100), F(199,1000)]:
    exponent = 2*p + (p-1)/2
    paired(exponent < 0, 2*F(1,5)+(F(1,5)-1)/2 < 0, "width boundary")
for n in range(2,14):
    # Exactly translated intervals, in units of the displacement.
    for u in [F(1,n), F(n,2), F(n)]:
        left, right = -u, u
        for shift in [F(-1), F(1)]:
            overlap = max(0, min(right, right-shift)-max(left, left-shift))
            paired(1-overlap/(2*u) == min(1, abs(shift)/(2*u)),
                   1-overlap/(2*u) == min(1, abs(shift)/(4*u))
                   if u >= 1 else overlap > 0, "label counting")

# Convex dual check: J=Z²/(2w), attractive scalar field K=−k.
for w in [F(1,3), F(1,2), F(5,6)]:
    for z in [F(-2,7), F(1,5), F(3,2)]:
        b, k = F(3,7), F(2,3)
        raw = z*z/(2*w)-k*z*z/2-z*(b-k*w*b)+w*b*(b-k*w*b)/2
        good = (1/w-k)*(z-w*b)**2/2
        paired(raw == good, raw == (1/w+k)*(z-w*b)**2/2, "field square")
# Localized and adjoint families in the lower bound. In the basis 1,i,
# (-D+i zbar) at the first harmonic has matrix [[mu,y],[-y,mu]].
for H in [F(2), F(19), F(237)]:
    mu = 1/H
    for j in range(-3,4):
        detuning = F(2*j+1,5)*mu
        denominator = mu**2+detuning**2
        real, imag = mu/denominator, detuning/denominator
        check(mu*real+detuning*imag == 1, "adjoint lift")
        paired(-detuning*real+mu*imag == 0, -detuning*real-mu*imag == 0,
               "adjoint sign")
    nodes = [F(j,8) for j in range(-8,9)]
    even = [max(0,1-x*x)**2 for x in nodes]
    odd = [1 if x>0 else -1 if x<0 else 0 for x in nodes]
    pairing = sum(a*b for a,b in zip(even, odd))
    paired(pairing == 0, sum(a*abs(b) for a,b in zip(even,odd)) == 0,
           "odd cancellation")
print("floor | adjoint inversion and localized odd cancellation")
# The derivative probe has L² kernel norm of order r^(-3/2).
# Cube of the sufficient alignment width and scaled volume identity.
for eps, H, g in [(F(1,64), F(32), F(5)), (F(1,90), F(90), F(8)),
                  (F(1,45), F(100), F(12))]:
    A2 = eps**4*H/g**2
    dH = (eps*H)**2/g
    paired(A2*H**3 == dH**2, A2*H**2 == dH**2, "strip scale")
    # Counts by incoming and outgoing intervals coincide under translation.
    for s in [F(1,2), F(3,2), F(7)]:
        shift = dH*F(3,4)
        right_inside = max(-s, min(s,s-shift))
        in_len = max(0, min(s,-s+shift)+s)
        paired((s-right_inside)==in_len and in_len/(2*s*dH)==F(3,8)/s,
               in_len/(2*s*dH)==F(3,4)/s, "two edges and half-width")
print("slices | resolution scale and boundary normalization")
print(f"PASS exact | {checks} rational checks, {controls} paired failing controls rejected")
