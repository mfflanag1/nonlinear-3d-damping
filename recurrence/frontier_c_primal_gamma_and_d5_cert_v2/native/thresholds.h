#include "major.h"
/* Omit a term only on a definite comparison. A straddling interval
   contributes its full positive part at either threshold. */
static int tail_bin(B sum,B x,B weight){
    if(arb_is_nonpositive(x))return 0;
    madd(sum,root(positive_part(x)),weight);
    return 1;
}
static void tail_excess(B sum,B y,B s){
    if(!arb_le(y,d(".2339"))){
        lt(s,"12");
        B theta=minus(one,times(d(".0244"),s));
        B excess=positive_part(minus(y,d(".2339")));
        madd(sum,d("4.704"),divide(root(excess),theta));
    }
}
/* Weighted Jacobi tail. Compare the local velocity mass with the
   derivative weight before applying the Jacobi spectral gap. */
static void tail_test(void){
    enum {NS=384,NW=640};
    int old=used;B f[NW],m0=integer(0),m1=integer(0),z=integer(0);
    for(int j=0;j<NW;j++){
        B u=frac(j,NW),L=plus(d(".0987"),plus(times(d(".695"),u),half(square(u))));
        f[j]=divide(L,minus(L,d(".08712")));
        if(j>=224)addto(f[j],divide(d(".34846"),minus(L,d(".34846"))));
    }
    for(int i=0;i<NS;i++){
        int m=used;
        B r=times(d("5.36"),frac(i,NS)),s=square(plus(r,divide(d("5.36"),integer(NS))));
        B y=positive_part(upper(Y(divide(square(r),integer(29)))));
        B sum=integer(0);
        for(int j=0;j<NW;j++)
            if(!tail_bin(sum,minus(y,frac(j,NW)),f[j]))break;
        sum=divide(sum,integer(NW));
        tail_excess(sum,y,s);
        B mass=times(d("3.751"),times(sum,divide(square(plus(s,integer(7))),integer(28))));
        arb_max(z,z,mass,BITS);
        B a=times(square(y),root(y)),b=positive_part(minus(y,d(".015")));
        B w=divide(times(d("5.36"),square(s)),integer(NS));
        madd(m0,w,minus(a,times(square(b),root(b))));
        madd(m1,w,a);
        used=m;
    }
    lt(z,"73");lt(m0,"1.45");lt(m1,"18");
    lt(plus(frac(73,132),d(".021")),".58");
    used=old;
}
static void limits(int k){
    const char *z[]={"6.1e-10","1e-13","6e-15","1.5e-14","1e-15","1e-15","1e-15"};
    const char *zu[]={"2.5e-10","2e-13","1e-14","1e-15","1e-15","1e-15","1e-15"};
    const char *f[]={"3e-9","4e-12","2e-11","2e-15","1e-14","1e-14","1e-14"};
    const char *g[]={"1.1e-5","9e-11","1e-11","6e-14","1e-14","1e-14","1e-14"};
    lt(mx[0],z[k]);lt(mx[8],zu[k]);
    lt(mx[1],pole?"2.1":"210");lt(mx[2],pole?".09":"7.1");
    lt(mx[3],pole?".90":"4.85");lt(mx[4],pole?".016":".15");lt(mx[5],pole?".00013":".002");
    lt(mx[6],".66");lt(mx[7],".25");lt(mx[9],pole?"3":"120");
    CHECK(arb_lt(times(d("1.1"),mx[28]),d(".545")));
    for(int j=0;j<NCOL-1;j++)lt(mx[10+j],f[k]);
    lt(mx[10+NCOL-1],g[k]);
    lt(mx[25],pole?"2.45":"230");lt(mx[26],pole?".21":"32");lt(mx[27],pole?".69":"36");
}
