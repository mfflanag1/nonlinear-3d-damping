/* All endpoints are signed integers in units of 2^-40.
   C division truncates toward zero. Intermediate products have 128 bits. */
#include "balls.h"
typedef __int128 Wide;
typedef struct {long l,h;} I;
#define ONE (1L<<40)
#define HALF (ONE/2)
static long mn(long a,long b){return a<b?a:b;}
static long mx(long a,long b){return a>b?a:b;}
static long fit(Wide x){CHECK(x>=LONG_MIN&&x<=LONG_MAX);return (long)x;}
static long dn(long a,long b){return fit(((Wide)a*b)>>40);}
static long up(long a,long b){return fit(((Wide)a*b+ONE-1)>>40);}
_Static_assert((-1L>>1)==-1,"arithmetic shift required");
static long quo(Wide a,long b){CHECK(b>0);return fit(a>=0?a/b:-((-a+b-1)/b));}
static long dl(long a,long b){return quo((Wide)a*ONE,b);}
static long du(long a,long b){return -quo(-(Wide)a*ONE,b);}
static long rat(long a,long b){return dl(a,b);}
static long sqlo(long a){return dn(a,a);}
static long sqhi(long a){return up(a,a);}
static long isqrt(long t){
    CHECK(t>=0);if(!t)return 0;
    Wide q=(Wide)t*ONE;
    long x=1L<<((105-__builtin_clzl((unsigned long)t))/2);
    for(;;){long y=(x+fit(q/x))/2;if(y>=x)break;x=y;}
    CHECK((Wide)x*x<=q&&(Wide)(x+1)*(x+1)>q);return x;
}
static I iv(long l,long h){CHECK(l<=h);return (I){l,h};}
static I enclosed(B x){B z=scale(ONE,x);return iv(rounded(z,0),rounded(z,1));}
static I intersect(I a,I b){return iv(mx(a.l,b.l),mn(a.h,b.h));}
static I sub(I a,I b){return iv(a.l-b.h,a.h-b.l);}
static I by(I a,long z){return iv(dl(a.l,z),du(a.h,z));}
static I rsqrt(I a){CHECK(a.l>0);return iv(dl(ONE,isqrt(a.h)+1),du(ONE,isqrt(a.l)));}

#define GRID 2048
#define SIDE 4
#define SAMPLES (SIDE*SIDE*GRID)
#define SINE 16384
#define ANGMAX 512
/* W(s)=-2s Y(s/29) and W' use the analytic rational comparison.
   H(s)=(q+rho)/2 encloses the actual second derivative. */
