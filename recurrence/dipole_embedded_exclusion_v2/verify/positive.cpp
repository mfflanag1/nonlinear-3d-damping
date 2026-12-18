#include "orbital.h"
int ND,FF,L,H;

struct Sum{
    double dyn=0,stat=0,tor=0;
    void inc(Sum v){
        dyn=add(dyn,v.dyn);stat=add(stat,v.stat);tor=add(tor,v.tor);
    }
    void widen(Sum v){
        dyn=max(dyn,v.dyn);stat=max(stat,v.stat);tor=max(tor,v.tor);
    }
};
struct Row{
    int count=0;
    vector<Sum> sums;
    Row():sums(H-L){}
};
int bin(double x){return max(L,min(H,int(x*FF)));}
Row solve(int i){
    vector<Cell> v;
    Row out;

    for(int b=i;b<R.h*RGRID;b+=DB){
        Geom o(i,b,i+DA,b+DB,32);
        if(o.h.h<0)break;
        v.emplace_back(o,ND);out.count++;

    }
    int N=v.size();need(N>0,"row coverage");
    for(int m=0;m<2*ND;m++){
        int n=(m+1)/2,j=(m%2? -1:1);
        vector<Sum> q(H-L);
        double cap=0,md=1e100;
        vector<I> f(N);
        vector<double> slope(N);
        for(int l=N-1;l>=0;l--){
            auto &a=v[l];auto &p=a.w[m];
            f[l]=a.freq(n,j);
            if(a.hh.l<=0)cap=max(cap,f[l].h);
            slope[l]=a.slope(n,j);
            md=min(md,lo(slope[l]/a.U));
            double near=divu(a.edge,lo(4*md));
            if(f[l].l>kineticCut)continue;
            int last=cap<double(L)/FF?L-1:min(H-1,bin(cap));
            int first=bin(lo(f[l].l/(H<=FF*9/32?3.:1.75)));
            for(int t=first;t<=last;t++){
                double u=min(cap,double(t+1)/FF),D=near;
                if(f[l].l>u)D=min(D,(I(a.W)*u*u/((I(f[l].l)-u)*(I(f[l].l)+u))).h);
                double x=mul(D,p.A);
                I b=I(max(0.,f[l].l))/u;
                double fac=max(0.,lo((b*b-1).l));
                q[t-L].inc({mul(x,max(0.,hi(1-(H<=FF*9/32?.125:1.)*fac))),mul(x,max(0.,hi(1-(H<=FF*9/32?.25*fac:lo(.75*fac))))),mul(x,max(0.,hi(1-.5*fac)))});
            }
        }
        // a surface candidate can occur anywhere in a terminal b block
        need(cap>0,"no surface");
        for(int z=0;z<N;z++){
            auto &u=v[z];I r=f[z];
            if(r.l>double(H)/FF||r.h<double(L)/FF)continue;
            Sum ans;
            double low=1e100,M=0,T=0,G=0,P=0,hr=0;
            for(int l=z;l>=0;l--){
                auto &a=v[l];auto &p=a.w[m];
                low=min(low,slope[l]);M=max(M,a.m1);T=max(T,p.rate);
                G=max(G,a.glim);P=max(P,a.psi);hr=max(hr,a.hot);if(f[l].l>kineticCut)continue;
                double direct=1e90;
                if(f[l].l>r.h)direct=(I(r.h)*r.h/((I(f[l].l)-r.h)*(I(f[l].l)+r.h))).h;
                double gap=lo(sq(u.b)-sq(a.bh));
                if(gap>0)direct=min(direct,divu(.5,lo(low*gap)));
                double cost=direct>=1e50?1e90:mul(direct,p.A);
                if(a.b>0){
                    double dx=hi(sq(u.bh)-sq(a.b));
                    double reduc=1;
                    if(a.inner>0)reduc=min(1.,(I(a.wmax)*root(I(dx)/a.inner)).h);
                    I Q=root(I(a.ratio)*reduc/(2*I(sq(a.b))));
                    I cs=(I(G)*(1+pi*(n+1)*.25)+P+I(hr)/sq(a.b))*root(I(M)/3);
                    Q.h=min(Q.h,hi(sqrt(mul(reduc,p.shift))));
                    double rate=min(cs.h,T);
                    I cut=I(Q.h)+rate*root(I(dx));
                    double cap1=(cut*cut/(2*I(low))).h;need(cap1<1e50,"local upper");
                    cost=min(cost,cap1);
                }
                if(m<nr&&l<z&&i>0&&a.bh>u.b*.56&&direct<1e50&&!p.z.empty()){double w=paircost(p,u.w[m],double(i+DA)/RGRID,1);cost=min(cost,mul(w,direct));}
                double x=mul(a.W,cost);
                if(a.b==0&&direct>1e50){
                    need(l<2&&a.b==0&&u.b<=a.bh,"uncontrolled centre");
                    // cancel B in the Jacobian

                    I rc=root(I(M)/3);
                    I comb=((I(G)*(1+pi*(n+1)*.25)+P)*sq(a.bh)+hr)*rc;
                    I jac=2*I(a.bh)*I(1)/9; // P, U <=1/3
                    x=(coef*(double(DA)/RGRID)*(double(DB)/RGRID)*(2*pi/a.om)*jac*(a.ratio+2*comb*root(p.full))/(2*I(low))).h;

                }
                double fac=direct>1e50?0:max(0.,lo(1/direct));
                ans.inc({mul(x,max(0.,hi(1-(H<=FF*9/32?.125:1.)*fac))),mul(x,max(0.,hi(1-(H<=FF*9/32?.25*fac:lo(.75*fac))))),mul(x,max(0.,hi(1-.5*fac)))});
            }
            for(int t=bin(lo(r.l));t<=min(H-1,bin(r.h));t++)q[t-L].widen(ans);
        }
        for(int t=L;t<H;t++)out.sums[t-L].inc(q[t-L]);
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception");
    return out;
}
int main(int argc,char**argv){
    need(argc==13,"usage positive key bits file da db nt nd workers hz low high dest");
    key=stoi(argv[1]);bits=stoi(argv[2]);DA=stoi(argv[4]);DB=stoi(argv[5]);NT=stoi(argv[6]);ND=stoi(argv[7]);NWORK=stoi(argv[8]);
    nr=2;dr=64;pre();FF=stoi(argv[9]);L=stoi(argv[10]);H=stoi(argv[11]);
    need(fegetround()==FE_TONEAREST&&(key==150||key==200)&&(bits==160||bits==224)&&NWORK>=1&&NWORK<=12,"config");
    need(DA>0&&DB>0&&NT>0&&SN%NT==0&&NT%32==0&&FF>0&&L>0&&H>L,"range");
    need((FF==1024&&H==(key==150?288:168)&&L==(key==150?123:88)&&ND==4&&DA==32&&DB==32)||
         (FF==512&&H==288&&L==(key==150?144:84)&&ND==(key==150?5:8)&&DA==64&&DB==64),"frequency block");
    bool base=H<=FF*9/32;kineticCut=(base?3.:1.75)*H/FF;
    read_table(argv[3]);knots();
    int N=int(C.h*RGRID/DA)+1;
    need(double(N*DA)/RGRID>=C.h,"pericentre cover");
    vector<Row> rows(N);
    atomic<int> next(0);
    auto task=[&](){feclearexcept(FE_ALL_EXCEPT);while(true){int i=next++;if(i>=N)return;rows[i]=solve(i*DA);}};
    vector<thread> pool;
    for(int j=0;j<NWORK;j++)pool.emplace_back(task);
    for(auto&t:pool)t.join();
    need(next==N+NWORK,"worker completion");
    Row res;
    for(auto &r:rows){
        res.count+=r.count;
        for(int t=0;t<H-L;t++)res.sums[t].inc(r.sums[t]);
    }
    printf("k=%d bits=%d rows=%d boxes=%d\n",key,bits,N,res.count);
    ofstream out(argv[12]);
    out<<key<<' '<<bits<<' '<<DA<<' '<<DB<<' '<<NT<<' '<<ND<<' '<<FF<<' '<<L<<' '<<H<<' '<<N<<' '<<res.count<<' '<<nr<<' '<<dr<<'\n';
    auto put=[&](double x){need(x>=0&&x<1e8,"range");out<<' '<<(long long)ceil(hi(x*0x1p36));};
    for(int t=L;t<H;t++){
        auto &x=res.sums[t-L];
        out<<t;put(x.dyn);put(x.stat);put(x.tor);out<<'\n';
        if(t%max(1,FF/32)==0)printf("w=%.7g dyn=%.7g second=%.7g third=%.7g\n",double(t)/FF,x.dyn*.5,x.stat*.5,x.tor*.5);
    }
    out.close();need(bool(out),"output");
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"final arithmetic");
}
