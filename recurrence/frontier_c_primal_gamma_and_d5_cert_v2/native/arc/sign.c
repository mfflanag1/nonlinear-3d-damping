/*
 * Verified implication for a unit-X input. All geometric endpoints are
 * outward dyadics. The 16B arc arithmetic includes local finiteness guards.
 * Build with signed-overflow traps and no fast math.
 */
#include "orbits.h"
#include <flint/arb_hypgeom.h>
#define DA 512
#define ANG 512
#define DS 512
#define NC 84
#define NS (12*DS)
static B dec(const char *s){B z=slot();CHECK(!arb_set_str(z,s,BITS));return z;}
static B box(const char *a,const char *b){return hull(dec(a),dec(b));}
static B ivb(I a){return hull(frac(a.l,ONE),frac(a.h,ONE));}
static B absb(B x){B z=slot();arb_abs(z,x);return z;}
static B sq(B x){B z=slot();arb_sqr(z,x,BITS);return z;}
static B sqrtup(B x){return upper(root(upper(x)));}
static B fourth(B x){return sq(sq(x));}
static B uniabs(B x){
    B lo=lower(x),hi=upper(x);
    if (arb_is_positive(lo))return x;
    if (arb_is_negative(hi))return scale(-1,x);
    return hull(integer(0),upper(absb(x)));
}
static B maxball(B x,B y){B z=slot();arb_max(z,x,y,BITS);return z;}
static B minball(B x,B y){B z=slot();arb_min(z,x,y,BITS);return z;}
static B within(B x,B y){B z=slot();CHECK(arb_intersection(z,x,y,BITS));return z;}
static I widen(I x,I y){return iv(mn(x.l,y.l),mx(x.h,y.h));}
static I mpos(I a,I b){CHECK(a.l>=0&&b.l>=0);return iv(dn(a.l,b.l),up(a.h,b.h));}
/* Product of nonnegative a by signed b. */
static I msigned(I a,I b){
    CHECK(a.l>=0);
    return iv(dn(b.l<0?a.h:a.l,b.l),up(b.h<0?a.l:a.h,b.h));
}
static I sum(I x,I y){return iv(x.l+y.l,x.h+y.h);}
static I half(I x){CHECK(x.l>=0);return iv(x.l/2,(x.h+1)/2);}

/* -W[A,A,s,B], -W[A,s,s,B], -W[A,s,B,B]. The first and last
 * are formed with a difference quotient where safe. W'' convex. */
typedef struct { I a,m,b; } D3;
static I mean_curv(long x,long z,int side){
    Datum a=star(x),b=star(z);long gap=z-x;
    I h=iv(b.h.l/2,(a.h.h+1)/2);
    if(!gap)return h;
    I m=slope(a,b,gap);
    return intersect(h,shift(by(side?sub(b.d,m):sub(m,a.d),gap)));
}
static D3 thirds(const Ends *e,I t,int high){
    long g=e->gap,top=du(251,6000);
    I full=iv(0,top);
    D3 v={full,full,full};
    if(!g)return v;
    long x=e->x,b=e->z,s=x+(high?dn(g,t.l):up(g,t.h));
    I first=half(e->a.h),last=half(e->b.h);
    I L=shift(e->L),U=shift(e->U);
    I outer=by(sub(U,last),g),inner=by(sub(first,L),g),middle=by(sub(L,U),g);
    I base=intersect(full,iv(outer.l,inner.h));
    v.a=intersect(base,iv(middle.l,base.h));
    v.b=intersect(base,iv(base.l,middle.h));
    v.m=intersect(base,by(sub(mean_curv(x,s,1),mean_curv(s,b,0)),g));
    I r=curvature(e,by(iv(s-x,s-x),g));
    if(s>x)v.a=intersect(v.a,by(sub(L,r),s-x));
    if(b>s)v.b=intersect(v.b,by(sub(r,U),b-s));
    v.a.l=mx(v.a.l,v.m.l);v.b.h=mn(v.b.h,v.m.h);
    v.m.l=mx(v.m.l,v.b.l);v.m.h=mn(v.m.h,v.a.h);
    return v;
}
static void partial(long a,long b,long c,long d,B *ma,B *mb){
    Ends low=ends(a,b),hi=ends(c,d);
    I av=iv(0,0),bv=iv(0,0);
    for(int i=0;i<ANG;i++){
        I t=tau[i*(ANGMAX/ANG)],z=tau[(i+1)*(ANGMAX/ANG)];
        D3 l=thirds(&hi,z,0),h=thirds(&low,t,1);
        I w=rsqrt(iv(curvature(&hi,z).l,curvature(&low,t).h));
        I cube=mpos(w,mpos(w,w));
        I va=iv(l.a.l+dn(ONE-z.h,l.m.l),h.a.h+up(ONE-t.l,h.m.h));
        I vb=iv(l.b.l+dn(t.l,l.m.l),h.b.h+up(z.h,h.m.h));
        av=sum(av,mpos(va,cube));bv=sum(bv,mpos(vb,cube));
    }
    *ma=times(ivb(av),frac(1,2*ANG));
    *mb=maxball(times(ivb(bv),frac(1,2*ANG)),frac(1,10));
}

