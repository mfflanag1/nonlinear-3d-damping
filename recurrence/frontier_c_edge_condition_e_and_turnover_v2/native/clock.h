/* All endpoints are signed integers in units of 2^-40.
   C division truncates toward zero. Intermediate products have 128 bits. */
/* Fixed point and endpoint interpolation adapted from 16B orbits.h. */
typedef __int128 Wide;
typedef struct {long l,h;} I;
#define ONE (1L<<40)
static long mn(long a,long b){return a<b?a:b;}
static long mx(long a,long b){return a>b?a:b;}
static long fit(Wide x){CHECK(x>=LONG_MIN&&x<=LONG_MAX);return (long)x;}
static long dn(long a,long b){return fit(((Wide)a*b)>>40);}
static long up(long a,long b){return fit(((Wide)a*b+ONE-1)>>40);}
_Static_assert(((Wide)-1>>1)==-1,"arithmetic shift required");
static long quo(Wide a,long b){CHECK(b>0);return fit(a>=0?a/b:-((-a+b-1)/b));}
static long dl(long a,long b){return quo((Wide)a*ONE,b);}
static long du(long a,long b){return -quo(-(Wide)a*ONE,b);}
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
#define LIMIT 29
#define SAMPLES (LIMIT*GRID)
#define ANGMAX 8192
/* W(s)=-2s Y(s/29) and W' use the analytic rational comparison.
   H(s)=(q+rho)/2 encloses the actual second derivative. */
