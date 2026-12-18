#include "mesh.h"
struct PriceBand{
    double reg,polar,surface,db,dn;
};
struct Test{double radial=0,angular=0;};
int NW;
constexpr double hugeCap=1e60;
struct Band{
    double left,right,co,cn;
};
vector<Band> bands;
double excess(I nu,const Band& w){
    if(nu.h<=w.left)return 0;
    if(nu.l<=w.right)return hugeCap;
    double val=(I(w.right)*w.right/((nu-w.right)*(nu+w.right))).h;
    return val<hugeCap?val:hugeCap;
}
void offers(const Box&t,int j,PriceBand* dest){
    int slot=j<0?0:max(1,j);
    auto& q=t.prices[slot];
    int m=plans[slot].m;
    double gap=min(1.,divu(t.off,sq(t.bh)));
    double gmin=t.b>0?max(0.,(1-I(sq(t.ah))/sq(t.b)).l):0;
    double invO=t.b==0?max(q.Bo,mul(q.O,t.off)):mul(q.O,t.off);
    double bo=mul(q.Bo,gap);
    for(int i=0;i<NW;i++){
        auto& w=bands[i];double Co=w.co,Cn=w.cn;
        double dd=0,dy=0;
        bool all=j<0,tail=w.right<0;
        if(all){dd=dy=hugeCap;}
        else {
            // Increasing ordinary sequences for the positive j branch and its reversal.
            for(int sign:{-1,1}){
                if(j==0&&sign<0)continue;
                for(int n=sign<0?1:(j==0?1:-m);;n++){
                    need(n<128,"ordinary count");
                    I nu=t.om*(n+I(sign*j)*t.kappa);
                    if(nu.h>w.left){
                        dd=max(dd,tail?hugeCap:excess(nu,w));break;
                    }
                }
            }
            for(int n=m+1;n<j;n++){
                I nu=t.om*(I(j)*t.kappa-n);
                if(tail)need(nu.h<=w.left,"upper interface");
                else dy=max(dy,excess(nu,w));
            }
        }
        I peak=root(I(4)/Cn);
        I arg(min(gap,peak.l),min(gap,peak.h));
        double dn=(4/arg-4+Cn*arg).l;
        double frac=key==150?.25:.5;
        I fee=I(q.Z)/t.h;
        double mino=max(fee.l,(I(Co/4)*q.O+fee*frac).l);
        double minn=(I(2+I(Cn)*gmin)*q.Bn/(4*I(t.ah)*t.bh*gap)).l;
        double o=mul(Co/4,invO);
        double surface=mul(q.Z,t.off);
        double direct=mul(t.off,dd);
        need(mino<hugeCap&&minn<hugeCap,"threshold");
        if(dd!=hugeCap&&(direct<=o||dd<=mino)){o=direct;surface=0;}
        else if(t.hl>0){
            double fee=divu(surface,t.hl);
            o=max(fee,add(o,mul(frac,fee)));
            if(dd!=hugeCap)o=min(direct,o);
            surface=0;
        }
        // polar price in units 1/a on the first pericentre strip
        double pol=mul(((2+I(Cn)*gap)/4).h,mul(q.N,t.bh));
        double reg=o;
        if(t.a>0){
            pol=divu(pol,t.a);
            if(dy!=hugeCap)pol=min(mul(dy,t.off),pol);
            reg=max(o,pol);pol=0;
        }else if(dy!=hugeCap&&mul(dy,t.off)<=o){pol=0;}
        else if(dy!=hugeCap&&mul(dy,t.off)<divu(pol,t.ah)){
            reg=mul(dy,t.off);pol=0;
        }
        double f=dd<=mino?0:divu(bo,lo(2*(Co+q.drift)));
        double g=dy<=minn?0:divu(mul(q.Bn,t.bh),2*dn);
        dest[i]={reg,pol,surface,f,g};
    }
}
// Summands are nonnegative. The guard covers all additions in one
// worker plus the fixed-size products since the last directed bound.
long long export_up(double value){
    need(value>=0&&value<1e6,"export range");
    return (long long)ceil(hi(add(mul(value,1+0x1p-27),0x1p-200)*0x1p32));
}
void run(int nr,int j,int mode,ofstream& out){
    constexpr int dr=8,group=4;
    int n=int(R.h*RGRID/dr)+1;
    need(double(n*dr)/RGRID>=R.h,"radial coverage");
    int ff=mode==3?256:16;
    double end=mode==3?.75:2.;
    bands.clear();
    if(mode==11)bands.push_back({0,-1,5,8});
    else{
        double co=mode==3?1.25:2.5,cn=mode==3?2:3.5;
        for(int t=0;t<end*ff;t++)bands.push_back({double(t)/ff,double(t+1)/ff,co,cn});
        bands.push_back({end,-1,mode==3?.75:3.,8});
    }
    NW=bands.size();
    // The addition formula gives E[j^2]=ell(ell+1)/2.
    double j2=j<0?66:sq(double(j));
    constexpr int jobs=12;
    vector<vector<Test>> all(jobs,vector<Test>(n*NW));
    workers(jobs,[&](int idx){
        vector<PriceBand> d(NW);
        for(int i=idx;i<nr;i+=jobs)for(auto& t:rows[i]){
            offers(t,j,d.data());
            double a=t.a,b=t.b,e=t.ah,h=t.bh;
            for(int id=int(a*RGRID/dr);id<n&&id*dr<h*RGRID;id++){
                double r=id*dr/double(RGRID),rh=r+double(dr)/RGRID,s=sq(r),sh=sq(rh);
                double y=min(sh,max(s,sq(e))),z=max(s,min(sh,sq(b)));
                double ax=(2*(root(I(y-sq(a)))-root(I(max(0.,y-sq(e)))))).h;
                double az=a==0?(r>e?mul(pi.h,divu(e,r)):pi.h):divu(ax,a);
                double bx=(2*(root(I(sq(h)-z))-root(I(max(0.,sq(b)-z))))).h;
                auto cap=t.at(s,sh);
                double base=(coef*.5*rh*t.P*t.U*cap.G).h;
                double factor=mul(mul(base,key==150?hi(sqrt(t.h)):t.h),bx);
                double hh=bx;
                if(key==150){
                    double sing=pi.h;
                    if(sh<sq(b))sing=min(sing,(2*root(I(sq(h)-sq(b))/I(sq(b)-sh))).h);
                    hh=mul(sing,hi(sqrt(hi(2/t.ul))));
                    if(t.hl>0)hh=min(hh,divu(bx,lo(sqrt(t.hl))));
                }
                double surf=mul(mul(base,hh),ax);
                double xv=mul(factor,ax),av=mul(factor,az),val=mul(xv,t.off);
                double so=mul(xv,mul(cap.rb,cap.rb)),sn=mul(av,mul(cap.rn,cap.rn));
                double ao=mul(xv,mul(j2,mul(cap.fb,cap.fb)));
                double an=mul(av,mul(j2,mul(cap.fn,cap.fn)));
                Test* output=all[idx].data()+id*NW;
                for(int q=0;q<NW;q++){
                    auto& u=d[q];
                    output[q].radial+=so*u.db+sn*u.dn;
                    output[q].angular+=val+xv*u.reg+av*u.polar+surf*u.surface+ao*u.db+an*u.dn;
                }
            }
        }
    });
    out<<mode<<' '<<j<<' '<<NW<<' '<<n<<' '<<group<<'\n';
    for(int q=0;q<NW;q++){
        out<<q;
        for(int start=0;start<n;start+=group){
            double ra=0,rb=0;
            for(int id=start;id<min(n,start+group);id++){
                double a=0,b=0;
                for(auto& part:all){auto& v=part[id*NW+q];a=add(a,v.radial);b=add(b,v.angular);}
                ra=max(ra,a);rb=max(rb,b);
            }
            out<<' '<<export_up(ra)<<' '<<export_up(rb);
        }
        out<<'\n';
    }
    out.flush();need(bool(out),"write block");
    cerr<<"finished "<<key<<" bits "<<bits<<" mode "<<mode<<" j "<<j<<" bands "<<NW<<"\n";
}
int main(int argc,char**argv){
    need(argc==6,"bands star bits table workers output");
    key=stoi(argv[1]);bits=stoi(argv[2]);NWORK=stoi(argv[4]);
    need((key==150||key==200)&&(bits==160||bits==224),"inputs");
    DA=DB=32;NT=256;read_table(argv[3]);knots();
    int nr=build(NPLAN);
    ofstream out(argv[5]);
    out<<key<<' '<<bits<<' '<<DA<<' '<<NT<<' '<<HN<<' '<<SECT<<' '<<nr<<'\n';
    for(const auto& row:rows)out<<row.size()<<' ';
    out<<'\n';
    run(nr,-1,11,out);
    for(int j:{1,3})run(nr,j,3,out);
    for(int j=0;j<=10;j++)run(nr,j,4,out);
    out.close();need(bool(out),"output");
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"arithmetic");
}
