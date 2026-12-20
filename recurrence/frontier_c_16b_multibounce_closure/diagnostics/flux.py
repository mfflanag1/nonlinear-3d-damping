"""A unitary finite lattice on one artificial ray, not stellar data."""
import cmath
from math import fsum, pi


def run(half, steps, flipped=False):
    # Transport to the left by n lattice slots. Every crossing of zero
    # receives its own scattering jump. There are no boundary exits.
    h = 3.0/steps
    r = (2+1j)/5**0.5
    nvals = tuple(range(-half, half+1))
    count = len(nvals)
    angles = [2*pi*i/count for i in range(count)]
    basis = [[cmath.exp(1j*n*a) for n in nvals] for a in angles]
    z = [0j]*count
    state = {}
    budget = 0.
    peak = 0.
    for index in range(steps):
        q = [0j]
        updated = {}
        for n in range(1, half+1):
            response = 1/(2*n*n-1j)
            marks = [state.get(j, z)[half+n] for j in range(n)]
            coeff = []
            for j, M in enumerate(marks):
                v = (r if n == 1 else 0.)-response*M/pi
                coeff.append(v)
                out = M+(-1 if not flipped else 1)*2j*pi*v
                updated.setdefault(j-n, z.copy())[half+n] = out
                updated.setdefault(n-j, z.copy())[half-n] = out.conjugate()
                if n == 1:
                    budget += 2*h*(abs(r)**2-(M*r).imag/pi)
            q.append(sum(coeff)/n)
        for j, row in state.items():
            for pos, n in enumerate(nvals):
                if (n > 0 and 0 <= j < n) or (n < 0 and n < j <= 0):
                    continue
                if row[pos]:
                    updated.setdefault(j-n, z.copy())[pos] = row[pos]
        # Apply a real angular kick in the dual basis by a unitary DFT.
        slope = [2*sum((1j*n*q[n]*vec[half+n]).real for n in range(1, half+1))
                 for vec in basis]
        for j, row in updated.items():
            physical = [sum(a*b for a, b in zip(vec, row))*cmath.exp(-1j*h*h*j*s)
                        for vec, s in zip(basis, slope)]
            updated[j] = [sum(p*vec[k].conjugate() for p, vec in zip(physical, basis))/count
                          for k in range(count)]
        state = updated
        direct = h*fsum(abs(v)**2 for row in state.values() for v in row)/(4*pi*pi)
        peak = max(peak, abs(direct-budget))
    return direct, peak


for modes, steps in [(3, 32), (4, 64), (4, 96)]:
    mass, err = run(modes, steps)
    if err > 1e-9 or abs(mass-6) < 1e-4:
        raise ArithmeticError("flux or feedback missing")
    print(f"PASS artificial ray |n|<={modes} steps={steps} energy={mass:.6f} max flux error < 1e-9")
if run(3, 32, flipped=True)[1] <= .01:
    raise ArithmeticError("wrong jump survived")
print("REJECT reversed scattering jump against the original work budget")
