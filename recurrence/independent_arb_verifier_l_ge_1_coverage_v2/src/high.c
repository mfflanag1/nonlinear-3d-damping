/* High-degree products: every absolute order, frequency band, grouped
   radial cell and slope interface. Use FLINT integers for both ends. */
#include "coverage.h"
#include <flint/fmpz.h>
#define U32 (INT64_C(1)<<32)
#define CAP (INT64_C(1)<<42)
_Static_assert(sizeof(slong)>=8,"64-bit FLINT words required");

static int64_t choose(int a) {
    int64_t x=1;
    for (int j=1;j<=a/2;++j) x=x*(a-j+1)/j;
    return x;
}

static int64_t *read_block(FILE *f,int mode,int order,int width,int fine) {
    int n=mode==3?193:mode==4?33:1;
    expect(f,mode); expect(f,order); expect(f,n); expect(f,fine); expect(f,4);
    int64_t *v=malloc(2*n*width*sizeof *v);
    check(v,"block allocation");
    for (int b=0;b<n;++b) {
        expect(f,b);
        for (int j=0;j<2*width;++j) {
            int64_t t=val(f);
            check(0<=t && t<CAP,"coefficient range");
            v[b*2*width+j]=t;
        }
    }
    return v;
}

/* P=999 mass 2^32 - 1000 sum A, Q analogous with ell(ell+1).
   Cap 2^42 and sum weights <= 2^20 imply sum A,sum B<2^62.
   Slopes and their local integer differences times node fit in slong. */
static void endpoints(int ell,int i,int64_t mass,int64_t a,int64_t b,int64_t u,int64_t v) {
    fmpz_t P,Q,g,t;
    fmpz_init(P); fmpz_init(Q); fmpz_init(g); fmpz_init(t);
    slong den=1000*mass;
    fmpz_set_si(P,999*mass*U32);
    fmpz_mul_ui(Q,P,ell*(ell+1));
    fmpz_set_si(t,a); fmpz_submul_ui(P,t,1000);
    fmpz_set_si(t,b); fmpz_submul_ui(Q,t,1000);
    check(fmpz_sgn(P)>0,"radial derivative budget");
    for (int j=i;j<=i+1;++j) {
        int64_t s=j==i?u:v;
        fmpz_set_si(t,s+j*(v-u));
        fmpz_mul_ui(t,t,den);
        fmpz_sub(g,Q,t); fmpz_mul(g,g,P);
        fmpz_set_si(t,s); fmpz_mul_ui(t,t,den);
        fmpz_submul(g,t,t);
        check(fmpz_sgn(g)>0,"nonpositive radial endpoint");
    }
    fmpz_clear(P); fmpz_clear(Q); fmpz_clear(g); fmpz_clear(t);
}

void high_degree(const Counts *pop) {
    const Counts *p=pop+9;
    int fine=p->fine, width=(fine+3)/4;
    check(width==p->coarse+1 && width<=NMAX,"radial group count");
    int next=0;
    for (int i=0;i<width;++i) for (int j=4*i;j<4*i+4 && j<fine;++j)
        check(j==next++,"fine radius junction");
    check(next==fine,"last radial group");
    FILE *f=input("%s/%d/radial%d.txt",work,p->bits,p->star);
    expect(f,p->star); expect(f,p->bits); expect(f,cfg[9].da); expect(f,cfg[9].nt);
    expect(f,512); expect(f,32); expect(f,p->rows);
    for (int i=0;i<p->rows;++i) expect(f,p->n[i]);
    int64_t *all=read_block(f,11,-1,width,fine);
    int64_t *a[11]={0},*b[11];
    a[1]=read_block(f,3,1,width,fine); a[3]=read_block(f,3,3,width,fine);
    for (int j=0;j<=10;++j) b[j]=read_block(f,4,j,width,fine);
    done(f);
    FILE *s=input("%s/%d/slopes%d.txt",work,p->bits,p->star);
    FILE *sum=input(HIGH "/verify/ledger/%d/summary%d.txt",p->bits,p->star);
    int total=0;
    for (int ell=3;ell<=11;++ell) {
        int n=ell==11?1:spec.hnum[ell!=3]+1;
        expect(sum,ell); expect(sum,n);
        Interval cover[194];
        int64_t mx[2]={0},least=U32;
        if (ell==11) {
            cover[0]=(Interval){0,INFTY,1,1};
            for (int i=0;i<2*width;++i) {
                if (all[i]>mx[i%2]) mx[i%2]=all[i];
                check(1000*all[i] < 999*(i%2?132:1)*U32,"uniform degree");
            }
        } else {
            int64_t **blk=ell==3?a:b;
            int64_t weights[11]={0}, mass=INT64_C(1)<<(2*ell),z=0,y=0;
            for (int j=ell%2;j<=ell;j+=2) {
                check(blk[j],"order missing");
                weights[j]=(j?2:1)*choose(ell+j)*choose(ell-j);
                z+=weights[j]; y+=2*j*j*weights[j];
            }
            check(z==mass && y==ell*(ell+1)*mass,"angular identities");
            int den=ell==3?256:16;
            Tick end=spec.high[ell!=3];
            check(ticks(n-1,den)==end,"high tail join");
            for (int k=0;k<n;++k) {
                expect(s,ell); expect(s,k);
                cover[k]=(Interval){ticks(k,den),k==n-1?INFTY:ticks(k+1,den),0,0};
                int64_t slope[NMAX+1];
                for (int i=0;i<=width;++i) {
                    int64_t x=val(s);
                    check(-CAP<x && x<CAP,"slope range");
                    slope[i]=x;
                    if (least>x) least=x;
                }
                check(1000*slope[width]>-999*U32*(ell+1),"exterior continuation");
                for (int i=0;i<width;++i) {
                    int64_t v[2]={0};
                    for (int t=0;t<2;++t) {
                        for (int j=ell%2;j<=ell;j+=2)
                            v[t]+=weights[j]*blk[j][2*(k*width+i)+t];
                        int64_t up=(v[t]+mass-1)/mass;
                        if (up>mx[t]) mx[t]=up;
                    }
                    endpoints(ell,i,mass,v[0],v[1],slope[i],slope[i+1]);
                }
            }
            total+=n;
        }
        expect(sum,mx[0]); expect(sum,mx[1]); expect(sum,least);
        if (plant==10 && ell==3) --n;
        spectrum(cover,n);
    }
    done(s); done(sum);
    printf("    H orders=14 bands=%d+uniform fine=%d groups=%d radial=%d endpoints=%d PASS\n",
           total,fine,width,total*width,2*total*width);
    free(all); free(a[1]); free(a[3]);
    for (int j=0;j<=10;++j) free(b[j]);
}
