// Four interior angles. Independent integration in derivatives.py checks
// the time-coordinate derivatives in the two directions used by the proof.
#include "local.h"
int main(int argc,char**argv){
    need(argc==4,"args");
    key=stoi(argv[1]);bits=stoi(argv[2]);NT=256;DA=DB=32;NWORK=1;
    need((key==150||key==200)&&(bits==160||bits==224),"inputs");
    read_table(argv[3]);knots();
    for(auto xy:vector<pair<int,int>>{{1,2},{24,40},{39,178},{72,72},
                                       {173,178},{224,225},{120,222},{83,308}}){
        int i=xy.first*64,j=xy.second*64;
        Geom o(i,j,i+32,j+32,NT);
        need(o.h.h>0,"sample");
        I X(sq(o.a),sq(o.ah)),B(sq(o.b),sq(o.bh));
        Rates rates(o,unit(X/B)*o.L/o.U);
        for(int p:{5,14,23,31}){
            I t=ts[p*8];
            int q=int(32*t.l);
            need(q==int(32*t.h),"panel");
            auto &v=rates.local.at(q);
            printf("%d %d %d %d %d %d",key,bits,i,j,p,q);
            for(double h:{v.G,v.rb,v.rn,v.fb,v.fn})printf(" %a",h);
            printf("\n");
        }
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"rates");
}
