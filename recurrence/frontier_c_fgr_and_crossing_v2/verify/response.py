"""Shot 4. Low polynomial borders. Grid and causal solve adapted from Shot 3.
No interval enclosure or certified eigenvalue. No numerical proof input.

Use the radial cutoff for search normalization. Integrate in sqrt(binding)
and J^2/J_c^2. Approximate the causal trace by subtracting a pole on
each fixed normalized-momentum slice. Derivatives in the canonical
bracket instead hold physical J fixed. No external modules, files or RNG.
"""
from math import cos, sin, sqrt, pi, log, gamma, hypot

def dot(a, b):
    return sum(x*y for x,y in zip(a,b))

def bisect(f, a, b, steps=43):
    neg = f(a) < 0
    for _ in range(steps):
        c = (a+b)/2
        if (f(c) < 0) == neg:
            a = c
        else:
            b = c
    return (a+b)/2

def gauss(n):
    for i in range(n):
        z = cos(pi*(i+0.75)/(n+0.5))
        for _ in range(9):
            u, v = 1., z
            for j in range(2,n+1):
                u, v = v, ((2*j-1)*z*v-(j-1)*u)/j
            der = n*(z*v-u)/(z*z-1)
            z -= v/der
        yield (1+z)/2, 1/((1-z*z)*der*der)

def solve(a, b):
    rows = [list(r)+[v] for r,v in zip(a,b)]
    for i in range(len(b)):
        j = max(range(i,len(b)),key=lambda j:abs(rows[j][i]))
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for j in range(len(b)):
            if j != i:
                rows[j] = [u-rows[j][i]*v for u,v in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]

