// Large degree constants. Integrated maxima along fixed a or fixed h.
#include "orbital.h"
constexpr int bins=256;
struct Row{
    int count=0;
    double cost=0,base=0,kmax=0;
    double ch[bins]{};
};
Row solve(int i){
    Row out;
    for(int j=i;j<R.h*RGRID;j+=DB){
        Geom o(i,j,i+DA,j+DB,64);
        if(o.h.h<0)break;
        ++out.count;
        I mass=coef*o.T*(key==150?root(I(o.h.h)):I(o.h.h));
        I w2=I(o.wmax)*o.wmax;
        I y=mass*o.L*o.U*sq(o.bh)*w2/(I(1.09375)*o.dbT);
        // At fixed s = (nu/omega)^2 - 1, the possible n occupy a short interval.
        I length=(I(sq(o.bh))-sq(o.b))*o.dbT*(54*root(I(2))/o.om+.45);
        out.base=add(out.base,y.h);
        out.cost=add(out.cost,mul(length.h,y.h));
        I x=mass*o.bh*root(o.Dzero)*w2*o.k;
        for(int t=0;t<bins;t++)if(o.h.h>=double(t)/bins&&o.h.l<=double(t+1)/bins)
            out.ch[t]=max(out.ch[t],x.h);
        if(o.a<=.3125)out.kmax=max(out.kmax,o.k.h);
    }
    need(out.count>0&&out.base>0,"row coverage");
    out.base=mul(double(DA)/RGRID,out.base);
    out.cost=mul(double(DA)/RGRID,out.cost);
    return out;
}
int main(int argc,char**argv){
    need(argc==6,"usage degree key bits table jobs output");
    int N=start(stoi(argv[1]),stoi(argv[2]),argv[3],64,64,128,stoi(argv[4]));
    auto rows=run(N,solve);
    ofstream out(argv[5]);
    out<<key<<' '<<bits<<' '<<N<<' '<<DA<<' '<<NT<<' '<<bins<<'\n';
    Row z;
    int n=0;
    for(auto &r:rows){
        out<<n++<<' '<<r.count;
        for(double x:{r.base,r.cost,r.kmax})put(out,x);
        for(int i=0;i<bins;i++){
            z.ch[i]=max(z.ch[i],r.ch[i]);
            put(out,r.ch[i]);
        }
        out<<'\n';
        z.base=add(z.base,r.base);z.cost=add(z.cost,r.cost);z.count+=r.count;
        z.kmax=max(z.kmax,r.kmax);
    }
    double h=0;for(double x:z.ch)h=add(h,x/bins);
    out.close();need(bool(out),"output");noflags();
    printf("k=%d bits=%d strips=%d boxes=%d base=%.7g regular=%.7g changing=%.7g small=%.6g\n",key,bits,N,z.count,z.base,z.cost,h,z.kmax);
}
