#include "speed.h"
typedef struct {B z[NCOL],im[NCOL],mode,pull,r,y,wt;} Node;
static Node *nodes;
static int npts;
#include "domains.h"
static B locate(B u){
    if(arb_equal(u,one))return zero;
    B a=zero,b=root(SM);
    for(int j=0;j<102;j++){
        B m=mid(half(plus(a,b)));int tmp=used;
        if(arb_gt(dep(square(m)),u))a=m;else b=m;
        used=tmp;
    }
    B radius=d("1e-28");a=minus(a,radius);b=plus(b,radius);
    CHECK(arb_gt(dep(square(a)),u));
    CHECK(arb_lt(dep(square(b)),u));return hull(a,b);
}
static void addpoint(B r,B wt){
    CHECK(npts<20000);
    Node *p=nodes+npts++;arb_set(p->r,r);arb_set(p->wt,wt);
    arb_set(p->y,dep(square(r)));
}
static void panel(int k,int j,B a,B b,int depth){
    CHECK(depth<18);
    int top=used;
    int ok=admissible(k,j,a,b,frac(7,2));used=top;
    if(!ok){
        B m=half(plus(a,b));
        panel(k,j,a,m,depth+1);panel(k,j,m,b,depth+1);
    }else{
        B width=minus(b,a),len=minus(radii[k],radii[k-1]);
        for(int q=0;q<rrule.n;q++){
            int u=used;B t=plus(a,times(width,rrule.v[q]));
            B jac=times(width,times(len,special(k,j)?t:half(one)));
            addpoint(mapped(k,j,t),times(jac,rrule.w[q]));used=u;
        }
    }
    used=top;
}
static void getgrid(int n){
    nodes=flint_calloc(20000,sizeof(Node));npts=0;
    B all=_arb_vec_init(20000*(2*NCOL+5));
    for(int i=0;i<20000;i++){
        Node *p=nodes+i;
        for(int k=0;k<NCOL;k++){p->z[k]=all++;p->im[k]=all++;}
        p->mode=all++;p->pull=all++;p->r=all++;p->y=all++;p->wt=all++;
    }
    gauss(&rrule,n);
    B pts[]={one,d(".75"),d(".55"),d(".35"),d(".29"),cutval,d(".25"),d(".15"),d(".05"),d(".015"),zero};
    for(int i=0;i<11;i++){cuts[i]=pts[i];radii[i]=locate(pts[i]);}
    gt(radii[10],"5.355275458");lt(radii[10],"5.355275460");
    CHECK(arb_lt(upper(square(radii[10])),lower(last)));
    for(int k=1;k<11;k++)for(int j=0;j<2;j++)panel(k,j,zero,one,0);
    CHECK(npts<=90*n);
}
static void contribute(int k){
    angular_prep();if(pole)fixedinit();int seg=NU*NZ;
    /* Keep the nominal interpolation map. Only the top integration
       interval ends at the monotone model's central depth. */
    B upper_energy=k==6?dep(zero):u2;
    if(k==6){
        lt(absb(minus(upper_energy,one)),"1.2e-14");
        lt(absb(econ(upper_energy)),"1.00000000001");
    }
    B norm=_arb_vec_init(3*seg),pv0=norm+seg,im=pv0+seg;
    for(int i=0;i<npts;i++){
        int old=used;Node *p=nodes+i;
        B y=p->y;if(arb_lt(y,u1))continue;
        CHECK(arb_gt(y,u1));
        if(k==6)CHECK(arb_le(y,upper_energy));
        B s=square(p->r),x=minus(divide(times(k0,s),plus(one,divide(s,Sl))),one);
        B vec=basisvec(x,N);
        kernel(s,y,upper_energy,norm,pv0,im);
        addto(p->mode,scale(15,project(vec,Z,norm)));
        if(k==0)arb_set(p->pull,boundary(s,y,vec));
        for(int j=0;j<NCOL;j++){
            addto(p->z[j],scale(15,project(vec,col[j],pole?pv0:norm)));
            if(pole)addto(p->im[j],scale(15,project(vec,col[j],im)));
        }
        used=old;
    }
    _arb_vec_clear(norm,3*seg);
}
static void assemble(void){
    B H=integer(0),DH=integer(0),R=integer(0),dist=integer(0),pull=integer(0),norm=integer(0);
    B G[LOW][LOW],D[LOW][LOW];for(int j=0;j<LOW;j++)for(int i=0;i<LOW;i++)G[j][i]=D[j][i]=NULL;
    for(int j=0;j<LOW;j++)for(int i=0;i<LOW;i++){G[j][i]=integer(0);D[j][i]=integer(0);}
    for(int i=0;i<npts;i++){
        int old=used;Node *p=nodes+i;
        B s=square(p->r),w=times(p->wt,square(s)),h=seedfun(s,NULL);
        B a[NCOL];fieldrows(s,a);
        madd(H,w,square(h));madd(DH,w,square(minus(p->mode,h)));madd(pull,w,square(p->pull));
        B re=minus(plus(minus(a[LOW],p->z[LOW]),p->im[LOW+1]),plus(p->z[LOW+2],p->pull));
        B im=minus(minus(a[LOW+1],p->z[LOW+1]),plus(p->im[LOW],p->im[LOW+2]));
        madd(R,w,plus(square(re),square(im)));
        for(int j=0;j<2;j++){
            B z=eval(cheb84[j],84,minus(divide(scale(2,s),last),one));
            madd(dist,w,square(minus(z,a[LOW+j])));madd(norm,w,square(z));
        }
        for(int j=0;j<LOW;j++)for(int k=0;k<LOW;k++){
            madd(G[j][k],w,times(p->z[j],a[k]));
            madd(D[j][k],w,times(p->z[j],p->z[k]));
        }
        used=old;
    }
    B fro=integer(0),tail=integer(0);
    for(int j=0;j<LOW;j++)for(int k=0;k<LOW;k++){addto(fro,square(G[j][k]));if(j==k)addto(tail,D[j][k]);}
    lt(absb(minus(H,one)),"1e-10");lt(DH,"1e-21");lt(pull,"32");
    lt(R,".00036");lt(dist,".00036");lt(norm,"8.17");
    lt(minus(tail,fro),".00385");
    /* Positive pivots for .70 I minus the symmetric compression. */
    for(int i=0;i<LOW;i++)for(int j=i;j<LOW;j++)
        D[i][j]=minus(i==j?d(".70"):zero,half(plus(G[i][j],G[j][i])));
    for(int i=0;i<LOW;i++){
        CHECK(arb_is_positive(D[i][i]));
        for(int j=i+1;j<LOW;j++)for(int h=j;h<LOW;h++)
            D[j][h]=minus(D[j][h],divide(times(D[i][j],D[i][h]),D[i][i]));
    }
    _arb_vec_clear(nodes[0].z[0],20000*(2*NCOL+5));flint_free(nodes);
}
