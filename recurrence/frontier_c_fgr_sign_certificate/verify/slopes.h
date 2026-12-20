/* Decreasing lower envelopes for minus the third derivative at the
   largest radius. All orbits here have outer turn <=4. */
static long slope_min(int mesh,int count){
    long global=ONE;
    for(int j=1;j<=4*mesh;j++){
        long b=j*(ONE/mesh),z=sqlo(b);int mark=used;
        B s=frac(z,ONE),t=divide(s,integer(29)),y=Y(t),q=add_error(Q0(t),frac(2,100000));
        CHECK(arb_gt(y,frac(1,10)));
        B rho=times(square(y),root(y));
        /* y^(p-1) >= (999/1000)y^(3/2) here. */
        B first=divide(minus(scale(3,q),rho),scale(4,s));
        B second=times(frac(4995,8000),times(q,times(y,root(y))));
        long mu=rounded(times(frac(ONE,6),plus(positive_part(first),second)),0);
        used=mark;
        for(int i=1;i<=j;i++){
            long a=i*(ONE/mesh);
            Ends c=ends(a,b),lo=ends(a-ONE/mesh,b-ONE/mesh);
            long der=mu;
            if(c.gap)der=mx(der,dl(shift(c.U).l-(c.b.h.h+1)/2,c.gap));
            long v=0;
            for(int k=0;k<count;k++){
                I f=tau[k*(ANGMAX/count)];
                long g=rsqrt(curvature(&lo,f)).l;
                v+=dn(ONE+f.l,dn(der,dn(g,sqlo(g))));
            }
            long m=v/(2*count);
            global=mn(global,m);
        }
    }
    return global;
}
