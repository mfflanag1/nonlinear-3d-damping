#include "local.h"
#include "curve.h"
constexpr int HN=512;
struct Plan{int j,m;}; // j=0 encodes the uniform split in units of 1/64
constexpr Plan plans[]={{0,19},{1,0},{2,0},{3,0},{4,1},{5,1},{6,1},{7,2},{8,2},{9,2},{10,3}};
constexpr int NPLAN=sizeof(plans)/sizeof(Plan);
struct Price{double O,Z,N,Bo,Bn,drift;};
struct Box{
    double a,b,ah,bh,off,P,U,ul,h,hl,z0,z1;
    array<Cap,SECT> local;
    Cap at(double s,double sh)const{
        int lo=s<=sq(ah)?0:max(0,int((I(s-sq(ah))*SECT/z1).l));
        int hi=sh>=sq(b)?SECT-1:min(SECT-1,int((I(sh-sq(a))*SECT/z0).h));
        need(lo<=hi&&local[lo].G>0,"sector");
        Cap h=local[lo];for(int k=lo+1;k<=hi;k++)h.take(local[k]);
        return h;
    }
    I om,kappa;
    int il,ir;
    array<Price,NPLAN> prices;
    explicit Box(const Geom& o){
        om=o.om;kappa=o.k;
        a=o.a;b=o.b;ah=o.ah;bh=o.bh;
        I X(sq(a),sq(ah)),B(sq(b),sq(bh)),v=unit(X/B.h);
        if(b>0)v=unit(X/B);else v=I(0,1);
        v=v*o.L/o.U;
        if(b==0)v=I(0,(o.L/o.U).h);
        off=o.q2.h;P=o.L.h;U=o.U.h;ul=o.U.l;h=o.h.h;hl=o.h.l;
        z0=sq(b)-sq(a);z1=sq(bh)-sq(ah);
        il=max(0,int(max(0.,hl)*HN));ir=min(HN-1,int(h*HN));need(il<=ir,"h");
        Rates r(o,v);
        local=r.local;
        Ends bot(int(a*RGRID),int(b*RGRID));
        I mA=bot.eval(bot.a.s).mb,mB=bot.eval(bot.b.s).mb;
        I drift=2+2*B/o.q2.h+2*B*o.dbT-2*B*(mA/o.L+2*mB/o.U);
        auto cv=bounds(o);
        I aw=max(4*bh<=5*a?1./16:1./32,cv.f);
        I tw=max(0.,cv.t);
        for(int f=0;f<NPLAN;f++){
            auto& pr=prices[f];auto [j,m]=plans[f];
            I frac=j==0?I(m)/64:I(m)/j;
            I pb=2*(o.dbT-o.k*o.dbK/(o.k-frac));
            need(pb.l>0,"ordinary rate");
            pr.Bo=hi(1/pb.l);
            pr.Z=mul(.5,mul(U,pr.Bo));
            pr.O=b==0?0:divu(pr.Bo,sq(b));
            pr.drift=(drift+2*B*pb).l;
            need(pr.drift>=0,"density drift");
            if(j==1){pr.N=pr.Bn=0;continue;}
            I den=I((o.k-(j==0?frac:I(m+1)/j)).h);
            double lower=(o.L/root(o.Dzero)*(aw/(2*den)+pi*tw*a*b*root(o.Dzero)/o.T)).l;
            if(a>0&&o.q2.l>0){
                I z=I(a,ah)*I(b,bh)*unit(o.q2/B);
                I dK=r.ka-v*r.kb,dT=v*r.tb-r.ta;
                lower=max(lower,((pos(dK)/den+pos(dT))/z).l);
            }
            if(ah<=.3125 && b>0){
                I ka=o.dt*(1-4*X);
                I kb=I(ah)/I(b)*o.L/o.U*2*o.k*o.dbK;
                // v*k_b/(ab) = a/b * (P/U) * 2 k dbK.
                lower=max(lower,((ka-kb)/den).l);
            }
            pr.Bn=pr.N=hi(1/lower);
        }
    }
};
using Row=vector<Box>;
vector<Row> rows;
template<class F>void workers(int size,F solve){
    atomic<int> next(0);
    vector<thread> pool;
    for(int n=0;n<NWORK;n++)pool.emplace_back([&](){
        feclearexcept(FE_ALL_EXCEPT);
        need(fegetround()==FE_TONEAREST,"round mode");
        for(;;){int i=next++;if(i>=size)break;solve(i);}
        need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"float exception");
    });
    for(auto& th:pool)th.join();
    need(next==size+NWORK,"join");
}
int build(int np){
    int nr=int(C.h*RGRID/DA)+1;
    need(double(nr*DA)/RGRID>=C.h,"cover");
    setupCurves();workers(NC,tile);
    cerr<<"curvatures complete\n";
    rows.resize(nr);
    workers(nr,[&](int i){
        int a=i*DA;rows[i].reserve(int(R.h*RGRID/DB)+1-i);
        for(int j=a;j<R.h*RGRID;j+=DB){
            Geom o(a,j,a+DA,j+DB,NT);
            if(o.h.h<0)break;
            rows[i].emplace_back(o);
        }
        for(int p=0;p<np;p++){
            double z=0,y=0,q=1e20;
            for(auto it=rows[i].rbegin();it!=rows[i].rend();it++){
                auto& pr=it->prices[p];
                pr.O=y=max(y,pr.O);pr.Z=z=max(z,pr.Z);
            }
            for(auto& box:rows[i])q=box.prices[p].drift=min(q,box.prices[p].drift);
        }
    });
    for(int p=0;p<np;p++){
        double envelope[HN]{};
        for(auto& row:rows){
            for(auto&t:row)for(int i=t.il;i<=t.ir;i++)envelope[i]=max(envelope[i],t.prices[p].N);
            for(auto&t:row)for(int i=t.il;i<=t.ir;i++)t.prices[p].N=max(t.prices[p].N,envelope[i]);
        }
    }
    int count=0;
    for(auto& row:rows){need(!row.empty(),"strip coverage");count+=int(row.size());}
    need(nr==(key==150?468:625)&&count==(key==150?221827:401878),"mesh populations");
    cerr<<"star "<<key<<" bits "<<bits<<" strips "<<nr<<" boxes "<<count<<"\n";
    return nr;
}
