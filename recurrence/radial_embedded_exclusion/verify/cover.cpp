// Radial trace cover. All interval endpoints are binary64; input balls from tables.py.
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cfenv>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <thread>
#include <vector>
using namespace std;
[[noreturn]] void fail(const char *s){cerr<<"FAILED "<<s<<"\n";abort();}
inline void need(bool b,const char *s){if(!b)fail(s);}
#ifdef __FAST_MATH__
#error no fast math
#endif
static_assert(numeric_limits<double>::is_iec559 && sizeof(double)==8 &&
              numeric_limits<float>::is_iec559 && sizeof(float)==4);
inline double hi(double a){return a+(abs(a)*0x1p-51+0x1p-280);}
inline double lo(double a){return a-(abs(a)*0x1p-51+0x1p-280);}
inline double add(double a,double b){return hi(a+b);}
inline double mul(double a,double b){return hi(a*b);}
inline double divu(double a,double b){return hi(a/b);}
inline double sq(double a){return a*a;}
struct I{double l,h; I(double x=0):l(x),h(x){} I(double x,double y):l(x),h(y){}};
I operator+(I a,I b){return {lo(a.l+b.l),hi(a.h+b.h)};}
I operator-(I a,I b){return {lo(a.l-b.h),hi(a.h-b.l)};}
I operator-(I a){return {-a.h,-a.l};}
I operator*(I a,I b){
    if(a.l>=0 && b.l>=0)return {lo(a.l*b.l),hi(a.h*b.h)};
    return {lo(min({a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h})),hi(max({a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h}))};
}
I operator/(I a,I b){
    need(b.l>0,"nonpositive denominator");
    return a*I(lo(1/b.h),hi(1/b.l));
}
I root(I a){need(a.h>=0,"square root");return {a.l<=0?0:lo(sqrt(a.l)),hi(sqrt(a.h))};}
I meet(I x,I y){I z(max(x.l,y.l),min(x.h,y.h));need(z.l<=z.h,"empty intersection");return z;}
I unit(I x){return meet(x,I(0,1));}
double clipped(double x){return max(0.,min(1.,x));}
constexpr int RGRID=4096, SN=65536;
int key, bits;
I pi,R,C,coef;
struct Data{I w,d,H,m;};
vector<Data> tab;
vector<I> trig;
void read_table(const char* path){
    ifstream f(path,ios::binary);
    auto read=[&](){double x[2];f.read((char*)x,sizeof x);
        need(bool(f)&&isfinite(x[0])&&isfinite(x[1])&&x[0]<=x[1],"bad input");return I(x[0],x[1]);};
    auto getint=[&](int z){I t=read();need(t.l<z&&t.h>z&&t.h-t.l<1e-6,"wrong table");};
    getint(key);getint(bits);getint(RGRID);getint(SN);pi=read();R=read();C=read();coef=read();
    need(C.l>3&&C.h<5&&R.l>6&&R.h<9.9&&pi.l>3.14&&pi.h<3.15&&coef.l>2&&coef.h<5,"header");
    for(int i=0;i<=10*RGRID;i++)tab.push_back({read(),read(),read(),read()});
    for(int j=0;j<=SN;j++)trig.push_back(read());
    need(f.peek()==EOF,"trailing data");
}
// W, W', H and -H' are functions of squared radius. H and -H' decrease.
Data lookup(I s){
    s.l=max(0.,s.l);
    int j=int(sqrt(s.l)*RGRID); if(sq(double(j)/RGRID)>s.l)--j;
    need(j>=0&&j<10*RGRID&&sq(double(j)/RGRID)<=s.l,"radius lookup");
    int m=j;
    while(sq(double(m)/RGRID)<s.h){++m;need(m<=10*RGRID,"table end");}
    auto &a=tab[j],&b=tab[m];
    I H(b.H.l,a.H.h),u=s-sq(double(j)/RGRID);
    return {a.w+u*(a.d+u*H*.5),a.d+u*H,H,I(b.m.l,a.m.h)};
}
struct Node{
    I s;Data p;
    Node(I z):s(z),p(lookup(z)){}
    explicit Node(int j):s(sq(double(j)/RGRID)),p(tab.at(j)){}
};
I slope(const Node& a,const Node& b){
    I h=b.s-a.s;
    I bound(a.p.d.l,b.p.d.h);
    if(h.l<=0)return bound;
    return meet((b.p.w-a.p.w)/h,bound);
}
struct Ends{
    Node a,b;
    I gap,m,L,U,base;
    Ends(int i,int j):a(i),b(j),gap(b.s-a.s),m(slope(a,b)),
            base(I(b.p.H.l,a.p.H.h)*.5){
        L=U=base;
        if(i<j){
            L=meet(base,(m-a.p.d)/gap);
            U=meet(base,(b.p.d-m)/gap);
        }
        need(L.l>0&&U.l>0,"curvature");
    }
    // lower bounds for both -d_B D and -d_S D are needed only on the upper corner
    I eval(I t,double* der)const{
        if(der)*der=lo(b.p.m.l/6);
        if(gap.l<=0)return base;
        if(t.l==1)return U;
        if(t.h==0){
            if(der)*der=max(*der,((L-U)/gap).l);
            return L;
        }
        Node c(a.s+t*gap);
        I x=slope(a,c),y=slope(c,b);
        I d=meet((y-x)/gap,{U.l,L.h});
        if(der && c.s.h<b.s.l){
            I k=b.s-c.s;
            double mb=max(*der,((d-U)/k).l), ms=mb;
            if(c.s.l>a.s.h){
                I e=(c.p.d-x)/(c.s-a.s);
                ms=max(ms,((e-d)/k).l);
            }
            // d/dB along S=A+t(B-A). Return separate partials via pointer.
            der[0]=mb;der[1]=ms;
        }
        return d;
    }
};
int NT,NQ,DA,DB,DQ,NWORK;
vector<I> ts;
vector<double> qs;
void knots(){
    for(int j=0;j<=NT;j++){
        auto v=trig.at(j*(SN/NT));
        ts.push_back(j==0?I(0):j==NT?I(1):unit(v*v));
    }
    for(int j=0;j<=NQ;j++)qs.push_back(double(j*DQ)/RGRID);
    need(qs.back()>=R.h,"spatial coverage");
}
// Time primitive as a fraction of the full half period.
struct Orbit{
    int ia,ib,ia1,ib1;
    double a,b,ah,bh;
    I T,h,q2,Slope,L,U;
    double J, Tp, aM,aN, W, Wsing;
    vector<I> cdf;
    Orbit(int i,int j,int i1,int j1):ia(i),ib(j),ia1(min(i1,j1)),ib1(j1),
        a(double(i)/RGRID),b(double(j)/RGRID),ah(double(ia1)/RGRID),bh(double(j1)/RGRID){
        need(i<=j&&i<=ia1&&j<j1&&ia1<=j1,"turning box");
        Ends bot(i,j),top(ia1,j1);
        Slope={bot.m.l,top.m.h}; h=-Slope*.5;
        L={top.L.l,bot.L.h};U={top.U.l,bot.U.h};
        q2=I(sq(b),sq(bh))-I(sq(a),sq(ah));
        q2.l=max(0.,q2.l);
        J=(2*I(bh)*q2.h*L.h*U.h).h;
        vector<double> low(NT+1),high(NT+1),der(NT+1);
        for(int g=0;g<=NT;g++){
            I v=bot.eval(ts[g],nullptr);
            double m0=lo(top.b.p.m.l/6);
            double m[2]={m0,m0};
            I u=top.eval(ts[g],m);
            low[g]=lo(1/hi(sqrt(v.h)));
            high[g]=hi(1/lo(sqrt(u.l)));
            der[g]=lo(m[0]+lo(ts[max(g-1,0)].l*m[1]));
            need(low[g]>0 && high[g]>=low[g] && der[g]>0,"integrand");
        }
        double l=0,z=0,d=0,mm=0,nn=0;
        for(int g=1;g<=NT;g++){
            l=lo(l+low[g-1]);z=hi(z+high[g]);
            double v=low[g-1];
            d=lo(d+lo(lo(v*v)*lo(v*der[g])));
            // a/r and t/r^2, r^2=(1-t)a^2+t b^2
            I a2=sq(ah), b2=sq(b);
            double f=1;
            if(b>ah){
                f=min(1.,(I(ah)/root(a2+(b2-a2)*ts[g-1])).h);
            }
            mm=hi(mm+hi(f*high[g]));
            if(b>0){
                I t=ts[g],den=(1-t)*sq(a)+t*sq(b);
                double fac=(!a || den.l<=0)?1:clipped((t*sq(b)/den).h);
                nn=hi(nn+hi(hi(f*high[g])*fac));
            }
        }
        T=pi*I(l,z)/NT; Tp=lo(lo(pi.l*d)/(2*NT));
        aM=min(1.,hi(mm/l));
        aN=b>0?hi(min(aM,hi(nn/l))/sq(b)):0;
        need(T.l>0&&Tp>0&&isfinite(T.h),"time");
        cdf.resize(NT+1);
        I left(0),right(0);
        for(int g=1;g<NT;g++){
            left=left+I(low[g-1],high[g]);
            cdf[g]=unit(left/I(l,z));
        }
        for(int g=NT-1;g>0;g--){
            right=right+I(low[g],high[g+1]);
            cdf[g]=meet(cdf[g],1-right/I(l,z));
        }
        cdf.back()=1;
        double area=sq(1./RGRID)*(i1-i)*(j1-j);
        double mass=(coef*area*T*J/(pi*pi)).h;
        W=Wsing=0;
        if(h.h<=0)return;
        W=hi(mass*(key==200?h.h:hi(sqrt(h.h))));
        Wsing=mass;
        if(key==150){
            Wsing=h.l>0?hi(mass/lo(sqrt(h.l))):1e100;
            if(b>0){
                // average h^(-1/2) on the active part of a radial interval
                I len=double(j1-j)/RGRID;
                Wsing=min(Wsing,(2*I(mass)/root(len*b*U.l)).h);
            }
            need(Wsing<1e90,"surface");
        }
    }
    vector<I> phase()const{
        vector<I> out;
        int j=0,k=0;
        for(double q:qs){
            if(q==0){out.emplace_back(0);continue;}
            I z=sq(q);
            if(z.l>=q2.h){out.emplace_back(1);continue;}
            while(j<NT && hi(ts[j+1].h*q2.h)<=z.l)++j;
            while(k<NT && lo(ts[k].l*q2.l)<z.h)++k;
            // Bracket by full angular cells, including partial cells on both sides.
            out.emplace_back(cdf[j].l,cdf[k].h);
            need(out.back().l<=out.back().h,"phase");
        }
        return out;
    }
};
I sine(I phase,int n){
    I d=phase*(n*2*SN);
    int a=max(0,int(floor(d.l))),b=min(n*2*SN,int(ceil(d.h)));
    auto at=[](int t){
        int j=t%(4*SN);
        bool neg=j>=2*SN;
        j=j%(2*SN);if(j>SN)j=2*SN-j;
        I r=trig[j];return neg?-r:r;
    };
    I x=at(a),y=at(b);
    double l=min(x.l,y.l),u=max(x.h,y.h);
    if(((a+3*SN-1)/(4*SN))*4*SN+SN<=b)u=1;
    if(((a+SN-1)/(4*SN))*4*SN+3*SN<=b)l=-1;
    return {max(-1.,l),min(1.,u)};
}
double weight(int i,int k){
    I a=double(i)/RGRID,b=double(i+DA)/RGRID,x=sq(qs[k]),y=sq(qs[k+1]);
    double f=k==0?1:(b/root(b*b+x)).h;
    double g=i==0&&k==0?0:(root((a*a+x)/(a*a+y))).l;
    return mul(f,hi(1-g));
}
struct Wave{
    vector<float> low,high;
    double mass;
    Wave(const Orbit& o,const vector<I>& angle,const vector<double>& sw,int n){
        mass=0;
        for(int k=0;k<NQ&&sq(qs[k])<o.q2.h;k++){
            I s=sine({angle[k].l,angle[k+1].h},n);
            // Encode endpoints, padding both outward by > 1 float ulp.
            double z=sw[k];
            need(z>=0&&z<=1.001&&s.l<=s.h,"wave range");
            float l=float(s.l*z-0x1p-21),h=float(s.h*z+0x1p-21);
            low.push_back(l);high.push_back(h);
            mass=add(mass,max(sq(double(l)),sq(double(h))));
        }
        mass=min(mass,hi(1-lo(o.a/o.bh)));
    }
    double diff(const Wave& other)const{
        int n=low.size(),m=other.low.size();
        need(n<=m,"bad radial ordering");
        // Independent lanes for the nonnegative dot product.
        using V=float __attribute__((vector_size(16)));
        auto vec=[](const float* a){V x;__builtin_memcpy(&x,a,sizeof x);return x;};
        auto mx=[](V a,V b){return (a>b)?a:b;};
        V v[2]={};
        int i=0;
        for(;i+8<=n;i+=8){
            for(int j=0;j<2;j++){
                int t=i+4*j;
                V x=mx(vec(&high[t])-vec(&other.low[t]),vec(&other.high[t])-vec(&low[t]));
                v[j]+=x*x;
            }
        }
        double d=0;
        for(;i<n;i++){
            float x=max(high[i]-other.low[i],other.high[i]-low[i]);
            d=hi(d+x*x);
        }
        for(;i+8<=m;i+=8){
            for(int j=0;j<2;j++){
                int t=i+4*j;
                V x=mx(vec(&other.high[t]),-vec(&other.low[t]));
                v[j]+=x*x;
            }
        }
        for(;i<m;i++){
            float x=max(other.high[i],-other.low[i]);
            d=hi(d+x*x);
        }
        for(int j=0;j<2;j++)for(int k=0;k<4;k++)d=hi(d+v[j][k]);
        // NQ<=4096, so fewer than 520 successive roundings in each lane
        return hi(d*1.0001+1e-30);
    }
};
// Frequencies u=omega/n. Each bucket is closed at both ends.
constexpr int F=512,NF=592;
int DETAIL=5;
vector<int> groups;
struct Bound{
    double whole=0,dyn=0;
    void inc(Bound p){whole=add(whole,p.whole);dyn=add(dyn,p.dyn);}
    void unite(Bound p){whole=max(whole,p.whole);dyn=max(dyn,p.dyn);}
    Bound scale(double v)const{return {mul(v,whole),mul(v,dyn)};}
};
struct Row{
    vector<vector<Bound>> e;
    double G=0,H=0,U=0;
    int count=0;
    Row():e(groups.size(),vector<Bound>(NF)){}
    void inc(const Row& o){
        G=add(G,o.G);H=add(H,o.H);U=add(U,o.U);count+=o.count;
        for(size_t g=0;g<groups.size();g++)
            for(int i=0;i<NF;i++)e[g][i].inc(o.e[g][i]);
    }
};
int idx(double u){return max(0,min(NF-1,int(F*u)));}
I freq(I t){return 2*pi/t;}
struct Piece{
    int first,last;
    vector<Bound> sum;
    Piece(I u):first(idx(lo(u.l))),last(idx(u.h)),sum(groups.size()){}
};
struct Cell{
    double W,Tl,Th,der,base,C1,C2,edge;
    vector<Wave> wave;
    Cell(const Orbit &o,const vector<double>& sw):W(o.W),Tl(o.T.l),Th(o.T.h),der(o.Tp),base(hi(1-lo(o.a/o.bh))){
        // W times a times the two terms in the phase displacement estimate.
        I c=1.5*pi;
        C1=(c*W*o.aM).h;
        if(o.b>0)C2=(c*W*o.aN*.5*Th).h;
        else{
            // J/a divided by b^2 <= 2 b L U (J here already has a divided out)
            double area=sq(1./RGRID)*DA*(o.ib1-o.ib);
            C2=(c*coef*area*Th*2*o.bh*o.L.h*o.U.h/(pi*pi)*.5*Th).h;
        }
        if(DETAIL){
            auto ang=o.phase();
            for(int n=1;n<=DETAIL;n++)wave.emplace_back(o,ang,sw,n);
        }
    }
    double K(size_t g)const{return g<wave.size()?wave[g].mass:base;}
    double G(double tmin)const{return add(C1,divu(C2,tmin));}
};
Row solve_row(int i){
    vector<double> sw;
    for(int k=0;k<NQ;k++)sw.push_back(hi(sqrt(weight(i,k))));
    vector<Cell> cells;
    vector<double> de,ws;
    vector<Piece> pieces;
    // Same grid starts at the lower pericentre, including a triangular first box.
    for(int j=i;j<double(R.h)*RGRID;j+=DB){
        Orbit o(i,j,i+DA,j+DB);
        if(o.h.h<0)break;
        cells.emplace_back(o,sw);
        pieces.emplace_back(freq(o.T));
        de.push_back(lo(o.Tp/o.U.h));
        ws.push_back(o.Wsing);
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception in orbit");
    Row out;
    int M=cells.size();out.count=M;
    need(M>0,"empty row");
    double caphi=0,md=1e100;
    // u below the surface frequency: no trace used, including equality.
    // Coarse upper bound on the maximum surface frequency from the first box meeting h=0.
    for(int j=0;j<M;j++){
        int b=i+j*DB;
        if(Ends(min(i+DA,b+DB),b+DB).m.h>=0){caphi=freq(I(cells[j].Tl)).h;break;}
    }
    need(caphi>0,"surface missing");
    // If the last b-endpoint was below R only because the next lower corner has positive slope,
    // the previous upper corner is still a valid bracket.

    for(int j=M-1;j>=0;--j){
        Cell &v=cells[j];
        md=min(md,de[j]);
        need(md>0 && md<1e50,"surface slope");
        v.edge=divu(mul(v.Th,ws[j]),lo(4*md));
        double nearMin=v.der;
        // For omega>=10, the first positive n is at most x+1.
        for(int t=j+1;t<M&&cells[t].Tl<=hi(1.125*v.Th);t++) nearMin=min(nearMin,cells[t].der);
        out.G=add(out.G,mul(v.G(nearMin),freq(I(v.Tl)).h));
        out.U=add(out.U,mul(mul(v.W,v.base),freq(I(v.Tl)).h));
        out.H=add(out.H,(I(v.base)*(I(v.W)+v.edge)*freq(I(v.Tl))*freq(I(v.Tl))).h);
    }
    // A positive term has b no larger than its anchor z. Form the two
    // simultaneous bounds for every anchor, including the coalescing cell.
    for(int j=0;j<M;j++){
        Cell &z=cells[j];
        Piece &p=pieces[j];
        double minDer=1e100;
        for(int l=j;l>=0;--l){
            Cell &v=cells[l];
            minDer=min(minDer,v.der);
            double P=v.G(minDer);
            double d=min(1.,hi(v.Th/z.Tl));
            double dmin=lo(v.Tl/z.Th);
            double ds=min(1.,hi(d*d)),den=lo(1-ds);
            double wh=den>0?hi(v.W/den):0;
            double dy=den>0?hi(wh*ds):0;
            double f0=divu(P,lo(1+dmin)), f1=divu(mul(P,ds),lo(1+d));
            for(size_t g=0;g<groups.size();g++){
                double k=v.K(g);
                if(den>0 && int(g)<DETAIL && l<j) k=min(k,v.wave[g].diff(z.wave[g]));
                double q=groups[g];
                Bound term{mul(f0,q),mul(f1,q)};
                if(den>0){
                    term.whole=min(mul(wh,k),term.whole);
                    term.dyn=min(mul(dy,k),term.dyn);
                }
                need(term.whole>=0&&term.dyn>=0&&term.whole<1e20&&term.dyn<1e20,"anchor");
                p.sum[g].inc(term);
            }
        }
        for(int id=p.first;id<=p.last;id++)
            for(size_t g=0;g<groups.size();g++)out.e[g][id].unite(p.sum[g]);
    }
    for(int id=0;id<=idx(caphi);id++){
        vector<Bound> sub(groups.size());
        double u=min(caphi,double(id+1)/F);
        for(auto& v:cells){
            double d=(I(u)*v.Th/(2*pi)).h;
            double ds=hi(d*d);
            double E=v.edge;
            if(ds<1)E=min(E,divu(mul(v.W,ds),lo(1-ds)));
            for(size_t g=0;g<groups.size();g++)
                sub[g].inc(Bound{add(v.W,E),E}.scale(v.K(g)));
        }
        for(size_t g=0;g<groups.size();g++)out.e[g][id].unite(sub[g]);
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception in accumulation");
    for(auto &r:out.e)for(auto p:r)need(p.whole>=0&&p.dyn>=0&&p.whole<1e10&&p.dyn<1e10,"row");
    return out;
}
int main(int argc,char**argv){
    need(argc==11,"usage: cover k bits tables DA DB DQ NT detail workers output");
    key=stoi(argv[1]);bits=stoi(argv[2]);
    DA=stoi(argv[4]);DB=stoi(argv[5]);DQ=stoi(argv[6]);NT=stoi(argv[7]);DETAIL=stoi(argv[8]);NWORK=stoi(argv[9]);
    need(fegetround()==FE_TONEAREST && (key==150||key==200)&&(bits==160||bits==224),"setup");
    need(DA>=2&&DA<=256&&DB>=2&&DB<=256&&DQ>=10&&DQ<=256&&NT>=16&&NT<=4096&&SN%NT==0&&DETAIL>=1&&DETAIL<=16&&NWORK>=1&&NWORK<=16,"settings");
    read_table(argv[3]);NQ=int(R.h*RGRID/DQ)+1;need(NQ<=4096,"dot length");knots();
    for(int j=1;j<=DETAIL;j++)groups.push_back(j);
    for(int j:{4,6,8,10,12,16,20,24,32,48,64,96,128,192})if(j>DETAIL)groups.push_back(j);
    int N=int(C.h*RGRID/DA)+1;
    need(double(N*DA)/RGRID>=C.h,"pericentre cover");
    vector<Row> rows(N);
    atomic<int> next(0);
    auto task=[&](){feclearexcept(FE_ALL_EXCEPT);while(true){int i=next++;if(i>=N)return;rows[i]=solve_row(i*DA);}};
    vector<thread> pool;
    for(int j=0;j<NWORK;j++)pool.emplace_back(task);
    for(auto&t:pool)t.join();
    need(next==N+NWORK,"worker completion");
    Row res;
    for(auto& r:rows)res.inc(r);
    printf("k=%d bits=%d DA=%d DB=%d DQ=%d NT=%d detail=%d rows=%d boxes=%d G=%.9g H=%.9g U=%.9g\n",key,bits,DA,DB,DQ,NT,DETAIL,N,res.count,res.G,res.H,res.U);
    ofstream out(argv[10]);
    auto emit=[&](double x){
        need(x>=0&&x<1e6,"aggregate range");
        out<<' '<<(long long)ceil(hi(x*0x1p32));};
    out<<key<<' '<<bits<<' '<<F<<' '<<NF<<' '<<DETAIL<<' '<<DA<<' '<<DB<<' '<<DQ<<' '<<NT<<' '<<N<<' '<<res.count;
    emit(res.G);emit(res.H);emit(res.U);out<<'\n';
    for(size_t g=0;g<groups.size();g++){
        out<<groups[g];
        for(auto p:res.e[g]){emit(p.whole);emit(p.dyn);}
        out<<'\n';
    }
    out.close();need(bool(out),"output");
}
