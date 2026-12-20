/* Arb arithmetic with arena-scoped temporaries. */
#include <flint/arb.h>
#include <flint/flint.h>
#include <stdlib.h>
#include <stdint.h>
#include <inttypes.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(long)==8,"need 64-bit long");
#define CHECK(condition) do {if(!(condition)){fprintf(stderr,"Rejected %s:%d %s\n",__FILE__,__LINE__,#condition);exit(2);}}while(0)
#ifndef BITS
#define BITS 128
#endif
#define CAP 131072
typedef arb_ptr B;
static B pool;
static int used;
static B slot(void){ CHECK(used<CAP); return pool+used++; }
static B integer(long v){B z=slot();arb_set_si(z,v);return z;}
static B plus(B x,B y){B z=slot();arb_add(z,x,y,BITS);return z;}
static B minus(B x,B y){B z=slot();arb_sub(z,x,y,BITS);return z;}
static B times(B x,B y){B z=slot();arb_mul(z,x,y,BITS);return z;}
static B scale(long n,B x){B z=slot();arb_mul_si(z,x,n,BITS);return z;}
static B divide(B x,B y){CHECK(!arb_contains_zero(y)); B z=slot();arb_div(z,x,y,BITS);return z;}
static B frac(long n,long d){return divide(integer(n),integer(d));}
static B square(B x){return times(x,x);}
static B root(B x){CHECK(arb_is_nonnegative(x));B z=slot();arb_sqrt(z,x,BITS);return z;}
static B positive_part(B x){B z=slot();arb_nonnegative_part(z,x);return z;}
static B hull(B x,B y){B z=slot();arb_union(z,x,y,BITS);return z;}
static B upper(B x){CHECK(arb_is_finite(x));B z=integer(0);arb_get_ubound_arf(arb_midref(z),x,BITS);return z;}
static B lower(B x){CHECK(arb_is_finite(x));B z=integer(0);arb_get_lbound_arf(arb_midref(z),x,BITS);return z;}
static B add_error(B x,B err){B z=slot();arb_set(z,x);arb_add_error(z,err);return z;}
static long rounded(B x,int up){
    arf_t y;arf_init(y);
    if(up) arb_get_ubound_arf(y,x,BITS); else arb_get_lbound_arf(y,x,BITS);
    CHECK(arf_is_finite(y)&&arf_cmpabs_2exp_si(y,62)<0);
    long v=arf_get_si(y,up?ARF_RND_CEIL:ARF_RND_FLOOR);arf_clear(y);return v;
}
/* These are true outward bounds. Only the transcript is quantized. */
static void record24(const char *what,B x){
    int begin=used;
    B y=scale(1L<<24,x);
    printf("%s in [%ld,%ld] * 2^-24\n",what,rounded(y,0),rounded(y,1));
    used=begin;
}
static void show(const char *what,B x){
    printf("%s ",what);arb_printn(x,19,0);printf("\n");fflush(stdout);
}
static B poly(B x,const long c[],int len){
    B p=integer(0);
    for (int j=len-1;j>=0;j--) p=plus(integer(c[j]),times(x,p));
    return p;
}
static long num[]={1000000,-39450,-1239258,420577,-162871};
static long den[]={1000000,4793897,4409199,-1746383,807846};
/* Shot 4, Lemma 2. Variable t=r^2/29, central normalization. */
static B Y0(B t){return divide(poly(t,num,5),poly(t,den,5));}
static B Y(B t){return add_error(Y0(t),times(frac(15,100000),t));}
static B Q0(B t){
    long n[4],d[4];for(int i=0;i<4;i++){n[i]=(i+1)*num[i+1];d[i]=(i+1)*den[i+1];}
    return times(frac(-2,29),divide(minus(poly(t,n,4),times(Y0(t),poly(t,d,4))),poly(t,den,5)));
}
static void start(void){
    setbuf(stdout,NULL);flint_set_num_threads(1);CHECK(flint_get_num_threads()==1);
    pool=_arb_vec_init(CAP);
}
static void finish(void){_arb_vec_clear(pool,CAP);flint_cleanup();}
