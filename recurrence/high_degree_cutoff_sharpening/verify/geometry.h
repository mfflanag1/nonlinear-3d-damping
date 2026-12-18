// Shared orbit enclosures for the nonradial bounds. All interval endpoints are binary64; input balls from tables.py.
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
[[noreturn]] void fail(const char *s){cerr<<"FAILED "<<s<<"\n";exit(EXIT_FAILURE);}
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
inline double divu(double a,double b){need(b>0,"division by nonpositive lower bound");return hi(a/b);}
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
I meet(I x,I y,int idx=__builtin_LINE()){I z(max(x.l,y.l),min(x.h,y.h));if(z.l>z.h)fprintf(stderr,"line %d [%.12g %.12g] [%.12g %.12g]\n",idx,x.l,x.h,y.l,y.h);need(z.l<=z.h,"empty intersection");return z;}
I unit(I x){return meet(x,I(0,1));}

constexpr int RGRID=4096, SN=65536;
int key, bits, NT, DA, DB, NWORK;
I pi,R,C,coef;
struct Data{I w,d,H,m;};
vector<Data> tab;
vector<I> trig;
void read_table(const char* path){
    need(fegetround()==FE_TONEAREST && NT>=32 && NT<=SN && SN%NT==0 && NT%32==0,"angular settings");
    need(DA>=0&&DB>=0&&DA<=64&&DB<=64&&NWORK>0&&NWORK<=12,"mesh settings");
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

    // -D_B and -D_s are third differences with repeated nodes.
    struct Val{I d,mb,ms,ma;};
    Val eval(I s)const{
        I r0(lo(b.p.m.l/6),hi(a.p.m.h/6));
        if(gap.l<=0)return {base,r0,r0,r0};
        I k=b.s-s,j=s-a.s,br=(L-U)/gap;
        I mr=meet(r0,{r0.l,br.h});
        I left=meet(r0,(a.p.H*.5-L)/gap),right=meet(r0,(U-b.p.H*.5)/gap);
        I mb(right.l,mr.h),ms(right.l,left.h);
        if(j.h<=1e-40)return {L,meet(mb,br),meet(ms,left),left};
        if(k.h<=1e-40)return {U,right,right,br};
        I d(U.l,L.h);
        if(j.l>0&&k.l>0){
            Node c(s);
            I x=slope(a,c),y=slope(c,b);
            d=meet(d,(y-x)/gap);
            if(k.l>=j.l){
                mb=meet(mb,(d-U)/k);
                I e=(c.p.d-x)/j;
                ms=meet(ms,(e-d)/k);
            }else{
                I e=(b.p.d-y)/k;
                mb=meet(mb,(U-e)/j);
                ms=meet(ms,(d-(y-c.p.d)/k)/j);
            }
        }
        I ma(br.l,left.h);
        if(j.l>0)ma=meet(ma,(L-d)/j);
        return {d,mb,ms,ma};
    }
    I D0()const{
        if(a.s.l==0)return L;
        return meet({L.l,hi(tab[0].H.h*.5)},(m-a.p.w/a.s)/b.s);
    }
    I mb0(I d0)const{
        if(b.s.l==0)return {lo(b.p.m.l/6),hi(tab[0].m.h/6)};
        return meet({lo(b.p.m.l/6),hi(tab[0].m.h/6)},(d0-U)/b.s);
    }
};
vector<I> ts;
void knots(){
    need(fegetround()==FE_TONEAREST,"rounding mode");
    for(int i=0;i<=NT;i++){
        I t=trig.at(i*(SN/NT));
        ts.push_back(i==0?I(0):i==NT?I(1):unit(t*t));
    }
}
I at_s(const Ends &e,I t){
    if(t.h==0)return e.a.s;
    if(t.l==1)return e.b.s;
    return e.a.s+t*e.gap;
}
struct Point{
    I g,f,mb,ms,ma;
    Point(const Ends& e,I t, I d0){
        I s=at_s(e,t);
        auto v=e.eval(s);
        g=1/root(v.d);
        I m0(lo(e.b.p.m.l/6),hi(tab[0].m.h/6));
        if(s.l>0)m0=meet(m0,(d0-v.d)/s);
        f=m0; // numerator of regular angular correction
        mb=v.mb;ms=v.ms;ma=v.ma;
    }
};
I interp(I a,I b,int idx=__builtin_LINE()){if(a.l>b.h)fprintf(stderr,"interp %d %.12g %.12g\n",idx,a.l,b.h);need(a.l<=b.h,"monotone interpolation");return {a.l,b.h};}
I range(I a,I b){return {min(a.l,b.l),max(a.h,b.h)};}
struct Geom{
    I h,L,U,q2,T,k,om,dbT,dbK,dt,ak,bk,slowbot;
    double J,W,V,area,a,ah,b,bh,m0,m1,ratio,ratio_up,grel,minG,rel,wmax;
    vector<I> g,ang,rate,arate;I Dzero;
    Geom(int i,int j,int i1,int j1,int PN){
        Ends bot(i,j),top(min(i1,j1),j1);
        a=double(i)/RGRID; ah=double(min(i1,j1))/RGRID;
        b=double(j)/RGRID; bh=double(j1)/RGRID;
        h=-interp(bot.m,top.m)*.5;
        if(h.h<0)return;
        L=interp(top.L,bot.L); U=interp(top.U,bot.U);
        q2=I(sq(b),sq(bh))-I(sq(a),sq(ah)); q2.l=max(0.,q2.l);
        J=(2*I(bh)*q2.h*L.h*U.h).h;
        I d1=bot.D0(),d2=top.D0(),d0=interp(d2,d1);
        Dzero=d0; I md0=interp(top.mb0(d2),bot.mb0(d1));
        I lowF=0,lowG=0;
        I sum(0),F(0),dd(0),ab=I(a,ah)*I(b,bh);
        double sw=0,sy=0,sup=0;
        m0=0; minG=1e100;
        vector<Point> low,high;
        for(int z=0;z<=NT;z++){
            low.emplace_back(bot,ts[z],d1);
            high.emplace_back(top,ts[z],d2);
        }
        for(int z=0;z<NT;z++){
            I t=ts[z],u=ts[z+1];
            I G0=interp(low[z].g,low[z+1].g);lowG=lowG+G0;
            lowF=lowF+interp(low[z+1].f,low[z].f)*G0*G0/(1+G0*root(d1));
            I G=interp(low[z].g,high[z+1].g);g.push_back(G);sum=sum+G;
            I A=interp(high[z+1].f,low[z].f)*G*G/(1+G*root(d0));
            ang.push_back(A*ab);F=F+A;
            I dg;
            {
                // bracket the two positive third differences separately
                auto &l=low[z],&r=high[z+1];
                dg=.5*(interp(r.mb,l.mb)+interp(t,u)*interp(r.ms,l.ms))*G*G;
            }
            arate.push_back((interp(high[z+1].ma,low[z].ma)+(1-interp(t,u))*interp(high[z+1].ms,low[z].ms))*G*G);
            rate.push_back(dg);dd=dd+dg*G; m0=max(m0,dg.h);minG=min(minG,dg.l);
            double f=1;
            if(b>ah)f=min(1.,(I(ah)/root(sq(ah)+(sq(b)-sq(ah))*t)).h);
            sw=add(sw,mul(f,G.h));
            double part=1;
            if(a>0&&b>0)part=min(1.,(u*sq(b)/(sq(a)+(sq(b)-sq(a))*u)).h);
            // Only ratio/b_min^2 uses the lower B. The undivided
            // fraction increases with B and u, decreases with X.
            sy=add(sy,mul(mul(f,G.h),part));
            double upper=1;
            if(a>0)upper=min(1.,(u*sq(bh)/(sq(a)+(sq(bh)-sq(a))*u)).h);
            sup=add(sup,mul(mul(f,G.h),upper));
        }
        slowbot=2*I(a)*b*lowF/lowG;
        grel=mul(g.back().h,hi(sqrt(d0.h))); T=pi*sum/NT;om=2*pi/T;dt=F/(2*NT);
        k=meet(.5+ab*dt,{.5,1});dbT=dd/sum;
        m1=hi(sw/sum.l);
        ratio=b==0?1:min(1.,hi(sy/sum.l));
        ratio_up=min(1.,divu(sup,sum.l));
        need(ratio_up>0&&ratio_up<=1,"absorb bound");
        // d_B log kappa via p=atan((b/a)tan(x)) at fixed p.
        I da(0),ad(0),bd(0);
        auto atp=[](const Ends& e,I u){
            if(u.l==1)return e.b.s;
            if(u.h==0||e.a.s.l==0)return e.a.s;
            return e.a.s*e.b.s/(e.b.s*(1-u)+e.a.s*u);
        };
        auto tp=[](const Ends& e,I u){
            if(u.l==1)return I(1);
            if(u.h==0||e.a.s.l==0)return I(0);
            return unit(e.a.s*u/(e.b.s*(1-u)+e.a.s*u));
        };
        for(int z=0;z<PN;z++){
            I t=ts[z*(NT/PN)],u=ts[(z+1)*(NT/PN)];
            I r=atp(bot,t),s=atp(top,u);
            auto l=bot.eval(r),q=top.eval(s);
            I D=interp(q.d,l.d);
            auto tg=[](I x,double b0){return b0>0?I(0,min(1.,hi(x.h/sq(b0)))):I(0,1);};
            
            double zmax=ah>=b ? u.h : tp(Ends(int(ah*RGRID),j),u).h;
            I ds=I(0,zmax)*tg(s,b);
            I ee=(interp(q.mb,l.mb)+ds*interp(q.ms,l.ms))/D-md0/d0;
            da=da+ee*root(d0/D);
            if(a>0){
                I X(sq(a),sq(ah)),B(sq(b),sq(bh));
                I sx=interp(r,s);
                I tx=unit(X*interp(t,u)/(B*(1-interp(t,u))+X*interp(t,u)));
                I ms=interp(q.ms,l.ms),ma=interp(q.ma,l.ma),mb=interp(q.mb,l.mb);
                I v= B*interp(top.mb0(d2),bot.mb0(d1));
                I v1=interp((d2-top.L)/top.a.s,(d1-bot.L)/bot.a.s);
                ad=ad+((X*ma+sx*(1-tx)*ms)/D-X*v1/d0)*root(d0/D);
                bd=bd+((B*mb+sx*tx*ms)/D-v/d0)*root(d0/D);
            }
        }
        dbK=da/(4*PN*k);ak=ad/PN;bk=bd/PN;
        if(b>0)dbK.h=min(dbK.h,(((k-.5)/k)*(.5/I(sq(b))+2*I(m0)+.5*md0/d0)).h);
        rel=max((.5*md0/d0).h,(I(m0)-.5*md0/d0).h);
        wmax=(g.back()*NT/sum).h;
        m0=hi(m0-minG);
        area=sq(1./RGRID)*(i1-i)*(j1-j);
        V=(coef*area*T*J).h;
        W=mul(V,key==200?h.h:hi(sqrt(h.h)));
        need(dbT.l>0&&dbK.h>=0&&k.l>=.5&&isfinite(W)&&m0>=0&&ratio>0,"orbit");
    }
};

