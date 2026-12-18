#include "orbital.h"
struct Zone{double x,z,tau,eps;};
vector<Zone> zones;
int ND;
struct Row{
    int count=0;
    vector<double> sums;
    Row():sums(zones.size()){}
};
// upper logarithm used only for a small interval of ratios
double ulog(double x){
    need(x>=1&&isfinite(x),"log domain");
    int n=0;
    while(x>=2)x*=.5,n++;
    // log(1+t) <= t(2+t)/(2+2t); use 3 terms of atanh instead.
    I t=(I(x)-1)/(I(x)+1); t.l=0;
    I y=t*t;
    return (I(n)*.693147180559946+2*t*(1+y*(1./I(3)+y*(1./I(5)+y/(7*(1-y)))))).h;
}
Row calc(int i){
    Row out;
    vector<Cell> vec;
    vector<double> bare;
    for(int b=i;b<R.h*RGRID;b+=DB){
        Geom o(i,b,i+DA,b+DB,32);
        if(o.h.h<0)break;
        vec.emplace_back(o,ND);
        bare.push_back((coef*o.T*o.L.h*o.U.h*(double(DA)/RGRID)).h);
    }
    int N=int(vec.size());out.count=N;need(N>0,"empty row");
    // s=(nu/omega)^2-1.  The correction left over after kinetic Parseval is (1/s - tau*omega^2) ds.
    struct W{double l,h,d,p,E,near;};
    vector<W> w(N);
    for(int m=0;;m++){
        int j=(m%2==0?1:-1), n=(m+1)/2;
        double mx=0,mn=1e100;
        for(int l=N-1;l>=0;l--){
            auto &v=vec[l];I f=v.freq(n,j);
            auto &t=w[l];
            t.l=max(f.l,0.);t.h=f.h;
            if(l<N-1)t.h=max(t.h,w[l+1].h);
            mx=max(mx,t.h);mn=min(mn,t.l);
            t.p=v.slope(n,j);

            t.E=m<2*ND?v.w[m].A:v.major(n,j);
            t.d=divu(mul(v.vol,t.E),t.p);
            double edge=(I(bare[l])*(I(sq(v.bh))-sq(v.au))*t.E/t.p).h;
            t.near=edge;
        }
        if(mn>26&&m%2==1)break;
        need(m<600,"harmonic tail");
        for(int l=1;l<N;l++)w[l].l=min(w[l].l,w[l-1].l);
        int left=0,right=0; double prev=1e50;
        for(int q=int(zones.size())-1;q>=0;q--){
            auto &g=zones[q];
            if(mx<g.x)continue;
            double tau=lo(lo(g.tau*g.x)*g.x);
            double cut=hi(1/tau);
            if(hi(g.z*hi(sqrt(hi(1+cut))))<mn)continue;
            double top=mul(g.z,hi(sqrt(hi(1+g.eps))));need(top<=prev&&g.eps>0&&cut>g.eps,"ordered frequency windows");prev=top;while(left<N&&w[left].l>top)left++;
            while(right<N&&w[right].h>=g.x)right++;
            double first=0;
            for(int l=left;l<right;l++){
                auto &t=w[l];auto &v=vec[l];
                double lb=t.p,G=v.glim,P=v.psi,M=v.m1,H=v.hot,rate=m<2*ND?v.w[m].rate:1e60;
                bool term=false;
                double md=lo(lb/v.U);
                for(int z=l;z<right;z++){
                    auto &a=vec[z];lb=min(lb,w[z].p);
                    md=min(md,lo(w[z].p/a.U));if(a.hh.l<=0)term=true;
                    G=max(G,a.glim);P=max(P,a.psi);H=max(H,a.hot);M=max(M,a.m1);
                    if(m<2*ND)rate=max(rate,a.w[m].rate);
                }
                I h=I(v.hh.h);
                double dens=(I(bare[l])*(key==150?root(h):h)/t.p).h;
                I q2=I(sq(v.bh))-sq(v.au);
                I rc=root(I(M)/3);
                I before=(I(G)*(1+pi*(n+1)*.25)+P);
                I combined=(before*q2+H)*rc;
                double a0=(I(dens)*(v.ratio_up+2*combined*root(t.E))/(2*I(lb))).h;
                if(v.b>0){
                    I cap=root(I(v.ratio)/(2*I(sq(v.b))));
                    if(m<2*ND)cap.h=min(cap.h,hi(sqrt(v.w[m].shift)));
                    if(v.inner>0)cap.h=mul(cap.h,hi(sqrt(min(1.,(I(v.wmax)*root(I(g.eps)/(2*I(lb)*v.inner))).h))));
                    double rate1=min(rate,((before+I(H)/sq(v.b))*rc).h);
                    I top=I(cap.h)+rate1*root(I(g.eps)/(2*I(lb)));
                    a0=min(a0,(I(v.vol)*top*top/(2*I(lb)*t.p)).h);
                }
                double b0=0;
                if(term)b0=mul(t.near,key==150?hi(sqrt(hi(.25/md))):hi(.25/md));
                first=max(first,add(mul(a0,g.eps),mul(b0,key==150?hi(2*sqrt(g.eps)):g.eps)));
            }
            double val=first;
            int a=left,b=right;
            // integrate a monotone piecewise envelope along each fixed-a row
            for(double s=g.eps;s<cut;){
                double e=min(cut,1.125*s);
                double upper=mul(g.z,hi(sqrt(hi(1+e))));
                double lower=lo(g.x*lo(sqrt(lo(1+s))));
                while(a>0&&w[a-1].l<=upper)--a;
                while(b>0&&w[b-1].h<lower)--b;
                if(b==0)break;
                double peak=0;
                for(int l=a;l<b;l++)peak=max(peak,w[l].d);
                if(peak>0){
                    I fac=I(ulog(hi(e/s)))-I(tau)*(I(e)-s);
                    val=add(val,mul(peak,max(0.,fac.h)));
                }
                s=e;
            }
            out.sums[q]=add(out.sums[q],hi(val*.25));
        }
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception");
    return out;
}
int main(int argc,char**argv){
    need(argc==10,"usage far key bits file mesh nt nd workers hz dest");
    key=stoi(argv[1]);bits=stoi(argv[2]);DA=DB=stoi(argv[4]);NT=stoi(argv[5]);ND=stoi(argv[6]);NWORK=stoi(argv[7]);
    need(fegetround()==FE_TONEAREST&&(key==150||key==200)&&(bits==160||bits==224)&&NWORK>=1&&NWORK<=12,"config");
    need(DA==64&&NT==512&&ND==16&&stoi(argv[8])==128,"parameters");
    read_table(argv[3]);knots();
    int d=stoi(argv[8]);
    for(int f=2*d;f<24*d;){
        int u=min(24*d,f+max(1,f/96));
        double l=double(f)/d;
        zones.push_back({l,double(u)/d,.125,.067/(l*l)});
        f=u;
    }
    int N=int(C.h*RGRID/DA)+1;
    need(double(N*DA)/RGRID>=C.h,"pericentre cover");
    vector<Row> rows(N);
    atomic<int> next(0);
    auto task=[&](){feclearexcept(FE_ALL_EXCEPT);while(true){int i=next++;if(i>=N)return;rows[i]=calc(i*DA);}};
    vector<thread> pool;
    for(int j=0;j<NWORK;j++)pool.emplace_back(task);
    for(auto&t:pool)t.join();
    need(next==N+NWORK,"worker completion");
    Row res;
    for(auto &r:rows){
        res.count+=r.count;
        for(size_t t=0;t<zones.size();t++)res.sums[t]=add(res.sums[t],r.sums[t]);
    }
    printf("k=%d bits=%d rows=%d boxes=%d\n",key,bits,N,res.count);
    ofstream out(argv[9]);
    out<<key<<' '<<bits<<' '<<DA<<' '<<NT<<' '<<ND<<' '<<d<<' '<<N<<' '<<res.count<<' '<<zones.size()<<'\n';
    for(int t=0;t<int(zones.size());t++){
        auto z=zones[t];double x=res.sums[t];
        need(x>0&&x<1e6,"aggregate range");
        out<<t<<' '<<int(z.x*d)<<' '<<int(z.z*d)<<' '<<(long long)ceil(hi(x*0x1p36))<<'\n';
        printf("w=%.7g bound=%.7g\n",z.x,add(z.tau,x));
    }
    out.close();need(bool(out),"output");
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"final arithmetic");
}
