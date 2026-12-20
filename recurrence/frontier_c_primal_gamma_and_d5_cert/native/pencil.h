#include "curve.h"
#include "proj.h"
#define NL0 12
#define NN 96
#define NE 54
#define NM 55
#define SZ (NE*NM)
#define M arb_mat_entry
typedef struct { B s,y,q,rho,h,hs,x,t[NN],v[NN],a[NN],ax; } Pt;
static int N,NU,NZ,pole;
static B S,Sl,Su,k0,lo,hi,lm,u1,u2,mu,du;
#define NCOL 13
#define LOW 10
static B Z,col[NCOL],fe[NL0]; 
#include "fields.h"
static B cosnode(int i,int n){return cs(i,n);}
static void curve_init(void){
    for(int i=0;i<NL0;i++)fe[i]=d(level_coeff[i]);
}
static B level(B l){return cheb(minus(times(frac(2,3),l),one),fe,NL0);}
static B dot(B *f,B g,int n){
    B z=integer(0);for(int j=0;j<n;j++)madd(z,f[j],g+j);
    return z;
}
static B ck(B *a,int n,B x,B *der){
    B b[MAXT+2];b[n]=b[n-1]=zero;
    for(int i=n-2;i>=0;i--)b[i]=plus(b[i+2],scale(2*(i+1),a[i+1]));
    b[0]=half(b[0]);
    *der=eval(b,n-1,x);return eval(a,n,x);
}
static void point(Pt *p,B x){
    B g=k0,t=p->ax=minus(one,divide(plus(one,x),times(Sl,g)));
    B s=p->s=divide(plus(one,x),times(t,g)),v0=sx(s);p->x=x;
    p->q=eval(Qc,PR,v0);p->y=eval(Yc,PR,v0);p->rho=eval(Dc,PR,v0);
    p->h=seedfun(s,&p->hs);
    B xp=times(g,square(t)),xx=scale(-2,divide(times(xp,t),Sl));
    B *T=p->t,*v=p->v,*a=p->a;
    T[0]=one;v[0]=a[0]=zero;T[1]=x;v[1]=xp;a[1]=xx;
    for(int j=1;j<N-1;j++){
        T[j+1]=slot();v[j+1]=slot();a[j+1]=slot();int m=used;
        arb_set(T[j+1],minus(scale(2,times(x,T[j])),T[j-1]));
        arb_set(v[j+1],minus(scale(2,plus(times(xp,T[j]),times(x,v[j]))),v[j-1]));
        arb_set(a[j+1],minus(scale(2,plus(times(xx,T[j]),plus(scale(2,times(xp,v[j])),times(x,a[j])))),a[j-1]));
        used=m;
    }
}
static B es(B x){B b=plus(mu,times(du,x));return pole?b:divide(minus(one,b),times(Su,b));}
static B ell(B x){return times(lm,plus(x,one));}
static void tr(B p,int n,int stride){
    B a[MAXT];for(int j=0;j<n;j++)a[j]=p+stride*j; dct(a,n);
}
static B at(B p,int i,int j){return p+N*(i*NU+j);}
typedef struct{const char *a,*b,*s,*l;int map,n,u,h;} Box;
static const Box boxes[]={
 {"0",".015","28.6789755","5.55",30,56,18,26},
 {".015",".05","27.2","5.4",25,49,20,22},
 {".05",".15","24","4.9",20,46,26,26},
 {".15",".35","17","3.7",14,38,34,24},
 {".35",".55","8","1.9",14,32,25,20},
 {".55",".75","5",".85",14,32,26,22},
 {".75","1","5",".85",14,30,34,24}};
static void params(int k){
    const Box *b=boxes+k;pole=k==3;
    u1=d(b->a);u2=d(b->b);S=d(b->s);lm=half(d(b->l));Sl=integer(b->map);Su=integer(14);
    k0=plus(divide(integer(2),S),divide(integer(2),Sl));
    lo=divide(one,plus(one,times(u2,Su)));hi=divide(one,plus(one,times(u1,Su)));
    mu=half(plus(lo,hi));du=half(minus(hi,lo));N=b->n;NU=b->u;NZ=b->h;
    if(pole){mu=d(".25");du=d(".1");}
    CHECK(N<=NN&&NU+4<NE&&NZ+NL0+1<NM);
}
/* Fits are candidates only. The validation below always uses the
   rounded coefficients of the complete radial and invariant series. */
