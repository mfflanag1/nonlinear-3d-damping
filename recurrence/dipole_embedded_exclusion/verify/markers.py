"""Enclose all three exceptional frequencies independently of the frequency ledger."""
from profile_arb import Profile, ctx, B, check


def enclose(k):
    profile=Profile(k)
    q=6 if k==150 else 7
    n=8192
    # Upper bounds on the first four s derivatives of y_+^q.
    m=[B(1)]
    for j in range(1,5):
        m.append(m[-1]*(q+j-1)/3)
    size=24*m[1]+156*100*m[2]+112*100**2*m[3]+16*100**3*m[4]
    error=10*size/(180*n**4)
    # Both endpoints are zero. Use y_+ even when a ball contains zero.
    total=B(0)
    for j in range(1,10*n):
        x=B(j)/n
        y=profile.y(x)
        if y<0:break
        yy=max(B(0),y.lower()).union(max(B(0),y.upper()))
        total+=(2+2*(j%2))*x*x*yy**q
    t2=total/(3*n)+B(0,error.upper())
    p=profile.A(profile.R)
    root=(t2/(3*profile.R**3*p)).sqrt()
    circ=profile.A(profile.C).sqrt()
    check(root.rad()<B("1e-8") and p.sqrt()<circ<root and root<B(".31"),"markers")
    z=B(".30707254516550336" if k==150 else ".2915129144270257")
    check(abs(root-z)<B("1e-8"),"continuous-profile sample")
    print("k",k,"bits",ctx.prec,"omega_c",p.sqrt(),"circular edge",circ,"translation pairing zero",root,"t squared",t2, flush=True)


if __name__=="__main__":
    for k in [150,200]:enclose(k)