class Star:
    def __init__(self, k, dim, modes, nodes, split=None):
        self.split = split
        self.k, self.dim, self.modes, self.nodes = k, dim, modes, nodes
        self.a = gamma(k+2.5)/(16*pi*pi*sqrt(2)*gamma(k+1)*gamma(1.5))
        self.grid = [(1.,0.)]
        h = self.step = 1/512
        def acc(r, y, yp):
            return -max(0,y)**(k+1.5)-2*yp/r if r else -1/3
        while self.grid[-1][0] >= 0 or len(self.grid) < 5:
            r = (len(self.grid)-1)*h
            y, v = self.grid[-1]
            a = acc(r,y,v)
            b = acc(r+h/2,y+h*v/2,v+h*a/2)
            c = acc(r+h/2,y+h*(v+h*a/2)/2,v+h*b/2)
            d = acc(r+h,y+h*(v+h*b/2),v+h*c)
            self.grid.append((y+h*v+h*h*(a+b+c)/6,v+h*(a+2*b+2*c+d)/6))
        self.R = bisect(lambda r:self.profile(r)[0], 0., (len(self.grid)-1)*h)
        self.amp = 2*(1+8/self.R**2)
        self.chol = []
        cuts = [0.,self.R] if split is None else [0.,split[0],self.R]
        raw = [(a+(b-a)*r,w*(b-a),self.raw(a+(b-a)*r,True))
               for a,b in zip(cuts,cuts[1:]) for r,w in gauss(60)]
        for i in range(dim):
            row = []
            for j in range(i+1):
                v = sum(w*r*r*p[i]*p[j] for r,w,p in raw)
                if i == j:
                    row.append(sqrt(v-dot(row,row)))
                else:
                    row.append((v-dot(row,self.chol[j]))/self.chol[j][j])
            self.chol.append(row)
        self.tgrid = [sin(pi*(j+0.5)/(2*nodes))**2 for j in range(nodes)]
        self.worst = self.broken = 0.
        self.bound = self.orbit(0.,0.,False)
        self.center = 2/sqrt(3)

    def profile(self,r):
        t = r/self.step
        j = min(int(t),len(self.grid)-2)
        t -= j
        y,v = self.grid[j]
        z,w = self.grid[j+1]
        a = v*self.step
        b = 3*(z-y)-2*a-w*self.step
        c = 2*(y-z)+a+w*self.step
        return y+t*(a+t*(b+t*c)), (a+t*(2*b+3*t*c))/self.step

    def raw(self,r,der=False):
        if self.split is not None:
            # Gradients of interior and exterior fields have disjoint support.
            edge,ni=self.split
            x,y=min(1.,r*r/edge**2),max(0.,(r*r-edge**2)/(self.R**2-edge**2))
            if der:
                dx,dy=2*r/edge**2,2*r/(self.R**2-edge**2)
                ins=[dx*(1-x)*((j*x**(j-1)*(1-x) if j else 0.)-2*x**j)
                     for j in range(ni)]
                out=[dy*(j+2)*y**(j+1) for j in range(self.dim-ni)]
            else:
                ins=[x**j*(1-x)**2 for j in range(ni)]
                out=[y**(j+2)-1 for j in range(self.dim-ni)]
            return ins+out
        x = self.amp*r*r/(r*r+8)-1
        dx = 16*self.amp*r/(r*r+8)**2
        u,v,a,b = 1.,x,0.,dx
        ans = []
        for _ in range(self.dim):
            ans.append(b if der else v-1)
            u,v,a,b = v,2*x*v-u,b,2*dx*v+2*x*b-a
        return ans

    def basis(self,r):
        y = []
        for x,row in zip(self.raw(r),self.chol):
            y.append((x-dot(row,y))/row[len(y)])
        return y

    def circle(self,e):
        def residual(r):
            y,v = self.profile(r)
            return 2*(y-e)+r*v
        c = bisect(residual,0.,self.R)
        return c,2*c*c*(self.profile(c)[0]-e)

    def orbit(self,e,J2,full=True,c=None):
        if c is None:
            c = self.circle(e)[0]
        def p(r):
            return 2*r*r*(self.profile(r)[0]-e)-J2
        a = bisect(p,0.,c)**2 if J2 else 0.
        b = bisect(p,c,self.R)**2 if (J2 or e) else self.R**2
        self.width = (b-a)/2
        radii, wt = [], []
        for u in self.tgrid:
            r = sqrt(a+(b-a)*u)
            radii.append(r)
            wt.append((b-a)*sqrt(u*(1-u)/p(r)))
        total = sum(wt)
        freq = 2*len(wt)/total
        if not full:
            return freq
        # Midpoint times corrected for curvature of the period integrand.
        cum = 0.
        cs = [[0.]*self.dim for _ in range(self.modes+1)]
        self.zmom = [0.]*(self.modes+1)
        vir = wrong = 0.
        for i,(r,w) in enumerate(zip(radii,wt)):
            correction = (wt[min(i+1,len(wt)-1)]-wt[max(i-1,0)])/24
            angle = pi*(cum+w/2-correction)/total
            cum += w
            v = self.basis(r)
            y,yp = self.profile(r)
            vir += w*(y+0.5*r*yp-e)/total
            wrong += w*(y-e)/total
            for m,row in enumerate(cs):
                f = w*cos(m*angle)/total
                self.zmom[m] += f*r*r/2
                for j,z in enumerate(v):
                    row[j] += f*z
        if self.split is not None and b<=self.split[0]**2:
            for row in cs[1:]:
                for j in range(self.split[1],self.dim):
                    row[j]=0. # Fourier coefficients of an orbit constant.
        self.worst = max(self.worst, abs(vir))
        self.broken = max(self.broken, abs(wrong))
        return freq,cs

    def sample(self,x,y,deriv):
        e = x*x
        c,Jc2 = self.circle(e)
        j = Jc2*y
        o,u = self.orbit(e,j,True,c)
        wt = 4*pi*pi*(2*pi/o)*self.k*self.a*e**(self.k-1)*2*x*Jc2
        if not deriv:
            return wt,o,u,None,None
        # E = -e, so decreasing binding increases action.
        step = min(0.00002, (1-e)*(1-y)*0.01)
        zr = self.zmom
        op,up = self.orbit(e-step,j)
        zp = self.zmom
        om,um = self.orbit(e+step,j)
        sc = o/(2*step)
        self.quad = zr, [(a-b)*sc for a,b in zip(zp,self.zmom)]
        du = [[(a-b)*sc for a,b in zip(r,t)] for r,t in zip(up,um)]
        return wt,o,u,(op-om)*sc,du

def top(m):
    v = [1.]+[0.]*(len(m)-1)
    for _ in range(38):
        x = [dot(row,v) for row in m]
        eig = hypot(*x)
        v = [a/eig for a in x]
    return eig, v

def root(star, samples):
    d = star.dim
    def mat(q):
        m = [[0.]*d for _ in range(d)]
        for wx,wy,(_,o,u,_,_) in samples:
            for l,row in enumerate(u[1:],1):
                a = 2*wx*wy/(1-(q*star.bound/(l*o))**2)
                for i,r in enumerate(row):
                    f = a*r
                    for j in range(i+1):
                        m[i][j] += f*row[j]
        for i in range(d):
            for j in range(i):
                m[j][i] = m[i][j]
        return top(m)
    q = bisect(lambda q:mat(q)[0]-1.,0.,0.9999,22)
    eig,h = mat(q)
    assert abs(eig-1)<1.e-5 and 0.5<q<1
    return q,h

