// Uniform caps and direct multipliers for the slow branch (-1,2).
#include "orbital.h"
int FF,H;
struct Tile{
    I freq,h;
    double pl,dhi,a,ah,b,bh,P,U,ul,d0,d0low,W,V,wtop,edge,A,wmax,inner;
    double pa=-100,pb=-100,ra=1e50,rb=1e50,qa=1,qb=1;
    Tile(const Geom&o):h(o.h),a(o.a),ah(o.ah),b(o.b),bh(o.bh),P(o.L.h),U(o.U.h),ul(o.U.l),d0(o.Dzero.h),d0low(o.Dzero.l),W(o.W),V(o.V),wmax(o.wmax),inner(o.q2.l){
        I X(sq(a),sq(ah)),B(sq(b),sq(bh));
        I d=2*o.dt*I(a,ah)*I(b,bh);
        freq=d*o.om;
        pl=o.L.l;dhi=d.h;
        wtop=(coef*o.area*o.T*2*o.bh*B.h*P*U*(key==150?root(I(o.h.h)):I(o.h.h))).h;
        edge=Cell(o,0).edge;
        auto ang=angles(o);
        Wave p(o,ang,prepare(o,ang),-1,2);
        A=p.A;
        qb=min(1.,(2*B*p.shift).h);
        if(a>0){
            I av=0;
            for(int i=0;i<NT;i++)av=av+ang[i].dt*o.arate[i]*X;
            I L=I(a,ah)*I(b,bh)*root(o.Dzero);
            I q=0,u=0;
            vector<I> pd(NT),td(NT);
            qa=0;
            for(int i=0;i<NT;i++){
                auto &v=ang[i];
                I dw=v.dt*(o.arate[i]*X-av);
                td[i]=pi*(q+I(0,1)*dw);q=q+dw;
                I r2=v.r*v.r;
                I shift=unit(X*(1-interp(ts[i],ts[i+1]))/r2);
                I dv=L*o.g[i]/r2*(o.L/o.Dzero+o.arate[i]*X-2*shift)*(pi/(2*NT));
                pd[i]=u+I(0,1)*dv;u=u+dv;
                I co=cosq(2*d*v.time-2*v.p);
                qa=add(qa,(v.dt*co*co*shift*unit(I(a,ah)/v.r)).h);
            }
            I derA=meet(2*u/pi,o.ak)/d-av;
            I derB=2*B*o.dbT-meet(4*B*o.dbK*o.k,o.bk)/d;
            pa=derA.l;pb=derB.l;
            freq=meet(freq,o.slowbot+freq*(derA*I(0,ah-a)/I(a,ah)-derB*I(0,bh-b)/I(b,bh)));
            ra=0;rb=(2*B*p.rate).h;
            for(int i=0;i<NT;i++){
                auto &v=ang[i];
                I phase=2*d*v.time-2*v.p;
                I co=cosq(phase),si=cosq(1-phase);
                I deriv=co*(o.arate[i]*X-av)-si*(d*td[i]-2*(pd[i]-v.time*u));
                ra=add(ra,(v.dt*root(unit(I(a,ah)/v.r)/5)*mag(deriv)).h);
            }
        }
        if(ah<=.3125){
            pa=max(pa,(1-5*X).l);
            ra=min(ra,((I(41)/10)*root(I(o.m1)/5)).h);
            qa=min(qa,o.m1);
        }
    }
};
vector<vector<Tile>> grid;
struct Count{int count=0;};
Count fillrow(int i){
    vector<Tile>& row=grid.at(i/DA);
    for(int b=i;b<R.h*RGRID;b+=DB){
        Geom o(i,b,i+DA,b+DB,128);
        if(o.h.h<0)break;
        row.emplace_back(o);
    }
    need(!row.empty(),"empty");
    return {int(row.size())};
}
double absorb(double A,double Q2,double C){
    I u=(root(I(Q2))+root(I(Q2)+4*C*root(I(A))))*.5;
    return (u*u).h;
}
struct Row{
    int count=0; double maxf=0,total=0; vector<double> sums;
    Row():sums(H){}
};
double capA(int i,int j){
    auto &x=grid[i][j-i];
    double p=1e10,C=0,z=0,ans=1e60;
    if(x.ah<=.3125){
        // For log-displacements up to log(10/9), or use direct evaluation.
        double n=max(absorb(x.A,mul(hi(10./9),1.),((I(41)/10)/root(I(5))).h),mul(10,x.A));
        ans=divu(n,(2*(1-5*I(sq(x.ah)))).l);
        if(i==0)return ans;
    }
    for(int k=i;k>=0;k--){
        const Tile&r=grid[k][j-k];
        if(r.pa<=0)break;
        p=min(p,r.pa);C=max(C,r.ra);
        double ratio=r.a==0?1e40:divu(x.ah,r.a);
        if(ratio>1.7)break;
        double red=1;
        if(x.inner>0)red=min(red,(I(r.wmax)*root((I(sq(x.ah))-sq(r.a))/x.inner)).h);
        double local=absorb(x.A,(I(r.qa)*ratio*ratio*ratio*red).h,mul(C,upRoot(ratio)));
        if(x.a>r.ah)local=min(local,(I(x.A)*x.a/(I(x.a)-r.ah)).h);
        z=max(z,local);
        if(x.a>r.a){
            double escape=(I(x.A)*x.a/(I(x.a)-r.a)).h;
            ans=min(ans,divu(max(z,escape),lo(2*p)));
        }
    }
    return ans;
}
double capB(int i,int j){
    auto &x=grid[i][j-i];
    double p=1e10,C=0,z=0,ans=1e60,term=0,hu=0;
    for(int k=j-i;k<int(grid[i].size());k++){
        auto &r=grid[i][k];
        if(r.pb<=0||r.bh>1.7*x.b)break;
        p=min(p,r.pb);C=max(C,r.rb);
        double red=1;
        if(x.inner>0)red=min(red,(I(x.wmax)*root((I(sq(r.bh))-sq(x.b))/x.inner)).h);
        double local=absorb(x.A,(I(x.qb)*red*square(divu(r.bh,x.b))).h,C);
        if(r.b>x.bh)local=min(local,(I(x.A)*r.b/(I(r.b)-x.bh)).h);
        z=max(z,local);
        hu=max(hu,mul(sq(r.bh),r.U));
        if(r.h.l<=0)term=(I(x.A)*hu*x.edge).h;
        if(r.bh>x.bh){
            double escape=(I(x.A)*r.bh/(I(r.bh)-x.bh)).h;
            ans=min(ans,divu(max(term,mul(x.W,max(z,escape))),lo(2*p)));
        }
    }
    return ans;
}
double capH(int i,int j){
    const auto&x=grid[i][j-i];
    if(i==0)return 1e60;
    double ans=1e60;
    // Log a decreases, log b increases on the fixed energy path.
    for(int m:{1,2,4,8,16,32,64}){
        int u=max(i-m,1),v=j+m;
        double lower=double(u*DA)/RGRID,upper=double((v+1)*DB)/RGRID;
        if(!(lower<x.a&&upper>x.bh))continue;
        double p=1e10,speed=0,C=0;
        for(int s=u;s<=i;s++)for(int t=j;t<=v&&t-s<int(grid[s].size());t++){
            const auto&y=grid[s][t-s];
            double c=(I(sq(y.ah))*y.P/(I(sq(y.b))*y.ul)).h;
            speed=max(speed,c);
            C=max(C,add(y.ra,mul(y.rb,c)));
            double strong=upper*4<=lower*5?.0625:1./32;
            // p is a lower bound for the logarithmic slope divided by 1-X/B.
            double slope=(I(y.pa)+I(y.pb)*I(sq(y.a),sq(y.ah))*I(y.pl,y.P)/(I(sq(y.b),sq(y.bh))*I(y.ul,y.U))).l;
            if(slope>0)slope=(I(slope)/(1-I(sq(y.a))/sq(y.bh))).l;
            p=min(p,max(slope,(I(strong)*y.a*y.b*root(I(y.d0low))*y.pl/(I(y.dhi)*y.d0)).l));
        }
        double dist=min(((I(x.a)-lower)/x.a).l,((I(upper)-x.bh)/(I(upper)*speed)).l);
        double Q2=(I(x.ah)*max(1.,speed)/lower).h;
        double c=max(absorb(x.A,Q2,mul(C,upRoot(divu(x.ah,lower)))),divu(x.A,dist));
        ans=min(ans,(I(x.wtop)*c/(2*I(p))).h);
    }
    return ans;
}
Row solve(int id){
    Row out;
    int i=id/DA;
    for(int l=0;l<int(grid[i].size());l++){
        const Tile &x=grid[i][l];
        int j=i+l;
        double val=min(mul(x.W,capA(i,j)),capB(i,j));
        if(val>mul(x.W,1.5))val=min(val,capH(i,j));
        need(val<1e30,"uncovered");
        out.total=add(out.total,val);
        out.maxf=max(out.maxf,x.freq.h);
        out.count++;
        for(int t=0;t<H&&double(t)/FF<=x.freq.h;t++){
            double u=double(t+1)/FF,v=val;
            if(x.freq.l>u)v=min(v,(I(x.W)*x.A*u*u/((I(x.freq.l)-u)*(I(x.freq.l)+u))).h);
            out.sums[t]=add(out.sums[t],v);
        }
    }
    return out;
}
int main(int argc,char**argv){
    need(argc==10,"usage slow key bits tables mesh NT jobs FF H out");
    int N=start(stoi(argv[1]),stoi(argv[2]),argv[3],stoi(argv[4]),stoi(argv[4]),stoi(argv[5]),stoi(argv[6]));
    FF=stoi(argv[7]);H=stoi(argv[8]);
    need(FF==8192&&H==1536&&DA==64&&NT==256,"production grid");
    grid.resize(N);run(N,fillrow);
    auto rows=run(N,solve);
    Row z;
    for(auto &r:rows){
        z.count+=r.count;z.maxf=max(z.maxf,r.maxf);
        z.total=add(z.total,r.total);
        for(int t=0;t<H;t++)z.sums[t]=add(z.sums[t],r.sums[t]);
    }
    printf("k=%d bits=%d rows=%d boxes=%d max=%.7g total=%.6g\n",key,bits,N,z.count,z.maxf,z.total);
    need(z.maxf<double(H)/FF,"slow coverage");
    ofstream out(argv[9]);
    out<<key<<' '<<bits<<' '<<DA<<' '<<NT<<' '<<FF<<' '<<H<<' '<<N<<' '<<z.count;put(out,z.maxf);out<<'\n';
    for(int t=0;t<H;t++){
        double x=mul(.375,z.sums[t]);
        out<<t;put(out,x);out<<'\n';
        if(t%max(1,FF/128)==0)printf("w=%.7g dyn=%.7g\n",double(t)/FF,x);
    }
    out.close();need(bool(out),"output");noflags();
}
