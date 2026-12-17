"""Rational arithmetic for the limiting exponent inequalities in the inward proof."""
from fractions import Fraction as F
def margins(m,M,Lam,band=10):
    h=F(1,100*M)
    length=F(1,2)+h
    rsmall,rbig=F(3,2)+3*h,F(3,2)+2*h
    delta1=F(3,2)+4*h
    width=F(3,2)+band*h
    goal=F(1,2)+h/3
    return {
        'detuning':rsmall-rbig, 'arc':delta1-rsmall, 'band':width-delta1,
        'small part':(rbig-length)/2-goal,
        'time anchoring':F(3,4)-3*h/2-goal,
        'high trace':F(3,5)-goal, 'edge cut':rbig-1+F(1,m)-length,
        'width versus Taylor':min(F(1,2),F(1,m)/2)-20*h,
        'time':3-delta1-goal, 'source':F(1,2)-delta1+Lam/2+width/2-goal,
        'freeze':min(F(1,16),10*h)-2*h, 'residual':F(1,4)+h/4-F(1,16),
        'pole':F(1,4)+h/4-2*h, 'weight':1-F(101,1100)-F(9,10),
    }
for M in (2,4,6,16,64,128,512):
    store=[]
    for m in range(2,M+1,2):
        for L in [F(3,2),F(7,4),F(2),F(5,2)]:
            a=margins(m,M,L)
            store.extend(a.values())
            assert min(a.values())>0
    c=margins(M,M,F(3,2),band=8)['source']
    d=margins(M,M,F(149,100))['source']
    print('M %3d  least positive %.4e  wider control %.4e  thinner density control %.4e'%(
        M,min(store),c,d))
    assert c<0 and d<0
print('PASS scale inequalities, wider window and lower exponent lose the source margin')