def bracket_data(sample,omega,h):
    wt,o,u,do,du = sample
    n,d = len(u)-1,len(h)
    modes = range(-n,n+1)
    hv = [dot(row,h) for row in u]
    dh = [dot(row,h) for row in du]
    # X_m = i S_m, so the bracket coefficients below are real.
    X = {m:hv[abs(m)]/(m*o-omega) for m in modes}
    dX = {m:(dh[abs(m)]-m*do*X[m])/(m*o-omega) for m in modes}
    q = {m:m*o*X[m] for m in modes}
    B = {}
    pull = [0.]*d
    for l in modes:
        val = 0.
        c = 0.5*q[-l]
        for j in modes:
            m = l-j
            if abs(m)>n:
                continue
            a,b = j*dX[m],m*X[m]
            val += a*hv[abs(j)]-b*dh[abs(j)]
            r,s = u[abs(j)],du[abs(j)]
            for i in range(d):
                pull[i] += c*(a*r[i]-b*s[i])
        B[l] = 0.5*val
    return B,pull

def radiation(star, rows, omega, h):
    d,n = star.dim,star.modes
    lam = 2*omega
    sum_rule = no_pull = 0.
    A = [[0j]*d for _ in range(d)]
    rhs = [0j]*d
    def halfwidth(binding_root,fraction):
        e=binding_root**2
        center,jc=star.circle(e)
        star.orbit(e,jc*fraction,False,center)
        return star.width
    xrad=bisect(lambda x: star.orbit(x*x,0.,False)-lam,0.,0.93,31)
    lmax=halfwidth(xrad,0.)
    arcs=[]
    traces = []
    def accumulate(f,v,b):
        for i in range(d):
            a = f*v[i]
            rhs[i] += a*b
            for j in range(d):
                A[i][j] += a*v[j]
    for y,wy,items in rows:
        def divisor(x):
            c,Jc2 = star.circle(x*x)
            return star.orbit(x*x,Jc2*y,False,c)-lam
        x0 = bisect(divisor,0.,0.94,31)
        det = (divisor(x0+0.0001)-divisor(x0-0.0001))/0.0002
        assert det>0 and abs(divisor(x0))<1.e-5
        res = star.sample(x0,y,True)
        b0 = bracket_data(res,omega,h)[0][1]
        v0 = res[2][1]
        factor = wy*res[0]*lam/det
        traces.append((pi*factor,v0,b0))
        a=(halfwidth(x0,y)/lmax)**2
        assert 0<a<1
        arcs.append((1.,2*a-1.,6*a**2-6*a+1))
        # Real Cauchy principal value plus upper boundary imaginary part.
        accumulate(factor*(log((1-x0)/x0)+1j*pi),v0,b0)
        for x,wx,s,(zr,dzr) in items:
            wt,o,u,do,du = s
            # Add the virial field as an unprojected final test column.
            # The mean includes -2u with action derivative +2 Omega.
            v = [row+[((m*o)**2-lam**2)*zr[m]-2*x*x*(m==0)]
                 for m,row in enumerate(u)]
            dv = [row+[((m*o)**2-lam**2)*dzr[m]+2*m*m*o*do*zr[m]+2*o*(m==0)]
                  for m,row in enumerate(du)]
            B,pull = bracket_data((wt,o,v,do,dv),omega,h+[0.])
            direct = sum(l*o*(l*o+lam)*zr[abs(l)]*B[l] for l in range(-n,n+1))
            sum_rule += wx*wy*wt*(pull[-1]+direct)
            no_pull += wx*wy*wt*direct
            for i in range(d):
                rhs[i] += wy*wx*wt*pull[i]
            for l in range(-n,n+1):
                if l:
                    accumulate(wx*wy*wt*l*o/(l*o-lam),u[abs(l)],B[l])
            accumulate(-wx*factor/(x-x0),v0,b0)
    W = solve([[(i==j)-x for j,x in enumerate(row)] for i,row in enumerate(A)],rhs)
    err = max(abs(W[i]-dot(A[i],W)-rhs[i]) for i in range(d))
    assert err < 1.e-9
    bare = sum(f*b*b for f,v,b in traces)
    dressed = sum(f*abs(dot(v,W)+b)**2 for f,v,b in traces)
    broken = sum(f*abs(dot(v,W)-b)**2 for f,v,b in traces)
    # Independent consequence of the real PV part for real h.
    balance = bare + sum((2*rhs[i].imag*W[i].real -
                         (rhs[i]*W[i].conjugate()).imag) for i in range(d))
    assert abs(dressed-balance) < 1.e-9
    assert abs(broken-dressed) > 1.e-6
    # A second, entirely real solve, with the principal-value operator P.
    P = [[(i==j)-x.real for j,x in enumerate(row)] for i,row in enumerate(A)]
    T = [[sqrt(f)*x for x in v] for f,v,_ in traces]
    b = [sqrt(f)*val for f,_,val in traces]
    c = [x.real for x in rhs]
    assert max(abs(dot(col,b)-val.imag) for col,val in zip(zip(*T),rhs))<1.e-9
    dual, constant, bad = dual_solve(P,T,b,c,[sqrt(f) for f,_,_ in traces])
    assert abs(dual-dressed)<1.e-7*max(1.,dressed)
    assert 0.<=constant<=dressed+1.e-7
    assert abs(bad-dressed)>1.e-6
    # Real borders, and first three complex bordered tests orthonormalized
    # using the actual weighted finite arc. Polynomial coefficients are
    # functions of the normalized squared half width, not of J/Jc.
    real,orth=[],[]
    G=[[(i==j)-x for j,x in enumerate(row)] for i,row in enumerate(A)]
    dg=determinant(G)
    proj=0.
    for test in zip(*arcs):
        y=[sqrt(f)*value for (f,_,_),value in zip(traces,test)]
        R=[row+[dot(col,y)] for row,col in zip(P,zip(*T))]
        real.append(determinant(R+[[-x for x in c]+[dot(b,y)]]))
        for old in orth:
            comp=dot(old,y)
            y=[u-comp*t for u,t in zip(y,old)]
        norm=hypot(*y)
        y=[u/norm for u in y]
        orth.append(y)
        block=[row+[-v] for row,v in zip(G,rhs)]
        row=[dot(col,y) for col in zip(*T)]
        coeff=determinant(block+[row+[dot(b,y)]])/dg
        assert abs(coeff-dot(row,W)-dot(b,y))<1.e-7
        proj+=abs(coeff)**2
    assert proj<=dressed+1.e-7
    if star.split:
        edge,ni=star.split
        assert edge>sqrt(2*lmax)
        assert all(v==0. for row in T for v in row[ni:])
        out=[row[ni:] for row in P[ni:]]
        for j in range(1,len(out)+1):
            minor=[[out[i][l]-23/588*(i==l) for l in range(j)] for i in range(j)]
            assert determinant(minor)>0.
        Y=[sqrt(f) for f,_,_ in traces]
        a=[dot(col,Y) for col in zip(*T)]
        def reduce_row(r):
            z=solve(out,r[ni:])
            return [v-dot(row[ni:],z) for v,row in zip(r[:ni],P[:ni])]
        R=[reduce_row(row)+[a[j]] for j,row in enumerate(P[:ni])]
        deti=determinant(R+[[-x for x in reduce_row(c)]+[dot(b,Y)]])
        assert abs(determinant(out)*deti-real[0])<1.e-8
        wrong=determinant(R+[[-x for x in c[:ni]]+[dot(b,Y)]])
        assert abs(wrong-deti)>1.e-6
        print(f"Split check at r={edge:.3f}, sampled r_o={sqrt(2*lmax):.5f}, "
              f"det(P_oo)={determinant(out):.6f}, interior border={deti:.6f}")
    return dressed,constant,real,proj,sum_rule,no_pull

