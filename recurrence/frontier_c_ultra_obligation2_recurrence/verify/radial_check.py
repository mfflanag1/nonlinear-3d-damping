"""Independent finite radial quadrature of the energy crossing. NumPy only."""
import numpy as np

def run(n):
    # Shell potential is exact on this discrete set of radii. 36 nested
    # waterbags define an auxiliary rank law, not a proposed smooth launch.
    dr = 11.0/n
    r = (np.arange(n)+0.5)*dr
    base = (4*np.pi)**2/3*2**1.5*r*r*dr
    seed = -2.0/np.sqrt(r*r+1.6**2)
    ranks = np.linspace(-1.23,-.34,36)
    volumes = np.maximum(ranks[:,None]-seed,0)**1.5 @ base
    heights = np.sqrt(-.30-ranks)
    heights *= 2.0 / (heights @ volumes)

    def potential(mass):
        return -(np.cumsum(mass)/r+np.cumsum((mass/r)[::-1])[::-1]-mass/r)

    def equilibrium(lam, U):
        b = 1+2*lam*r*r
        e = np.zeros(len(heights))
        for iteration in range(180):
            # Convex sublevel volumes. Newton from the ceiling, or lift
            # the previous threshold by the uniform potential change.
            for _ in range(40):
                d = np.maximum(e[:,None]-U,0)
                derivative = np.sqrt(d)*(base/b)
                sections = derivative*d
                residual = np.sum(sections,axis=1)-volumes
                if np.max(abs(residual)/volumes)<2.e-12:
                    break
                e -= residual/(1.5*np.sum(derivative,axis=1))
            else:
                raise ArithmeticError("rank solve")
            mass = heights @ sections
            V = potential(mass)
            err = np.max(abs(V-U))
            if err<2.e-13:
                break
            U = V
            e += err
        else:
            raise ArithmeticError("field iteration")
        if not (abs(sum(mass)-2)<2.e-11 and np.max(e)<0 and mass[-1]==0):
            raise ArithmeticError("mass or support")
        K = heights @ (sections*d) @ ((1+2/b)/5)
        W = -.5*(mass @ V)
        return V,mass,K-W,abs(2*K-W),iteration

    U,m0,H0,vir0,i0 = equilibrium(0.,seed)
    print(f"shells={n} H0={H0:.10g} virial residual={vir0:.3g} iterations={i0+1}")
    rows=[]
    for lam in (8.e-4,4.e-4,2.e-4,1.e-4):
        V,m,H,vir,it = equilibrium(lam,U.copy())
        change = m-m0
        force = np.sqrt(-4*np.pi*(potential(change) @ change))
        rows.append(((H-H0)/lam**2,force/lam,vir))
        print(f"  lambda={lam:.4g} dH/lambda^2={rows[-1][0]:.6f} "
              f"dF/lambda={rows[-1][1]:.6f} vir={vir:.3g} iter={it+1}")
    arr = np.array(rows)
    if not (np.isfinite(arr).all() and np.min(arr[:,:2])>0
            and np.max(abs(arr[-2,:2]/arr[-1,:2]-1))<.03):
        raise ArithmeticError("small parameter consistency")
    return np.r_[arr[-1,:2],vir0]

if __name__ == "__main__":
    coarse, fine = run(480),run(960)
    if not (np.max(abs(coarse[:2]/fine[:2]-1)) < .03
            and fine[2] < .6*coarse[2] and fine[2]<1.e-4):
        raise ArithmeticError("resolution check")
    print("Two-grid diagnostics passed. No evolution or proof input.")

