"""Independent binary64 stellar Galerkin diagnostic at the limiting index one.

Only for choosing candidate waves. No interval claim for the stellar data.
"""
import pathlib
import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre
from numpy.polynomial.chebyshev import chebval

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parents[1] / "frontier_c_d5_sign_and_beyond_bounce_v2"
W0 = 15/(64*np.pi**2*np.sqrt(2))
LAM = 2*np.sqrt(.087112877324)
CHI = .30135
R2 = 28.678975241883077

def demand(test, what):
    if not test:
        raise ArithmeticError(what)

def gauss(n):
    x,w = roots_legendre(n)
    return (1+x)*.5,w*.5

class Star:
    """Squared turns A=tB and B. The profile is sampled in squared radius."""
    def __init__(self, fields=28, harmonics=36, angles=96):
        self.fields, self.harmonics = fields, harmonics
        self.indices = np.arange(1,harmonics+1)
        def ode(r,y):
            return [y[1],-max(y[0],0)**2.5-2*y[1]/r]
        # Center expansion Y=1-r^2/6+5r^4/240 + O(r^6).
        r = .001
        solution = solve_ivp(ode, (r,5.5),
                    [1-r*r/6+r**4/48,-r/3+r**3/12],
                    method="DOP853", rtol=4.e-14, atol=2.e-14,
                    max_step=.01, dense_output=True)
        grid = np.arange(0.,30.+1.e-6,1./1024)
        profile = np.r_[1.,solution.sol(np.sqrt(grid[1:]))[0]]
        self.Y = CubicSpline(grid,profile,bc_type=((1,-1/6),'not-a-knot'))
        demand(abs(self.Y(R2))<1.e-10, "surface radius")
        self.f = np.loadtxt(BASE/"native"/"f.dat")/1.e16
        self.field = (np.loadtxt(BASE/"native"/"cheb84.dat") @ np.array([1,1j]))/1.e15

        psi = np.pi*(np.arange(angles)+.5)/angles
        self.tau = np.sin(psi/2)**2
        self.dmu = np.sin(psi)/angles
        n = np.arange(1,angles)
        self.integrate = (psi[None,:]+2*np.cos(psi[:,None]*n) @
                          (np.sin(n[:,None]*psi)/n[:,None]))/angles
        self.cut_circle = brentq(lambda v:self.Y(v)+v*self.Y(v,1),7,10)
        self.maximum = 2/np.sqrt(3)
        self.minimum = 2/self.clock(np.array([0.]),np.array([R2]))[0]
        self.outer_circle = 2/self.clock(np.array([self.cut_circle]),np.array([self.cut_circle]))[0]

    def W(self,v):
        return -2*v*self.Y(v)

    def Wd(self,v):
        return -2*(self.Y(v)+v*self.Y(v,1))

    def taylor(self,v):
        y = np.maximum(self.Y(v),0.)
        q = -2*self.Y(v,1)
        qp = -2*self.Y(v,2)
        qpp = -2*self.Y(v,3)
        return ((q+y**2.5)/2,(qp-1.25*q*y**1.5)/2,
                 (qpp+np.sqrt(y)*(.9375*q*q-1.25*y*qp))/2)

    def clock(self,A,B,all_parts=False):
        d = B-A
        v = A[:,None]+d[:,None]*self.tau
        c = (A+B)/2
        Wv, Wa, Wb = self.W(v),self.W(A),self.W(B)
        def slope(x,wx):
            delta = v-x[:,None]
            z = (Wv-wx[:,None])/np.where(delta==0,1,delta)
            row,col = np.nonzero(abs(delta)<.003)
            if len(row):
                p = delta[row,col]
                f,g,h = self.taylor(x)
                z[row,col] = self.Wd(x)[row]+p*(f[row]/2+p*(g[row]/6+p*h[row]/24))
            return z
        small = abs(d)<.015
        safe = np.where(small,1,d)
        q = (slope(B,Wb)-slope(A,Wa))/safe[:,None]
        common = (Wb-Wa)/safe
        lower, upper = (common-self.Wd(A))/safe,(self.Wd(B)-common)/safe
        if small.any():
            f,g,h = (arr[:,None] for arr in self.taylor(c[small]))
            r = d[small,None]/2
            def three(w):
                return f/2+w*g/6+h*(w*w+r*r)/24
            q[small] = three(v[small]-c[small,None])
            lower[small], upper[small] = three(-r)[:,0], three(r)[:,0]
        flat = 1/np.sqrt(q)
        m = flat.mean(axis=1)
        if not all_parts:
            return m
        return m, lower, upper, v, (flat@self.integrate)/m[:,None]

    def cut(self,t):
        B = R2/(1+2.7*t**.8)
        for _ in range(8):
            B -= (self.W(B)-self.W(t*B))/(self.Wd(B)-t*self.Wd(t*B))
        demand(np.max(abs(self.W(B)-self.W(t*B)))<1e-10 and np.min(B)>8., "cutoff")
        return B

    def shear(self,A,B):
        # Only for diagnostic roots. The curve derivative uses fixed t.
        h = .0003
        ma = (self.clock(A+h,B)-self.clock(A-h,B))/(2*h)
        mb = (self.clock(A,B+h)-self.clock(A,B-h))/(2*h)
        return ma, mb

    def pole(self,t,x):
        m = 2/x
        bmax = self.cut(t)
        B = bmax*(m-np.sqrt(3))/(self.clock(t*bmax,bmax)-np.sqrt(3))
        for _ in range(6):
            h = .0004
            deriv = (self.clock(t*(B+h),B+h)-self.clock(t*(B-h),B-h))/(2*h)
            delta = (self.clock(t*B,B)-m)/deriv
            B = B-delta
            if np.max(abs(delta))<1e-10:
                break
        demand(np.max(abs(self.clock(t*B,B)-m))<3.e-9,"pole solve")
        return B

    def corner(self,x):
        if x<=self.minimum:
            return 0.
        if x>=self.outer_circle:
            return 1.
        def eq(t):
            if t==0:
                return self.minimum-x
            if t==1:
                return self.outer_circle-x
            B = self.cut(np.array([t]))
            return 2/self.clock(t*B,B)[0]-x
        return brentq(eq,0,1)

    def basis(self,v):
        # F_i=Jacobi(0,3/2) normalized for V'_i(r)=r F_i(r²).
        x = 2*v/R2-1.
        out = np.empty((*x.shape,self.fields))
        out[...,0],out[...,1] = 1.,1.75*x-.75
        for i in range(2,self.fields):
            z = 2*i+1.5
            out[...,i] = ((z-1)*(z*(z-2)*x-2.25)*out[...,i-1]-
                          2*(i-1)*(i+.5)*z*out[...,i-2])/(2*i*(i+1.5)*(z-2))
        return out*np.sqrt((4*np.arange(self.fields)+5)/R2**2.5)

    def traces(self,A,B,indices):
        M,L,U,v,theta = self.clock(A,B,True)
        coeff = -(B-A)[:,None,None]/(4*indices[None,:,None])
        coeff = coeff*np.sin(indices[None,:,None]*theta[:,None,:])*self.dmu
        return M,L,U, coeff @ self.basis(v), coeff, v

    def arc(self,t,w,x,j):
        B = self.pole(t,x)
        A = t*B
        M,L,U,Z,coeff,v = self.traces(A,B,np.array([j]))
        ma,mb = self.shear(A,B)
        d = B-A
        sig = 8*np.pi**4*W0*d*L*U*B/(x*x*(mb+t*ma))
        twist = -x**3*(B*mb/U-A*ma/L)/d
        demand(np.min(sig)>0 and np.max(twist)<-.1,"arc density and twist")
        # Use the 16B fixed center and the bare-term fit, then project
        # onto the real-source subspace of the discrete outgoing equation.
        if j==1 and x==LAM:
            ell = 2*A*B*(self.Y(A)-self.Y(B))/d
            drive = -chebval(2*ell/3-1,self.f)*coeff[:,0].sum(axis=1)
            trace = (chebval(2*v/R2-1,self.field)*coeff[:,0]).sum(axis=1)
            center = CHI*(drive+trace)
        else:
            center = None
        return dict(Z=Z[:,0],wt=sig*w,twist=twist,center=center,B=B)

    def response(self,nrows,nt,nb):
        """Real Galerkin operators via explicit pole subtraction at fixed t."""
        rows = np.arange(1,nrows+1)
        shifts = (LAM*rows[:,None])/self.indices
        admissible = np.logical_and(shifts>self.minimum,shifts<self.maximum)
        lines = [(n,j) for n,j in zip(*np.nonzero(admissible))]
        splits = {0.,1.}
        for n,j in lines:
            x = shifts[n,j]
            if x<self.outer_circle:
                splits.add(round(self.corner(x),11))
        tmesh = sorted(splits)
        ts,ws=[],[]
        for lo,hi in zip(tmesh,tmesh[1:]):
            # Log singularities only occur at endpoints of these intervals.
            z,w = gauss(max(10,int(nt*np.sqrt(hi-lo))))
            ts.append(lo+(hi-lo)*z)
            ws.append(w*(hi-lo))
        t,w = np.concatenate(ts),np.concatenate(ws)
        cut = self.cut(t)
        P = np.tile(np.eye(self.fields),(nrows,1,1))
        z,wz = gauss(nb)
        # Quadratic surface grading on the exterior side of a pole endpoint.
        B = cut[:,None]*(1-z*z)
        mass = w[:,None]*cut[:,None]*(2*wz*z)
        first = (t[:,None]*B).ravel()
        Z = np.zeros((B.size,self.harmonics,self.fields))
        M = np.zeros(B.size)
        W = np.zeros(B.size)
        for block in range(0,B.size,250):
            sl = slice(block,block+250)
            u,v = first[sl],B.ravel()[sl]
            m,l,r,Z[sl],_,_ = self.traces(u,v,self.indices)
            M[sl] = m
            W[sl] = (2*np.pi**3*W0*m*(v-u)*l*r*v)*mass.ravel()[sl]
        for j in range(self.harmonics):
            vals = np.ascontiguousarray(Z[:,j])
            for n in range(nrows):
                ratio = shifts[n,j]*M/2
                factor = 2*W/((1-ratio)*(1+ratio))
                P[n] -= vals.T@(vals*factor[:,None])
        for n,j in lines:
            x = shifts[n,j]
            mask = t<self.corner(x)
            data = self.arc(t[mask],w[mask],x,j+1)
            pole = data['B']
            vals = data['Z']
            mat = np.sum(mass[mask]/w[mask,None]/(B[mask]-pole[:,None]),axis=1)
            mat -= np.log((cut[mask]-pole)/pole)
            P[n] -= vals.T@(vals*(data['wt']*mat/np.pi)[:,None])
        demand(np.max(abs(P-P.transpose(0,2,1)))<1.e-9,'PV symmetry')
        return .5*(P+P.transpose(0,2,1))

