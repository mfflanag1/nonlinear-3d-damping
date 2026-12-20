/* Diagnostic only. Compare dyadic operations and model divided differences
   against independent Arb evaluation of the same exact rational inputs. */
#include "orbits.h"
static int contains(I v,B b){
    return arb_le(frac(v.l,ONE),b)&&arb_ge(frac(v.h,ONE),b);
}
static B model(long s){
    return times(frac(-2*s,ONE),Y0(frac(s,29*ONE)));
}
int main(void){
    start();init_orbits();
    int rejected=0;
    for(long j=1;j<=4096;j++){
        int mark=used;
        long a=(j*1093)%8192,b=8193+(j*197)%8192;
        Ends e=ends(a*(ONE/4096),b*(ONE/4096));
        long s=(1991*j)%511+1;
        B r=slot();arb_sin_pi(r,frac(s,1024),BITS);
        B h=frac(e.gap,ONE),t=square(r);
        B x=plus(frac(e.x,ONE),times(t,h));
        B z=scale(-2,times(x,Y0(divide(x,integer(29)))));
        B p=divide(minus(z,model(e.x)),times(h,t));
        B q=divide(minus(model(e.z),z),times(h,minus(integer(1),t)));
        B w=divide(minus(q,p),h);
        I tube=curvature(&e,tau[s]);
        CHECK(contains(tube,w));
        if(!contains(tube,plus(w,frac(1,50))))rejected++;
        for(int sign=-1;sign<=1;sign+=2){
            long n=sign*(a*ONE/1024+371*j),d=b*ONE/2048+17*j;
            B x=frac(n,ONE),y=frac(d,ONE);
            CHECK(contains(iv(dl(n,d),du(n,d)),divide(x,y)));
            CHECK(contains(iv(dn(n,d),up(n,d)),times(x,y)));
            long k=isqrt(d);CHECK(contains(iv(k,k+1),root(y)));
        }
        used=mark;
    }
    CHECK(rejected==4096);
    printf("Diagnostic only. 4096 signed arithmetic pairs, square roots and interpolated model curvatures passed.\n");
    printf("Displaced model curvatures rejected 4096 times.\n");
    finish();return 0;
}
