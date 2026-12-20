#include "balls.h"
/* Positive reciprocal moments evaluated only at the endpoints. */
static void moments(B z,B *m,B *n,B *d,B *e){
    if(arb_le(z,frac(1,10000000))){
        B h=hull(frac(999999,1000000),integer(1));
        *m=*n=h;*d=*e=times(frac(5,7),h);return;
    }
    CHECK(arb_is_positive(z));
    B w=plus(integer(1),z),g=slot();
    arb_atanh(g,root(divide(z,w)),BITS);
    B a=divide(g,root(times(z,w)));
    B a1=divide(minus(times(w,a),integer(1)),z);
    B a2=divide(minus(times(w,a1),frac(1,3)),z);
    B a3=divide(minus(times(w,a2),frac(1,5)),z);
    *m=scale(5,a2);*d=scale(5,a3);
    *n=divide(scale(5,minus(integer(1),scale(3,a1))),scale(2,z));
    *e=divide(scale(5,minus(integer(1),scale(5,a2))),scale(2,z));
}
static B moment(B c,B d,B mass,B first,B second){
    return plus(times(square(c),mass),plus(scale(2,times(times(c,d),first)),times(square(d),second)));
}
int main(int argc,char **argv){
    start();
    int lower_target=argc==2&&strcmp(argv[1],"lower-target")==0;
    CHECK(argc==1||lower_target);
    const int panels=32768;
    B sum=integer(0);
    const long a[]={100,163,49},b[]={1265,220,-403};
    for(int i=0;i<panels;i++){
        int mark=used;
        B t=hull(frac(i,panels),frac(i+1,panels));
        B y=Y(t),q=add_error(Q0(t),frac(2,100000));
        if(arb_is_negative(y)){used=mark;continue;}
        B yl=positive_part(lower(y)),yh=upper(y);
        B rho0=times(square(yl),root(yl)),rho1=times(square(yh),root(yh));
        B rho=hull(positive_part(minus(rho0,frac(15,1000000))),rho1);
        B m0,n0,d0,e0,m1,n1,d1,e1;
        moments(scale(30,yl),&m0,&n0,&d0,&e0);
        moments(scale(30,yh),&m1,&n1,&d1,&e1);
        B m=hull(m0,m1),n=hull(n0,n1),d=hull(d0,d1),e=hull(e0,e1);
        B c=times(frac(1,3000),poly(t,b,3)),f=minus(times(frac(1,100),poly(t,a,3)),c);
        B cp=times(frac(1,3000),plus(integer(b[1]),scale(2*b[2],t)));
        B fp=minus(times(frac(1,100),plus(integer(a[1]),scale(2*a[2],t))),cp);
        B adj=frac(10003,10000);
        B m2=moment(c,f,integer(1),m,n);
        B m2k=hull(minus(m2,times(frac(1,4000),square(plus(c,f)))),times(adj,m2));
        B var=times(adj,times(square(f),minus(n,square(m))));
        B der=upper(times(adj,moment(cp,fp,frac(5,7),d,e)));
        CHECK(arb_is_positive(c)&&arb_is_positive(f)&&arb_is_nonnegative(der));
        B factor=times(times(t,root(positive_part(t))),rho);
        B val=plus(times(minus(q,frac(lower_target?8700:8775,100000)),m2k),plus(times(rho,var),times(times(frac(24,145),times(t,yh)),der)));
        arb_add(sum,sum,upper(times(factor,val)),BITS);
        used=mark;
    }
    show("trial signed integral upper",divide(sum,integer(panels)));
    CHECK(arb_is_negative(sum));
    finish();return 0;
}
