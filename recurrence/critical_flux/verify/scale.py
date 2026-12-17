"""Exact exponent accounting at the near, middle and long time scales."""
from fractions import Fraction as F
for rho in (F(1,9),F(1,12),F(1,100),F(1,1000)):
    # Exponents in d, multiplying powers means adding these numbers.
    sig=rho/5
    N=F(-2)
    D=2-sig
    m=-F(2,3)+rho
    M=-1-rho
    # Count off-diagonal time coincidences separately.
    diagonal=N+m+1-1
    pairs=N+2*m+1+1-1
    assert min(diagonal,pairs)==N+m
    cost=m-N-2+D+min(diagonal,pairs)/2
    long=M-N-F(3,2)+N/2+D
    error=-2-N+N/2+D+M+1
    far=-(M+1)
    # Mistakenly estimating the angular test just by the r-minimum
    # loses a factor d^(-1/2) in this comparison.
    naive=cost-F(1,2)
    variation=(1+m)+(m-1)
    assert cost==3*rho/2-sig and long==F(1,2)-rho-sig
    assert error==1-rho-sig and far==rho
    assert min(cost,long,error,far)>0 and naive<0
    assert variation<-1
    print("rho",rho,"sigma",sig,"near",cost,"linear",long,
          "angle",error,"far-square",far,"variation-N",-variation/2,"naive",naive)
for eps in (F(1,2),F(1,7),F(1,64)):
    Delta=-1+eps/4
    err1=Delta+1-eps
    err2=F(1,2)+2*Delta+F(3,2)-eps
    squeezed=-1-Delta
    assert max(err1,err2,squeezed)<0
    assert F(1,2)+2*Delta+F(3,2)>0
    print("curvature margin",eps,"amplitude",err1,"phase",err2,"cell term",squeezed)
print("PASS exact powers for the direct estimate, velocity test and curvature costs")
