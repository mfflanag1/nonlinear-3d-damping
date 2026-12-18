// Positive excess for the three regular quadrupole series.
#include "orbital.h"
int FF,L,H,ND;
double beta,tau;
struct Row{
    int count=0,diags=0;
    vector<double> sums;
    Row():sums(H-L){}
};
int bin(double x){return max(L,min(H,int(x*FF)));}
Row solve(int i){
    vector<Cell> v; Row out;
    for(int b=i;b<R.h*RGRID;b+=DB){
        Geom o(i,b,i+DA,b+DB,32);
        if(o.h.h<0)break;
        v.emplace_back(o,ND);out.count++;
        if(b<i+DA)out.diags++;
    }
    int N=v.size();need(N>0,"empty row");
    for(int m=0;m<3*ND;m++){
        int n=radial(m),j=az(m);
        vector<double> q(H-L);
        double cap=0,md=1e100;
        vector<I> f(N);
        vector<double> slope(N),off(N);
        for(int l=N-1;l>=0;l--){
            auto &a=v[l];auto &p=a.w[m];
            f[l]=a.freq(n,j);
            if(a.hh.l<=0)cap=max(cap,f[l].h);
            slope[l]=a.slope(n,j);
            md=min(md,lo(slope[l]/a.U));
            double near=divu(a.edge,lo(4*md));
            off[l]=(1-I(beta)-tau*I(f[l].l)*f[l].l).h;
            if(f[l].l>kineticCut)continue;
            int last=cap<double(L)/FF?L-1:min(H-1,bin(cap));
            int first=beta>1?bin(lo(f[l].l/3)):L;
            for(int t=first;t<=last;t++){
                double u=min(cap,double(t+1)/FF);
                double cost=add(near,mul(a.W,max(0.,off[l])));
                if(f[l].l>u){
                    double direct=(I(u)*u/((I(f[l].l)-u)*(I(f[l].l)+u))).h;
                    cost=min(cost,mul(a.W,max(0.,add(direct,off[l]))));
                }
                q[t-L]=add(q[t-L],mul(cost,p.A));
            }
        }
        need(cap>0,"surface");
        for(int z=0;z<N;z++){
            auto &u=v[z];I r=f[z];
            if(r.l>double(H)/FF||r.h<double(L)/FF)continue;
            double ans=0;
            double low=1e100,M=0,T=0,G=0,P=0,hr=0;
            for(int l=z;l>=0;l--){
                auto &a=v[l];auto &p=a.w[m];
                low=min(low,slope[l]);M=max(M,a.m1);T=max(T,p.rate);
                G=max(G,a.glim);P=max(P,a.psi);hr=max(hr,a.hot);
                if(f[l].l>kineticCut)continue;
                double direct=1e90;
                if(f[l].l>r.h)direct=(I(r.h)*r.h/((I(f[l].l)-r.h)*(I(f[l].l)+r.h))).h;
                double gap=lo(sq(u.b)-sq(a.bh));
                if(gap>0)direct=min(direct,divu(.5,lo(low*gap)));
                if(direct<1e50&&add(direct,off[l])<=0)break; // all preceding positive multipliers are smaller
                double cost=1e90;
                double before=(I(G)*(1+pi*(n+abs(j))*.25)+abs(j)*I(P)).h;
                if(a.b>0){
                    double dx=hi(sq(u.bh)-sq(a.b));
                    double reduc=1;
                    if(a.inner>0)reduc=min(1.,(I(a.wmax)*root(I(dx)/a.inner)).h);
                    I Q=root(I(a.ratio)*reduc/(2*I(sq(a.b))));
                    I cs=(I(before)+abs(j)*I(hr)/sq(a.b))*root(I(M)/5);
                    Q.h=min(Q.h,upRoot(mul(reduc,p.shift)));
                    double rate=min(cs.h,T);
                    I cut=I(Q.h)+rate*root(I(dx));
                    cost=(I(a.W)*cut*cut/(2*I(low))).h;
                }else{
                    // absorb the apparent B^{-1} in the Jacobian at the origin
                    I comb=(I(before)*sq(a.bh)+abs(j)*I(hr))*root(I(M)/5);
                    I jac=2*I(a.bh)/9;
                    cost=(coef*(double(DA)/RGRID)*(double(DB)/RGRID)*(2*pi/a.om)*jac*(a.ratio+2*comb*root(I(p.A)))/(2*I(low))).h;
                }
                double x=add(cost,mul(mul(a.W,max(0.,off[l])),p.A));
                if(direct<1e50)x=min(x,mul(mul(a.W,max(0.,add(direct,off[l]))),p.A));
                ans=add(ans,x);
            }
            for(int t=bin(lo(r.l));t<=min(H-1,bin(r.h));t++)q[t-L]=max(q[t-L],ans);
        }
        for(int t=L;t<H;t++)out.sums[t-L]=add(out.sums[t-L],mul(gammaQ(m),q[t-L]));
    }
    return out;
}
int main(int argc,char**argv){
    need(argc==12,"usage ordinary key bits file da db nt workers hz low high dest");
    int N=start(stoi(argv[1]),stoi(argv[2]),argv[3],stoi(argv[4]),stoi(argv[5]),stoi(argv[6]),stoi(argv[7]));
    FF=stoi(argv[8]);L=stoi(argv[9]);H=stoi(argv[10]);
    need(FF>0&&(FF&(FF-1))==0&&L>=0&&L<H,"binning");
    need(FF==256&&((L==0&&H==288)||(L==288&&H==512))&&DA==64&&DB==32&&NT==256,"production grid");
    bool base=L==0;
    beta=base?1.125:0;tau=base?0:.25;
    kineticCut=base?3.*H/FF:upRoot(add(4,sq(double(H)/FF)));
    ND=int(kineticCut/.12)+1;
    need((I(ND)*.12).l>kineticCut,"tail");
    auto rows=run(N,solve);
    Row res;
    for(auto &r:rows){
        res.count+=r.count;res.diags+=r.diags;
        for(int t=L;t<H;t++)res.sums[t-L]=add(res.sums[t-L],r.sums[t-L]);
    }
    printf("k=%d bits=%d rows=%d boxes=%d diag=%d\n",key,bits,N,res.count,res.diags);
    ofstream out(argv[11]);
    out<<key<<' '<<bits<<' '<<DA<<' '<<DB<<' '<<NT<<' '<<ND<<' '<<FF<<' '<<L<<' '<<H<<' '<<N<<' '<<res.count<<' '<<res.diags<<'\n';
    for(int t=L;t<H;t++){
        double x=res.sums[t-L];
        out<<t;put(out,x);out<<'\n';
        if(t%max(1,FF/32)==0)printf("w=%.7g dyn=%.7g total=%.7g\n",double(t)/FF,x,tau+beta*.45+x);
    }
    out.close();need(bool(out),"output");noflags();
}
