// Dipole high-frequency proof. One row of step heights per pericentre strip.
#include "orbital.h"
struct Tile{
    double a,b,p,dx,terminal,pu,normal;
};
struct Row{
    int count=0;
    double regular=0,edge=0,vol=0,variation=0,vol2=0,var2=0;
};
Row solve(int i){
    Row z;
    vector<Tile> v;
    double da=double(DA)/RGRID,prev=0;
    for(int j=i;j<R.h*RGRID;j+=DB){
        Geom o(i,j,i+DA,j+DB,32);
        if(o.h.h<0)break;
        Cell c(o,0);++z.count;
        need(hi(o.dbK.h/o.dbT.l)<.45&&o.grel<3.2&&o.k.h<1,"derivative or apsis");
        need(mul(sq(o.bh),max(o.m0,o.rel))<.5,"shape");
        I whole=coef*o.T*o.L.h*o.U.h*(key==200?I(o.h.h):root(I(o.h.h)));
        I t=root(1-I(o.a)/o.bh)/pi;
        I g=t+o.k/root(I(3));
        double amp=square(g.h);
        if(o.a>0){
            I u=t*(1+root(I(2))/(16*I(o.a)))+root(I(o.m1)/3)/(48*o.om);
            amp=min(amp,square(u.h));
        }
        I weight=amp*o.om*o.om;
        double p=o.dbT.l;
        double step=(whole*o.q2.h*weight/(.8984375*I(p))).h;
        double norm=(whole*o.om/(.8984375*I(p))).h;
        double dx=(1.1015625*I(o.dbT.h)*(I(sq(o.bh))-sq(o.b))/o.om).h;
        z.regular=add(z.regular,mul(c.W,weight.h));
        z.vol=add(z.vol,mul(step,dx));
        z.variation=add(z.variation,max(0.,hi(step-prev)));
        prev=step;
        v.push_back({o.om.l,o.om.h,p,dx,mul(c.edge,weight.h),lo(p/o.U.h),norm});
    }
    need(z.count>0,"empty");
    z.vol=mul(da,z.vol);z.variation=mul(da,z.variation);
    double den=1e100;
    for(int j=z.count-1;j>=0;j--){
        den=min(den,v[j].pu);
        z.edge=add(z.edge,(I(v[j].terminal)/(3.59375*I(den))).h);
    }
    prev=0;
    for(int j=0;j<z.count;j++){
        double p=v[j].p;
        for(int l=j+1;l<z.count;l++){
            if(hi(v[l].b*1.125)<v[j].a)break;
            p=min(p,v[l].p);
        }
        double h=mul(da,divu(v[j].normal,p));
        z.vol2=add(z.vol2,mul(h,v[j].dx));
        z.var2=add(z.var2,max(0.,hi(h-prev)));prev=h;
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"arithmetic");return z;
}
int main(int argc,char**argv){
    need(argc==6,"usage infinite key bits table threads output");
    key=stoi(argv[1]);bits=stoi(argv[2]);DA=DB=64;NT=128;NWORK=stoi(argv[4]);
    need((key==150||key==200)&&(bits==160||bits==224)&&fegetround()==FE_TONEAREST&&NWORK>=1&&NWORK<=12,"parameters");
    read_table(argv[3]);knots();
    int N=int(C.h*RGRID/DA)+1;
    need(double(N*DA)/RGRID>=C.h,"coverage");
    vector<Row> rows(N);
    atomic<int> next(0);
    auto task=[&](){feclearexcept(FE_ALL_EXCEPT);while(true){int i=next++;if(i>=N)return;rows[i]=solve(i*DA);}};
    vector<thread> pool;
    for(int j=0;j<NWORK;j++)pool.emplace_back(task);
    for(auto&t:pool)t.join();
    need(next==N+NWORK,"worker completion");
    ofstream out(argv[5]);
    out<<key<<' '<<bits<<' '<<DA<<' '<<NT<<' '<<N<<'\n';
    for(int i=0;i<N;i++){
        auto &a=rows[i];
        out<<i<<' '<<a.count;
        for(double x:{a.regular,a.edge,a.vol,a.variation,a.vol2,a.var2}){
            need(0<x&&x<1e7,"summand");
            out<<' '<<(long long)ceil(hi(x*0x1p36));
        }out<<'\n';
    }
    out.close();need(bool(out),"output");
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"final arithmetic");
}
