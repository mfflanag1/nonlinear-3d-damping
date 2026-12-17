"""Independently solve the turn equations after scaling Cartesian positions and
velocities, then compare coherent scalar pairings at long delays.
"""
from stars import Star,np,brentq,roots_legendre
def trial(k):
    st=Star(k)
    t,w=roots_legendre(44)
    errors=[];wrong=[];loss=[];spread=[];slopes=[]
    for a,b in [(.013,.37),(.14,1.8),(.41,3.27)]:
        E,l=st.pair(a,b)
        base=st.freq(a,b)
        def freq(G,L):
            f=lambda s:2*G*s-st.B(s)-L
            mid=(a+b)/2
            return st.freq(brentq(f,0,mid,xtol=3.e-15),
                           brentq(f,mid,b+.33,xtol=3.e-15))
        h=2.e-4
        def fd(f):return (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)
        energy=fd(lambda u:freq(E+u,l))
        spin=fd(lambda u:freq(E,l+u))
        s=(a+b)/2-(b-a)/2*np.cos(np.pi*(t+1)/2)
        r=np.sqrt(s)
        v2=2*(E+st.y(r))
        weights=w/np.sqrt((v2*s-l)/((b-s)*(s-a)))
        weights/=weights.sum()
        slope=1.5*base+energy*(-r*st.y(r,1)-v2/2)+spin*l
        spread.append(np.ptp(slope))
        slopes.append(np.mean(slope))
        # The time scale factor T = c/(2 eps), n alpha c / 2 = .8.
        target=weights@np.cos(.8*slope)
        loss.append(1-target)
        local=[]
        for eps in [1.e-3,1.e-4]:
            lam=1+eps
            freq2=[]
            for x,u in zip(r,v2):
                # Build vectors with angular momentum sqrt(l), then dilate the vectors.
                X=np.array([x,0.,0.])*lam
                V=np.array([np.sqrt(u-l/x**2),np.sqrt(l)/x,0.])/np.sqrt(lam)
                freq2.append(freq(.5*(V@V)-st.y(np.linalg.norm(X)),np.linalg.norm(np.cross(X,V))**2))
            raw=np.array(freq2)
            measured=(lam**1.5*raw-base)/eps
            local.append(max(abs(measured-slope)))
            if eps<2.e-4:
                errors.append(abs(weights@np.cos(.8*measured)-target))
                wrong.append(abs(weights@np.cos(.8*(raw-base)/eps)-target))
        assert local[1]<.25*local[0] and local[1]<.002
    print('k %.2f slope %.4g angle spread %.4g loss %.5g error %.3g omit clock %.4g'%(
        k,min(slopes),max(spread),min(loss),max(errors),max(wrong)))
    assert max(errors)<.002 and min(loss)>.05 and max(wrong)>.21 and max(spread)>.1
for k in [1.1,1.5,2.5,3.3]:trial(k)
print('PASS mass preserving dilation and finite phase loss, rescaling the particle without the clock fails')