def determinant(matrix):
    a=[list(row) for row in matrix]
    n=len(a)
    value=1.
    for i in range(n):
        j=max(range(i,n),key=lambda k:abs(a[k][i]))
        if a[j][i]==0:
            return 0.
        if i!=j:
            a[i],a[j]=a[j],a[i]
            value=-value
        p=a[i][i]
        value*=p
        for k in range(i+1,n):
            q=a[k][i]/p
            for l in range(i,n):
                a[k][l]-=q*a[i][l]
    return value

def dual_solve(P,T,b,c,y):
    # This diagnostic only tests invertible real finite matrices. The
    # analytic projection onto ker P is checked on a fixture separately.
    invrows = [solve(P,r) for r in T]
    D = [[dot(r,u) for u in T] for r in invrows]
    H = [[(i==j)+dot(r,u) for j,u in enumerate(D)] for i,r in enumerate(D)]
    rhs = [bi+dot(r,c) for bi,r in zip(b,invrows)]
    bad = [bi-dot(r,c) for bi,r in zip(b,invrows)]
    v = [-dot(col,y) for col in zip(*invrows)]
    assert max(abs(dot(row,v)+dot(col,y)) for row,col in zip(P,zip(*T)))<1.e-7
    tv = [dot(row,v) for row in T]
    border=[row+[dot(col,y)] for row,col in zip(P,zip(*T))]
    full=determinant(border+[[-x for x in c]+[dot(b,y)]])
    reduced=determinant(P)*(dot(b,y)-dot(c,v))
    assert abs(full-reduced)<1.e-8*max(abs(full),1.)
    flipped=determinant(border+[c+[dot(b,y)]])
    assert abs(flipped-full)>1.e-8*abs(full)
    constant = (dot(c,v)-dot(b,y))**2/(dot(y,y)+dot(tv,tv))
    return dot(rhs,solve(H,rhs)),constant,dot(bad,solve(H,bad))

