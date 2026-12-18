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

// The coefficient of the inward derivative coordinate is the time primitive divided by r^2.
double square(double x){return mul(x,x);}
struct Extra{
    I fac,dr,vel,Lr,pot;
    double ma,tw;
};
vector<Extra> prepare(const Geom&o,const vector<Angle>&ang){
    vector<Extra> out;
    for(int i=0;i<NT;i++){
        auto &v=ang[i];I r=v.r;
        I tr=interp(ts[i],ts[i+1]);
        I num=o.q2*root(tr*(1-tr));
        I aa(o.a,o.ah), bb(o.b,o.bh);
        I ar= o.a>0?unit(aa/r):I(0,1);
        I w=o.a>0 ? num/r : I(0,1);
        I A=I(0,hi(1./3));
        if(o.a>0){
            auto z=lookup(r*r);
            A=meet(A,(z.d-z.w/(r*r))/(r*r));
        }
        out.push_back({ar,w, o.a>0?w/v.r/o.g[i]:I(0),
            o.a>0?ar*bb*root(o.Dzero)/r:I(0),A,
            o.a>0?(aa*w/(r*r*r*r)*(pi/(2*NT))).h:0,
            (v.dt*root(ar/3)).h});
    }return out;
}
int nr=0,dr=32;
vector<I> invs;
void pre(){
    for(int k=0;k<11*dr;k++){
        double left=double(k)/dr,right=double(k+1)/dr;
        invs.push_back(k==0?I(0):root((1/(I(left)*left*left)-1/(I(right)*right*right))/3));
        if(k)need(invs.back().l>0&&hi(invs.back().h-invs.back().l)<lo(1e-10*invs.back().l),"shell factor");
    }
}
struct Block{double c,r;};
struct Wave{
    vector<Block> z;
    int ma=0,mi=0;
    double A=0,AR=0,r=0,rate=0,shift=0,full=0;
    I fr;
    Wave()=default;
    Wave(const Geom&o,const vector<Angle>&ang,const vector<Extra>&aux,int n,int j){
        I h=0,s=0,d=n+j*o.k,nu=d*o.om;
        vector<I> val;
        bool repr=(2*n-(j<0)<nr && o.a>0);
        if(repr){
            ma=int(o.bh*dr)+1;mi=int(o.a*dr);
            val.resize(ma-mi,I(1e20,-1e20));
        }
        double M=0,mass=0;
        for(int i=0;i<NT;i++){
            auto &v=ang[i];auto &u=aux[i];
            I phase=2*d*v.time-j*v.p;
            I co=cosq(phase);
            I w=v.dt*co;
            if(o.a>0){
                I si=cosq(1-phase);
                I ds=d*v.td-j*v.pd;
                rate=add(rate,mul(u.tw,mag(co*v.wd-si*ds)));
                shift=add(shift,(w*co*u.fac*.5*v.ratio).h);
                I part=v.r*w;
                I cc=s+I(0,1)*part;
                if(nu.l>0){
                    I vS=v.r*((nu+j*u.Lr)*si+u.vel*co);
                    I via=(vS*o.om/pi+h+I(0,1)*part*u.pot)/(nu*nu);
                    cc=meet(cc,via);
                }
                mass=add(mass,mul(u.ma,square(mag(cc))));
                if(repr){
                    int a=max(mi,int(v.r.l*dr));int b=min(ma-1,int(v.r.h*dr));
                    for(int k=a;k<=b;k++)val[k-mi]=range(val[k-mi],cc);
                }
                h=h+part*u.pot;
            }
            s=s+v.r*w; M=add(M,mag(w));
        }
        if(o.a==0)rate=shift=1e60;
        fr=s;
        if(nu.l>0&&o.a>0)fr=meet(fr,h/(nu*nu));
        r=mag(fr);
        full=hi(min(o.m1,square(M))/3);
        if(o.a>0)full=min(full,add(mass,(I(o.ah)*square(r)/(3*I(o.b)*o.b*o.b)).h));
        double t2=key==150?.576:.488;
        A=hi(full-(I(o.a)*small(fr)*small(fr)/(3*R*R*R)).l);
        AR=full;
        double m=small(fr);
        if(nu.l>0)AR=hi(full-(I(o.a)*nu.l*nu.l*nu.l*nu.l*m*m/t2).l);
        if(repr){
            for(int k=mi;k<ma;k++){
                I val0=val[k-mi];
                double left=max(double(k)/dr,o.a), right=double(k+1)/dr;
                if(right>=o.b)val0=range(val0,fr);
                need(val0.l<=val0.h,"shell");
                I inv=(1/(I(left)*left*left)-1/(I(right)*right*right))/3;
                I x=val0*root(inv);
                double mid=(x.l+x.h)*.5;
                z.push_back({mid,hi(max(x.h-mid,mid-x.l))});
            }
        }
        need(full>=0&&A>=0&&AR>=0,"orbital variance");
    }
};
// An individual witness is checked by an interval upper sum. Elements are
// coefficient midpoints and radii in the measure ds/s^4.
double paircost(const Wave& l,const Wave&r,double ah,double c){
    if(l.z.empty()||r.z.empty())return 1e50;
    need(l.mi==r.mi&&l.ma<=r.ma,"radial cells");
    double sum[4]{};
    for(size_t i=0;i<l.z.size();i++){
        Block x=l.z[i],y=r.z[i];
        double d=abs(x.c-c*y.c)+x.r+abs(c)*y.r;
        sum[i%4]+=d*d;
    }
    double d=sum[0]+sum[1]+sum[2]+sum[3];
    if(r.ma>l.ma){
        for(int k=l.ma;k<r.ma;k++){
            double v=invs[k].h;Block y=r.z[k-r.mi];
            d+=sq(max(abs(l.fr.l*v-c*y.c),abs(l.fr.h*v-c*y.c))+abs(c)*y.r);
        }
    }
    double t=double(r.ma)/dr;
    if(t<R.h){
        I u=l.fr-c*r.fr;
        d+=(I(square(mag(u)))*(1/(I(t)*t*t)-1/(R*R*R))/3).h;
    }
    need(c==1&&d>=0&&d<1e6,"dot range");
    return add(mul(ah,mul(d,1.00000001)),1e-9);
}
double kineticCut=1e9;
struct Cell{
    double b,bh,W,V,m1,ratio,ratio_up,edge,hot,glim,psi,der,U,wmax,inner,dk,vol,au,lu,c1;
    I om,k,hh;
    vector<Wave> w;
    Cell(const Geom&o,int nmax):b(o.b),bh(o.bh),W(o.W),V(o.V),m1(o.m1),ratio(o.ratio),ratio_up(o.ratio_up),glim(o.m0),der(o.dbT.l),U(o.U.h),dk(o.dbK.h),om(o.om),k(o.k),hh(o.h){
        psi=(pi*k*I(o.rel)).h;wmax=o.wmax;inner=o.q2.l;
        hot=hi(o.grel/4);
        edge=V;
        if(key==150){
            double u=hh.l>0?hi(V/lo(sqrt(hh.l))):1e100;
            if(b>0)u=min(u,(2*I(V)/root((bh-b)*b*o.U.l)).h);
            edge=u;
        }
        need(o.dbK.h<der,"azimuth frequency");
        vol=(coef*o.T*o.q2.h*o.L.h*o.U.h*(key==200?I(o.h.h):root(I(o.h.h)))*(double(DA)/RGRID)).h;
        au=o.a;
        lu=(I(o.ah)*o.bh*root(o.Dzero)).h;
        c1=square((root(1-I(au)/bh)/pi+k/root(I(3))).h);
        if(nmax>0){
            auto ang=angles(o);auto aux=prepare(o,ang);
            for(int n=0;n<nmax;n++){
                for(int j:{1,-1}){
                    int d=n+(j<0);
                    if(freq(d,j).l>kineticCut){w.emplace_back();w.back().rate=1e60;}
                    else w.emplace_back(o,ang,aux,d,j);
                }
            }
        }
    }
    I freq(int n,int j) const{return om*(n+j*k);}
    double slope(int n,int j)const{
        double v=j>0?lo(der-(I(dk)*k/(n+k)).h):der;
        need(v>0,"positive frequency slope");return v;
    }
    double major(int n,int j)const{
        I d=n+j*k,nu=d*om;
        double c=c1;
        if(au>0&&nu.l>0){
            I a=au;
            I u=1-a/bh;
            I q=(1-(a*a*a)/(I(bh)*bh*bh))/(3*a*a);
            I e=root(u+q*((j>0?2*I(lu)/nu:0)+2/(nu*nu)))/pi+root(I(m1)/3)/(3*nu*om);
            c=min(c,square(e.h));
        }
        return min(hi(m1/3.),(I(c)/(d*d)).h);
    }
};
