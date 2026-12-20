/* Independent enclosures on r=i/128. No imported integrator or profile inputs. */
#include "coverage.h"

enum { CENTRE=32, DEG=24 };
static int twice_p;

/* f=y^p, using y f'=p f y'. */
static void power(arb_ptr f, arb_srcptr y, int n) {
    if (!n) {
        arb_pow_ui(f, y, twice_p, PREC);
        arb_sqrt(f, f, PREC);
        return;
    }
    arb_t a;
    arb_init(a);
    arb_zero(f+n);
    for (int j=1; j<=n; ++j) {
        arb_mul_si(a, y+j, (twice_p+2)*j-2*n, PREC);
        arb_addmul(f+n, a, f+n-j, PREC);
    }
    arb_mul_si(a, y, 2*n, PREC);
    arb_div(f+n, f+n, a, PREC);
    arb_clear(a);
}

/* Even series in s=r^2. On |s|<=1/4 a contraction gives |y|<=5/4.
   The geometric tail beyond degree 32 for y and (r y)' is < 2^-123
   on r<=1/8. See COVERAGE_REPORT.md for the constants. */
static void centre(arb_t z, arb_t v, const arb_t r) {
    arb_ptr y=_arb_vec_init(CENTRE+1), f=_arb_vec_init(CENTRE);
    arb_t s;
    arb_init(s);
    arb_sqr(s,r,PREC);
    arb_one(y);
    for (int j=0; j<CENTRE; ++j) {
        power(f,y,j);
        arb_div_si(y+j+1,f+j,-(2*j+2)*(2*j+3),PREC);
    }
    arb_zero(z); arb_zero(v);
    for (int j=CENTRE; j>=0; --j) {
        arb_mul(z,z,s,PREC); arb_add(z,z,y+j,PREC);
        arb_mul(v,v,s,PREC); arb_addmul_si(v,y+j,2*j+1,PREC);
    }
    arb_add_error_2exp_si(z,-123); arb_add_error_2exp_si(v,-123);
    arb_mul(z,z,r,PREC);
    arb_clear(s);
    _arb_vec_clear(y,CENTRE+1); _arb_vec_clear(f,CENTRE);
}

/* z=ry, v=z', z''=-r y^p. Recurrence also applies to every point
   in a positive tube, returning a Lagrange remainder coefficient. */
static void jet(arb_ptr a, const arb_t r, const arb_t z, const arb_t v, int degree) {
    arb_ptr y=_arb_vec_init(degree), f=_arb_vec_init(degree);
    arb_set(a,z); arb_set(a+1,v);
    for (int j=0; j<=degree-2; ++j) {
        if (j) arb_sub(y+j,a+j,y+j-1,PREC); else arb_set(y,a);
        arb_div(y+j,y+j,r,PREC);
        power(f,y,j);
        arb_mul(a+j+2,r,f+j,PREC);
        if (j) arb_add(a+j+2,a+j+2,f+j-1,PREC);
        arb_div_si(a+j+2,a+j+2,-(j+1)*(j+2),PREC);
    }
    _arb_vec_clear(y,degree); _arb_vec_clear(f,degree);
}

/* On [r,r+h], before any zero, v0-h(r+h)y0^p <= v <= v0.
   If the resulting z tube stays positive, there can be no first zero.
   Subdivision is by exact dyadic halves and is never trusted unchecked. */
static void advance(arb_t z, arb_t v, const arb_t r, const arb_t h, int depth) {
    check(depth<50,"step did not validate");
    arb_ptr buf=_arb_vec_init(9);
    arb_ptr t=buf, x=t+1, u=x+1, Z=u+1, V=Z+1, next=V+1, d=next+1, m=d+1, tol=m+1;
    arb_ptr c=_arb_vec_init(DEG+2);
    arb_add(next,r,h,PREC); arb_union(x,r,next,PREC);
    arb_union(u,u,h,PREC); /* zero through h */
    arb_div(t,z,r,PREC); power(d,t,0);
    arb_mul(d,d,next,PREC); arb_mul(d,d,u,PREC);
    arb_sub(V,v,d,PREC);
    arb_set(Z,z); arb_addmul(Z,V,u,PREC);
    int ok=arb_is_positive(Z);
    if (ok) {
        jet(c,x,Z,V,DEG+1);
        arb_pow_ui(t,h,DEG,PREC); arb_mul(t,t,c+DEG+1,PREC);
        arb_mul_si(t,t,DEG+1,PREC);
        arb_one(tol); arb_mul_2exp_si(tol,tol,-105);
        arb_abs(t,t); ok=arb_lt(t,tol);
    }
    if (ok) {
        /* The same Taylor jet encloses both remainders separately. */
        jet(c,r,z,v,DEG); /* c[DEG+1] still holds the tube coefficient */
        arb_zero(z); arb_zero(v);
        for (int j=DEG+1; j>=0; --j) {
            arb_mul(z,z,h,PREC); arb_add(z,z,c+j,PREC);
            if (j) { arb_mul(v,v,h,PREC); arb_addmul_si(v,c+j,j,PREC); }
        }
        check(arb_is_positive(z)&&arb_is_finite(v),"invalid advanced state");
    } else {
        arb_mul_2exp_si(d,h,-1); arb_add(m,r,d,PREC);
        advance(z,v,r,d,depth+1); advance(z,v,m,d,depth+1);
    }
    _arb_vec_clear(c,DEG+2); _arb_vec_clear(buf,9);
}

