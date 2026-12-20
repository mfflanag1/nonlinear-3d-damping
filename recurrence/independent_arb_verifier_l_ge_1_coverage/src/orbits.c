/* Source-driven candidate grid vs. independent, monotone profile cut. */
#include "coverage.h"
#include <float.h>
_Static_assert(sizeof(double)==8 && DBL_MANT_DIG==53 && FLT_RADIX==2,"binary64 tables");
typedef struct { double lo,hi; } Pair;
typedef struct { Pair w,d,H,m; } Node;
typedef struct { Tick a,A,b,B; } Box;
static Node nodes[NMAX+1];

static void encloses(Pair z, const arb_t a) {
    arb_t lo,hi;
    arb_init(lo); arb_init(hi);
    arb_set_d(lo,z.lo); arb_set_d(hi,z.hi);
    check(arb_lt(lo,a)&&arb_lt(a,hi),"Arb knot not strictly inside source interval");
    arb_clear(lo); arb_clear(hi);
}

static int read_table(const Profile *p,int star,int bits) {
    FILE *f=input("%s/%d/%d.bin",work,bits,star);
    Pair h[8];
    check(fread(h,sizeof(Pair),8,f)==8,"table header");
    int fields[]={star,bits,4096,65536};
    for (int k=0;k<4;++k)
        check(h[k].lo<fields[k] && h[k].hi>fields[k] && h[k].hi-h[k].lo<1e-6,"table identity");
    encloses(h[5],p->R); encloses(h[6],p->C);
    int fine=1+(int)(h[5].hi*512);
    arb_t t;
    arb_init(t);
    arb_set_si(t,fine-1); arb_mul_2exp_si(t,t,-9);
    check(arb_lt(t,p->R),"last radial cell");
    arb_set_si(t,fine); arb_mul_2exp_si(t,t,-9);
    check(arb_lt(p->R,t),"surface inside radial mesh");
    arb_clear(t);
    check(128*h[6].lo>p->circle && 128*h[6].hi<p->circle+1,"circular mesh");
    check(128*h[5].lo>p->last && 128*h[5].hi<p->last+1,"surface mesh");
    check(!fseek(f,0,SEEK_END) && ftell(f)==16*(8+4*(40960+1)+65537),"table length");
    for (int i=0;i<=p->last;++i) {
        check(!fseek(f,16*(8+4*32*i),SEEK_SET) && fread(nodes+i,sizeof(Node),1,f)==1,"table knot");
        encloses(nodes[i].w,p->w+i); encloses(nodes[i].d,p->d+i);
    }
    check(!fclose(f),"table close");
    return fine;
}

/* No floating point interpolation. For i<j the lower secant endpoint
   has sign W_j^- - W_i^+. The margin guards dominate every widening in
   slope and h.h (see report). W'_i < 0, also checked below. */
static int keep(int i,int j) {
    check(nodes[i].d.hi < -0x1p-45,"diagonal sign guard");
    if (i==j) return 1;
    double diff=nodes[j].w.lo-nodes[i].w.hi;
    check(diff < -0x1p-45 || diff > 0x1p-45,"secant sign guard");
    return diff<0;
}

/* Independent occupancy test at a lower corner. Monotonicity of W[X,B]
   suffices for the entire excluded suffix, including the h=0 boundary. */
static int occupied(const Profile *p,int i,int j) {
    if (j>p->last) return 0;
    if (i==j) {
        check(arb_is_negative(p->d+i),"diagonal test");
        return 1;
    }
    if (arb_lt(p->w+j,p->w+i)) return 1;
    check(arb_lt(p->w+i,p->w+j),"unresolved secant");
    return 0;
}
static void erase(Box *v,int *m,int t) {
    check(t>=0 && t<*m,"deletion index");
    --*m;
    memmove(v+t,v+t+1,(*m-t)*sizeof *v);
}

/* Probe mutations only after extraction, before checking the union. */
static void alter(Box *v,int *m,int i,int da,int db,const Profile *p) {
    if (i==20) {
        if (plant==1) erase(v,m,12);
        if (plant==4) v[12].B-=1000;             /* exactly 10^-12 */
        if (plant==9) v[12]=v[11];              /* population preserved */
    }
    if (i==0 && plant==2) erase(v,m,100);
    if (i==0 && plant==7) erase(v,m,*m-1);      /* (0,R) */
    if (i+da>p->circle && plant==3) erase(v,m,(p->circle-i)/db);
}

/* A row is a closed rectangular strip intersected with a<=b. For each
   b interval require reach across its complete clipped pericentre span.
   Then require a gapless b chain to a certified empty suffix. */
