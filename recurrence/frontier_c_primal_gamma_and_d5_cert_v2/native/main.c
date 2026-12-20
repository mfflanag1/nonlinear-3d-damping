/* All scientific kernels in this executable use FLINT balls or checked
   integer enclosures. The real operator is tested on the entire space. */
#include "assemble.h"
#include "thresholds.h"
#include "jets.h"
extern int signed_arc(void);
static void transfer(void){
    B err=d(".006"),block=times(root(integer(10)),err);
    B low=plus(d(".70"),block),cross=plus(root(d(".00385")),block),tail=d(".58");
    B c=d(".22"),x=minus(one,c);
    CHECK(arb_lt(low,x)&&arb_lt(tail,x));
    CHECK(arb_lt(square(cross),times(minus(x,low),minus(x,tail))));
    B center=d(".020"),primal=d(".060");
    CHECK(arb_lt(plus(divide(primal,c),center),d(".300")));
}
int main(int argc,char **argv){
    flint_set_num_threads(1);CHECK(flint_get_num_threads()==1);
    CHECK(argc==1);(void)argv;
    setup();readfields();curve_init();tail_test();transfer();

    profiles();profile_check();depth_check();
    cutval=level(zero);
    getgrid(212);gauss(&prule,128);gauss(&zrule,56);gauss(&poles,88);
    printf("FLINT one thread. %d radial panels, Gauss 212/128/88.\n",npts/212);
    puts("Local majorant < 73. Tail compression < .58.");
    for(int k=0;k<7;k++){
        int top=used;params(k);fit();majorants(k);
        if(pole)pole_tests();else other_tests(k);
        residual(1260);limits(k);
        printf("Energy box %d of 7. Transport residuals and growth tests passed.\n",k+1);
        contribute(k);clearfit();used=top;
    }
    assemble();
    puts("Squared model mode mismatch < 1e-21. Squared model field defect < .00036.");
    puts("Model compression < .70, off-block sum of squares < .00385.");
    puts("With the analytic transfers: column errors < .006, Re A2 >= .22 I.");
    puts("Unit-source primal residual at rational field < .060. Center distance < .020.");
    puts("Full X error to cheb84 < .300. Margin to .350 exceeds .050.");
    CHECK(flint_get_num_threads()==1);
    _arb_vec_clear(pool,CAP);
    int result=signed_arc();
    CHECK(flint_get_num_threads()==1);
    flint_set_num_threads(1);CHECK(flint_get_num_threads()==1);
    return result;
}
