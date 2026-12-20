/* All proof arithmetic is integral or Arb.  No floating point trial construction here. */
#include "balls.h"
#include <flint/arb_hypgeom.h>
#define I 16
#define J 12
#define K 8
#define ORD 114
#ifndef NR
#define NR 110
#endif
#define NX 300
#define SCALE 1000000000000L
#define END 5355275458000L
#define ETA 100000000000000L
static B bet,eta,one;
static B power(B x,int n){B z=slot();arb_pow_ui(z,x,n,BITS);return z;}
static B tiny(int n){return divide(one,power(integer(10),n));}
static B absb(B a){B z=slot();arb_abs(z,a);return z;}
static B cloneb(B a){B z=slot();arb_set(z,a);return z;}
static void madd(B a,B b,B c){arb_addmul(a,b,c,BITS);}
/* Scaled Taylor coefficients of the comparison profile of index 5/2. */
static void advance(B r,B L,B *y,B *v){
    B p[ORD+1];
    p[0]=times(square(y[0]),root(y[0]));
    for(int n=0;n<ORD;n++){
        if(n){
            B a=integer(0);
            for(int j=1;j<=n;j++){
                int m=used;madd(a,scale(7*j-2*n,y[j]),p[n-j]);used=m;
            }
            p[n]=divide(a,scale(2*n,y[0]));
        }
        y[n+1]=times(v[n],divide(L,integer(n+1)));
        B b=arb_is_zero(r)?divide(p[n],integer(n+3)):
            divide(plus(plus(scale(n+2,v[n]),times(r,p[n])),n?times(L,p[n-1]):integer(0)),scale(n+1,r));
        v[n+1]=scale(-1,times(L,b));
    }
}
static B value(B *p,B t){
    B a=cloneb(p[ORD]);
    for(int n=ORD-1;n>=0;n--){
        arb_mul(a,a,t,BITS);arb_add(a,a,p[n],BITS);
    }
    arb_add_error_2exp_si(a,7-ORD);
    return a;
}
/* Disk radius 2L at left endpoint. Actual profile and the comparison profile. */
static int safe(B r,B L,B y,B v){
    B d=scale(2,L);
    if(arb_is_zero(r))return arb_lt(d,frac(81,100));
    B lo=minus(y,times(square(r),eta)),hi=plus(y,times(square(r),eta));
    B a=plus(absb(v),times(r,eta));
    if(!arb_is_positive(lo)||!arb_lt(a,integer(2))||!arb_lt(d,frac(51,100))||
       !arb_lt(d,times(frac(2,5),r)))return 0;
    B err=divide(plus(times(a,d),scale(3,square(times(d,hi)))),minus(one,divide(d,r)));
    return arb_lt(err,times(frac(9,10),lo))&&arb_lt(hi,frac(101,100));
}
