"""Stellar periods inside, across and outside the free boundary.
Compute radial periods from quadrature and independently by ODE return times.
"""
from stars import Star,np,brentq,roots_legendre,solve_ivp
from scipy.interpolate import CubicSpline
class Orbit:
    def __init__(self,k):
        self.star=st=Star(k)
        self.R=st.R
        self.M=st.M
        self.e0=-st.M/st.R
        x=np.linspace(0,st.R,18001)
        self.y=CubicSpline(x,st.sol(x)[0])
    def U(self,r):
        a=np.clip(r,0,self.R)
        return np.where(r<=self.R,self.e0-self.y(a),-self.M/np.maximum(r,self.R))
    def radial(self,s):
        r=np.sqrt(abs(s))
        if r>self.R:return -self.M/r
        return 2*(self.e0-self.y(r))-r*self.y(r,1)
    def cycle(self,E,l,check=True):
        f=lambda s:2*s*(E-self.U(np.sqrt(s)))-l
        # d/ds of f = 2 E - B'(s).
        far=(1.2*self.M/abs(E))**2
        c=brentq(lambda s:2*E-self.radial(s),0,far)
        a=brentq(f,0,c,xtol=2.e-15)
        b=brentq(f,c,far,xtol=2.e-14)
        x,w=roots_legendre(115)
        y=(1+x)*np.pi/2
        s=a+(b-a)*np.sin(.5*y)**2
        p=(np.pi/2)*np.dot(w,np.sqrt((s-a)*(b-s)/f(s)))
        if check:
            def turn(t,z):return z[1]
            turn.direction=-1
            sol=solve_ivp(lambda t,z:(2*z[1],2*E-self.radial(z[0])),
                         [0,1.16*p],[b,0],events=turn,method='DOP853',
                         rtol=5.e-12,atol=1.e-13,max_step=p/60)
            assert sol.success and len(sol.t_events[0])==2
            assert abs(sol.t_events[0][1]/p-1)<2.e-6
        return p,np.sqrt(a),np.sqrt(b)

def check(k):
    st=Orbit(k)
    for l in [0.,.32**2]:
        # Choose inner negative energies well above the circular energy.
        inside=[st.cycle(st.e0+e,l) for e in [-.58,-.43,-.24]]
        assert all(c[2]<st.R for c in inside)
        crossing=[st.cycle(f*st.e0,l) for f in [.86,.72,.63]]
        assert all(c[1]<st.R<c[2] for c in crossing)
        ratio=lambda x: max(z[0] for z in x)/min(z[0] for z in x)
        delta=[ratio(g) for g in [inside,crossing]]
        assert min(delta)>1.15
        print('k %.2f j %.2f period max/min interior %.7f crossing %.7f'%(k,np.sqrt(l),*delta))
    scale=3*st.R
    E=-st.M/(2*scale)
    l=st.M*scale*(1-.38**2)
    T,a,b=st.cycle(E,l)
    assert a>st.R and abs(T/(2*np.pi*st.M/(-2*E)**1.5)-1)<1.e-7
    # Abel width in an exactly quadratic trap has zero relative spread.
    j=.2
    q=np.linspace(.25,.66,25)
    h=np.sqrt(q*q-j*j)
    width=(np.sqrt(q+h)-np.sqrt(q-h))/np.sqrt(q-j)
    assert np.ptp(width)<1.e-12
    inside=[st.cycle(st.e0+e,j**2,False) for e in [-.58,-.43,-.24]]
    rc=brentq(lambda r:-r**3*st.y(r,1)-j**2,.05,1.6)
    ec=st.U(rc)+j**2/(2*rc**2)
    width=np.array([z[2]-z[1] for z in inside])/np.sqrt(st.e0+np.array([-.58,-.43,-.24])-ec)
    assert np.ptp(width)>.05
    print('k %.2f Kepler ratio %.8f stellar width spread %.6f'%(k,T/(2*np.pi*st.M/(-2*E)**1.5),np.ptp(width)))
if __name__=='__main__':
    for k in [1.09,1.5,2.5,3.08]: check(k)
    print('PASS radial, regular, surface crossing and Kepler clocks, constant-width trap distinguished')
