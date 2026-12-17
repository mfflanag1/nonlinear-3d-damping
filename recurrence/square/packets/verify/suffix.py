"""A nonautonomous volume-preserving flow with a stationary mean.
Integrate the ordered triangle directly and by restarted blocks.
The work is a time derivative, so a long suffix telescopes exactly."""
import numpy as np

def model(n,spin):
    # Leaves are material labels on a torus. Rotation frequency depends
    # on the leaf. Stationary data are invariant under the unforced flow.
    t=(np.arange(n)+.5)/n
    H=1.+.4*np.cos(7*t)
    th=2*np.pi*(np.arange(48)+.15)/48
    x,p=np.meshgrid(th,th,indexing='ij')
    X=x.ravel().copy(); P=p.ravel().copy()
    energy=lambda P: np.cos(P)
    mean=lambda P: np.sin(2*P)+.4*np.sin(P)
    e0=energy(P)
    D=[np.zeros_like(P)]
    labels=[]
    st=[]
    input0=[]
    for u,h in zip(t,H):
        X+=spin*(1.+.2*np.sin(P))/n
        labels.append(mean(P))
        st.append(h)
        input0.append(h*(np.cos(X)*np.sin(P)+.4*np.cos(X+u))/n)
        P+=.2*h*(np.sin(X)+.4*np.cos(7*u)*np.sin(2*X+.1))/n
        D.append(energy(P)-e0)
    return np.array(D),np.array(labels),np.array(st)/n,np.array(input0)

def check(n,spin):
    D,L,A,B=model(n,spin)
    work=np.diff(D,axis=0)
    # The mean frozen at the second kick has a nonzero same-kick
    # pairing in this discrete model. Keep it on both sides.
    direct=np.mean(np.sum((np.cumsum(A[:,None]*L,axis=0)-L*np.cumsum(A)[:,None])*work,axis=0))
    suffix=D[-1]-D[1:-1]
    predicted=-np.mean(np.sum(np.cumsum(A)[:-1,None]*np.diff(L,axis=0)*suffix,axis=0))
    assert abs(predicted-direct)<1.e-14 and abs(direct)>1.e-7
    assert abs(direct+predicted)>1.e-7
    full=np.mean(np.sum(np.cumsum(B,axis=0)*work,axis=0))
    assert abs(full)>1.e-6
    def triangle(l,u):
        if u==l+1:
            return B[l]*work[l]
        m=(l+u)//2
        return triangle(l,m)+triangle(m,u)+B[l:m].sum(axis=0)*(D[u]-D[m])
    errors=[]
    for blocks in [1,3,11,53]:
        total=0.
        for I in np.array_split(np.arange(n),blocks):
            l,u=I[0],I[-1]+1
            total+=np.mean(triangle(l,u)+B[l:u].sum(axis=0)*(D[-1]-D[u]))
        errors.append(abs(total-full))
    bad=np.linalg.norm(abs(work).sum(axis=0))/np.linalg.norm(D[-1])
    print("spin %3d mean %.4g block error %.1e absolute-work loss %.2f"%(spin,direct,max(errors),bad))
    assert max(errors)<1e-13 and bad>4
    return bad
loss=[check(384,k) for k in [20,50,100]]
assert loss[-1]>2*loss[0]
print("PASS stationary summation by parts, dyadic triangles and true suffix on a kicked torus")