/* W_app'/r as a polynomial in 2s/L-1. First-order interval Taylor
 * enclosure on each spatial cell. Arb values at integration nodes
 * also give its exact squared field norm by polynomial exactness. */
static B cf[2][NC],d2[2],last,v3f[10];
static I field[2][NS],primitive[2][NS];
static void poly_eval(B s,B rad,B v[2]){
    B x=minus(divide(scale(2,s),last),integer(1));
    B h=divide(scale(2,rad),last);
    CHECK(arb_lt(absb(x),integer(1)));
    B a=integer(1),b=x,da=integer(0),db=integer(1);
    B dy[2];
    for(int k=0;k<2;k++){
        v[k]=plus(cf[k][0],times(b,cf[k][1]));dy[k]=plus(cf[k][1],integer(0));
    }
    for(int j=2;j<NC;j++){
        B c=minus(scale(2,times(x,b)),a);
        B dc=minus(scale(2,plus(b,times(x,db))),da);
        for(int k=0;k<2;k++){
            arb_addmul(v[k],cf[k][j],c,BITS);arb_addmul(dy[k],cf[k][j],dc,BITS);
        }
        a=b;b=c;da=db;db=dc;
    }
    for(int k=0;k<2;k++){
        arb_add_error(v[k],times(h,plus(absb(dy[k]),times(h,d2[k]))));
    }
}
static B prepare(void){
    FILE *f=fopen("native/cheb84.dat","r");CHECK(f);
    last=dec("28.678975241883077");
    for(int k=0;k<2;k++)d2[k]=integer(0);
    for(long j=0;j<NC;j++)for(int k=0;k<2;k++){
        long n;CHECK(fscanf(f,"%ld",&n)==1);B z=frac(n,1000000000000000L);
        cf[k][j]=z;arb_addmul(d2[k],frac(j*j*j*j,2),absb(z),BITS);
    }
    char c;CHECK(fscanf(f," %c",&c)==EOF);CHECK(!fclose(f));
    for(int j=0;j<NS;j++){
        int m=used;
        B v[2];poly_eval(frac(2*j+1,2*DS),frac(1,2*DS),v);
        for(int k=0;k<2;k++)field[k][j]=enclosed(v[k]);
        used=m;
    }
    /* Separate primitive for a direct cosine-transform diagnostic. */
    for(int k=0;k<2;k++){
        I w={0,0};
        for(int j=0;j<NS;j++){
            I zs=field[k][j];
            I step=iv(quo(zs.l,2*DS),-quo(-zs.h,2*DS));
            primitive[k][j]=widen(w,sum(w,step));
            w=sum(w,step);
        }
    }
    f=fopen("native/f.dat","r");CHECK(f);
    for(int j=0;j<10;j++){
        long n;CHECK(fscanf(f,"%ld",&n)==1);v3f[j]=frac(n,10000000000000000L);
    }
    CHECK(fscanf(f," %c",&c)==EOF);CHECK(!fclose(f));
    B norm=integer(0),half_R=times(frac(1,2),root(last));
    for(int i=0;i<2*NC+1;i++){
        int m=used;
        B x=slot(),w=slot(),v[2];
        arb_hypgeom_legendre_p_ui_root(x,w,2*NC+1,i,BITS);
        B r=times(plus(integer(1),x),half_R);
        poly_eval(square(r),integer(0),v);
        arb_addmul(norm,times(times(w,half_R),fourth(r)),plus(sq(v[0]),sq(v[1])),BITS);
        used=m;
    }
    return root(norm);
}
typedef struct {B re,im,bare,nu,mass,norm;} Slice;

