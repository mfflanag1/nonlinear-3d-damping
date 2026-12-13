"""Follow the original period and the two signed levels up to both events."""
from star_cubic import data,level,np,brentq
A=.022
B=.175
for p,h in ((60,1),(120,4),(400,7)):
    entrance=[level(B,B,p,m) for m in (-2*h,0,2*h)]
    exit_values=[level(A,A,p,m) for m in (-2*h,0,2*h)]
    assert np.all(np.diff(entrance+exit_values)>0)
    for end,sig in (('A',exit_values[0]),('B',entrance[2])):
        L=2*np.pi*p/sig
        b0=brentq(lambda b:data(0.,b)[0]-L,1.e-5,.5)
        circ=[]
        excess=[]
        for m in (-2*h,0,2*h):
            c=brentq(lambda x:level(x,x,p,m)-sig,.001,.25)
            circ.append(c)
            def eq(a,b):
                T,H,j=data(a,b)
                return T-m/sig*j*H-L
            turns=[]
            for r in np.linspace(0,np.sqrt(c),80):
                a=r*r
                b=brentq(lambda z:eq(a,z),.004,.5)
                turns.append(b)
                assert a<b+1.e-11
                assert abs(level(a,b,p,m)/sig-1)<1.e-11
                d=1.e-6*b
                assert (eq(a,b+d)-eq(a,b-d))/(2*d)>.5
            assert abs(turns[-1]-c)<1.e-10 and abs(turns[0]-b0)<1.e-10
            excess.append(max(turns)-b0)
        assert np.all(np.diff(circ)>0)
        if end=='A':
            assert abs(circ[0]-A)<1.e-11 and circ[2]<B and b0<B
        else:
            assert abs(circ[2]-B)<1.e-11 and circ[0]>A and b0>B
        print('%s p %d h %d root %.7f diagonal %.7f %.7f %.7f max overrun %.8f'%(
                 end,p,h,b0,*circ,max(excess)))
print('PASS both events, diagonal ordering, shared radial root and partner access.')
