"""Exact transport of the scalar and resolved directional tests on a torus.
The torus is a local Fourier diagnostic, not a simulated stellar solution.
"""
import numpy as np
import sympy as sp

def algebra():
    x,y,t=sp.symbols("x y t")
    h=sp.Function("h")(x,y,t)
    f=sp.Function("f")(x,y,t)
    g=sp.Function("g")(x,y,t)
    q=(x,y)
    grad=lambda b: sp.Matrix([b.diff(v) for v in q])
    p=grad(h)
    v=sp.Matrix([-p[1],p[0]])
    Q=v.dot(sp.hessian(h,q)*v)
    expr=Q.diff(t)+grad(Q).dot(sp.Matrix([f,g]))
    rhs=-grad(h).dot(sp.Matrix([f,g]))
    # Use differentiated transport on each jet containing one t derivative.
    rule={}
    for a in expr.atoms(sp.Derivative):
        if a.expr==h and t in a.variables:
            b=rhs
            for j in a.variables:
                if j!=t:b=b.diff(j)
            rule[a]=b
    actual=expr.xreplace(rule)
    div=f.diff(x)+g.diff(y)
    target=-p[0]*v.dot(sp.hessian(f,q)*v)-p[1]*v.dot(sp.hessian(g,q)*v)
    assert sp.expand(actual+2*div*Q-target)==0
    assert sp.expand(actual+div*Q-target)!=0 and sp.expand(actual+2*div*Q)!=0
    d=sp.symbols("d")
    m=sp.Matrix([[d*d,0],[0,d]])
    r=m.T*p
    w=sp.Matrix([-r[1],r[0]])
    assert sp.expand(w.dot(m.T*sp.hessian(h,q)*m*w)-d**6*Q)==0
    print("symbolic transport, divergence coefficient and anisotropic power verified")

def waves(n,mode):
    # Resolve all frequencies by Fourier differentiation. Periodized smooth
    # compact nonnegative kernel in scaled space. Only a mechanism check.
    t=2*np.pi*np.arange(n)/n
    a=(np.arange(n)+n//2)%n-n//2
    x,y=t[None,:],t[:,None]
    u,v=1j*a[None,:],1j*a[:,None]
    p=9*x+7*y
    q=9*x-7*y
    h=1+.37*np.sin(p)
    if mode==2:h+=.29*np.cos(q)
    r2=((a[:,None]*2*np.pi/n)**2+(a[None,:]*2*np.pi/n)**2)/.21**2
    kernel=np.zeros_like(r2)
    kernel[r2<1]=np.exp(-1/(1-r2[r2<1]))
    kernel/=kernel.sum()
    sh=np.fft.fft2(h)*np.fft.fft2(kernel)
    def sample(der):return np.fft.ifft2(sh*der).real
    hx,hy=sample(u),sample(v)
    A,B,C=sample(u*u),sample(u*v),sample(v*v)
    Q=hy**2*A-2*hx*hy*B+hx**2*C
    bad=hy**2*A+hx**2*C
    return np.mean(abs(Q)),np.mean(abs(bad)),np.mean(A*A+C*C)

algebra()
for mode in (1,2):
    fine,bad,large=waves(1024,mode)
    coarse=waves(512,mode)[0]
    print(f"modes {mode} scalar {fine:.6g} omit mixed {bad:.6g}",
          f"second moment {large:.6g} grid change {abs(fine-coarse):.4g}")
    assert bad>10 and large>80 and abs(fine-coarse)<.02
    if mode==1:assert fine<1.e-8
    else:assert fine>10
print("PASS exact evolution and scaling, one or two directions and omitted mixed derivative")
