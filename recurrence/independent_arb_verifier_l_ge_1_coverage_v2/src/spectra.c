/* Bind each finite slab to its orbit configuration and raw source rows.
   All endpoints are integer multiples of 10^-15. */
#include "coverage.h"

static FILE *raw(const char *pkg,const Counts *p,const char *name) {
    FILE *f=input("%s/verify/logs/%d/%s%d.txt",pkg,p->bits,name,p->star);
    expect(f,p->star); expect(f,p->bits);
    return f;
}
static void fields(FILE *f,int n) {
    while (n-->0) check(val(f)>=0,"negative coefficient");
}

static void regular(const Counts *pop,int k,const char *name,int harmonics,int den,int lo,int hi) {
    const Counts *p=pop+k;
    FILE *f=raw(k<4?DIP:QUAD,p,name);
    expect(f,cfg[k].da); expect(f,cfg[k].db); expect(f,cfg[k].nt);
    expect(f,harmonics); expect(f,den); expect(f,lo); expect(f,hi);
    expect(f,p->rows); expect(f,p->boxes);
    if (k==5) expect(f,p->diag);
    else { expect(f,den==256?6:2); expect(f,den==256?32:64); }
    for (int i=lo;i<hi;++i) {
        expect(f,i); fields(f,k==5?1:3);
    }
    done(f);
}

/* Traces are auxiliary constraints on entire frequency cells. They
   select individual pericentres and have no orbit-tiling requirement. */
static void traces(const Counts *p,int quad,const char *name,int nt,int den,int lo,int hi,int step) {
    FILE *f=raw(quad?QUAD:DIP,p,name);
    expect(f,nt); expect(f,128); expect(f,16); expect(f,p->coarse);
    expect(f,den); expect(f,lo); expect(f,hi); expect(f,step);
    int64_t err=val(f);
    check(err>0 && err<U36/14 && step%32==0 && 65536%nt==0,"trace setup");
    for (int i=lo;i<hi;++i) {
        expect(f,i); int64_t n=val(f),c=val(f);
        check(n>=1 && n<256 && c>=0 && c<=1 && val(f)>0,"trace cell");
    }
    done(f);
}

static void strip_counts(const Counts *pop,int k,const char *name,int width) {
    const Counts *p=pop+k;
    FILE *f=raw(k==3?DIP:QUAD,p,name);
    if (k!=3) expect(f,p->rows);
    expect(f,cfg[k].da); expect(f,cfg[k].nt);
    if (k==3) expect(f,p->rows);
    if (k==8) expect(f,256);
    for (int i=0;i<p->rows;++i) {
        expect(f,i); expect(f,p->n[i]); fields(f,width-2);
    }
    done(f);
}

static void add(Interval *v,int *count,Tick l,Tick u) {
    check(*count<2700 && l<u,"spectral slab");
    v[(*count)++]=(Interval){l,u,0,0};
}
static void far(const Counts *pop,int k,int end,int count,Interval *v,int *n) {
    const Counts *p=pop+k;
    FILE *f=raw(k==2?DIP:QUAD,p,"far");
    expect(f,cfg[k].da); expect(f,cfg[k].nt); expect(f,16); expect(f,128);
    expect(f,p->rows); expect(f,p->boxes); expect(f,count);
    int x=256;
    for (int i=0;i<count;++i) {
        int y=x+x/96;
        if (y>end*128) y=end*128;
        expect(f,i); expect(f,x); expect(f,y); fields(f,1);
        add(v,n,ticks(x,128),ticks(y,128));
        x=y;
    }
    done(f);
    check(x==end*128,"far-edge schedule");
}

