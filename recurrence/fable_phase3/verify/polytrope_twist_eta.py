"""Twist in the coordinates (E, eta), eta = lambda_c(E) - L^2/2, lambda_c(E) = L_circ(E)^2/2.  Radial motion in q = r^2/2, u = r p:
u^2/2 + W_E(q) = -L^2/2,  W_E(q) = -2q(E-U).   Question: is dT/dE at fixed eta positive on the closed set
U(0) <= E < E_escape, 0 <= eta <= lambda_c(E), including circular (eta=0), radial (L=0) and central orbits?"""
import numpy as np
src = open('polytrope_twist.py').read(); exec(src[:src.index('print("grid')])      # star, bis, quadrature
def setup(U, dU, x1, mu):
    W  = lambda q, E: -2*q*(E-U(np.sqrt(2*q)))
    def dW(q, E):
        r = np.sqrt(2*q); return -2*(E-U(r))+r*dU(r)
    return W, dW
def T_eta(E, eta, W, dW, qmax):
    """E, eta 1-d arrays; period of q'=u, u'=-dW/dq at 'energy' min W_E + eta"""
    E = E[:, None]; eta = eta[:, None]; o = np.ones_like(E)
    qc = bis(lambda q: dW(q, E), 1e-14*o, qmax*o); Wc = W(qc, E)
    X = np.sqrt(eta)*np.sin(th)[None, :]; pos = X > 0; O = np.ones_like(X)
    q = bis(lambda q: np.sign(q-qc)*np.sqrt(np.maximum(W(q, E)-Wc, 0))-X, np.where(pos, qc, 0*qc)*O, np.where(pos, qmax, qc)*O)
    return np.sqrt(2)*np.sum(wth*2*X/dW(q, E), axis=1), -Wc[:, 0]
if __name__ == "__main__":
    # Kepler control: T = 2 pi (-2E)^(-3/2) independent of eta
    W = lambda q, E: -2*q*(E+1/np.sqrt(2*q+1e-300)); dW = lambda q, E: -2*E-1/np.sqrt(2*q+1e-300)
    E = np.array([-.5, -.4, -.3]); T, lc = T_eta(E, .6*1/(-4*E), W, dW, 1e3)
    print("Kepler control, relative error:", np.max(abs(T/(2*np.pi*(-2*E)**-1.5)-1)))
    for k in (1.05, 1.5, 2.0, 2.5, 3.0, 3.4):
        x1, mu, U, dU = star(k+1.5); Einf = mu/x1; U0 = -1.0; W, dW = setup(U, dU, x1, mu); qmax = .5*(40*x1)**2
        res = []
        for e in np.r_[1e-3, 1e-2, np.linspace(.05, .95, 19)]*(Einf-U0)*np.r_[np.ones(20), .97]:
            E0 = U0+e; d = 1e-3*min(e, Einf-E0)
            lc = [T_eta(np.array([E0+s*d]), np.array([1e-12]), W, dW, qmax)[1][0] for s in (-1, 1)]
            for x in (1e-4, .01, .05, .1, .2, .35, .5, .65, .8, .9, .97, .995):   # eta as a fraction of the smaller lambda_c
                eta = np.array([x*lc[0]])
                Tm = T_eta(np.array([E0-d]), eta, W, dW, qmax)[0][0]; Tp = T_eta(np.array([E0+d]), eta, W, dW, qmax)[0][0]
                res.append((e/(Einf-U0), x, (Tp-Tm)/(2*d)/(.5*(Tp+Tm))*(Einf-U0)))
        res = np.array(res); i = np.argmin(res[:, 2]); c = res[res[:, 0] < .02]
        print(f"k={k:4.2f}: min (Einf-U0) dlnT/dE at fixed eta = {res[i,2]:.4f} at e-fraction {res[i,0]:.3f}, eta-fraction {res[i,1]:.4f};   near the centre between {c[:,2].min():.4f} and {c[:,2].max():.4f}")