/* Diagonal estimate. For G<.25 use the arcsine integration by parts
 * estimate on (M_B-M_A)/G. The explicit constants are checked below. */
static B twist(long a,long c,I b,I g,Orbit *o,B ma,B mb,B lam){
    B aa=ivb(iv(sqlo(a),sqhi(c))),bb=ivb(iv(sqlo(b.l),sqhi(b.h)));
    B L=ivb(o->L),U=ivb(o->U),lam3=times(lam,square(lam));
    B unit=divide(mb,U),term;
    if(g.l>rat(1,5)){
        term=divide(minus(times(bb,unit),times(aa,divide(ma,L))),ivb(g));
    }else{
        CHECK(g.h<rat(1,4)&&o->U.l>rat(7,100));
        B q=frac(7,100),d=frac(251,6000),e=frac(1,120);
        B var=times(frac(1,2),plus(divide(scale(3,square(d)),scale(2,q)),scale(2,e)));
        B cd=divide(plus(e,var),scale(2,times(q,root(q))));
        B diff=add_error(integer(0),cd);
        B m=divide(plus(diff,divide(times(ma,hull(integer(0),d)),L)),U);
        term=plus(unit,times(aa,m));
    }
    return scale(-1,times(lam3,term));
}
/* v3 polynomial f(J^2), using the near-resonance bounds of §5 there. */
static B f_coeff(long a,long c,I b,I g){
    if(g.l<=rat(1,10))return box(".230",".248");
    B A=ivb(iv(sqlo(a),sqhi(c))),D=ivb(iv(sqlo(b.l),sqhi(b.h)));
    B ell=divide(scale(2,times(times(A,D),minus(Y(divide(A,integer(29))),Y(divide(D,integer(29)))))),
                 ivb(g));
    B x=minus(times(frac(2,3),within(ell,box("0","2.66"))),integer(1));
    B p=integer(1),q=slot();arb_get_mid_arb(q,x);
    B f=plus(v3f[0],times(v3f[1],q)),d=absb(v3f[1]),t=q;
    CHECK(arb_le(absb(t),integer(1)));
    for(int j=2;j<10;j++){
        B u=minus(scale(2,times(t,q)),p);p=q;q=u;
        arb_addmul(f,v3f[j],u,BITS);arb_add(d,d,scale(j*j,absb(v3f[j])),BITS);
    }
    return within(add_error(f,times(d,minus(x,t))),box(".230",".248"));
}
static Slice panel(long a,B lambda,B fact){
    long c=a+ONE/DA;
    I b=pole(a,c,enclosed(lambda),ANG);
    CHECK(b.h>=c&&b.l>=a&&b.h<rat(16,5));
    Orbit o=flight(a,b.l,c,b.h,ANG);
    I g=iv(mx(0,sqlo(b.l)-sqhi(c)),sqhi(b.h)-sqlo(a));
    B ma,mb;partial(a,b.l,c,b.h,&ma,&mb);
    int probe=(a==0||a==ONE);
    Ends A=ends(a,b.l),D=ends(c,b.h);
    B direct[2]={integer(0),integer(0)};
    B mass=divide(times(times(fact,ivb(iv(a,c))),times(ivb(g),times(ivb(o.L),ivb(o.U)))),scale(DA,mb));
    if(c>rat(20759125255L,10000000000L))mass=hull(integer(0),mass);
    B nu=twist(a,c,b,g,&o,ma,mb,lambda);

    long phi=0;
    /* sin(theta)/r <= pi/(M sqrt(U G)). Used near the axis,
       together with dr/dpsi <= sqrt(G)/2. */
    long guard=g.l>0?du(pi.h,dn(o.mean.l,isqrt(dn(o.U.l,g.l)))):0;
    I sy={0,0},tv[2]={{0,0},{0,0}};
    for(int i=0;i<ANG;i++){
        I st=sinphase(o.cdf[i].l,o.cdf[i+1].h);
        I sp=sinphase(i*(ONE/ANG),(i+1)*(ONE/ANG));
        I weight=mpos(st,sp);
        sy=sum(sy,weight);
        long t=tau[i*(ANGMAX/ANG)].l,v=tau[(i+1)*(ANGMAX/ANG)].h;
        long low=sqlo(a)+dn(g.l,t),high=sqhi(c)+up(g.h,v);
        int beg=(int)(low/(ONE/DS)),end=(int)(high/(ONE/DS));
        CHECK(0<=beg&&beg<=end&&end<NS);
        for(int k=0;k<2;k++){
            I f=field[k][beg];
            for(int j=beg+1;j<=end;j++)f=widen(f,field[k][j]);
            tv[k]=sum(tv[k],msigned(weight,f));
        }
        if(probe){
            int hold=used;
            I wt=rsqrt(iv(curvature(&D,iv(v,v)).l,curvature(&A,iv(t,t)).h));
            B ct=slot();arb_cos_pi(ct,ivb(iv(o.cdf[i].l,o.cdf[i+1].h)),BITS);
            for(int k=0;k<2;k++){
                I f=primitive[k][beg];
                for(int j=beg+1;j<=end;j++)f=widen(f,primitive[k][j]);
                arb_addmul(direct[k],times(ct,ivb(f)),ivb(wt),BITS);
            }
            used=hold;
        }
        long r=isqrt(low);
        CHECK(guard||r);
        long d=(isqrt(g.h)+2)/2;
        if(r)d=mn(d,du(up(g.h,sp.h),4*r));
        long h=r?du(st.h,r):guard;
        if(guard)h=mn(h,guard);
        phi+=up(d,sqhi(h));
    }
    B norm=sqrtup(divide(ivb(iv(0,phi)),scale(ANG,ivb(pi))));
    B fac=times(frac(1,4*ANG),ivb(g)),y=times(fac,ivb(sy));
    long ell=mx(0,b.l-c);
    B err=dec(".00023");
    if(b.h-a>rat(1,10))err=dec(".00073");
    if(b.h-a>rat(6,10))err=dec(".0165");
    if(a>0){
        B ue=plus(divide(dec(".000103"),root(frac(a,ONE))),dec("1e-7"));
        B better=plus(times(ue,plus(dec("23.000012"),scale(90,ue))),dec(".0000035"));
        err=minball(err,better);
    }
    B bare=times(box(".999","1.001"),add_error(times(f_coeff(a,c,b,g),y),err));
    if(ell<du(6,1000))bare=hull(bare,hull(integer(0),times(frac(1,10),ivb(g))));
    bare=within(bare,hull(integer(0),dec(".50")));
    B transformed[2];
    for(int k=0;k<2;k++){
        transformed[k]=scale(-1,times(fac,ivb(tv[k])));
        if(probe){
            B w=divide(direct[k],scale(ANG,ivb(o.mean)));
            CHECK(arb_overlaps(w,transformed[k]));
            CHECK(!arb_overlaps(w,scale(-1,transformed[k])));
            CHECK(!arb_overlaps(w,scale(2,transformed[k])));
        }
    }
    return (Slice){transformed[0],transformed[1],bare,nu,mass,norm};
}

