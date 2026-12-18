#include "geometry.h"
double mag(I x){return max(abs(x.l),abs(x.h));}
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

inline double square(double x){return mul(x,x);}
inline double upRoot(double x){need(x>=0,"root domain");return hi(sqrt(x));}
struct Extra{I r2,ar,measure,rv,A,vr,vt;double tw;};
vector<Extra> prepare(const Geom&o,const vector<Angle>&ang){
    vector<Extra> out;
    for(int i=0;i<NT;i++){
        auto &v=ang[i];
        I t=interp(ts[i],ts[i+1]),r=v.r;
        I num=o.q2*root(t*(1-t));
        I aa(o.a,o.ah), ar=o.a>0?unit(aa/r):I(0,1);
        I m=o.a>0?aa*num*pi/(2*NT*r*r*r*r*r*r*r):I(0);
        I rv=num/o.g[i],A=0,vt=0,vr=0;
        if(o.a>0){
            auto p=lookup(r*r);
            A=meet(I(0,hi(1./3)),(p.d-p.w/(r*r))/(r*r));
            vt=ar*I(o.b,o.bh)*root(o.Dzero);vr=rv/r;
        }
        out.push_back({r*r,ar,m,rv,A,vr,vt,(v.dt*root(ar/5)).h});
    }
    return out;
}
int reprs=0, dr=64;
struct Wave{
    int mi=0,ma=0;
    I fr;
    vector<I> shell;
    double A=1e50,rate=1e50,shift=1e50;
    Wave()=default;
    Wave(const Geom&o,const vector<Angle>&ang,const vector<Extra>&aux,int n,int j){
        I s=0,d=n+j*o.k,nu=d*o.om;
        I ell=I(o.a,o.ah)*I(o.b,o.bh)*root(o.Dzero);
        I rem=0;
        bool repr=(n*3-j<reprs&&reprs>0&&o.a>0);
        if(repr){
            ma=int(o.bh*dr)+1;mi=int(o.a*dr);
            shell.resize(ma-mi,I(1e20,-1e20));
        }
        double mass=0,M=0,sm=0,dispersion=0;
        I green=0;
        for(int i=0;i<NT;i++){
            auto &v=ang[i];auto &u=aux[i];
            I phase=2*d*v.time-j*v.p;
            I co=cosq(phase);
            I w=v.dt*co;
            I part=u.r2*w;
            if(o.a>0){
                I si=cosq(1-phase);
                I ds=d*v.td-j*v.pd;
                sm=add(sm,mul(u.tw,mag(co*v.wd-si*ds)));
                dispersion=add(dispersion,(w*co*u.ar*.5*v.ratio).h);
                I cc=s+I(0,1)*part;
                if(nu.l>0){
                    // Twice integrate the rotated quadratic along the orbit.
                    I g2=2*(co*(u.vr*u.vr+(j==0?1:-1)*u.vt*u.vt-u.A*u.r2)+j*si*u.vr*u.vt);
                    I extra=v.dt*g2;
                    I J=((nu*u.r2+j*ell)*si+2*u.rv*co)*o.om/pi;
                    cc=meet(cc,(J-rem-I(0,1)*extra)/(nu*nu));
                    rem=rem+extra;
                }
                if(repr){
                    int a=max(mi,int(v.r.l*dr));int b=min(ma-1,int(v.r.h*dr));
                    for(int k=a;k<=b;k++)shell[k-mi]=range(shell[k-mi],cc);
                }
                mass=add(mass,mul(u.measure.h,square(mag(cc))));
                green=green+w*(s+.5*part)/(v.r*u.r2);
            }
            s=s+part; M=add(M,mag(w));
        }
        if(o.a>0&&nu.l>0)s=meet(s,-rem/(nu*nu));
        fr=s;
        if(repr){
            for(int k=mi;k<ma;k++){
                if(double(k+1)/dr>=o.b)shell[k-mi]=range(shell[k-mi],fr);
                need(shell[k-mi].l<=shell[k-mi].h,"uncovered shell");
            }
        }
        A=hi(min(o.m1,square(M))/5);
        if(o.a>0){
            A=min({A,add(mass,(I(o.ah)*square(mag(s))/(5*I(o.b)*o.b*o.b*o.b*o.b)).h),
                   (2*I(o.ah)*green/5).h});
            rate=sm;shift=dispersion;
        }
        need(A>=0&&A<1&&rate>=0&&shift>=0,"orbital variance");
    }
};
I tailmass(double x){
    I y=x;return 1/(5*y*y*y*y*y);
}
// Only harmonics with sign fixed positive, excluding (-1,2).
int radial(int m){return m/3+m%3;}
int az(int m){return 2-2*(m%3);}
double gammaQ(int m){return m%3==1?.25:.375;}
double kineticCut=1e9;
struct Cell{
    double b,bh,W,V,m1,ratio,edge,hot,glim,psi,der,U,wmax,inner,dk,vol,au,lu,c1;
    I om,k,hh;
    vector<Wave> w;
    Cell(const Geom&o,int nmax):b(o.b),bh(o.bh),W(o.W),V(o.V),m1(o.m1),ratio(o.ratio),glim(o.m0),der(o.dbT.l),U(o.U.h),dk(max(0.,o.dbK.h)),om(o.om),k(o.k),hh(o.h){
        psi=(pi*k*I(o.rel)).h;wmax=o.wmax;inner=o.q2.l;
        hot=hi(o.grel/4);
        edge=V;
        if(key==150){
            double u=hh.l>0?hi(V/lo(sqrt(hh.l))):1e100;
            if(b>0)u=min(u,(2*I(V)/root(I(bh-b)*b*o.U.l)).h);
            edge=u;
        }
        need(o.dbK.h<der&&k.h<1&&om.l>.121,"azimuth frequency");
        vol=(coef*o.T*o.q2.h*o.L.h*o.U.h*(key==200?I(o.h.h):root(I(o.h.h)))*(double(DA)/RGRID)).h;
        au=o.a;
        lu=(I(o.ah)*o.bh*root(o.Dzero)).h;
        c1=(root(1-I(au)/bh)/pi).h;
        if(nmax>0){
            auto ang=angles(o);auto aux=prepare(o,ang);
            for(int m=0;m<3*nmax;m++){
                int n=radial(m),j=az(m);
                if(freq(n,j).l>kineticCut)w.emplace_back();
                else w.emplace_back(o,ang,aux,n,j);
            }
        }
    }
    I freq(int n,int j)const{return om*(n+j*k);}
    double slope(int n,int j)const{
        double v=j>0?lo(der-(I(dk)*j*k/(n+j*k)).h):der;
        need(v>0,"positive frequency slope");return v;
    }
    double major(int n,int j)const{
        I d=n+j*k;
        I c=I(c1)+abs(j)*k/root(I(5)),nu=d*om;
        if(au>0&&nu.l>0){
            I t=I(au)/bh;
            I e=root((1-t*t*t)/3)/au;
            I v=root((1-t*t*t*t*t)/5)/sq(au);
            I q=(root(1-t)+2*root(I(2))*e/nu+
                (4*v+root(1-t)*2/3+(2+8*pi*k/3)*root(1-t*4/5))/(nu*nu))/pi;
            c.h=min(c.h,q.h);c.l=0;
        }
        return min(hi(m1/5.),(c*c/(d*d)).h);
    }
};
int start(int k,int pr,const char* file,int da,int db,int nt,int work){
    key=k;bits=pr;DA=da;DB=db;NT=nt;NWORK=work;
    need(fegetround()==FE_TONEAREST&&(key==150||key==200)&&(bits==160||bits==224),"configuration");
    need(DA>0&&DB>0&&DA%DB==0,"mesh");
    read_table(file);knots();
    int N=int(C.h*RGRID/DA)+1;
    need(double(N*DA)/RGRID>=C.h,"coverage");
    return N;
}
void noflags(){
    need(fegetround()==FE_TONEAREST&&!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception");
}
template<class Row> vector<Row> run(int N,Row (*calc)(int)){
    vector<Row> rows(N);
    atomic<int> next(0);
    auto task=[&](){feclearexcept(FE_ALL_EXCEPT);while(true){int i=next++;if(i>=N)break;rows[i]=calc(i*DA);noflags();}};
    vector<thread> pool;
    for(int j=0;j<NWORK;j++)pool.emplace_back(task);
    for(auto&t:pool)t.join();
    need(next==N+NWORK,"worker completion");noflags();
    return rows;
}
void put(ostream&out,double x){
    need(x>=0&&x<1e7,"numerator");out<<' '<<(long long)ceil(hi(x*0x1p36));
}
