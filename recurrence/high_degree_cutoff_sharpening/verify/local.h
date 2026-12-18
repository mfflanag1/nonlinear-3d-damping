#include "geometry.h"

double mag(I x){return max(abs(x.l),abs(x.h));}
I span(double h){return I(0,h);}
I pos(I x){return meet(x,{0,1e99});}
constexpr int SECT=32;
struct Cap{
    double G=0,rb=0,rn=0,fb=0,fn=0;
    void take(Cap h){
        G=max(G,h.G);rb=max(rb,h.rb);rn=max(rn,h.rn);fb=max(fb,h.fb);fn=max(fn,h.fn);
    }
};
struct Rates{
    array<Cap,SECT> local;
    void include(I t,Cap item){
        int lo=max(0,int(t.l*SECT)),hi=min(SECT-1,int(t.h*SECT));
        for(int q=lo;q<=hi;q++)local[q].take(item);
    }
    I ta,tb,ka,kb;

    Rates(const Geom&o,I v){
        I X(sq(o.a),sq(o.ah)),B(sq(o.b),sq(o.bh));
        I avg=o.T/pi,total=avg*NT,L=I(o.a,o.ah)*I(o.b,o.bh)*root(o.Dzero);
        struct Panel{I t,r2,G,w,ta,tb,da,db,rot,wa,wb;};
        vector<Panel> m(NT);
        I av=0,ad=0,bd=0; double amin=1e10,amax=0,bmin=1e10,bmax=0;
        for(int i=0;i<NT;i++){
            auto& l=m[i];
            l.t=interp(ts[i],ts[i+1]);
            l.r2=interp(I(X.l)+ts[i]*(B.l-X.l),I(X.h)+ts[i+1]*(B.h-X.h));
            l.G=o.g[i];l.w=l.G/total;
            l.ta=o.arate[i]*X; l.tb=2*B*o.rate[i];
            av=av+l.w*l.ta;
            amin=min(amin,l.ta.l);amax=max(amax,l.ta.h);
            bmin=min(bmin,l.tb.l);bmax=max(bmax,l.tb.h);
            if(o.a>0){
                l.wb=unit(B*l.t/l.r2);l.wa=unit(1-l.wb);
                l.rot=L*l.G/l.r2*(pi/(2*NT));
                l.da=l.rot*(o.L/o.Dzero+l.ta-2*l.wa);
                l.db=l.rot*(o.U/o.Dzero+l.tb-2*l.wb);
                ad=ad+l.da;bd=bd+l.db;
            }
        }
        ta=av;tb=2*B*o.dbT;
        kb=2*B*o.dbK*o.k;
        ka={0,o.k.h};
        if(o.a>0){
            ka=meet(ad/pi,o.ak*.5);
            kb=meet(meet(bd/pi,o.bk*.5),kb);
        }
        I oa=hi(amax-amin),ob=hi(bmax-bmin);
        // At fixed polar angle the log-b motion of s is at most
        // the fixed-x motion. For log-a use the regular angle instead.
        I bpeak=max(bmax,(1-o.U/o.Dzero).h);
        double efb=(o.grel*(.5+pi*.5*ob)+pi*o.k*bpeak).h;
        double efa=(.5+pi*(o.k-.5)*mag(range(1-4*X,1+2*X))
                    +pi*.5*o.grel*oa).h;
        double capb=add(1,ob.h),capn=add(add(1,oa.h),mul(v.h,capb));
        double capfb=efb,capfn=add(efa,mul(v.h,efb));
        if(o.a==0){
            for(auto& l:m)include(l.t,{l.G.h,capb,capn,capfb,capfn});
            return;
        }
        // Prefix and suffix integrals for differentiation at fixed time angle.
        struct State{I x,y,u,z;};
        vector<State> st(NT+1);
        auto inc=[&](Panel&l){
            return State{l.w*(l.ta-ta),l.w*(l.tb-tb),l.da-l.w*pi*ka,l.db-l.w*pi*kb};
        };
        for(int i=0;i<NT;i++){
            auto q=inc(m[i]);auto p=st[i];
            st[i+1]={p.x+q.x,p.y+q.y,p.u+q.u,p.z+q.z};
        }
        State back{};
        for(int i=NT-1;i>=0;i--){
            auto& l=m[i];auto q=inc(l);auto p=st[i];
            auto val=[](I x,I y,I d){return meet(x+span(1)*d,y-span(1)*d);};
            I xa=-val(p.x,back.x,q.x)*o.T/(2*l.G);
            I xb=-val(p.y,back.y,q.y)*o.T/(2*l.G);
            I pa=val(p.u,back.u,q.u),pb=val(p.z,back.z,q.z);
            I rx=o.q2*root(unit(l.t*(1-l.t)))/l.r2;
            I px=L*l.G/l.r2;
            I ab=l.wb+rx*xb,an=v*l.wb-l.wa+rx*(v*xb-xa);
            I wb=pb+px*xb;
            I wn=v*pb-pa+px*(v*xb-xa);
            include(l.t,{l.G.h,min(capb,mag(ab)),min(capn,mag(an)),min(capfb,mag(wb)),min(capfn,mag(wn))});
            back={back.x-q.x,back.y-q.y,back.u-q.u,back.z-q.z};
        }

    }
};