typedef struct {I w,d,h;} Datum;
static Datum table[SAMPLES+1];
static I sine_table[SINE+1],tau[ANGMAX+1],pi;
static void init_orbits(void){
    int mark=used;
    B p=slot(); arb_const_pi(p,BITS);pi=enclosed(p);
    for(int j=0;j<=SINE;j++){
        int submark=used;
        B f=slot();arb_sin_pi(f,frac(j,2*SINE),BITS);sine_table[j]=enclosed(f);
        if(j%(SINE/ANGMAX)==0) tau[j/(SINE/ANGMAX)]=enclosed(square(f));
        used=submark;
    }
    CHECK(tau[0].l==0&&tau[ANGMAX].h==ONE);
    for(int j=0;j<=SAMPLES;j++){
        int submark=used;
        B s=frac(j,GRID),t=divide(s,integer(29)),y=Y0(t),q=Q0(t);
        B ytrue=Y(t),rho=times(square(ytrue),root(ytrue));
        /* |y^p-y^(5/2)|<=15/10^6, q error <=2/10^5 */
        B h=add_error(times(frac(1,2),plus(q,rho)),frac(175,10000000));
        table[j]=(Datum){enclosed(scale(-2,times(s,y))),enclosed(minus(times(s,q),scale(2,y))),enclosed(h)};
        used=submark;
    }
    used=mark;
}
static Datum star(long s){
    CHECK(0<=s&&s<=SIDE*SIDE*ONE);int i=(int)(s/(ONE/GRID));
    Datum v=table[i];long dx=s-i*(ONE/GRID);if(!dx)return v;
    /* H decreases. Comparison curvature differs by <=55/10^6. */
    v.h.l=table[i+1].h.l;long err=du(55,1000000);
    long a=dn(dx,v.h.l-err),b=up(dx,v.h.h+err);
    v.w.l+=dn(dx,v.d.l+a/2-1);v.w.h+=up(dx,v.d.h+b/2+1);
    v.d.l+=a;v.d.h+=b;
    return v;
}
static I slope(Datum a,Datum b,long dist){
    CHECK(dist>=0);
    I out=iv(a.d.l,b.d.h);
    return dist?intersect(out,by(sub(b.w,a.w),dist)):out;
}
typedef struct {
    long x,z,gap;Datum a,b; I L,U,H;
} Ends;
static Ends ends(long a,long b){
    CHECK(a<=b&&sqlo(a)==sqhi(a)&&sqlo(b)==sqhi(b));
    Ends E;E.x=sqlo(a);E.z=sqlo(b);E.gap=E.z-E.x;
    E.a=star(E.x);E.b=star(E.z);
    long err=du(55,1000000);
    E.H=iv((E.b.h.l-err)/2,(E.a.h.h+err+1)/2);
    E.L=E.U=E.H;
    if(E.gap){
        I m=slope(E.a,E.b,E.gap);
        E.L=intersect(E.H,by(sub(m,E.a.d),E.gap));
        E.U=intersect(E.H,by(sub(E.b.d,m),E.gap));
    }
    return E;
}
static I shift(I v){
    long err=du(55,2000000);return iv(v.l-err,v.h+err);
}
static I curvature(const Ends *E,I t){
    if(!t.h)return shift(E->L);
    if(t.l==ONE)return shift(E->U);
    long x=E->x,z=E->z,g=E->gap;
    if(!g)return shift(E->H);
    /* Use floor for a single exact interior node. Correct its displacement
       with |d_s Q|<=1/6 from |H'|<=1, for the actual star. */
    long r=x+dn(t.l,g);Datum c=star(r);
    I m=slope(E->a,c,r-x),n=slope(c,E->b,z-r);
    I u=shift(intersect(E->H,by(sub(n,m),g)));
    long e=(up(t.h,g)-(r-x)+5)/6;
    I tight=iv(shift(E->U).l,shift(E->L).h);
    return intersect(iv(u.l-e,u.h),tight);
}
typedef struct {int n;I cdf[ANGMAX+1];I mean;I L,U;} Orbit;
static Orbit flight(long a0,long b0,long a1,long b1,int n){
    CHECK(a0<=a1&&b0<=b1&&ANGMAX%n==0);
    Ends A=ends(a0,b0),D=ends(a1,b1);
    Orbit o;o.n=n;
    o.L=iv(shift(D.L).l,shift(A.L).h);o.U=iv(shift(D.U).l,shift(A.U).h);
    long lo[ANGMAX+1],hi[ANGMAX+1];
    lo[0]=hi[0]=0;
    for(int j=0;j<n;j++){
        I t=tau[j*(ANGMAX/n)],v=tau[(j+1)*(ANGMAX/n)];
        I w=rsqrt(iv(curvature(&D,v).l,curvature(&A,t).h));
        lo[j+1]=lo[j]+w.l;hi[j+1]=hi[j]+w.h;
    }
    o.mean=iv(lo[n]/n,(hi[n]+n-1)/n);
    for(int j=0;j<=n;j++)
        o.cdf[j]=iv(dl(lo[j],lo[j]+hi[n]-hi[j]),du(hi[j],hi[j]+lo[n]-lo[j]));
    return o;
}
static I sinphase(long a,long b){
    CHECK(0<=a&&a<=b&&b<=ONE);
    long l=mn(a,ONE-b),h=mn(b,ONE-a);
    if(a<=HALF&&b>=HALF)h=HALF;
    int i=(int)(l/(ONE/(2*SINE))),j=(int)((h+ONE/(2*SINE)-1)/(ONE/(2*SINE)));
    return iv(mx(0,sine_table[i].l),mn(ONE,sine_table[j].h));
}
/* qlo,qhi are squared distances from inner turn in s, and g is B-X. */
static I wave(const Orbit *o,long qlo,long qhi,I g,int *l,int *h){
    CHECK(0<=qlo&&qlo<=qhi&&0<=g.l&&g.l<=g.h);
    int n=o->n;
    if(qlo>=g.h)return iv(0,0);
    while(*l<n&&up(g.h,tau[(*l+1)*(ANGMAX/n)].h)<=qlo) (*l)++;
    while(*h<n&&dn(g.l,tau[*h*(ANGMAX/n)].l)<qhi)(*h)++;
    return sinphase(o->cdf[*l].l,o->cdf[*h].h);
}
/* Outer-turn bracket for a pole. Input inner turn ranges in [a0,a1].
   For a circular endpoint absent on the upper edge, use lower bracket a0. */
static I pole(long a0,long a1,I lam,int n){
    long step=ONE/65536,left=a0,right=4*ONE;
    CHECK(a0%step==0&&a1%step==0&&a0<=a1);
    while(right-left>step){
        long b=left+((right-left)/(step*2))*step;
        if(b<a1){right=b;continue;}
        Orbit o=flight(a1,b,a1,b,n);
        if(up(o.mean.h,lam.h)<2*ONE)left=b;else right=b;
    }
    long lower_b=left;
    left=a0;right=4*ONE;
    CHECK(dn(flight(a0,right,a0,right,n).mean.l,lam.l)>2*ONE);
    while(right-left>step){
        long b=left+((right-left)/(step*2))*step;
        Orbit o=flight(a0,b,a0,b,n);
        if(dn(o.mean.l,lam.l)>2*ONE)right=b;else left=b;
    }
    return iv(lower_b,right);
}
