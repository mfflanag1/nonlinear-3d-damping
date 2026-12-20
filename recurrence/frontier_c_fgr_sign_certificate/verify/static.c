#include "orbits.h"
#define DENS 128
#define SIZE (11*DENS/2)
#define MOM 3
#define TRACE 3
#define RANK (MOM+TRACE)
static long inner[TRACE]={ONE/4,5*ONE/4,7*ONE/4};
static long penalties[TRACE]={8,8,8};
static B diag[SIZE+1],linker[SIZE+1],couple[SIZE+1][RANK],small[RANK][RANK];
static B plus_to(B u,B v){arb_add(u,u,v,BITS);return u;}
static void terms(B *m,B y,B beta){
    if(!arb_is_positive(y)){CHECK(arb_is_nonpositive(y));for(int i=0;i<2*MOM-1;i++)m[i]=integer(0);return;}
    B b=frac(695,1000),c=minus(frac(987,10000),beta),gap=root(minus(square(b),scale(2,c)));
    B d=minus(b,gap),e=plus(b,gap),z=root(y),q[2];
    for(int i=0;i<2;i++){
        B f=root(plus(y,i?e:d)),g=slot();arb_atanh(g,divide(z,f),BITS);
        q[i]=scale(2,minus(times(g,f),z));
    }
    B v=times(frac(2,3),times(y,z));
    for(int i=0;i<2*MOM-1;i++){
        m[i]=times(frac(150045,40000),plus(v,times(divide(beta,gap),minus(q[0],q[1]))));
        q[0]=minus(v,times(d,q[0]));q[1]=minus(v,times(e,q[1]));
        v=times(times(y,v),frac(2*i+2,2*i+5));
    }
}
static void allocate(void){
    for(int i=0;i<=SIZE;i++){
        diag[i]=slot();linker[i]=slot();
        for(int j=0;j<RANK;j++)couple[i][j]=slot();
    }
    for(int j=0;j<RANK;j++)for(int k=0;k<RANK;k++)small[j][k]=slot();
}
static void base(B beta){
    for(int j=0;j<RANK;j++)for(int k=0;k<RANK;k++)arb_zero(small[j][k]);
    for(int i=0;i<=SIZE;i++){
        arb_zero(diag[i]);arb_zero(linker[i]);
        for(int j=0;j<RANK;j++)arb_zero(couple[i][j]);
    }
    for(int i=0;i<SIZE;i++){
        int mark=used;
        B t=frac(i*i,29*DENS*DENS);
        if(arb_gt(t,integer(1))){used=mark;continue;}
        B y=upper(Y(t)),moment[2*MOM-1];terms(moment,y,beta);
        B unit=frac(1,6*DENS);
        B cell=times(unit,moment[0]);
        plus_to(diag[i],scale(-2,cell));plus_to(diag[i+1],scale(-2,cell));plus_to(linker[i],scale(-1,cell));
        for(int j=0;j<MOM;j++){
            B h=times(frac(1,DENS),unit);
            plus_to(couple[i][j],scale(3*i+1,times(h,moment[j])));
            plus_to(couple[i+1][j],scale(3*i+2,times(h,moment[j])));
            for(int k=0;k<MOM;k++){
                B d=times(frac(-2,DENS),h);
                plus_to(small[j][k],scale(3*i*i+3*i+1,times(d,moment[j+k])));
            }
        }
        used=mark;
    }
}
static B traces(I lam){
    B extra=integer(0);
    for(int j=0;j<TRACE;j++){
        int mark=used;long a=inner[j],r=a+ONE/1024,x=sqlo(a);CHECK(x==sqhi(a)&&a%(ONE/DENS)==0);
        I z=pole(a,r,lam,ANGMAX);
        CHECK(z.l>r&&up(flight(r,r,r,r,ANGMAX).mean.h,lam.h)<2*ONE);
        Orbit o=flight(a,z.l,r,z.h,ANGMAX);I g=iv(sqlo(z.l)-sqhi(r),sqhi(z.h)-x);
        int l=0,h=0;B err=integer(0);
        for(int i=(int)(a/(ONE/DENS));i<4*DENS;i++){
            int saved=used;
            I w=wave(&o,mx(0,sqlo(i*(ONE/DENS))-sqhi(r)),sqhi((i+1)*(ONE/DENS))-x,g,&l,&h);
            B m=frac(w.l+w.h,2*ONE),rad=frac(w.h-w.l,2*ONE);
            plus_to(err,times(square(rad),frac(DENS,i*(i+1))));
            plus_to(couple[i][j+MOM],times(m,frac(-DENS,i)));
            plus_to(couple[i+1][j+MOM],times(m,frac(DENS,i+1)));
            used=saved;
        }
        arb_set(small[j+MOM][j+MOM],frac(-1,penalties[j]));
        plus_to(extra,scale(penalties[j],err));
        used=mark;
    }
    return extra;
}
/* Symmetric scalar elimination with the dense border retained. */
static int index_at(B tau){
    B a=scale(DENS,tau);int neg=0;
    for(int i=1;i<SIZE;i++)plus_to(diag[i],scale(2,a));
    for(int i=1;i<SIZE;i++){
        int mark=used;
        B p=diag[i];CHECK(arb_is_positive(p)||arb_is_negative(p));neg+=arb_is_negative(p);
        B x=minus(linker[i],a);
        if(i+1<SIZE)plus_to(diag[i+1],divide(scale(-1,square(x)),p));
        for(int j=0;j<RANK;j++){
            B ratio=divide(scale(-1,couple[i][j]),p);
            if(i+1<SIZE)plus_to(couple[i+1][j],times(ratio,x));
            for(int k=j;k<RANK;k++)plus_to(small[j][k],times(ratio,couple[i][k]));
        }
        used=mark;
    }
    for(int i=0;i<RANK;i++){
        B p=small[i][i];CHECK(arb_is_positive(p)||arb_is_negative(p));neg+=arb_is_negative(p);
        for(int j=i+1;j<RANK;j++)for(int k=j;k<RANK;k++)
            plus_to(small[j][k],divide(scale(-1,times(small[i][j],small[i][k])),p));
    }
    return neg;
}
static void measure(long l,long r,long tau,long errmax){
    int save=used;
    I lam=iv(rat(l,10000),du(r,10000));B beta=square(frac(r,20000));
    base(beta);B e=traces(lam);
    long err=rounded(scale(1000000,e),1);
    int n=index_at(frac(tau,1000));
    printf("%ld %ld   index %d   tau/1000 %ld   error/10^6 %ld\n",l,r,n,tau,err);
    CHECK(n==RANK&&err<=1000*errmax);used=save;
}
int main(int argc,char **argv){
    start();init_orbits();allocate();
    if(argc==2&&strcmp(argv[1],"omit-traces")==0){
        base(square(frac(5925,20000)));
        for(int j=MOM;j<RANK;j++)arb_set_si(small[j][j],-1);
        int n=index_at(frac(565,1000));
        CHECK(n==RANK);
        finish();return 0;
    }
    CHECK(argc==1);
    const long test[]={334,348,368,396,434,488,565};
    const long err[]={27,27,28,29,30,32,33};
    for(long i=0;i<7;i++)measure(5050+125*i,5175+125*i,test[i],err[i]);
    finish();return 0;
}
