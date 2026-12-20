/* Velocity majorant and finite element inertia test. The bordered
   elimination follows v1 index.c, with a new singular moment rule. */
#define DENS 256
#define SIZE (11*DENS/2)
#define INNER (DENS/128)
#define OUTER (DENS*341/64)
#define MOM 3
#define ORD (2*MOM-1)
#define ZCUT 64
#define DEEP 36
static B diag[SIZE+1],linker[SIZE+1],couple[SIZE+1][MOM],small[MOM][MOM];
static void accumulate(B u,B v){arb_add(u,u,v,BITS);}
static B slope_h, slope_l, beta_max, weight_max;
static int moments_done;
static long mass_cap24;

/* Angular bins use the right endpoint of z=|cos(v,x)|. Last cap uses
   AM-GM before integration. y and low are outward point values. */
static void terms(B *m,B x,B y,B low){
    CHECK(arb_is_positive(low));
    B v[ORD],sqrt_y=root(y),qscale=times(beta_max,divide(y,low));
    v[0]=times(frac(2,3),times(y,sqrt_y));
    for(int j=1;j<ORD;j++)v[j]=times(times(y,v[j-1]),frac(2*j,2*j+3));
    for(int j=0;j<ORD;j++)m[j]=times(weight_max,v[j]);
    B e=scale(2,times(slope_l,x));
    for(int i=1;i<ZCUT+DEEP;i++){
        int mark=used;
        B width=i<ZCUT?frac(1,ZCUT):frac(1,(long)ZCUT<<(i-ZCUT+1));
        B z=i<ZCUT?frac(i,ZCUT):minus(integer(1),width);
        B f=times(e,minus(integer(1),square(z)));
        B c=minus(slope_h,f),g=divide(times(f,y),c);
        CHECK(arb_is_positive(c)&&arb_is_positive(g));
        B t=root(plus(y,g)),a=slot();arb_atanh(a,divide(sqrt_y,t),BITS);
        B w=divide(times(times(weight_max,width),qscale),c);
        B moment=scale(2,minus(times(a,t),sqrt_y));
        for(int j=0;j<ORD;j++){
            accumulate(m[j],times(w,moment));
            moment=minus(v[j],times(g,moment));
        }
        used=mark;
    }
    B cap=frac(1,(long)ZCUT<<DEEP);
    B f=scale(2,times(times(weight_max,qscale),
                  root(divide(times(cap,y),times(slope_h,e)))));
    for(int j=0;j<ORD;j++){
        accumulate(m[j],divide(f,integer(2*j+1)));
        f=times(f,y);
    }
    CHECK(arb_lt(m[0],integer(20)));
    mass_cap24=mx(mass_cap24,rounded(scale(1L<<24,m[0]),1));
    moments_done++;
}
static void allocate(void){
    for(int i=0;i<=SIZE;i++){
        diag[i]=integer(0);linker[i]=integer(0);
        for(int j=0;j<MOM;j++)couple[i][j]=integer(0);
    }
    for(int j=0;j<MOM;j++)for(int k=0;k<MOM;k++)small[j][k]=integer(0);
}
static void base(void){
    for(int i=INNER;i<OUTER;i++){
        int mark=used;
        B x=frac(i*i,DENS*DENS);
        B y=upper(Y(divide(x,integer(29))));
        B low=lower(Y(frac((i+1)*(i+1),29*DENS*DENS)));
        B moment[ORD];terms(moment,x,y,low);
        B unit=frac(1,6*DENS);
        B cell=times(unit,moment[0]);
        accumulate(diag[i],scale(-2,cell));accumulate(diag[i+1],scale(-2,cell));
        accumulate(linker[i],scale(-1,cell));
        for(int j=0;j<MOM;j++){
            B h=times(frac(1,DENS),unit);
            accumulate(couple[i][j],scale(3*i+1,times(h,moment[j])));
            accumulate(couple[i+1][j],scale(3*i+2,times(h,moment[j])));
            for(int k=j;k<MOM;k++){
                B d=times(frac(-2,DENS),h);
                accumulate(small[j][k],scale(3*i*i+3*i+1,times(d,moment[j+k])));
            }
        }
        used=mark;
    }
}
/* Symmetric scalar elimination in nodal order then moment order. */
static int index_at(B tau){
    B a=scale(DENS,tau);int neg=0;
    for(int i=1;i<SIZE;i++)accumulate(diag[i],scale(2,a));
    for(int i=1;i<SIZE;i++){
        int mark=used;
        B p=diag[i];CHECK(arb_is_positive(p)||arb_is_negative(p));if(arb_is_negative(p)){
            neg++; printf("node %d ",i); record24("negative pivot",p);
        }
        B x=minus(linker[i],a);
        if(i+1<SIZE)accumulate(diag[i+1],divide(scale(-1,square(x)),p));
        for(int j=0;j<MOM;j++){
            B ratio=divide(scale(-1,couple[i][j]),p);
            if(i+1<SIZE)accumulate(couple[i+1][j],times(ratio,x));
            for(int k=j;k<MOM;k++)accumulate(small[j][k],times(ratio,couple[i][k]));
        }
        used=mark;
    }
    for(int i=0;i<MOM;i++){
        B p=small[i][i];CHECK(arb_is_positive(p)||arb_is_negative(p));if(arb_is_negative(p)){
            neg++; printf("moment %d ",i); record24("negative pivot",p);
        }
        for(int j=i+1;j<MOM;j++)for(int k=j;k<MOM;k++)
            accumulate(small[j][k],divide(scale(-1,times(small[i][j],small[i][k])),p));
    }
    return neg;
}
static B natural_log(B x){CHECK(arb_is_positive(x));B z=slot();arb_log(z,x,BITS);return z;}
static void velocity(int bad){
    int mark=used;
    slope_h=frac(55,100);slope_l=frac(2,1000);
    beta_max=frac(101,1000);weight_max=frac(150045,40000);
    B a=frac(INNER,DENS),b=frac(OUTER,DENS),star=frac(11,2);
    B d=divide(slope_h,scale(2,slope_l));
    B inner=times(times(weight_max,times(frac(1,2),square(a))),
       plus(frac(2,3),times(divide(beta_max,minus(slope_h,scale(2,times(slope_l,square(a))))),
                          plus(integer(2),natural_log(divide(d,square(a)))))));
    B y=upper(Y(divide(square(b),integer(29))));
    B outer=times(weight_max,
       times(root(y),plus(times(y,frac(2,3)),
               times(divide(beta_max,minus(slope_h,scale(2,times(slope_l,square(star))))),
                          plus(integer(1),natural_log(divide(d,square(b))))))));
    B surf=frac(536,100);
    CHECK(arb_is_negative(Y(divide(square(surf),integer(29)))));
    CHECK(arb_lt(y,frac(1,100)));
    CHECK(arb_lt(inner,frac(1,1000))&&arb_lt(outer,frac(20,100)));
    CHECK(arb_lt(times(outer,times(minus(surf,b),minus(star,b))),frac(15,10000)));
    B tau=bad?frac(82,100):frac(94,100);
    CHECK(arb_lt(plus(plus(tau,frac(20,9*DENS*DENS)),frac(5,1000)),frac(95,100)));
    allocate();base();CHECK(moments_done==OUTER-INNER);
    /* 2 r^2 P^2 in both omitted regions, via sum of squares. */
    B core=scale(6,times(a,frac(1,1000)));
    B tip=scale(6,times(outer,times(square(surf),minus(surf,b))));
    for(int j=0;j<MOM;j++){
        accumulate(small[j][j],scale(-1,plus(core,tip)));
        tip=divide(tip,integer(10000));
    }
    record24("central tail bound",inner);
    record24("outer tail bound",times(outer,times(minus(surf,b),minus(star,b))));
    printf("interior mass <= %ld * 2^-24\n",mass_cap24);
    int count=index_at(tau);
    printf("velocity cells=%d angular bins=%d+1 interior nodes=%d border=%d negative pivots=%d\n",
        moments_done,ZCUT+DEEP-1,SIZE-1,MOM,count);
    CHECK(count==MOM+1);
    puts("tails < 0.002 + 0.003 plus moment penalty; mass density < 20; FE threshold 0.94; second eigenvalue < 0.95");
    used=mark;
}
