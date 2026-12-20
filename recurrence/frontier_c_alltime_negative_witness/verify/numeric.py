"""Independent, unvalidated quadratures and ordinary floating point examples."""
from math import sin, cos, pi, sqrt, exp, fsum, hypot, log


def check(x, name):
    if not x:
        raise ArithmeticError(name)


def lane_emden(p, step):
    # In radius, integrate potential and enclosed mass. Locate the circular
    # energy cutoff by a sign change and linear interpolation in radius.
    def rhs(r, y, m):
        return (-m/r**2 if r else 0.0, r*r*max(y, 0.0)**p)

    def take(r, y, m):
        h = step
        a, b = rhs(r, y, m)
        c, d = rhs(r+h/2, y+a*h/2, m+b*h/2)
        e, f = rhs(r+h/2, y+c*h/2, m+d*h/2)
        g, i = rhs(r+h, y+e*h, m+f*h)
        return (r+h, y+(a+2*c+2*e+g)*h/6, m+(b+2*d+2*f+i)*h/6)

    r, y, m = 0.0, 1.0, 0.0
    for _ in range(int(1500/step)):
        s, z, n = take(r, y, m)
        if n >= 2*s*z:
            frac = (2*r*y-m)/((2*r*y-m)+(n-2*s*z))
            rc, yc, mc = r+step*frac, y+(z-y)*frac, m+(n-m)*frac
            return rc, rc**3*yc**p/mc, sqrt(3*mc/rc**3)
        r, y, m = s, z, n
    raise ArithmeticError("unreached circle")


print("Lane-Emden ODE. Columns p, step, last radius, H, P/P*, 4-3 sqrt(1+H)")
for p in (2.5, 2.6, 3.0, 4.0, 4.8):
    values = []
    for h in (0.02, 0.01, 0.005):
        r, H, ratio = lane_emden(p, h)
        overlap = 4-3*sqrt(1+H)
        print(f"{p:.1f} {h:.3f} {r:.6f} {H:.7f} {ratio:.7f} {overlap:.7f}")
        check(0 < H < 7/9 and ratio < 3/5 and overlap > 0, "overlap sample")
        values.append(H)
    check(abs(values[-1]-values[-2]) < 0.0001, "mesh check")
check(4-3*sqrt(1+.8) < 0, "loose circular bound")
print("reject H = 0.8 as a sufficient overlap bound")

# Passing action, for alpha=A=1. Differentiate using centered finite
# differences instead of using the orbital period formula.
def action(e, size=8192):
    return fsum(sqrt(max(0, 2*(e-cos(2*pi*(j+.5)/size)))) for j in range(size))/size


print("Passing action above the separatrix. Offset, action, d action/d energy")
rates = []
for gap in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
    dh = gap/30
    s = action(1+gap)
    v = (action(1+gap+dh)-action(1+gap-dh))/(2*dh)
    print(f"{gap:.0e} {s:.7f} {v:.6f}")
    rates.append(v)
check(abs(action(1)-4/pi) < 1.e-7 and min(rates[j+1]-rates[j]
      for j in range(4)) > 0.25, "separatrix")
check(abs(200-action(200)**2/2) < .001, "matched passing tail")
check(abs(200-action(200)**2/3) > 50, "unmatched tail")
print("reject an action tail with coefficient -1/3 instead of -1/2")

# Direct longitude and latitude integration of the frequency projection.
def projection(n):
    num = den = 0.
    for j in range(n):
        z = 2*(j+.5)/n-1
        for k in range(17):
            phi = 2*pi*(k+.5)/17
            qphi = -2*(1-z*z)*sin(2*phi)
            num += qphi*qphi*(1-3*z*z)
            den += qphi*qphi
    return num/den


for n in (16, 64, 256):
    c = projection(n)
    print(f"polar and longitude quadrature {n:3d} x 17   {c:.9f}")
check(abs(c-4/7) < 1.e-7, "quadrature")
print("Clock comparison. Relative size, old high index, shifted contrast")
for eps in (.1, .05, .025):
    shift = c*((.8*.6/2)**2+(.6*.8/3)**2)*eps**2
    j = round(.5/shift)
    contrast = abs(cos(pi*j*(1+shift)))
    check(contrast < 0.001, "dephasing")
    print(f"{eps:.3f} {j} {contrast:.6f}")

# The modulus of two measured equatorial rows is unchanged by a common
# rotation. Single rotations and converging contrasts are negative controls.
def measurement(a, b, angle):
    return hypot(cos(2*(a+angle))+cos(2*(b+angle)),
                 sin(2*(a+angle))+sin(2*(b+angle)))/2


for j in range(93):
    a, b = .23*j, .14*j
    check(abs(measurement(a, b, .47*j)-abs(cos(a-b))) < 1.e-12, "common rotation")
    check(abs(measurement(a, a, .47*j)-1) < 1.e-12, "rigid shape")
check(2*exp(-50) < 1.e-19, "decaying diameter")
print("93 common rotations checked. Reject a rigid bar and a decaying envelope.")

# A periodic narrow trough has order-one variation on a shrinking set.
print("Toy narrow trough. Width, squared error, L1 variation, L2 derivative")
for width in (.1, .02, .004):
    n = 32768
    f = [max(0.,1-abs(2*pi*j/n-pi)/width) for j in range(n)]
    dx = 2*pi/n
    err = fsum(x*x*dx for x in f)
    v = fsum(abs(f[j]-f[j-1]) for j in range(n))
    norm = sqrt(fsum((f[j]-f[j-1])**2/dx for j in range(n)))
    check(abs(v-2) < 1.e-9 and 1.11 < sqrt(err)*norm < 1.18, "variation")
    print(f"{width:.3f} {err:.7f} {v:.5f} {norm:.5f}")
print("Numerical diagnostics only. No trajectory integration or proof inputs.")