static void row_union(const Profile *p,const Box *v,int m,int i,int da) {
    Tick x=i*STEP, X=(i+da)*STEP, end=x;
    int circle=0, radial=0;
    for (int j=0;j<m;++j) {
        Box z=v[j];
        if (z.a<=p->circle*STEP && z.A>=(p->circle+1)*STEP &&
            z.b<=p->circle*STEP && z.B>=(p->circle+1)*STEP) circle=1;
        if (z.a==0 && z.b<=p->last*STEP && z.B>=(p->last+1)*STEP) radial=1;
    }
    if (i+da>p->circle && !circle) gap("J-max",i,p->circle*STEP,(p->circle+1)*STEP);
    if (i==0 && !radial) gap("radial-corner",i,p->last*STEP,(p->last+1)*STEP);
    for (int j=0;j<m;++j) {
        const Box z=v[j];
        check(z.a==x && z.B>z.b && z.b>=x && z.A==(X<z.B?X:z.B),"clipped pericentre span");
        if (z.b>end) gap("orbit-gap",i,end,z.b);
        if (z.B>end) end=z.B;
    }
    if (end%STEP || occupied(p,i,(int)(end/STEP))) gap("orbit-suffix",i,end,end);
    check(m>0 && !((v[m-1].b)%STEP) && occupied(p,i,(int)(v[m-1].b/STEP)),"last occupied corner");
}

static void scan(int cfgid, const Counts *pop) {
    const Config c=cfg[cfgid];
    const char *prefix=cfgid<4?"dip":cfgid<9?"quad":"hd";
    FILE *f=input(OLD "/unblind/p2/scan/%s_%c_%d.scan.txt",prefix,'A'+cfgid,pop->star);
    int key,bits,da,db,nt,pn,rows,boxes;
    check(fscanf(f,"config key=%d bits=%d DA=%d DB=%d NT=%d PN=%d rows=%d boxes=%d",
                 &key,&bits,&da,&db,&nt,&pn,&rows,&boxes)==8,"release 35 scan");
    check(key==pop->star && bits==160 && da==c.da && db==c.db && nt==c.nt && pn==c.pn &&
          rows==pop->rows && boxes==pop->boxes && !fclose(f),"release 35 configuration");
}

/* Fractions are of a quarter turn for x,u, or of [0,1] for h,t. */
static void panels(int n) {
    check(n>0 && 65536%n==0,"panel divisor");
    int end=0;
    for (int j=0;j<n;++j) {
        check(j*(65536/n)==end,"panel seam");
        end=(j+1)*(65536/n);
    }
    check(end==65536,"panel end");
}

void orbits(Counts *pop,const Profile *p,int star,int bits) {
    int fine=read_table(p,star,bits);
    check(fine==spec.fine[star==200],"published radial subdivision");
    for (int k=0;k<10;++k) {
        const Config c=cfg[k];
        const int da=c.da/32, db=c.db/32;
        Counts *z=pop+k;
        z->star=star; z->bits=bits; z->coarse=p->last; z->fine=fine;
        panels(c.nt); panels(c.pn); check(c.nt%c.pn==0,"polar step");
        if (k==8) panels(256);
        if (k==9) { panels(512); panels(32); }
        Tick edge=0;
        int surface=0;
        for (int i=0;i<=p->circle;i+=da) {
            Box v[NMAX+1];
            int m=0,j=i;
            if (i*STEP>edge) gap("strip-gap",i,edge,i*STEP);
            for (; j<=p->last && keep(i,j); j+=db) {
                int top=i+da<j+db?i+da:j+db;
                v[m++]=(Box){i*STEP,top*STEP,j*STEP,(j+db)*STEP};
                z->diag+=(j<i+da);
            }
            if (plant && k==0 && star==150 && bits==160) alter(v,&m,i,da,db,p);
            row_union(p,v,m,i,da);
            edge=(i+da)*STEP;
            check(j+db<=NMAX,"radial lookup reach");
            surface+=(j>p->last);
            if (certificate)
                fprintf(certificate,"%d\t%d\t%c\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%s\n",
                    star,bits,'A'+k,z->rows,32*i,32*(i+da),32*i,32*j,c.db,m,
                    j>p->last?"R":"h<0",i==0?"(0,R)":i+da>p->circle?"(C,C)":"-");
            z->n[z->rows++]=m; z->boxes+=m;
        }
        check(edge>p->circle*STEP && z->rows==p->circle/da+1,"last strip");
        check(z->diag==p->circle/db+1,"diagonal count");
        int layout=da==1?0:db==1?1:2;
        check(z->boxes==spec.mesh[layout][2+(star==200)],"manuscript population");
        if (bits==160) scan(k,z);
        printf("  %d/%d %c %dx%d x=%d u=%d strips=%d boxes=%d diag=%d stops(h,R)=%d,%d\n",
            star,bits,'A'+k,c.da,c.db,c.nt,c.pn,z->rows,z->boxes,z->diag,z->rows-surface,surface);
    }
}
