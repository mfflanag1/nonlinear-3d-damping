/* Validated radial profile disks and the fractional-power trial gradient. */
#include "profile.h"
#define NPAN 64
typedef struct {B a,b,L,y[ORD+1],v[ORD+1];} Disk;
static Disk bg[NPAN];
static int nbg;
static B zero,pi,rcut;
static B d(const char *s){B z=slot();CHECK(!arb_set_str(z,s,BITS));return z;}
static B neg(B a){B z=slot();arb_neg(z,a);return z;}
static B half(B a){B z=slot();arb_mul_2exp_si(z,a,-1);return z;}
static B mid(B a){B z=slot();arb_get_mid_arb(z,a);return z;}
static B sinb(B a){B z=slot();arb_sin(z,a,BITS);return z;}
static B cosb(B a){B z=slot();arb_cos(z,a,BITS);return z;}
static B logb(B a){B z=slot();CHECK(arb_is_positive(a));arb_log(z,a,BITS);return z;}
static void addto(B a,B b){arb_add(a,a,b,BITS);}
/* Evaluate Y and q of the comparison star. The input to value() must
   be inside the real panel. The last point is below the first zero. */
static void background(void){
    B a=one,b=zero;
    for(long left=0;left<END;){
        long len=left?SCALE/4:2*SCALE/5;
        if(len>END-left)len=END-left;
        CHECK(nbg<NPAN);Disk *p=bg+nbg++;
        p->a=frac(left,SCALE);p->y[0]=a;p->v[0]=b;
        int mark=used;
        for(;;){
            used=mark;CHECK(len>0);
            if(safe(p->a,frac(len,SCALE),a,b))break;
            len=(len*4)/5;
        }
        used=mark;p->L=frac(len,SCALE);left+=len;p->b=frac(left,SCALE);
        B y[ORD+1],v[ORD+1];y[0]=a;v[0]=b;
        for(int j=1;j<=ORD;j++){p->y[j]=slot();p->v[j]=slot();}
        mark=used;advance(p->a,p->L,y,v);
        for(int j=1;j<=ORD;j++){arb_set(p->y[j],y[j]);arb_set(p->v[j],v[j]);}
        used=mark;a=value(p->y,one);b=value(p->v,one);
    }
    CHECK(nbg==62&&arb_is_positive(a)&&arb_lt(a,tiny(10)));
}
static B depth(B s,B *q){
    B r=root(s);
    int lo=0,hi=nbg;
    while(lo+1<hi){
        int k=(lo+hi)/2;if(arb_lt(r,bg[k].a))hi=k;else lo=k;
    }
    Disk *p=bg+lo;
    CHECK((arb_ge(r,p->a)&&arb_le(r,p->b))||arb_is_zero(s));
    B t=divide(minus(r,p->a),p->L);
    if(q)*q=arb_is_zero(s)?frac(1,3):neg(divide(value(p->v,t),r));
    return value(p->y,t);
}
static B cheb(B x,B *c,int n){
    B a=zero,b=zero,z=scale(2,x);
    for(int j=n-1;j>0;j--){B v=plus(minus(c[j],b),times(z,a));b=a;a=v;}
    return plus(minus(c[0],b),times(x,a));
}
static void setup(void){
    start();one=integer(1);zero=integer(0);bet=frac(87112877324L,SCALE);eta=frac(1,ETA);
    pi=slot();arb_const_pi(pi,BITS);rcut=frac(END,SCALE);
    background();
}