/* A rectangular cover of the field-error disk. For each quadrant
 * sector, enclose the two outward displacements separately. */
#define SECT 24
static B cx[SECT],sy[SECT];
static void sectors(void){
    for(int j=0;j<SECT;j++){
        cx[j]=slot();sy[j]=slot();
        arb_cos_pi(cx[j],frac(j,2*SECT),BITS);
        arb_sin_pi(sy[j],frac(j+1,2*SECT),BITS);
        CHECK(arb_is_positive(cx[j])&&arb_is_positive(sy[j]));
    }
}
static B loabs(B x){return positive_part(lower(uniabs(x)));}
static B hiabs(B x){return upper(absb(x));}
static B disc4(B a,B b,B r){
    B mx=integer(-100);
    for(int j=0;j<SECT;j++){
        int hold=used;
        B re=plus(a,times(cx[j],r)),im=positive_part(minus(b,times(sy[j],r)));
        arb_max(mx,mx,minus(fourth(re),fourth(im)),BITS);
        used=hold;
    }
    return mx;
}
typedef struct {B d5,G,F,H,J,minimum;} Ledger;
static Ledger ledger(void){
    return (Ledger){integer(0),integer(0),integer(0),integer(0),integer(0),integer(0)};
}
static void addpanel(Slice v,B delta,Ledger l){
    B x=plus(v.re,v.bare),y=v.im,r=times(v.norm,delta);
    B xa=hiabs(x),xb=loabs(x),ya=hiabs(y),yb=loabs(y);
    B up4=disc4(xa,yb,r),down4=disc4(ya,xb,r);
    B su=plus(root(plus(sq(xa),sq(ya))),r);
    B sd=positive_part(minus(root(plus(sq(xb),sq(yb))),r));
    B mu=upper(v.mass),md=positive_part(lower(v.mass)),nu=hiabs(v.nu),nd=loabs(v.nu);
    B w=times(mu,sq(nu)),d=times(md,sq(nd));
    B hi=maxball(times(d,up4),times(w,up4)),lo=maxball(times(d,down4),times(w,down4));
    arb_add(l.d5,l.d5,hull(scale(-1,lo),hi),BITS);
    arb_add(l.G,l.G,hull(times(md,sq(sd)),times(mu,sq(su))),BITS);
    B F=times(w,fourth(su)),gain=sq(times(nu,su));
    arb_addmul(l.minimum,d,fourth(sd),BITS);
    arb_add(l.F,l.F,F,BITS);arb_addmul(l.H,F,gain,BITS);arb_addmul(l.J,F,sq(gain),BITS);
}
static B d9bound(Ledger l){
    B a=times(frac(1,96),plus(frac(1,6720),frac(67,17920)));
    B b=times(frac(1,720),frac(247,14336));
    B c=absb(minus(plus(a,b),frac(41,645120)));
    return plus(times(plus(c,a),l.H),times(b,root(times(l.F,l.J))));
}
static void bound(B v,const char *a,const char *b){
    CHECK(arb_gt(v,dec(a))&&arb_lt(v,dec(b)));
}
/* Serialize measured bounds too. Round two endpoints separately with directed
 * rounding, so no format-library decision enters a displayed enclosure. */
