static void probe(void){
    resetmx();B v1[PR],v2[PR];
    v1[PR-1]=v2[PR-1]=zero;
    for(int j=PR-2;j>=0;j--)v1[j]=plus(scale(2*(j+1),Qc[j+1]),j+2<PR?v1[j+2]:zero);
    for(int j=PR-2;j>=0;j--)v2[j]=plus(scale(2*(j+1),v1[j+1]),j+2<PR?v2[j+2]:zero);
    v2[0]=half(v2[0]);
    for(int j=0;j<1600;j++){
        int m=used;
        B s=scale(6,plus(one,cs(j,1600))),x=sx(s),r,t,a;
        B y=ck(Yc,PR,x,&a),q=ck(Qc,PR,x,&t),rho=ck(Dc,PR,x,&r);
        B q2=divide(scale(4,eval(v2,PR,x)),square(SM));
        t=divide(scale(2,t),SM);r=divide(scale(2,r),SM);
        note(0,plus(scale(4,times(rho,r)),scale(5,times(q,power(y,4)))));
        note(1,minus(plus(scale(5,t),scale(2,times(s,q2))),r));
        note(2,plus(divide(scale(4,a),SM),q));
        used=m;
    }
    lt(mx[0],"6.2e-13");lt(mx[1],"1.7e-13");lt(mx[2],"2.1e-19");
}
static B jet(B a,int dr,int du0,int dl){
    B val=integer(0);int m=used;
    for(int j=0;j<NZ;j++)for(int i=0;i<NU;i++){
        B q=integer(0);
        for(int k=0;k<N;k++){
            int r=used;
            B v=absb(at(a,j,i)+k);
            B f=scale(k*k,k0);
            if(dr==1)v=times(f,v);
            if(dr==2)v=times(v,times(f,plus(times(frac(1,3),f),divide(integer(2),Sl))));
            if(dr==3)v=times(v,times(f,plus(times(frac(1,15),square(f)),plus(divide(scale(2,f),Sl),divide(integer(6),square(Sl))))));
            addto(q,v);used=r;
        }
        for(int j0=0;j0<du0;j0++)q=scale(10*i*i,q);
        for(int j0=0;j0<dl;j0++)q=times(q,divide(integer(j*j),lm));
        addto(val,q);used=m;
    }
    return val;
}
static void pole_tests(void){
    int old=used;probe();
    B dif[20];
    for(int j=0;j<20;j++){
        B l=times(d("1.4"),plus(one,cs(j,20)));
        dif[j]=minus(level(l),cheb(minus(divide(l,lm),one),eig,20));
    }
    cosine_transform(dif,20,1);
    lt(bound_series(dif,20,one),"5e-15");
    B diff=integer(0);for(int j=1;j<20;j++)madd(diff,absb(dif[j]),frac(5*j*j,7));
    lt(diff,"9e-13");
    for(int j=0;j<20;j++)dif[j]=minus(level(ell(cs(j,20))),cheb(cs(j,20),eig,20));
    cosine_transform(dif,20,1);
    lt(bound_series(dif,20,one),"7e-11");
    const char *c[3][3]={{"2.45","37","3.25"},{".66","9","1"},{"1.1","12","1"}};
    for(int a=0;a<NCOL;a++){
        for(int j=0;j<3;j++)for(int i=0;i<3;i++)lt(jet(col[a],i,j==1,j==2),c[i][j]);
        lt(jet(col[a],3,0,0),"3");
    }
    lt(jet(Z,0,0,1),".004");lt(jet(Z,1,0,1),".001");
    lt(jet(Z,2,1,0),".27");
    lt(jet(Z,0,1,1),".072");lt(jet(Z,1,1,1),".016");
    lt(jet(Z,0,2,0),"89");lt(jet(Z,1,2,0),"20");
    used=old;
}
static void field_tests(void){
    int old=used;
    lt(bound_series(seeds,NSRC,d("1.001")),"5");
    /* X'(s) <= X'(0) and |T_i'| <= i^2 on [-1,1]. */
    B dx=divide(scale(2,plus(last,integer(30))),scale(30,last));
    for(int j=0;j<2;j++){
        B v=hull(d(".999999996"),d("1.000000004"));
        lt(absb(cheb(v,field[j],NF)),".001");
        lt(absb(eval(cheb84[j],84,one)),".001");
        lt(bound_series(cheb84[j],84,one),"6");lt(bound_series(field[j],NF,one),"6");
        B rate=integer(0);
        for(int i=1;i<NF;i++)madd(rate,integer(i*i),absb(field[j][i]));
        B bound=times(dx,rate);
        CHECK(arb_lt(bound,d("150")));lt(bound,"1.873");
    }
    used=old;
}
static void other_tests(int k){
    int old=used;
    B x=times(jet(Z,2,1,0),divide(d("1.4"),du));
    lt(x,"9");
    if(!k)field_tests();
    used=old;
}
