#include "residual.h"
#define POINTS 400
typedef struct{int n; B v[POINTS],w[POINTS];} GL;
static GL rrule,prule,zrule,poles;
static void gauss(GL *g,int n){
    g->n=n;CHECK(n<=POINTS);
    for(int j=0;j<n;j++){
        B v=slot(),w=slot();arb_hypgeom_legendre_p_ui_root(v,w,n,j,BITS);
        g->w[j]=half(w);g->v[j]=half(plus(one,v));
    }
}
static B cutval;
static void tbasis(B a[],int n,B x){
    a[0]=one;a[1]=x;
    for(int j=2;j<n;j++)a[j]=minus(scale(2,times(a[j-1],x)),a[j-2]);
}
static B polyf[NL0],mom[NM][NM];
static void angular_prep(void){
    for(int j=0;j<NZ;j++){
        mom[j][0]=frac((j&1)?-1:1,3);
        for(int h=0;h<j;h++)mom[j][h+1]=times(mom[j][h],frac(2*(h*h-j*j),(2*h+1)*(2*h+5)));
    }
    B p[NL0],q[NL0];
    for(int j=0;j<NL0;j++)p[j]=q[j]=polyf[j]=zero;
    p[0]=one;q[0]=integer(-1);q[1]=frac(2,3);
    for(int i=0;i<NL0;i++){
        B w[NL0];
        for(int j=0;j<NL0;j++){
            polyf[j]=plus(polyf[j],times(p[j],fe[i]));
            w[j]=minus(minus(j?times(frac(4,3),q[j-1]):zero,scale(2,q[j])),p[j]);
        }
        for(int j=0;j<NL0;j++){p[j]=q[j];q[j]=w[j];}
    }
}
static B poly_level(B x){
    B q=cloneb(polyf[NL0-1]);
    for(int i=NL0-2;i>=0;i--){arb_mul(q,q,x,BITS);addto(q,polyf[i]);}
    return q;
}
static B slope_l(B l){B b=integer(0),x=minus(times(frac(2,3),l),one),v=one,u=zero;for(int j=1;j<NL0;j++){madd(b,v,scale(j,fe[j]));B t=minus(scale(2,times(x,v)),u);u=v;v=t;}return times(frac(2,3),b);}
static B pole_location(B y,B k){
    B z=minus(y,cutval);
    for(int i=0;i<4;i++){
        B l=times(k,z),b=plus(one,times(k,slope_l(l)));
        z=mid(minus(z,divide(minus(plus(z,level(l)),y),b)));
    }
    B e=minus(plus(z,level(times(k,z))),y);
    lt(absb(times(k,z)),"5.9");lt(absb(e),"1e-6");return add_error(z,scale(3,e));
}
static B raylog(B p,B t){
    B v=root(t);return divide(logb(divide(plus(p,v),absb(minus(p,v)))),scale(2,v));
}
static B primitive(B a,B b,B t){
    B integral=times(minus(a,b),plus(t,times(frac(1,3),plus(plus(square(a),square(b)),times(a,b)))));
    if(arb_is_zero(a)&&arb_lt(absb(t),times(d(".001"),square(b)))){
        B w=slot();arb_sqrtpos(w,neg(t),BITS);
        B z=divide(t,square(b)),v=add_error(zero,d(".068"));
        for(int j=6;j>=0;j--)v=plus(frac(1,2*j+1),times(z,v));
        return plus(integral,minus(times(divide(square(t),b),v),times(half(pi),times(w,square(w)))));
    }
    if(arb_is_positive(t))return plus(integral,times(square(t),minus(raylog(b,t),raylog(a,t))));
    if(!(arb_is_zero(a)&&arb_is_negative(t))){show("a",a);show("t",t);CHECK(0);}
    B w=root(neg(t)),q=slot();arb_atan(q,divide(b,w),BITS);
    return minus(integral,times(times(neg(t),w),q));
}
/* The integrated functional is shared by all transport solutions.
   Rows are angular momentum coefficients, columns are energies. */
static B basisvec(B x,int n){
    B y=mid(x),t[NN],a=slot();used+=n-1;CHECK(used<CAP);
    tbasis(t,n,y);
    lt(absb(x),"1.000001");
    B e=scale(2,minus(x,y));
    for(int j=0;j<n;j++){arb_set(a+j,t[j]);if(j)arb_add_error(a+j,scale(j*j,e));}
    return a;
}
static B econ(B u){
    return divide(minus(pole?u:divide(one,plus(one,times(Su,u))),mu),du);
}
static void weight(B out,B x,B w,int n){
    /* T_j(x) by scalar recurrence. Round the argument only, with
       the derivative bound charged to each result. */
    int top=used;B y=mid(x),e=times(w,minus(x,y));
    lt(absb(x),"1.000001");
    B a=cloneb(w),b=times(w,y),c=slot();y=scale(2,y);
    addto(out,a);addto(out+1,b);arb_add_error(out+1,e);
    for(int j=2;j<n;j++){
        arb_mul(c,y,b,BITS);arb_sub(c,c,a,BITS);
        addto(out+j,c);arb_add_error(out+j,scale(2*j*j,e));
        B z=a;a=b;b=c;c=z;
    }
    used=top;
}
/* Short fixed-point branch for well separated pole terms.
   All point approximations are enclosed to two last places. */
