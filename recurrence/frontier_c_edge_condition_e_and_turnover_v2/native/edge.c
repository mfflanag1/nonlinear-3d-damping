/* Frontier C 18A, field response at the first threshold. */
#include "balls.h"
#include "profile.h"
#include "homology.h"
#include "clock.h"
#include "velocity.h"

int main(int argc,char **argv){
    int bad_profile=argc==2&&!strcmp(argv[1],"--tight-profile");
    int bad_clock=argc==2&&!strcmp(argv[1],"--excess-slope");
    int bad_index=argc==2&&!strcmp(argv[1],"--tight-index");
    CHECK(argc==1||bad_profile||bad_clock||bad_index);
    CHECK(BITS==128||BITS==192);
    start();
    puts("FLINT/Arb threads=1; normalized pure star 1 <= k <= 1.0001");
    profile_check(bad_profile);
    clock_bounds(bad_clock);
    homology();
    velocity(bad_index);
    CHECK(flint_get_num_threads()==1);
    finish();
    CHECK(argc==1);
    puts("PASS spectrum avoids [0.95,1.05]; inverse norm < 20; (E) holds");
    return 0;
}