static void emit(const char *what,B x,long unit){
    long lo=rounded(scale(unit,lower(x)),0),hi=rounded(scale(unit,upper(x)),1);
    CHECK(lo<=hi);
    printf("Computed %s in [%ld,%ld] / %ld\n",what,lo,hi,unit);
}
static B normalize(void){
    B ep=dec("151e-9"),h=box(".14466",".14470");
    B g2=hull(minus(dec(".27786"),sq(scale(102,ep))),dec(".27787"));
    return divide(scale(4,sq(h)),g2);
}
int signed_arc(void){
    flint_set_num_threads(1);CHECK(flint_get_num_threads()==1);pool=_arb_vec_init(CAP);init_orbits();sectors();
    B norm=prepare();
    B lambda=scale(2,root(add_error(dec(".087112877324"),dec("1e-11"))));
    B fact=times(times(square(ivb(pi)),divide(integer(15),scale(8,root(integer(2))))),
                 divide(integer(2),square(lambda)));
    B corr=box(".999999999","1.000000001");fact=times(fact,corr);
    Ledger exact=ledger(),full=ledger(),wide=ledger(),flip=ledger(),real=ledger(),absent=ledger();
    B mass=integer(0),maxn=integer(0),co=integer(0),b2=integer(0);
    B zero=integer(0),eps=dec(".35"),oversize=dec(".40");
    for(long a=0;a<du(20759125285L,10000000000L);a+=ONE/DA){
        int mark=used; Slice v=panel(a,lambda,fact);
        addpanel(v,zero,exact);addpanel(v,eps,full);addpanel(v,oversize,wide);
        arb_max(maxn,maxn,v.norm,BITS);arb_add(mass,mass,v.mass,BITS);
        arb_addmul(b2,v.mass,sq(v.bare),BITS);
        arb_submul(co,v.nu,divide(v.mass,corr),BITS);
        /* Mutants are integrated on the same complete arc. */
        Slice wrong=v;wrong.bare=scale(-1,v.bare);addpanel(wrong,zero,flip);
        wrong=v;wrong.im=zero;addpanel(wrong,zero,real);
        wrong=v;wrong.re=wrong.im=zero;addpanel(wrong,zero,absent);
        used=mark;
    }
    /* Signed twist integral reduces to the endpoint squared momentum. */
    B A=square(box("2.0759125255","2.0759125285"));
    B jc=times(square(A),add_error(Q0(divide(A,integer(29))),dec(".00002")));
    B end=times(divide(scale(15,sq(ivb(pi))),scale(8,root(integer(2)))),times(lambda,jc));
    CHECK(arb_overlaps(co,end));
    CHECK(!arb_overlaps(scale(-1,co),end));
    CHECK(!arb_overlaps(scale(2,co),end));
    bound(co,"18.60","20.92");bound(end,"19.73","19.75");
    bound(mass,"34.09","35.47");bound(root(b2),"1.23","1.32");
    bound(norm,"2.85669","2.85670");CHECK(arb_lt(maxn,dec(".261")));
    bound(exact.d5,"-.042","-.029");bound(exact.G,"2.08","2.47");
    bound(full.d5,"-.108","-.0012");bound(full.G,"1.19","3.72");
    CHECK(arb_lt(full.F,dec(".174"))&&arb_lt(full.H,dec(".00917")));
    CHECK(arb_lt(full.J,dec(".000520")));
    B d9=d9bound(full);
    CHECK(arb_lt(d9,dec("6.1e-7")));
    B chi=normalize();
    bound(chi,".3012",".3015");
    bound(times(sq(chi),full.G),".1085302",".3378723");
    B scaled=hull(times(fourth(upper(chi)),lower(full.d5)),
                  times(fourth(lower(chi)),upper(full.d5)));
    bound(scaled,"-.0008846904","-.0000099602");
    CHECK(arb_lt(times(times(fourth(chi),sq(chi)),d9),dec("4.6e-10")));
    CHECK(arb_is_positive(full.minimum));
    CHECK(arb_is_positive(flip.d5));
    CHECK(arb_is_positive(real.d5));
    CHECK(arb_is_positive(absent.d5));
    CHECK(arb_is_positive(upper(wide.d5))&&arb_is_negative(lower(wide.d5)));
    CHECK(flint_get_num_threads()==1);
    puts("FLINT threads = 1. Outward Arb bounds and signed 2^-40 geometry.");
    puts("Mass (34.09,35.47), norm(bare) (1.23,1.32), max trace norm < .261.");
    puts("Signed twist (18.60,20.92) overlaps endpoint (19.73,19.75).");
    puts("Direct cosine transform overlaps the derivative form at a=0 and a=1 panels.");
    puts("Trial norm (2.85669,2.85670). Trial G (2.08,2.47), D5 (-.042,-.029).");
    puts("The established full field estimate implies the local .35 disk bound.");
    puts("Unit G (1.19,3.72), D5 (-.108,-.0012), |D9| < 6.1e-7.");
    puts("Upper moments F < .174, H < .00917, J < .000520.");
    puts("Drive factor (.3012,.3015). Physical G (.1085302,.3378723), D5 (-.0008846904,-.0000099602), |D9| < 4.6e-10.");
    puts("Rejected defects: reverse or double twist, reverse or double transform.");
    puts("Rejected sign controls: flip bare, drop imaginary, drop field, modulus, error .40.");
    emit("integrated signed twist with minus sign",co,1000000L);
    emit("norm of trial",norm,100000000L);
    emit("trial D5 in unit source",exact.d5,100000000L);
    emit("D5 in unit source at .35",full.d5,100000000L);
    emit("D5 in unit source at .40",wide.d5,100000000L);
    emit("drive factor",chi,100000000L);
    emit("physical G at .35",times(sq(chi),full.G),10000000L);
    emit("physical D5 at .35",scaled,10000000000L);
    emit("physical majorant for abs(D9)",times(times(fourth(chi),sq(chi)),d9),100000000000000L);

    CHECK(flint_get_num_threads()==1);
    flint_set_num_threads(1);CHECK(flint_get_num_threads()==1);
    finish();return 0;
}