typedef struct {I w,d,h;} Datum;
static Datum table[SAMPLES+1];
static I tau[ANGMAX+1];
static void init_orbits(void){
    int mark=used;

    for(int j=0;j<=ANGMAX;j++){
        int submark=used;
        B f=slot();arb_sin_pi(f,frac(j,2*ANGMAX),BITS);
        tau[j]=enclosed(square(f));
        used=submark;
    }
    CHECK(tau[0].l==0&&tau[ANGMAX].h==ONE);
    for(int j=0;j<ANGMAX;j++)CHECK(tau[j].h<tau[j+1].l);
    for(int j=0;j<=SAMPLES;j++){
        int submark=used;
        B s=frac(j,GRID),t=divide(s,integer(29)),y=Y0(t),q=Q0(t);
        B ytrue=positive_part(Y(t)),ry=slot();arb_sqrtpos(ry,ytrue,BITS);
        B rho=times(square(ytrue),ry);
        /* |y^p-y^(5/2)|<=15/10^6, q error <=2/10^5 */
        B h=add_error(times(frac(1,2),plus(q,rho)),frac(175,10000000));
        table[j]=(Datum){enclosed(scale(-2,times(s,y))),enclosed(minus(times(s,q),scale(2,y))),enclosed(h)};
        used=submark;
    }
    CHECK(table[SAMPLES].h.l>du(55,1000000));
    used=mark;
}
static Datum star(long s){
    CHECK(0<=s&&s<=LIMIT*ONE);int i=(int)(s/(ONE/GRID));
    Datum v=table[i];long dx=s-i*(ONE/GRID);if(!dx)return v;
    /* H decreases. Comparison curvature differs by <=55/10^6. */
    v.h.l=table[i+1].h.l;long err=du(55,1000000);
    CHECK(v.h.l>=err); /* a/2 is a lower bound with truncation toward zero. */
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
    CHECK(a<=b);
    Ends E;E.x=a;E.z=b;E.gap=E.z-E.x;
    E.a=star(E.x);E.b=star(E.z);
    long err=du(55,1000000);
    CHECK(E.b.h.l>=err); /* C division agrees with floor on this numerator. */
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
/* From Q=W[a,s,b] and convex decreasing W'', bound the clock and its
   positive derivative magnitudes in a rectangle of squared turns. */
static long diameter_lo,diameter_hi,zero_lo,zero_hi;
static long clock_sides(long a,long b,int n,int upper_side){
    Ends E=ends(a,b);CHECK(ANGMAX%n==0);
    long mass=0;
    for(int j=0;j<n;j++){
        I t=tau[(j+1-upper_side)*(ANGMAX/n)];
        I w=rsqrt(curvature(&E,t));
        mass+=upper_side?w.l:w.h;
    }
    long m=upper_side?mass/n:(mass+n-1)/n;
    return upper_side?du(4*ONE,sqlo(m)):dl(4*ONE,sqhi(m));
}
static void diameter(void){
    int mark=used;
    zero_lo=dl(2865,100);zero_hi=du(2871,100);
    CHECK(arb_is_positive(Y(frac(2865,2900)))&&arb_is_negative(Y(frac(2871,2900))));
    diameter_lo=clock_sides(0,zero_hi,ANGMAX,0);
    diameter_hi=clock_sides(0,zero_lo,ANGMAX,1);
    printf("diameter Sigma^2 within [%ld,%ld] * 2^-40\n",diameter_lo,diameter_hi);
    CHECK(diameter_lo>du(999,10000)&&diameter_hi<dl(1006,10000));
    used=mark;
}
/* h=-W[a,b]/2. Error bound for W' = -2Y+s q is s(2*.00015/29+.00002).
   For W(s) it is 2*.00015*s^2/29. */
static long cmp_w(long s){return up(sqhi(s),du(3,290000));}
static I depth(Ends E){
    I m=slope(E.a,E.b,E.gap);
    long err=up(E.z,du(3,290000)+du(2,100000));
    if(E.gap)err=mn(err,du(cmp_w(E.x)+cmp_w(E.z),E.gap));
    return iv(-(m.h+err)/2-1,(-m.l+err)/2+1);
}
static long c_h=0,c_l=0;
static int corners=0,tiles=0;
static long min_f=LONG_MAX,min_g=LONG_MAX,min_bulk=LONG_MAX;
static int corner(long a0,long a1,long b0,long b1,int n){
    Ends A=ends(a0,b0),D=ends(a1,b1);
    CHECK(ANGMAX%n==0&&A.gap>0&&D.gap>0);
    long ma=0,mb=0,Da=0,Db=0;
    for(int j=0;j<n;j++){
        I tt=tau[j*(ANGMAX/n)],uu=tau[(j+1)*(ANGMAX/n)];
        long ta=tt.l,td=uu.h;
        long xa=A.x+dn(A.gap,ta),xd=D.x+up(D.gap,td);
        Ends as=ends(a0,xa),sb=ends(xa,b0);
        Ends ds=ends(a1,xd),se=ends(xd,b1);
        I qa=curvature(&A,iv(ta,ta));
        I qd=curvature(&D,iv(td,td));
        long wa=rsqrt(qa).l,wd=rsqrt(qd).h;
        ma+=wa;mb+=wd;
        /* Repeated differences at outward rounded middle nodes xa, xd.
           qa.l bounds Q(xa) from below. qd.l bounds Q at the exact
           right node from below. Rounding up to xd costs at most one
           grid unit by |d_s Q|<=1/6, hence rd uses qd.l-1. */
        long ra=shift(as.L).h-qa.l+1;
        long sa=shift(as.U).h-shift(sb.L).l;
        long rd=qd.l-shift(se.U).h-1;
        long sd=shift(ds.U).l-shift(se.L).h;
        long da=du(mx(0,ra)+up(ONE-ta,mx(0,sa)),A.gap);
        long db=dl(mx(0,rd)+dn(tt.l,mx(0,sd)),D.gap);
        Da+=up(up(sqhi(wd),wd),da);
        Db+=dn(dn(sqlo(wa),wa),db);
    }
    ma=ma/n;mb=(mb+n-1)/n;
    long fa=du(4*((Da+n-1)/n),dn(sqlo(ma),ma));
    long fb=dl(4*(Db/n),up(sqhi(mb),mb));
    long L=shift(D.L).l,U=shift(A.U).h;
    long dF=fb-up(c_h,U)/2-1;
    long dG=dl(fb,U)-du(fa,L)-up(c_l,b1-a0);
    if(dF>0&&dG>0){min_f=mn(dF,min_f);min_g=mn(dG,min_g);corners++;return 1;}
    return 0;
}
static void split_corner(long a0,long a1,long b0,long b1,int depth_left){
    if(corner(a0,a1,b0,b1,128))return;
    if(!depth_left){
        if(corner(a0,a1,b0,b1,2048))return;
        printf("Failed at corner %ld %ld %ld %ld\n",a0,a1,b0,b1);
        CHECK(0);
    }
    if(6*(a1-a0)>b1-b0){
        long m=(a0+a1)/2;
        split_corner(a0,m,b0,b1,depth_left-1);split_corner(m,a1,b0,b1,depth_left-1);
    }else{
        long m=(b0+b1)/2;
        split_corner(a0,a1,b0,m,depth_left-1);split_corner(a0,a1,m,b1,depth_left-1);
    }
}
static void split_bulk(long a0,long a1,long b0,long b1,int left){
    if(a0>b1)return;
    a1=mn(a1,b1);b0=mx(b0,a0);
    Ends A=ends(a0,b0);
    I h=depth(A);
    if(h.h<0)return;
    Ends D=ends(a1,b1);
    long max_l=-D.a.w.l+cmp_w(a1)-2*dn(a1,depth(D).l);
    long req=diameter_hi+up(c_h,h.h)+up(c_l,max_l);
    for(int n=16;n<=(left>8?32:left>2?128:1024);n*=4){
        long v=clock_sides(a1,b1,n,0);
        if(v>req){min_bulk=mn(v-req,min_bulk);tiles++;return;}
        if(left==0&&n==1024){
            printf("Failed tile %ld %ld %ld %ld h %ld l %ld req %ld have %ld\n",
                a0,a1,b0,b1,h.h,max_l,req,v);
            CHECK(0);
        }
    }
    CHECK(left>0);
    if(3*(a1-a0)>b1-b0){
        long m=(a0+a1)/2;
        split_bulk(a0,m,b0,b1,left-1);split_bulk(m,a1,b0,b1,left-1);
    }else{
        long m=(b0+b1)/2;
        split_bulk(a0,a1,b0,m,left-1);split_bulk(a0,a1,m,b1,left-1);
    }
}
/* A concrete occupied counterexample when replacing .002 by .005. */
static void check_turn(long c,long d){
    long a=2*ONE,b=20*ONE+3*ONE/4;
    Ends pair=ends(a,b);
    I h=depth(pair);CHECK(h.l>0);
    long ell=-pair.a.w.h-cmp_w(a)-2*up(a,h.h);
    CHECK(ell>0);
    long excess=clock_sides(a,b,2048,1)-diameter_lo-dn(c,h.l)-dn(d,ell);
    if(excess<0)puts("counterexample at squared turns (2,20.75) for proposed clock slope");
    CHECK(excess>=0);
}
static void clock_bounds(int bad){
    init_orbits();diameter();
    c_h=du(55,100);c_l=du(bad?5:2,1000);
    check_turn(dl(55,100),dl(bad?5:2,1000));
    long a=3*ONE/4,b=24*ONE;
    CHECK(depth(ends(a,b)).l>0);
    /* diameter() proves Y(28.71)<0. Since Y decreases,
       h(0,29)=Y(29)<0, hence h(a,29)<0 for all corner a. */
    CHECK(depth(ends(0,LIMIT*ONE)).h<0);
    split_corner(0,a,b,29*ONE,14);
    printf("corner rectangles=%d\n",corners);
    split_bulk(0,29*ONE,0,b,24);
    split_bulk(a,29*ONE,b,29*ONE,24);
    printf("bulk rectangles=%d\n",tiles);
    CHECK(min_f>0 && min_g>0 && min_bulk>0);
    printf("minimum checked slacks (corner F, corner G, bulk) >= (%ld,%ld,%ld) * 2^-40\n",
           min_f,min_g,min_bulk);
    puts("PASS Omega^2 - Sigma^2 >= 0.55 h + 0.002 J^2");
}