static void knot(arb_t x, int i) {
    arb_set_si(x,i); arb_mul_2exp_si(x,x,-7);
}

/* Positive part continued by z''=0. If even the tangent is negative
   at r+h, the surface lies strictly before r+h. Bisect toward it from
   below to improve the bracket before the affine estimates are used. */
static int surface(arb_t R, const arb_t z, const arb_t v, const arb_t r, const arb_t h) {
    arb_ptr b=_arb_vec_init(8);
    arb_ptr t=b, x=b+1, a=b+2, w=b+3, y=b+4, d=b+5, u=b+6, lo=b+7;
    arb_set(t,z); arb_addmul(t,h,v,PREC);
    int yes=arb_is_negative(t);
    if (yes) {
        arb_set(x,r); arb_set(a,z); arb_set(w,v);
        for (int j=0;j<2;++j) {
            arb_div(d,a,w,PREC); arb_neg(d,d);
            /* Move to a dyadic point safely inside the surface. */
            arb_mul_ui(t,d,7,PREC); arb_mul_2exp_si(t,t,-3);
            arb_mul_2exp_si(t,t,60); arb_set_si(d,arf_get_si(arb_midref(t),ARF_RND_FLOOR)); arb_mul_2exp_si(d,d,-60);
            check(arb_is_positive(d),"near surface");
            advance(a,w,x,d,0); arb_add(x,x,d,PREC);
            check(arb_is_exact(x),"dyadic radial mesh");
        }
        arb_div(y,a,x,PREC); power(t,y,0);
        arb_div(d,a,w,PREC); arb_neg(d,d);
        arb_add(u,x,d,PREC); arb_mul(t,t,u,PREC);
        arb_set(lo,w); arb_submul(lo,d,t,PREC);
        arb_div(t,a,lo,PREC); arb_sub(t,x,t,PREC);
        arb_union(R,t,u,PREC);
        arb_add(t,r,h,PREC);
        check(arb_lt(r,R)&&arb_lt(R,t),"surface bracket");
    }
    _arb_vec_clear(b,8);
    return yes;
}

/* W'=-y-v is strictly increasing. */
static void circle(arb_t C, const arb_t z, const arb_t v, const arb_t r, const arb_t h) {
    arb_ptr b=_arb_vec_init(8);
    arb_ptr m=b, a=b+1, w=b+2, x=b+3, lo=b+4, hi=b+5, t=b+6, f=b+7;
    arb_set(hi,h);
    for (int j=0;j<45;++j) {
        arb_add(m,lo,hi,PREC); arb_mul_2exp_si(m,m,-1);
        arb_set(a,z); arb_set(w,v);
        advance(a,w,r,m,0);
        arb_add(x,r,m,PREC); arb_div(t,a,x,PREC); arb_add(f,t,w,PREC);
        if (arb_is_positive(f)) arb_set(lo,m);
        else { check(arb_is_negative(f),"indeterminate circular cut"); arb_set(hi,m); }
    }
    arb_union(C,lo,hi,PREC); arb_add(C,C,r,PREC);
    _arb_vec_clear(b,8);
}

void integrate(Profile *p, int star) {
    twice_p=star==150?6:7;
    p->w=_arb_vec_init(NMAX+1); p->d=_arb_vec_init(NMAX+1);
    arb_init(p->R); arb_init(p->C);
    p->last=p->circle=0;
    arb_ptr b=_arb_vec_init(7);
    arb_ptr r=b, z=b+1, v=b+2, a=b+3, w=b+4, x=b+5, h=b+6;
    knot(h,1);
    arb_set_si(p->d,-2);
    for (int i=1;i<=NMAX;++i) {
        knot(r,i);
        if (i<=16) centre(z,v,r);
        else {
            knot(x,i-1);
            arb_set(a,z); arb_set(w,v);
            advance(z,v,x,h,0);
        }
        arb_mul(p->w+i,z,r,PREC); arb_mul_si(p->w+i,p->w+i,-2,PREC);
        arb_div(p->d+i,z,r,PREC); arb_add(p->d+i,p->d+i,v,PREC);
        arb_neg(p->d+i,p->d+i);
        check(arb_lt(p->d+i-1,p->d+i),"curvature at mesh");
        if (arb_is_positive(p->d+i) && !p->circle) {
            check(i>16 && arb_is_negative(p->d+i-1),"circular bracket");
            p->circle=i-1;
            circle(p->C,a,w,x,h);
        }
        if (surface(p->R,z,v,r,h)) { p->last=i; break; }
    }
    check(p->circle && p->last && p->last<NMAX,"profile incomplete");
    char *s=arb_get_str(p->C,18,0), *t=arb_get_str(p->R,18,0);
    printf("star=%d C=%s R=%s floor(128C)=%d floor(128R)=%d\n",
        star,s,t,p->circle,p->last);
    flint_free(s); flint_free(t); _arb_vec_clear(b,7);
}

void dispose(Profile *p) {
    _arb_vec_clear(p->w,NMAX+1); _arb_vec_clear(p->d,NMAX+1);
    arb_clear(p->R); arb_clear(p->C);
}
