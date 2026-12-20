#include "coverage.h"
#include <stdarg.h>
#include <errno.h>
#include <ctype.h>

const char *work;
int plant;
FILE *certificate;

FILE *input(const char *fmt, ...) {
    char path[4096];
    va_list args;
    va_start(args,fmt);
    int n=vsnprintf(path,sizeof path,fmt,args);
    va_end(args);
    check(n>0 && n<(int)sizeof path,"path");
    FILE *f=fopen(path,"rb");
    if (!f) { perror(path); exit(2); }
    return f;
}
int integer_end(FILE *f) {
    int x;
    do x=fgetc(f); while (x!=EOF && isspace(x));
    if (x==EOF) { check(!ferror(f),"read"); return 1; }
    check(ungetc(x,f)!=EOF,"ungetc");
    return 0;
}
void done(FILE *f) {
    check(integer_end(f) && !fclose(f),"extra input");
}
int64_t val(FILE *f) {
    char field[32],*end;
    check(fscanf(f,"%31s",field)==1 && strlen(field)<=20,"missing or long integer");
    errno=0;
    long long x=strtoll(field,&end,10);
    check(!errno && !*end && end>field,"integer format");
    return x;
}
void expect(FILE *f,int64_t field) {
    int64_t v=val(f);
    if (field!=v) {
        fprintf(stderr,"expected %" PRId64 ", got %" PRId64 "\n",field,v);
        exit(2);
    }
}

Tick ticks(int64_t n,int64_t den) {
    check(n>=0 && den>0 && den<=UNIT && !(UNIT%den) && n<=100*den,"lattice");
    return n*(UNIT/den);
}

void gap(const char *why,int i,Tick left,Tick right) {
    fprintf(stderr,"REJECT %d %s index=%d left=%" PRId64 " right=%" PRId64 " unit=1e-15\n",plant,why,i,left,right);
    exit(1);
}

/* Union of intervals ordered by left endpoint. Track the covered
   endpoint and whether it is included. A single lost point counts. */
void spectrum(const Interval *v,int n) {
    Tick end=0;
    int open=0;
    for (int i=0;i<n;++i) {
        Interval a=v[i];
        check(a.lo>=0 && a.hi>a.lo && (!i||v[i-1].lo<=a.lo),"spectral interval order");
        if (a.lo>end) gap("frequency-gap",i,end,a.lo);
        if (a.lo==end && open && a.openlo) gap("missing-point",i,end,end);
        if (a.hi>end) { end=a.hi; open=a.openhi; }
        else if (a.hi==end) open&=a.openhi;
    }
    if (end!=INFTY) gap("missing-tail",n,end,INFTY);
}

int main(int argc,char **argv) {
    check(argc==3 || (argc==4 && !strcmp(argv[2],"--plant")),
          "usage: coverage WORK ROWS.tsv | coverage WORK --plant ID");
    work=argv[1];
    if (argc==4) {
        char *end;
        long id=strtol(argv[3],&end,10);
        check(!*end && 1<=id && id<=14,"control index");
        plant=(int)id;
    } else {
        certificate=fopen(argv[2],"wx");
        check(certificate,"new row certificate");
        fprintf(certificate,"star\tbits\tconfig\tstrip\ta0\ta1\tb0\tb1\tstep\tcells\tstop\tcorner\n");
    }
    flint_set_num_threads(1);
    check(flint_get_num_threads()==1,"serial");
    printf("FLINT/Arb precision=%d threads=1 scale=%" PRId64 "\n",PREC,UNIT);
    parameters();
    int64_t total=0, row_count=0;
    for (int star=150;star<=200;star+=50) {
        Profile p;
        integrate(&p,star);
        for (int bits=160;bits<=224;bits+=64) {
            Counts pop[10]={0};
            orbits(pop,&p,star,bits);
            dipole(pop); quadrupole(pop); high_degree(pop);
            for (int k=0;k<10;++k) {
                total+=pop[k].boxes; row_count+=pop[k].rows;
            }
        }
        dispose(&p);
    }
    check(!plant,"planted error escaped detection");
    check(!fclose(certificate),"write row certificate");
    check(row_count==13124 && total==5620276,"overall populations");
    printf("PASS A-J native-traces=40 strips=%" PRId64 " boxes=%" PRId64
           " uncovered=0 missing-corners=0 frequency-gaps=0 open-junctions=0\n",row_count,total);
    flint_cleanup();
    return 0;
}