typedef __int128 Wide;
_Static_assert((-1L>>1)==-1,"arithmetic right shift required");
_Static_assert(((Wide)-1>>60)==-1,"arithmetic shift required for prod60");
#define FX (1L<<60)
static long tofix(B a){
    int m=used;B t=slot();arb_mul_2exp_si(t,a,60);
    long x=rounded(mid(t),0);
    CHECK(arb_lt(absb(minus(t,integer(x))),integer(2)));
    used=m;return x;
}
static long prod60(long a,long b){return (long)(((Wide)a*b)>>60);}
static long ratio60(long a,long b){
    Wide t=((Wide)a*FX)/b;
    CHECK(t<LONG_MAX&&t>LONG_MIN);return (long)t;
}
static long fc[NL0];
static void fixedinit(void){
    for(int i=0;i<NL0;i++){
        B x=times(polyf[i],power(integer(4),i));
        if(i)lt(absb(x),".05");else lt(absb(x),".27");
        fc[i]=tofix(x);
    }
}
static long fv(long x){
    long v=fc[NL0-1];
    for(int i=NL0-2;i>=0;i--)v=fc[i]+prod60(x,v);
    return v;
}
static void plusfixed(B a,long i,B err){
    int m=used;B t=integer(i);arb_mul_2exp_si(t,t,-60);arb_add_error(t,err);addto(a,t);used=m;
}
static void kernel(B s,B y,B upper_energy,B normal,B pv0,B im){
    int mark=used;
    B a=root(positive_part(minus(y,upper_energy)));
    B b=root(minus(y,u1)),h=minus(b,a);
    int sub=pole&&arb_gt(y,d(".25")),ng=prule.n,nz=pole?poles.n:0;
    if(pole&&!sub)CHECK(arb_le(y,d(".25")));
    B aw=_arb_vec_init((ng+nz)*NZ),et=_arb_vec_init((ng+nz)*NU);
    B ww=_arb_vec_init((ng+nz)*NZ);
    B t[POINTS],wp[POINTS];
    long tt[POINTS],gwt[POINTS],yt=0;
    if(pole)yt=tofix(y);
    for(int i=0;i<ng;i++){
        B p=plus(a,times(h,prule.v[i]));
        t[i]=square(p);wp[i]=times(square(t[i]),times(h,prule.w[i]));
        int tmp=used;
        if(pole){lt(wp[i],".004");tt[i]=tofix(t[i]);gwt[i]=tofix(wp[i]);}
        B u=minus(y,t[i]),x=divide(scale(2,times(s,t[i])),lm);
        lt(absb(minus(x,one)),"1.000001");
        B r=mid(x),e=minus(x,r);
        _arb_vec_set(et+NU*i,basisvec(econ(u),NU),NU);
        for(int j=0;j<NZ;j++){
            B w=cloneb(mom[j][j]);
            for(int k=j-1;k>=0;k--){arb_mul(w,w,r,BITS);addto(w,mom[j][k]);}
            arb_add_error(w,scale(j*j,e));arb_mul(aw+NZ*i+j,w,wp[i],BITS);
        }
        used=tmp;
    }
    for(int j=0;j<NU;j++)for(int k=0;k<NZ;k++)
        arb_dot(normal+k*NU+j,NULL,0,aw+k,NZ,et+j,NU,ng,BITS);
    if(pole){
        _arb_vec_zero(aw,(ng+nz)*NZ);
        long sums[POINTS][NM]={{0}},nfast[POINTS]={0};
        for(int j=0;j<nz;j++){
            int tmp=used;
            B z=square(poles.v[j]),w=times(z,poles.w[j]),k=scale(2,times(s,minus(one,z)));
            B T=NULL,rest=NULL,den=NULL,arg=NULL;
            if(sub){
                T=pole_location(y,k);
                B l=times(k,T);
                arg=minus(divide(l,lm),one);
                den=plus(one,times(k,slope_l(l)));
                rest=primitive(a,b,T);
                _arb_vec_set(et+NU*(ng+j),basisvec(econ(minus(y,T)),NU),NU);
            }
            lt(w,".02");long wh=tofix(w),kt=tofix(divide(k,integer(16))),rt=sub?tofix(T):0,sm=0,count=0;
            for(int i=0;i<ng;i++){
                long kl=4*prod60(kt,tt[i]);
                CHECK(kl>=-100&&kl<=(FX/100)*93);
                long delta=yt-tt[i]-fv(kl);
                if((delta>FX/1000||delta<-FX/1000)&&(!sub||rt-tt[i]>FX/1000||rt-tt[i]<-FX/1000)){
                    long h=ratio60(prod60(wh,gwt[i]),delta);
                    long x=ratio60(kl,37*(FX/80))-FX;
                    CHECK(x>=-FX-1000&&x<=FX+1000);
                    long *su=sums[i],a0=h,b0=prod60(h,x);
                    su[0]+=a0;su[1]+=b0;
                    for(int d=2;d<NZ;d++){
                        long v=2*prod60(x,b0)-a0;su[d]+=v;a0=b0;b0=v;
                    }
                    nfast[i]++;
                    if(sub){sm+=ratio60(gwt[i],rt-tt[i]);count++;}
                    continue;
                }
                int m=used;
                B l=times(k,t[i]),del=minus(minus(y,t[i]),poly_level(l));
                B wt=divide(times(w,wp[i]),del);
                weight(aw+NZ*i,minus(divide(l,lm),one),wt,NZ);
                if(sub)arb_sub(rest,rest,divide(wp[i],minus(T,t[i])),BITS);
                used=m;
            }
            if(sub){
                plusfixed(rest,-sm,times(integer(count),d("3e-13")));
                /* The pole can move to negative squared speed. */
                lt(absb(arg),"1.36");
                B g=divide(w,den),v=times(g,rest),u=slot();
                arb_sqrtpos(u,T,BITS);u=times(times(g,half(pi)),times(u,square(u)));
                B f[NM];tbasis(f,NZ,mid(arg));B e=minus(arg,mid(arg)),factor=one;
                for(int k=0;k<NZ;k++){
                    B val=add_error(f[k],scale(k*k,times(e,factor)));
                    arb_mul(aw+NZ*(ng+j)+k,val,v,BITS);
                    arb_mul(ww+NZ*(ng+j)+k,val,u,BITS);
                    factor=times(factor,d("2.29"));
                }
            }
            used=tmp;
        }
        for(int i=0;i<ng;i++){
            B err=times(integer(nfast[i]),d("4e-14"));
            for(int k=0;k<NZ;k++)plusfixed(aw+NZ*i+k,sums[i][k],err);
        }
        for(int j=0;j<NU;j++)for(int k=0;k<NZ;k++){
            arb_dot(pv0+k*NU+j,NULL,0,aw+k,NZ,et+j,NU,ng+nz,BITS);
            arb_dot(im+k*NU+j,NULL,0,ww+ng*NZ+k,NZ,et+ng*NU+j,NU,nz,BITS);
        }
    }
    _arb_vec_clear(aw,(ng+nz)*NZ);_arb_vec_clear(ww,(ng+nz)*NZ);_arb_vec_clear(et,(ng+nz)*NU);
    used=mark;
}
static B project(B vec,B A,B normal){
    B result=slot();int tmp=used;B v=slot();used+=NU*NZ-1;CHECK(used<CAP);
    for(int j=0;j<NU*NZ;j++)arb_dot(v+j,NULL,0,A+N*j,1,vec,1,N,BITS);
    arb_dot(result,NULL,0,v,1,normal,1,NU*NZ,BITS);
    used=tmp;return result;
}
static B boundary(B s,B y,B vec){
    B val=slot();int keep=used;
    B dvec=slot();used+=N-1;CHECK(used<CAP);
    B x=minus(divide(times(k0,s),plus(one,divide(s,Sl))),one);
    B rate=divide(k0,square(plus(one,divide(s,Sl))));
    arb_zero(dvec);arb_set(dvec+1,rate);
    for(int j=2;j<N;j++)arb_set(dvec+j,minus(scale(2,plus(times(x,dvec+j-1),times(rate,vec+j-1))),dvec+j-2));
    B q=eval(Qc,48,sx(s)),f=minus(scale(2,y),times(s,q)),e=basisvec(econ(zero),NU);
    B G[NM],D[NM];
    for(int i=0;i<NZ;i++){
        B a=G[i]=integer(0),b=D[i]=integer(0),z=slot();
        for(int j=0;j<NU;j++){
            arb_dot(z,NULL,0,at(Z,i,j),1,vec,1,N,BITS);madd(a,z,e+j);
            arb_dot(z,NULL,0,at(Z,i,j),1,dvec,1,N,BITS);madd(b,z,e+j);
        }
    }
    B sum=integer(0);
    for(int i=0;i<zrule.n;i++){
        int tmp=used;
        B z=square(zrule.v[i]),l=scale(2,times(times(s,y),minus(one,z)));
        B j=minus(divide(l,lm),one);
        B g=eval(G,NZ,j),dg=plus(times(f,g),scale(4,times(times(z,times(s,y)),eval(D,NZ,j))));
        madd(sum,times(z,zrule.w[i]),times(g,dg));
        used=tmp;
    }
    arb_set(val,times(times(frac(15,4),times(y,root(y))),sum));used=keep;return val;
}
