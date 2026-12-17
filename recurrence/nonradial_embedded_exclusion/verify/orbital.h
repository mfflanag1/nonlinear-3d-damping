#include "geometry.h"
double mag(I x){return max(abs(x.l),abs(x.h));}
double small(I x){return max({0.,x.l,-x.h});}
// Trigonometric lookup in turns of pi/2, including the extrema.
I cosq(I u){
    if(u.h-u.l>=4)return I(-1,1);
    int a=int(floor(u.l*SN)),b=int(ceil(u.h*SN));
    auto at=[](int n){
        int i=(n%(4*SN)+4*SN)%(4*SN);
        if(i>2*SN)i=4*SN-i;
        return i>SN?-trig.at(i-SN):trig.at(SN-i);
    };
    I t=range(at(a),at(b));
    if(a<=0&&b>=0)t.h=1;
    int x=(a%(4*SN)+4*SN)%(4*SN);
    if(x==0||x+b-a>=4*SN)t.h=1;
    if((x<=2*SN&&x+b-a>=2*SN)||x+b-a>=6*SN)t.l=-1;
    return meet(t,{-1,1});
}
// p=(2/pi)atan((b/a)tan(x)), bounded by verifying a proposed grid bracket.
double polar(double a,double b,int j,bool up){
    if(!j)return 0;
    if(j==NT||!a)return 1;
    if(a==b)return double(j)/NT;
    int g=j*(SN/NT);
    I u=b*trig[g], v=a*trig[SN-g];
    int k=max(0,min(SN,int(atan2(u.h,v.h)*(2*SN)/pi.l)));
    if(up){
        while(k<SN&&mul(trig[SN-k].h,u.h)>=lo(v.l*trig[k].l))k++;
    }else{
        while(k>0&&lo(trig[SN-k].l*u.l)<=mul(v.h,trig[k].h))k--;
    }
    return double(k)/SN;
}
struct Angle{
    I time,p,dt,r,wd,td,pd,ratio;
};
vector<Angle> angles(const Geom&o){
    vector<Angle> res;
    I left=0,cor=0,total=o.T*NT/pi;
    I q=0,u=0;
    I L=I(o.a,o.ah)*I(o.b,o.bh)*root(o.Dzero);
    I h=o.a>0?o.U/(2*I(sq(o.b),sq(o.bh))*o.Dzero):I(0);
    vector<I> cdf(NT+1);
    for(int i=1;i<NT;i++){left=left+o.g[i-1];cdf[i]=unit(left/total);}
    I right=0;
    for(int i=NT-1;i>0;i--){right=right+o.g[i];cdf[i]=meet(cdf[i],1-right/total);}
    cdf[NT]=1;
    for(int i=0;i<NT;i++){
        double a=o.a,b=o.b,c=o.ah,d=o.bh;

        I s=interp(I(sq(a))+ts[i]*(sq(b)-sq(a)),I(sq(c))+ts[i+1]*(sq(d)-sq(c)));
        I addend=o.ang[i]/NT;
        I p=I(polar(c,max(b,c),i,false),polar(a,d,i+1,true))+interp(cor,cor+addend);
        I w=o.g[i]/total;
        I der=o.rate[i]-o.dbT, dw=w*der;
        I dt=pi*(q+I(0,1)*dw);
        I ph=0,f=0;
        if(o.a>0){
            f=interp(ts[i],ts[i+1])/s;
            I dv=L*o.g[i]/s*(h+o.rate[i]-f)*(pi/(2*NT));
            ph=u+I(0,1)*dv;
            u=u+dv;
        }
        res.push_back({interp(cdf[i],cdf[i+1]),p,w,root(s),der,dt,ph,f});
        q=q+dw;
        cor=cor+addend;
    }
    for(auto &v:res)v.pd=v.pd-v.time*u;
    return res;
}
struct Wave{
    double A,AR,r,rate=0,shift=0;
    Wave(const Geom&o,const vector<Angle>&ang,int n,int j){
        I h=0,s=0,nu=(n+j*o.k)*o.om;
        double M=0;
        // Symmetric Green integral, accumulating the lower triangle.
        I H=0;
        for(auto &v:ang){
            I phase=2*(n+j*o.k)*v.time-j*v.p;
            I co=cosq(phase);
            I w=v.dt*co;
            if(o.a>0){
                I si=cosq(1-phase);
                I ds=(n+j*o.k)*v.td-j*v.pd;
                I fac=o.ah/v.r;
                rate=add(rate,(v.dt*mag(co*v.wd-si*ds)*root(fac/3)).h);
                shift=add(shift,(w*co*fac*.5*v.ratio).h);
            }
            h=h+v.r*w;
            if(v.r.l>0)H=H+(2*s+w*v.r)*w/(3*v.r*v.r);
            s=s+v.r*w; M=add(M,mag(w));
        }
        if(o.a==0)rate=shift=1e60;
        A=min(o.m1,hi(M*M));
        A=hi(A/3);
        if(o.a>0)A=min(A,mul(o.ah,H.h));
        double t2=key==150?.576:.488;

        AR=A;
        double m=small(h);
        if(nu.l>0)AR=hi(A-(I(o.a)*nu.l*nu.l*nu.l*nu.l*m*m/t2).l);
        need(A>=0&&AR>=0,"orbital variance");
        r=mag(h);
    }
};
struct Cell{
    double b,bh,W,V,m1,ratio,edge,hot,glim,psi,der,U,wmax,inner;
    I om,k,hh;
    vector<Wave> w;
    Cell(const Geom&o,int nmax):b(o.b),bh(o.bh),W(o.W),V(o.V),m1(o.m1),ratio(o.ratio),glim(o.m0),der(o.dbT.l),U(o.U.h),om(o.om),k(o.k),hh(o.h){
        // Fixed B derivative of the azimuth, ignoring the 1/B term.
        psi=(pi*k*I(o.rel)).h;wmax=o.wmax;inner=o.q2.l;
        hot=hi(o.grel/4);
        edge=V;
        if(key==150){
            double u=hh.l>0?hi(V/lo(sqrt(hh.l))):1e100;
            if(b>0)u=min(u,(2*I(V)/root((bh-b)*b*o.U.l)).h);
            edge=u;
        }
        need(o.dbK.h<der,"azimuth frequency");
        dp=lo(der-o.dbK.h);

        if(nmax>0){
            auto ang=angles(o);
            for(int n=0;n<nmax;n++){
                w.emplace_back(o,ang,n,1);
                w.emplace_back(o,ang,n+1,-1);
            }
        }
    }
    double dp;
    I freq(int n,int j) const{return om*(n+j*k);}
    double slope(int j)const{return j>0?dp:der;}
};

