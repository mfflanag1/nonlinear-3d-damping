/* Odd trial sigma*(1+r^2/20). Integrate complete cell ranges in r.
 * The pointwise density errors cover the full k interval, including vacuum.
 * All arithmetic after the integer loop limits is Arb arithmetic. */
static void homology(void){
    enum { n = 1024 };
    int begin = used;
    B gain = integer(0), bare = integer(0), field = integer(0);
    B norm = integer(0), direct = integer(0), error = integer(0);
    B step = frac(1,n), slope = frac(1,20), beta = frac(999,10000);
    B p = hull(frac(5,2), frac(25001,10000)), one = integer(1);
    B inv = divide(one,plus(one,p));
    for(long i=0; i*i<29L*n*n; i++){
        int mark = used;
        long hi = (i+1)*(i+1);
        if (hi>29L*n*n) hi=29L*n*n;
        B t0 = frac(i*i,29L*n*n), t1 = frac(hi,29L*n*n);
        B s = scale(29,hull(t0,t1));
        B y = hull(lower(Y(t1)), upper(Y(t0)));
        B q = add_error(hull(lower(Q0(t1)), upper(Q0(t0))),frac(2,100000));
        if (!arb_is_positive(y)) {
            if (arb_is_nonpositive(y)) {used=mark;continue;}
            B ymax=upper(y);
            y=hull(integer(0),ymax);
        }
        CHECK(hi==(i+1)*(i+1));
        B sy=slot();
        arb_sqrtpos(sy,y,BITS);
        B yp=times(y,sy);
        B rho = add_error(times(y,yp),frac(15,1000000));
        B rho1 = times(p,add_error(yp,frac(25,1000000)));
        B F=plus(one,times(s,slope)), F2=square(F);
        B A=times(s,times(s,rho)), m=times(A,F2);
        B d=times(m,rho);
        B rem=times(scale(12,square(slope)),times(times(s,y),inv));
        B loss=times(A,plus(times(q,F2),rem));
        B excess=times(A,minus(times(minus(beta,q),F2),rem));
        B free_test=times(A,minus(frac(1,10),q));
        B cs=times(s,slope), b=times(times(s,q),F);
        B fourth=plus(scale(15,F2),plus(scale(20,times(cs,F)),scale(12,square(cs))));
        B v4=times(times(times(rho,y),inv),fourth);
        B v2=times(scale(2,b),times(rho,plus(scale(3,F),scale(2,cs))));
        B raw=times(s,plus(minus(v4,v2),times(rho1,square(b))));
        arb_add(gain,gain,times(step,excess),BITS);
        arb_add(bare,bare,times(step,free_test),BITS);
        arb_add(field,field,times(step,d),BITS);
        arb_add(norm,norm,times(step,m),BITS);
        arb_add(direct,direct,times(step,raw),BITS);
        arb_add(error,error,times(step,plus(loss,d)),BITS);
        used=mark;
    }
    CHECK(arb_overlaps(direct,error));
    CHECK(!arb_overlaps(direct,minus(error,field)));
    CHECK(arb_is_negative(bare));
    CHECK(arb_is_positive(field));
    B margin=divide(gain,field);
#ifdef HOMOLOGY_TRACE
    show("norm",norm);show("gain",gain);show("field",field);
    show("bare",bare);show("direct",direct);show("by parts",error);show("margin",margin);
#endif
    record24("odd norm square",norm);
    record24("odd field square",field);
    record24("odd excess ratio",margin);
    record24("uncorrected excess",bare);
    CHECK(arb_gt(margin,frac(5,100)));
    CHECK(arb_lt(margin,frac(7,100)));
    printf("Odd trial: (.0999 norm^2 - form)/field^2 in (.05,.07). Top > 1.05.\n");
    printf("PASS direct velocity square vs orbit integration by parts. REJECT missing field and uncorrected dilation at .100.\n");
    used=begin;
}