void dipole(const Counts *pop) {
    const int second=pop->star==200;
    const Tick *joins=spec.dip[second];
    Interval v[2701];
    int n=0;
    FILE *f=raw(DIP,pop,"signed");
    int sw=second?180:250, left=second?88:123, cut=second?168:288;
    int bands=second?11:12;
    expect(f,cfg[1].da); expect(f,cfg[1].db); expect(f,cfg[1].nt);
    expect(f,sw); expect(f,pop[1].rows); expect(f,bands);
    for (int i=0;i<bands;++i) {
        int64_t a=val(f),b=val(f);
        expect(f,pop[1].boxes); fields(f,3);
        add(v,&n,ticks(a,2048),ticks(b,2048));
    }
    done(f);
    check(v[n-1].hi==joins[1] && joins[1]==ticks(sw,2048) && ticks(cut,1024)==joins[2],"mixed joins");
    int cut_at[6]={0,n,0,0,0,0};
    regular(pop,0,"low",4,1024,left,cut);
    regular(pop,2,"centre",second?8:5,512,cut/2,288);
    traces(pop,0,"rows",1024,1024,left,cut,384);
    traces(pop,0,"rc",512,512,cut/2,288,512);
    regular(pop,0,"kinetic",second?27:17,256,144,512);
    for (int i=left;i<cut;++i) if (2*i>=sw)
        add(v,&n,ticks(i,1024),ticks(i+1,1024));
    cut_at[2]=n;
    for (int i=cut/2;i<288;++i) add(v,&n,ticks(i,512),ticks(i+1,512));
    cut_at[3]=n;
    for (int i=144;i<512;++i) add(v,&n,ticks(i,256),ticks(i+1,256));
    cut_at[4]=n;
    far(pop,2,24,260,v,&n); cut_at[5]=n;
    check(n==spec.dnum[second],"dipole count");
    f=input(DIP "/verify/logs/%d/cells%d.tsv",pop->bits,pop->star);
    const char *tags[]={"moment","low","centre","kinetic","far"};
    for (int j=0;j<5;++j) {
        check(v[cut_at[j]].lo==joins[j] && v[cut_at[j+1]-1].hi==joins[j+1],"dipole block edge");
        for (int i=cut_at[j];i<cut_at[j+1];++i) {
            Tick l=ticks(val(f),2048),u=ticks(val(f),2048);
            char tag[24];
            check(fscanf(f,"%23s",tag)==1 && !strcmp(tag,tags[j]),"dipole tag");
            int64_t choice=val(f), num=val(f);
            check(choice>=0 && choice<=2 && num>0 && num<U36,"dipole ceiling");
            check(l==v[i].lo && u==v[i].hi,"dipole raw and ledger endpoints");
            v[i]=(Interval){l,u,0,0};
        }
    }
    done(f);
    strip_counts(pop,3,"inf",8);
    f=input(DIP "/verify/logs/%d/tail%d.txt",pop->bits,pop->star);
    int64_t tail=val(f); done(f);
    check(tail>0 && tail<U36,"D tail evidence");
    add(v,&n,24*UNIT,INFTY);
    if (plant==6) {
        /* A length-preserving overlap to the left of a 10^-15 hole. */
        const int i=cut_at[3];
        v[i].lo--; v[i].hi--;
    }
    if (plant==8) v[n-2].openhi=v[n-1].openlo=1;
    spectrum(v,n);
    printf("    D slabs %d+%d+%d+368+260=%d and [24,inf) raw joins & trace rows PASS\n",
           bands,cut_at[2]-bands,cut_at[3]-cut_at[2],n-1);
}

void quadrupole(const Counts *pop) {
    Interval v[2701];
    int n=0,cut_at[5]={0};
    regular(pop,5,"low",29,256,0,288);
    regular(pop,5,"kin",24,256,288,512);
    traces(pop,1,"trace",1024,512,96,576,512);
    FILE *f=raw(QUAD,pop,"slow");
    expect(f,cfg[7].da); expect(f,cfg[7].nt); expect(f,8192); expect(f,1536);
    expect(f,pop[7].rows); expect(f,pop[7].boxes);
    int64_t bound=val(f);
    check(bound>0 && bound<3*U36/16,"slow frequency cap");
    for (int i=0;i<1536;++i) {
        expect(f,i); fields(f,1);
        add(v,&n,ticks(i,8192),ticks(i+1,8192));
    }
    done(f);
    cut_at[1]=n;
    for (int i=96;i<576;++i) add(v,&n,ticks(i,512),ticks(i+1,512));
    cut_at[2]=n;
    for (int i=288;i<512;++i) add(v,&n,ticks(i,256),ticks(i+1,256));
    cut_at[3]=n;
    far(pop,6,64,356,v,&n);
    cut_at[4]=n;
    f=input(QUAD "/verify/logs/%d/cells%d.tsv",pop->bits,pop->star);
    for (int j=0;j<4;++j) {
        check(cut_at[j+1]-cut_at[j]==spec.qnum[j] && v[cut_at[j]].lo==spec.quad[j] &&
              v[cut_at[j+1]-1].hi==spec.quad[j+1],"Q manuscript blocks");
        for (int i=cut_at[j];i<cut_at[j+1];++i) {
            Tick l=ticks(val(f),8192),u=ticks(val(f),8192);
            expect(f,j+1); fields(f,3); int64_t y=val(f);
            check(l==v[i].lo && u==v[i].hi && y>0 && y<160*U36,"Q ledger");
            /* The first two blocks also require a complete ordinary interval. */
            if (j<=1) {
                int64_t t=l/(UNIT/256);
                check(0<=t && t<288 && u<=ticks(t+1,256),"ordinary containment");
            }
            v[i]=(Interval){l,u,0,0};
        }
    }
    done(f);
    strip_counts(pop,4,"inf",13); strip_counts(pop,8,"degree",261);
    f=input(QUAD "/verify/logs/%d/tail%d.tsv",pop->bits,pop->star);
    expect(f,pop->star); expect(f,1); expect(f,1); expect(f,64);
    expect(f,spec.cone); expect(f,spec.large);
    fields(f,5+6+4);
    for (int j=0;j<3;++j) {
        int64_t z=val(f);
        check(z>0 && z<U36,"Q three tail tests");
    }
    done(f);
    add(v,&n,64*UNIT,INFTY);
    if (plant==5) { --n; memmove(v+2240,v+2241,(n-2240)*sizeof *v); }
    spectrum(v,n);
    /* Work in omega/ell so both infinite families have constant ends. */
    Interval cone[3]={{0,spec.split,1,0},{spec.split,ticks(54,1),1,0},{ticks(spec.cone,1),INFTY,0,1}};
    if (plant==11) cone[2].lo++;
    spectrum(cone,3);
    check(5*64<6*spec.cone,"cone rescaling");
    printf("    Q slabs 1536+480+224+356=%d and [64,inf) cone [54,inf) split 6/5 PASS\n",n-1);
}
