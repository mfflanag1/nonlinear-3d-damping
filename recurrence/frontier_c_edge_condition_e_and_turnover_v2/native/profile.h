/* Recheck the squared Lane--Emden residual and shape inequalities by
   exact FLINT integer polynomial arithmetic, following the profile
   comparison in v1. Each row has a common implicit positive factor. */
#include <flint/fmpz_poly.h>
#define CP 30
static int positive_rows(fmpz *row,int n,int remaining){
    int i=0;
    while(i<=n&&fmpz_sgn(row+i)>0)i++;
    if(i>n)return 1;
    CHECK(remaining>0&&fmpz_sgn(row)>0&&fmpz_sgn(row+n)>0);
    fmpz l[CP],r[CP];
    for(int k=0;k<=n;k++){
        fmpz_init(l+k);fmpz_init(r+n-k);
        fmpz_mul_2exp(l+k,row,n-k);fmpz_mul_2exp(r+n-k,row+n-k,n-k);
        for(int j=0;j<n-k;j++)fmpz_add(row+j,row+j,row+j+1);
    }
    int a=positive_rows(l,n,remaining-1),b=positive_rows(r,n,remaining-1);
    for(int j=0;j<=n;j++){fmpz_clear(l+j);fmpz_clear(r+j);}
    return a+b;
}
static int bernstein(fmpz_poly_t p){
    int n=(int)fmpz_poly_degree(p);
    CHECK(n>=0&&n<CP);
    fmpz row[CP],t,u,w,z;
    fmpz_init(&t);fmpz_init(&u);fmpz_init(&w);fmpz_init(&z);
    for(int i=0;i<=n;i++){
        fmpz_init(row+i);
        for(int j=0;j<=i;j++){
            fmpz_poly_get_coeff_fmpz(&t,p,j);
            fmpz_fac_ui(&u,j);fmpz_fac_ui(&w,n-j);fmpz_bin_uiui(&z,i,j);
            fmpz_mul(&t,&t,&u);fmpz_mul(&t,&t,&w);fmpz_mul(&t,&t,&z);
            fmpz_add(row+i,row+i,&t);
        }
    }
    int count=positive_rows(row,n,18);
    for(int i=0;i<=n;i++)fmpz_clear(row+i);
    fmpz_clear(&t);fmpz_clear(&u);fmpz_clear(&w);fmpz_clear(&z);
    return count;
}
static void profile_check(int bad){
    fmpz_poly_t N,D,F,G,W,T,V,P,Q,C;
    fmpz_poly_init(N);fmpz_poly_init(D);fmpz_poly_init(F);fmpz_poly_init(G);
    fmpz_poly_init(W);fmpz_poly_init(T);fmpz_poly_init(V);fmpz_poly_init(P);
    fmpz_poly_init(Q);fmpz_poly_init(C);
    long check=0;
    for(int i=0;i<5;i++){
        fmpz_poly_set_coeff_si(N,i,num[i]);fmpz_poly_set_coeff_si(D,i,den[i]);
        check+=500*num[i]+den[i];
    }
    CHECK(check<0&&num[0]==den[0]);
    int count=bernstein(D);
    fmpz_poly_shift_left(T,N,1);fmpz_poly_scalar_mul_si(T,T,8);
    fmpz_poly_sub(C,D,T);count+=bernstein(C);
    fmpz_poly_derivative(F,N);fmpz_poly_mul(F,F,D);
    fmpz_poly_derivative(G,D);fmpz_poly_mul(T,G,N);
    fmpz_poly_sub(F,F,T);fmpz_poly_neg(C,F);count+=bernstein(C);
    /* rho_c = W/(29 D^3), F = N'D - D'N. */
    fmpz_poly_derivative(T,F);fmpz_poly_mul(T,T,D);
    fmpz_poly_mul(V,F,G);fmpz_poly_scalar_mul_si(V,V,2);
    fmpz_poly_sub(T,T,V);fmpz_poly_shift_left(T,T,1);
    fmpz_poly_scalar_mul_si(T,T,-4);
    fmpz_poly_mul(W,F,D);fmpz_poly_scalar_mul_si(W,W,-6);
    fmpz_poly_add(W,W,T);
    /* Q = 4m^2 (W^2 - 29^2 D N^5),
       P = 3*29 D^3 (4m W + 3*29 D^3), eta=3/m. */
    long m=bad?2500000:250000;
    fmpz_poly_pow(V,N,5);fmpz_poly_mul(V,V,D);fmpz_poly_scalar_mul_si(V,V,29*29);
    fmpz_poly_mul(Q,W,W);fmpz_poly_sub(Q,Q,V);fmpz_poly_scalar_mul_si(Q,Q,4*m*m);
    fmpz_poly_pow(V,D,3);fmpz_poly_scalar_mul_si(V,V,3*29);
    fmpz_poly_scalar_mul_si(T,W,4*m);fmpz_poly_add(T,T,V);
    fmpz_poly_mul(P,T,V);
    fmpz_poly_add(C,P,Q);count+=bernstein(C);
    fmpz_poly_sub(C,P,Q);count+=bernstein(C);
    printf("profile Bernstein leaves=%d; radial equation residual < 0.000030\n",count);
    fmpz_poly_clear(N);fmpz_poly_clear(D);fmpz_poly_clear(F);fmpz_poly_clear(G);
    fmpz_poly_clear(W);fmpz_poly_clear(T);fmpz_poly_clear(V);fmpz_poly_clear(P);
    fmpz_poly_clear(Q);fmpz_poly_clear(C);
}
