#define NSRC 64
#define NF 19
static B seeds[NSRC],field[2][NF],cheb84[2][84],ja[LOW][LOW],last;
static void readin(const char *path,B *a,B *b,int n,int scale0){
    FILE *f=fopen(path,"r");CHECK(f);
    B z=tiny(scale0);long m;
    for(int i=0;i<n;i++){
        CHECK(fscanf(f,"%ld",&m)==1);a[i]=times(integer(m),z);
        if(b){CHECK(fscanf(f,"%ld",&m)==1);b[i]=times(integer(m),z);}
    }
    char c;CHECK(fscanf(f," %c",&c)==EOF);CHECK(fclose(f)==0);
}
static void readfields(void){
    last=d("28.678975241883077");
    readin("native/seed.dat",seeds,NULL,NSRC,17);
    readin("native/field.dat",field[0],field[1],NF,16);
    readin("native/cheb84.dat",cheb84[0],cheb84[1],84,15);
    B mass=divide(times(integer(49),times(root(integer(7)),pi)),integer(32));
    for(int j=0;j<LOW;j++){
        if(j)mass=times(mass,frac((2*j+1)*(2*j+3)*(2*j+1),4*j*(j+2)*(2*j+3)));
        B a=one;
        for(int i=1;i<=j;i++)a=times(a,frac(-2*i-3,2*i));
        ja[j][0]=divide(a,root(mass));
        for(int i=1;i<=j;i++)ja[j][i]=times(ja[j][i-1],frac(2*(i-j-1)*(i+j+2),i*(2*i+3)));
    }
}
static B fieldarg(B s){return minus(divide(scale(2,times(s,plus(last,integer(30)))),times(last,plus(s,integer(30)))),one);}
static void fieldrows(B s,B *q){
    B w=divide(integer(7),plus(integer(7),s)),x=minus(one,w);
    for(int j=0;j<LOW;j++){
        B a=ja[j][j];for(int i=j-1;i>=0;i--)a=plus(ja[j][i],times(a,x));
        q[j]=times(a,square(w));
    }
    B t=fieldarg(s);
    for(int j=0;j<2;j++)q[LOW+j]=cheb(t,field[j],NF);
}
static B ck(B *a,int n,B x,B *der);
static B seedfun(B s,B *ds){
    B x=sx(s),z=minus(divide(scale(2,s),last),one);
    if(!ds)return times(eval(seeds,NSRC,z),eval(Dc,PR,x));
    B da,dr;
    B a=ck(seeds,NSRC,z,&da),rho=ck(Dc,PR,x,&dr);
    *ds=scale(2,plus(divide(times(da,rho),last),divide(times(a,dr),SM)));
    return times(a,rho);
}
