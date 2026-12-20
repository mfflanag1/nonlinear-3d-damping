/* Scalar radial background, independent of the choice of velocity box. */
#include "disks.h"
#include <flint/arb_mat.h>
#define PR 144
#define RA 640
#define MAXT 1024
static B Yc[PR],Qc[PR],Dc[PR],Hc[PR],SM,ceiling;
static B cs(int i,int n){B x=slot();arb_cos_pi(x,frac(2*i+1,2*n),BITS);return x;}
static void cosine_transform(B *p,int n,int keep){
    int m=used; B a[MAXT];CHECK(n<=MAXT);
    for(int i=0;i<n;i++)a[i]=integer(0);
    for(int i=0;i<n;i++){
        int b=used;B x=cs(i,n),q=one,r=x,z=times(frac(2,n),p[i]);
        addto(a[0],half(z));madd(a[1],z,x);
        for(int j=2;j<n;j++){B w=minus(scale(2,times(x,r)),q);q=r;r=w;madd(a[j],w,z);}
        used=b;
    }
    for(int i=0;i<n;i++){if(keep)arb_set(p[i],a[i]);else arb_get_mid_arb(p[i],a[i]);}used=m;
}
static void dct(B *p,int n){cosine_transform(p,n,0);}
static B mx[64];
static void resetmx(void){for(int i=0;i<64;i++)mx[i]=integer(0);}
static void note(int i,B x){B z=upper(absb(x));if(arb_gt(z,mx[i]))arb_set(mx[i],z);}
static void lt(B x,const char *lim){if(!arb_lt(x,d(lim))){show(lim,x);CHECK(0);}}
static void gt(B x,const char *lim){if(!arb_gt(x,d(lim))){show(lim,x);CHECK(0);}}
static B eval(B *c,int n,B x){
    B ret=slot();int m=used;
    B t=mid(x),err=integer(0),D=integer(0),a=zero,b=zero,z=scale(2,t);
    for(int j=n-1;j>0;j--){
        B w=plus(minus(c[j],b),times(z,a));b=a;a=mid(w);
        arb_add_error(err,minus(w,a));madd(D,integer(j*j),absb(c[j]));
    }
    B v=positive_part(minus(absb(t),one));
    lt(v,"1e-17");
    arb_set(ret,add_error(plus(minus(c[0],b),times(t,a)),scale(2,plus(err,times(minus(x,t),D)))));
    used=m;return ret;
}
static B sx(B s){return minus(divide(scale(2,s),SM),one);}
static B xs(B x){return times(SM,half(plus(one,x)));}
static void profiles(void){
    SM=d("28.6789755");ceiling=square(frac(END,SCALE));
    for(int j=0;j<PR;j++){
        Yc[j]=slot();Qc[j]=slot();Dc[j]=slot();Hc[j]=slot();
        int m=used;B q,s=xs(cs(j,PR)),y=depth(s,&q);arb_set(Qc[j],q);
        arb_set(Yc[j],y);arb_set(Dc[j],times(square(y),root(y)));
        used=m;
    }
    dct(Yc,PR);dct(Qc,PR);dct(Dc,PR);
}
static void profile_check(void){
    int old=used;resetmx();
    for(int j=0;j<nbg;j++)for(int i=0;i<600;i++){
        int m=used;Disk *p=bg+j;
        B t=half(plus(one,cs(i,600))),r=plus(p->a,times(t,p->L)),s=square(r),x=sx(s);
        B v=value(p->v,t),y=value(p->y,t);
        B q=neg(divide(v,r)),rho=times(square(y),root(y));
        note(0,minus(y,eval(Yc,PR,x)));note(1,minus(q,eval(Qc,PR,x)));
        note(2,minus(rho,eval(Dc,PR,x)));used=m;
    }
    lt(mx[0],"4e-20");lt(mx[1],"2e-17");lt(mx[2],"3e-13");
    used=old;
}
