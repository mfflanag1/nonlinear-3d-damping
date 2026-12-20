#include "orbits.h"
#include "slopes.h"
#ifndef MESH
#define MESH 32
#endif
#ifndef QDENS
#define QDENS 64
#endif
#ifndef ANG
#define ANG 128
#endif
#define STEPA (ONE/MESH)
#define STEPQ (ONE/QDENS)
#define CAPQ (SIDE*QDENS)
static long weight[CAPQ];
static I zsin[CAPQ],bsin[CAPQ];
static long weight_bound(long a,long b,long q,long r){
    long h=sqlo(a)+sqlo(q),j=sqhi(a)+sqhi(r);
    long v=ONE;
    if(q)v=du(b,isqrt(sqlo(b)+sqlo(q)));
    long u=isqrt(dl(h,j));
    return up(v,ONE-u);
}
static long remaining(int count){
    long xy=0,yy=0;
    for(int i=0;i<count;i++){
        long x=(bsin[i].l+bsin[i].h)/2,y=(zsin[i].l+zsin[i].h)/2;
        xy+=dn(weight[i],dn(x,y));yy+=dn(weight[i],sqlo(y));
    }
    long k=xy>=2*yy?2*ONE:dl(xy,yy);
    long total=0,other=0;
    for(int i=0;i<count;i++){
        long x=bsin[i].h-dn(k,zsin[i].l),y=up(k,zsin[i].h)-bsin[i].l;
        total+=up(weight[i],sqhi(mx(x,y)));other+=up(weight[i],sqhi(bsin[i].h));
    }
    return mn(total,other);
}
/* Sharper movement estimate using the normalized orbital CDF at fixed
   squared displacement. G=Z-X, p=(Z-B)/G, d=lambda*mean/2. */
static long refined(long a,long b,long r,I z,I lam,const Orbit *v,const Orbit *o,long d){
    long g=sqlo(z.l)-sqhi(r),gap=sqhi(z.h)-sqlo(a);
    if(g<ONE/8||b<ONE/2||b>=z.h)return LONG_MAX;
    long p=mn(ONE,du(sqhi(z.h)-sqlo(b),sqhi(z.h)-sqhi(r)));
    if(p>HALF)return LONG_MAX;
    CHECK(p>0);
    long h=ONE+isqrt(ONE-p);
    long xp=du(du(20*ONE,lam.l),g);
    long x2=du(up(p,xp),sqlo(h));
    /* log(10/p)<=2.31+n log(2), with 2^-n<=p. */
    int n=0;while((ONE>>n)>p){CHECK(n<40);n++;}
    long lg=du(331+70*n,100);
    long hb=du(ONE,dn(isqrt(v->U.l),v->mean.l));
    long hz=du(ONE,dn(isqrt(o->U.l),o->mean.l));
    long ratio=mn(ONE,du(r,b));
    long front=mn(ONE,up(ratio,du(gap,sqlo(z.h))));
    long outer=up(up(up(10*x2,sqhi(hz)),front),ONE);
    long c1=isqrt(up(du(172,1000),ONE-d))+1;
    long c2=isqrt(up(up(du(193,1000),x2),lg))+1;
    long inner=sqhi(up(pi.h,c1)+up(2*hb,c2));
    return du(inner+outer,ONE+d);
}
static long bound(long a,long b,long r,long s,I lam,I z,const Orbit *o,int count,long *cost){
    Orbit v=flight(a,b,r,s,ANG);
    long dlm=dn(lam.l,v.mean.l)/2,dhm=mn(ONE,(up(lam.h,v.mean.h)+1)/2);
    if(dlm>=ONE)return 0;
    CHECK(v.L.l>0&&v.U.l>0&&v.mean.l>0);
    long gap=sqhi(s)-sqlo(a);
    long mass=up(up(du(423,1000),v.mean.h),up(2*s,up(gap,up(v.L.h,v.U.h))));
    long factor=du(3*sqhi(dhm),4*ONE-sqhi(dhm));
    long move=LONG_MAX;
    if(b>0){
        long mb=du(5*v.mean.h,sqlo(b));
        move=up(du(3*pi.h,2*ONE+2*dlm),ONE+mb);
    }
    long direct=LONG_MAX;
    if(dhm<ONE){
        I g=iv(mx(0,sqlo(b)-sqhi(r)),gap);int l=0,h=0;
        for(int i=0;i<count;i++)
            bsin[i]=wave(&v,sqlo(i*STEPQ),sqhi((i+1)*STEPQ),g,&l,&h);
        long rem=mn(remaining(count),ONE-dl(a,s));
        long denom=ONE-sqhi(dhm);
        if(denom>ONE/10000)direct=du(rem,denom);
    }
    move=mn(move,refined(a,b,r,z,lam,&v,o,dlm));long x=mn(direct,move);CHECK(x!=LONG_MAX);
    CHECK(x>=0&&mass>=0&&factor>=0);
    long ans=up(up(mass,factor),x);
    if(move<=direct)*cost+=ans;
    return ans;
}
static void estimate(long left,long right,long cap){
    I lam=iv(rat(left,10000),du(right,10000));
    long total=0,cost=0;
    for(long a=0;a<4*ONE;a+=STEPA){
        long r=a+STEPA;
        if(dn(flight(a,a,a,a,ANG).mean.l,lam.l)>=2*ONE)break;
        I z=pole(a,r,lam,ANGMAX);long bot=mx(z.l,a);
        Orbit o=flight(a,bot,r<z.h?r:z.h,z.h,ANG);
        I gz=iv(mx(0,sqlo(z.l)-sqhi(r)),sqhi(z.h)-sqlo(a));
        int l=0,h=0,j=0;
        for(;j<CAPQ&&sqlo(j*STEPQ)<gz.h;j++){
            long q=j*STEPQ;
            weight[j]=weight_bound(a,r,q,q+STEPQ);
            zsin[j]=wave(&o,sqlo(q),sqhi(q+STEPQ),gz,&l,&h);
        }
        for(long b=a;b<z.h;b+=STEPA){
            long s=mn(b+STEPA,z.h);
            long ans=bound(a,b,mn(r,s),s,lam,z,&o,j,&cost);
            total+=ans;
        }
    }
    long square_mesh=(long)MESH*MESH;
    long e=-quo(-(Wide)total*1000000,square_mesh*ONE);
    long c=-quo(-(Wide)cost*1000000,square_mesh*ONE);
    printf("%ld %ld   excess/10^6 %ld   of which movement %ld\n",left,right,e,c);
    CHECK(e<=cap*1000&&0<=c&&c<=e);
}
int main(void){
    start();init_orbits();
    CHECK(MESH==32&&QDENS==64&&ANG==128);
    CHECK(slope_min(16,32)>du(1,10));
    long caps[]={315,310,304,298,292,287,281};
    for(long i=0;i<7;i++)estimate(5050+125*i,5175+125*i,caps[i]);
    finish();return 0;
}
