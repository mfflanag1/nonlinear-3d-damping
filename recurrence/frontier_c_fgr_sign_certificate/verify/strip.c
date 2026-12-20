#include "orbits.h"
#include "slopes.h"
int main(int argc,char **argv){
 start();init_orbits();
 long slope=slope_min(16,32);
 if(argc==2&&strcmp(argv[1],"inflate-slope")==0){CHECK(slope>du(1,8));finish();return 0;}
 CHECK(argc==1&&slope>du(1,10));
 long total=0;
 const long w=ONE/16;
 for(long a=0;a<4*ONE;a+=w){
    long row=0;
    for(long b=mx(ONE,a);b<4*ONE;b+=w){
        Orbit o=flight(a,b,a+w,b+w,32);
        if(dn(o.mean.l,rat(505,1000))>du(204,100)||up(o.mean.h,du(5925,10000))<rat(196,100)) continue;
        long gap=sqhi(b+w)-sqlo(a);
        long cap=up(up(du(846,1000),o.mean.h),up(gap,up(o.L.h,o.U.h)));
        row=mx(row,du(cap,rat(505,10000)));
    }
    total+=up(w,row);
 }
 CHECK(total<8*ONE);
 CHECK(dn(flight(0,4*ONE,0,4*ONE,128).mean.l,rat(505,1000))>du(204,100));
 CHECK(up(flight(ONE,ONE,ONE,ONE,128).mean.h,du(5925,10000))<rat(196,100));
 show("slope lower",frac(slope,ONE));
 show("ratio mass",frac(total,ONE));
 show("mean b4",frac(flight(0,4*ONE,0,4*ONE,128).mean.l,ONE));
 show("mean circ1",frac(flight(ONE,ONE,ONE,ONE,128).mean.h,ONE));
 finish();return 0;
}