#define PF 38
#define PL 20
static B pol[PL][PF],eig[PL];
static void eigenfit(void){
    Pt p[PF];N=PF;
    for(int i=0;i<PF;i++)point(&p[i],cs(i,PF));
    arb_mat_t A,f; arb_mat_init(A,PF,PF);arb_mat_init(f,PF,1);
    B b[PL];
    for(int k=0;k<PL;k++){
        for(int h=0;h<PF;h++)pol[k][h]=integer(h<2);
        eig[k]=slot(); int m=used;
        B l=ell(cs(k,PL)),u=mid(level(l));
        for(int it=0;it<5;it++){
            for(int i=0;i<PF;i++){
                int t=used;Pt *r=p+i;
                B v=scale(2,minus(r->y,u)),y=minus(v,times(r->s,r->q)),g=minus(times(r->s,v),l);
                B q=minus(plus(r->q,r->rho),scale(4,bet)),col=integer(0),rhs=integer(0);
                for(int j=0;j<PF;j++){
                    B z=minus(times(q,r->t[j]),plus(scale(6,times(y,r->v[j])),scale(4,times(g,r->a[j]))));
                    if(j)arb_set(M(A,i,j),z);
                    madd(rhs,pol[k][j],z);
                    madd(col,pol[k][j],plus(scale(12,r->v[j]),scale(8,times(r->s,r->a[j]))));
                }
                arb_set(M(A,i,0),col);arb_neg(M(f,i,0),rhs);used=t;
            }
            CHECK(arb_mat_approx_solve(f,A,f,BITS));
            for(int j=1;j<PF;j++)arb_get_mid_arb(pol[k][j],plus(pol[k][j],M(f,j,0)));
            u=mid(plus(u,M(f,0,0)));
        }
        arb_set(eig[k],u);used=m;
    }
    arb_mat_clear(A);arb_mat_clear(f);
    dct(eig,PL);
    for(int h=0;h<PF;h++){
        for(int i=0;i<PL;i++)b[i]=pol[i][h];
        dct(b,PL);
    }
}
static void fit(void){
    if(pole)eigenfit();
    int n=N*NU*NZ;
    Z=_arb_vec_init(n);
    for(int j=0;j<NCOL;j++)col[j]=_arb_vec_init(n);
    Pt p[NN];B g[NN][NCOL];
    for(int i=0;i<N;i++){point(p+i,cs(i,N));fieldrows(p[i].s,g[i]);}
    arb_mat_t A,rhs,src;
    arb_mat_init(A,N,N);arb_mat_init(rhs,N,NCOL);arb_mat_init(src,N,1);
    for(int m=0;m<NZ;m++){
        int top=used;
        B l=ell(cs(m,NZ));
        for(int step=0;step<2;step++){
            for(int k=0;k<NU;k++){
                int old=used;
                B x=cs(k,NU),u=es(x),dl=pole?minus(u,cheb(cs(m,NZ),eig,PL)):one;
                B z[NN],dz[NN];
                if(step){
                    B v[NE],dv[NE];
                    v[0]=one;v[1]=x;dv[0]=zero;dv[1]=pole?integer(10):neg(divide(times(Su,square(plus(mu,times(du,x)))),du));
                    for(int j=2;j<NU;j++){
                        v[j]=minus(scale(2,times(x,v[j-1])),v[j-2]);
                        dv[j]=minus(scale(2,plus(times(x,dv[j-1]),times(dv[1],v[j-1]))),dv[j-2]);
                    }
                    for(int j=0;j<N;j++){
                        z[j]=integer(0);dz[j]=integer(0);
                        for(int i=0;i<NU;i++){madd(z[j],v[i],at(Z,m,i)+j);madd(dz[j],dv[i],at(Z,m,i)+j);}
                    }
                }
                for(int i=0;i<N;i++){
                    int tmp=used;Pt *r=p+i;
                    B vv=scale(2,minus(r->y,u)),t=minus(vv,times(r->s,r->q)),h=minus(times(r->s,vv),l);
                    B c=minus(plus(r->q,r->rho),scale(step?4:1,bet));
                    for(int j=0;j<N;j++)arb_set(M(A,i,j),minus(times(c,r->t[j]),plus(scale(6,times(t,r->v[j])),scale(4,times(h,r->a[j])))));
                    if(!step)arb_set(M(src,i,0),r->h);
                    else{
                        B terms[4]={integer(0),integer(0),integer(0),integer(0)};
                        for(int j=0;j<N;j++)for(int a=0;a<4;a++)madd(terms[a],a>=2?dz[j]:z[j],(a&1)?r->v[j]:r->t[j]);
                        B q=times(r->hs,minus(times(h,terms[2]),times(r->s,terms[0])));
                        madd(q,r->h,minus(plus(scale(2,times(t,terms[2])),scale(3,times(h,terms[3]))),plus(scale(3,terms[0]),scale(5,times(r->s,terms[1])))));
                        g[i][NCOL-1]=q;
                        for(int j=0;j<NCOL;j++)arb_set(M(rhs,i,j),times(dl,g[i][j]));
                    }
                    used=tmp;
                }
                if(!step){
                    CHECK(arb_mat_approx_solve(src,A,src,BITS));
                    for(int i=0;i<N;i++)arb_get_mid_arb(at(Z,m,k)+i,M(src,i,0));
                }else{
                    CHECK(arb_mat_approx_solve(rhs,A,rhs,BITS));
                    for(int j=0;j<NCOL;j++)for(int i=0;i<N;i++)arb_get_mid_arb(at(col[j],m,k)+i,M(rhs,i,j));
                }
                used=old;
            }
            for(int i=0;i<N;i++){
                if(!step)tr(at(Z,m,0)+i,NU,N);
                else for(int j=0;j<NCOL;j++)tr(at(col[j],m,0)+i,NU,N);
            }
        }
        used=top;
    }
    for(int i=0;i<N*NU;i++){
        tr(Z+i,NZ,N*NU);
        for(int j=0;j<NCOL;j++)tr(col[j]+i,NZ,N*NU);
    }
    arb_mat_clear(A);arb_mat_clear(src);arb_mat_clear(rhs);
}
static void clearfit(void){
    _arb_vec_clear(Z,N*NU*NZ);
    for(int j=0;j<NCOL;j++)_arb_vec_clear(col[j],N*NU*NZ);
}