def build(nrows,labels,fields,nt,nb,harmonics,angles):
    star = Star(fields,harmonics,angles)
    P = star.response(nrows,nt,nb)
    rays = {}
    rows = []
    for n in range(1,nrows+1):
        entries = []
        for j in range(1,math.floor(n*LAM/star.minimum)+1):
            m = math.gcd(n,j)
            r,l = n//m, j//m
            x = r*LAM/l
            if x>=star.maximum:
                continue
            if (r,l) not in rays:
                u,w = gauss(labels)
                tc = star.corner(x)
                ray_data = star.arc(u*tc,w*tc,x,l)
                rays[r,l] = dict(t=u*tc,wt=ray_data['wt'],twist=l*l*ray_data['twist'])
                if n==1:
                    center = ray_data['center']
            ray = rays[r,l]
            t = ray["t"]
            B = star.pole(t,x)
            Z = star.traces(t*B,B,np.array([j]))[3][:,0]
            entries.append((r,l,m,Z,ray['wt']))
        keys = [item[:3] for item in entries]
        Z = np.concatenate([item[3] for item in entries])
        wt = np.concatenate([item[4] for item in entries])
        # Weighted coordinates give a symmetric scattering matrix.
        Y = Z*np.sqrt(wt[:,None])
        A = P[n-1]-1j*(Y.T@Y)
        Q = Y@np.linalg.solve(A,Y.T)
        S = np.eye(len(wt))+2j*Q
        demand(np.max(abs(S@S.conj().T-np.eye(len(wt))))<1.e-10,"scattering unitarity")
        if n==1:
            d = np.sqrt(wt)*center
            forced = .5*(d+S@d.conj())/np.sqrt(wt)
            demand(np.max(abs(forced-center))<.001,"inexact center")
        rows.append((keys,Q*np.sqrt(wt[None,:]/wt[:,None])))
    return rays, rows, forced, center