def screen(k,d,nx,ny,na,split=None):
    star = Star(k,d,d,na,split)
    samples,rows = [],[]
    for y,wy in gauss(ny):
        items = []
        for x,wx in gauss(nx):
            s = star.sample(x,y,True)
            samples.append((wx*s[0],wy,s))
            items.append((x,wx,s,star.quad))
        rows.append((y,wy,items))
    q,h = root(star,samples)
    g,lower,det,proj,rule,bad = radiation(star,rows,q*star.bound,h)
    assert star.worst<0.0001 and star.broken>0.01
    print(f"k={k:.5f} d=L={d} {nx}x{ny}x{na} omega^2={(q*star.bound)**2:.6f} "
          f"real-borders={','.join(format(v,'.6g') for v in det)}")
    print(f"    constant-dual={lower:.6f} complex-three={proj:.6f} full-grid={g:.6f}")
    assert abs(rule+0.5)<0.15 and abs(bad+0.5)>1.
    print(f"    virial-row={rule:.6f} without-pullback={bad:.6f}")
    return q

def controls():
    # P=diag(0,2,0), T rows (1,1,0),(0,2,0); Z=span(e3).
    # Here TN is the first trace axis, compressed D_0=2.
    for c1,c2,b1,b2 in [(2.,1.,3.,-1.),(0.,2.,-3.,-2.),(0.,2.,-3.,1.)]:
        h0=c1
        d0=b2+c2-h0
        val=h0*h0+d0*d0/5
        W=solve([[-1j,-1j],[-1j,2-5j]],[c1+1j*b1,c2+1j*(b1+2*b2)])
        actual=abs(b1+W[0]+W[1])**2+abs(b2+2*W[1])**2
        assert abs(actual-val)<1.e-11
        if not val:
            assert b1*b1+b2*b2>0 and abs(actual)<1.e-11
        if h0:
            assert abs(actual-(b2+c2)**2/5)>1.e-5
    # A unit source along e3 contradicts the exactly zero third row.
    P3=[0.,0.,0.]
    T3=[0.,0.]
    assert dot(P3,P3)+dot(T3,T3)==0 and dot([0,0,1],[1,1,1])!=0
    print("Singular fixtures passed. Tested ker P, invisible kernel, incompatibility, "
          "and exact cancellation with nonzero bare trace.")

if __name__=="__main__":
    print("DIAGNOSTIC ONLY. Truncated angular series, spatial basis and quadrature.")
    print("Numerical root searches scaled by the radial cutoff. No continuum sign certified.")
    controls()
    for k in [1.00005,1.00010]:
        a=screen(k,5,12,6,32)
        b=screen(k,7,18,8,48)
        c=screen(k,9,22,10,60)
        s=screen(k,9,22,10,60,(3.25,6))
        assert max(abs(a-b),abs(c-b),abs(s-c))<0.025
    print("Exterior Schur complement matched. Missing source correction rejected.")
    print("Bordered determinant matched the Schur formula. Reversed lower row sign rejected.")
    print("Rejected reversed trace sign, reversed real correction and omitted virial term.")
    print("No uniform discretization error bound. No proof of the sign in the continuum.")
