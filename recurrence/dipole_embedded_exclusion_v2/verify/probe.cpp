// Export exact binary64 endpoints, leaving the check to an independent Arb calculation.
#include "orbital.h"
int main(int argc,char**argv){
    need(argc==4,"probe args");
    key=stoi(argv[1]); bits=stoi(argv[2]); NT=512; DA=DB=64; NWORK=1;
    need((key==150||key==200)&&(bits==160||bits==224),"probe inputs");
    read_table(argv[3]);knots();
    int count=0;
    auto dump=[&](int i,int j){
        Geom g(i,j,i+64,j+64,32);
        need(g.h.h>=0,"empty sample");
        Cell c(g,0);
        printf("%d %d %d %d",key,bits,i,j);
        for(auto v:{g.h,g.L,g.U,g.Dzero,g.T,c.k,c.om,g.dbT,g.dbK})
            printf(" %a %a",v.l,v.h);
        for(auto v:{c.ratio_up,c.ratio,c.m1,c.wmax})printf(" %a",v);
        printf("\n");count++;
    };
    // Mesh indices in units 1/64. Include the centre, diagonal and surface region.
    for(auto pair:vector<pair<int,int>>{{0,0},{1,1},{1,2},{0,96},{1,192},{1,426},
        {9,63},{24,40},{39,178},{8,333},{72,72},{103,104},{173,178},{224,225},
        {120,222},{83,308},{48,380},{0,key==150?440:609}})dump(64*pair.first,64*pair.second);
    if(key==200)for(auto pair:vector<pair<int,int>>{{2,599},{42,499},{301,303},{281,301}})
        dump(64*pair.first,64*pair.second);
    need(count==(key==150?18:22)&&!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"probe");
}
