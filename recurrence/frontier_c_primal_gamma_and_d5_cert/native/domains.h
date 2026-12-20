#define PY 40
static B dep(B s){return eval(Yc,PY,sx(s));}
static void depth_check(void){
    B v=integer(0),q=integer(-20);
    for(int i=PY;i<PR;i++)addto(v,absb(Yc[i]));
    lt(v,"3e-15");
    for(int i=0;i<512;i++){
        int m=used;
        B s=hull(frac(i,512),frac(i+1,512)),x=minus(scale(2,s),one);
        B t=mid(x),der,d2=zero;
        ck(Yc,PY,t,&der);
        for(int j=2;j<PY;j++)d2=plus(d2,scale((long)j*j*j*j,absb(Yc[j])));
        arb_max(q,q,plus(der,divide(d2,integer(3*512))),BITS);
        used=m;
    }
    lt(q,"-.01");
}
/* Bound depth and depth derivative on a complex disk in squared radius.
   Successive Chebyshev differentiation, with the factorial and
   displacement scaled in before each step. */
static void depthdisk(B s,B ds,B *y,B *dy,B *dp){
    *y=dep(s);*dy=integer(0);*dp=integer(0);
    int m=used;
    B a[PY],b[PY+1],x=sx(s);
    for(int i=0;i<PY;i++)a[i]=Yc[i];
    for(int j=1;j<PY;j++){
        int n=PY-j;
        b[n]=b[n+1]=zero;
        for(int i=n-1;i>=0;i--)b[i]=plus(b[i+2],scale(2*i+2,a[i+1]));
        b[0]=half(b[0]);
        B f=divide(scale(2,ds),scale(j,SM));
        for(int i=0;i<n;i++)a[i]=times(b[i],f);
        B t=absb(eval(a,n,x));
        addto(*dy,t);
        if(j==1)arb_set(*dp,t);else arb_sub(*dp,*dp,scale(j,t),BITS);
    }
    used=m;
}
static B cuts[11],radii[11];
/* The two halves start at their respective end with a square.
   Smaller ordinary subintervals inherit exactly that same map. */
static int special(int k,int j){int t=k-1+j;return t>0&&t!=4&&t!=6;}
static B mapped(int k,int j,B t){
    B z=times(half(minus(radii[k],radii[k-1])),(special(k,j)?square(t):t));
    return j?minus(radii[k],z):plus(radii[k-1],z);
}
static int admissible(int k,int j,B a,B b,B rho){
    B t=half(plus(a,b)),h=times(frac(1,4),times(minus(b,a),plus(rho,divide(one,rho))));
    B r=mapped(k,j,t),dr=times(half(minus(radii[k],radii[k-1])),(special(k,j)?times(h,plus(scale(2,t),h)):h));
    B s=square(r),ds=times(dr,plus(scale(2,r),dr)),ss=plus(s,ds);
    if(!arb_lt(plus(absb(sx(s)),divide(scale(2,ds),SM)),d("1.16")))return 0;
    B y,dy,dp;depthdisk(s,ds,&y,&dy,&dp);
    if(!arb_lt(ss,integer(35))||!arb_lt(ds,times(d(".58"),plus(s,integer(7)))))return 0;
    B miny=minus(y,dy),maxy=plus(y,dy);
    if(!arb_lt(maxy,d("1.5")))return 0;
    int has=special(k,j)&&arb_le(a,h);
    if(has&&!arb_gt(dp,zero)&&!(k==1&&j==0))return 0;
    B base=cuts[j?k:k-1];
    for(int i=1;i<11;i++){
        if(i==4||i==6||(i==k-1+j&&has))continue;
        if(!arb_lt(dy,absb(minus(y,cuts[i]))))return 0;
    }
    if(k>=4&&k<=7){
        B gap=minus(y,cutval);
        if(k<7){
            if(!arb_lt(ss,d("12.49")))return 0;
            B kap=scale(2,ss);
            if(!arb_lt(times(kap,plus(absb(gap),dy)),times(integer(6),minus(one,times(d(".012"),kap)))))return 0;
            if(k>=5){
                if(!arb_lt(plus(absb(gap),dy),times(d(".51"),minus(miny,d(".15")))))return 0;
            }else if(!arb_lt(dy,half(gap)))return 0;
        }
    }
    if(k<=3){
        if(!arb_lt(ss,d("12.49"))||!arb_lt(dy,half(minus(y,cutval))))return 0;
        B kap=scale(2,ss);
        if(!arb_lt(times(kap,plus(absb(minus(y,cutval)),dy)),times(integer(6),minus(one,times(d(".012"),kap)))))return 0;
    }
    if(k==7&&(!arb_lt(maxy,d(".258"))||!arb_lt(ss,integer(17))))return 0;
    for(int l=0;l<7;l++){
        int hiidx=9-l-(l>2?3:0),loidx=9-l+1-(l>3?3:0);
        if(loidx<k)continue;
        B h0=integer(boxes[l].map),k0=plus(divide(integer(2),d(boxes[l].s)),divide(integer(2),h0));
        B dx=divide(times(ds,k0),times(plus(one,divide(s,h0)),plus(one,divide(minus(s,ds),h0))));
        if(!arb_lt(dx,d(".8")))return 0;
        B low=cuts[loidx],upper=cuts[hiidx],gap=minus(upper,low),P=minus(maxy,low);
        if(!arb_lt(P,d("1.25")))return 0;
        if(!arb_lt(times(ss,P),l==3?d("2.99"):d(boxes[l].l)))return 0;
        if(k>hiidx){
            if(!arb_lt(dy,times(d(".50"),gap)))return 0;
        }else if(has&&arb_equal(base,upper)){
            if(!arb_lt(plus(absb(minus(y,upper)),dy),times(d(".08"),gap)))return 0;
        }
    }
    return 1;
}
