static B major(B a,int nu,int nl,int nx,int diff){
    B sum=integer(0),u[NE],v[NM],x[NN];int m=used;
    for(int i=0;i<NU;i++)u[i]=power(integer(nu),i);
    for(int i=0;i<NZ;i++)v[i]=power(integer(nl),i);
    for(int i=0;i<N;i++)x[i]=power(frac(nx,10),i);
    int tmp=used;
    for(int h=0;h<NZ;h++)for(int i=0;i<NU;i++){
        B q=integer(0);
        for(int k=0;k<N;k++)madd(q,x[k],absb(at(a,h,i)+k));
        if(diff==1)q=scale(i*i,q);
        if(diff==2)q=scale(h*h,q);
        madd(sum,q,times(u[i],v[h]));used=tmp;
    }
    used=m;return sum;
}
static B bound_series(B *c,int n,B r){
    B v=integer(0);
    for(int i=n-1;i>=0;i--){arb_mul(v,v,r,BITS);addto(v,absb(c[i]));}
    return v;
}
static void majorants(int k){
    int m=used;resetmx();
    for(int i=-1;i<NCOL;i++){
        B a=i<0?Z:col[i];
        note(0,major(a,pole?12:48,11,40,0));
        note(1,major(a,pole?12:48,11,10,0));
        if(pole)note(2,major(a,3,10,10,0));
        if(!k&&i<0)note(3,major(a,1,11,40,0));
        for(int j=0;j<3;j++)note((i<0?4:7)+j,major(a,1,1,10,j));
        if(pole&&i>=0)note(10,major(a,1,3,10,0));
    }
    if(!k){
        note(11,bound_series(Qc,48,d("2.7")));
        note(12,times(bound_series(Dc,PR,d("2.7")),bound_series(seeds,NSRC,d("2.7"))));
        note(13,bound_series(Qc+48,PR-48,one));
    }
    lt(mx[0],"1e58");lt(mx[1],pole?"3e43":"3e49");lt(mx[2],"5e22");lt(mx[3],"5e36");
    lt(mx[4],pole?".90":"4.85");lt(mx[5],pole?".21":"1.31");lt(mx[6],pole?".007":"2.4");
    lt(mx[7],pole?"2.45":"254");lt(mx[8],pole?"3.7":"194");lt(mx[9],pole?"6":"370");
    lt(mx[10],"27");lt(mx[11],"1e6");lt(mx[12],"2e61");lt(mx[13],"2e-14");
    used=m;
}
