#include "orbital.h"
// Dipole low frequencies. The full residual supplies a separate scalar test.
constexpr int F=4096;
int NF,Ndetail;
struct Bnd{
    double d=0,m=0;
    void plus(Bnd x){d=add(d,x.d);m=add(m,x.m);}
    void grow(Bnd x){d=max(d,x.d);m=max(m,x.m);}
};
struct Row{
    vector<Bnd> e;
    int count=0;
    double slope=0;
    Row():e(NF){}
};
struct Path{
    double lower=1e100,G=0,H=0,P=0,M=0,S=0;
    void extend(const Cell&v,int j,int a){S=max(S,v.w[a].rate);
        lower=min(lower,v.slope(j));M=max(M,v.m1);G=max(G,v.glim);P=max(P,v.psi);
        H=max(H,v.hot);
    }
};
int index0(double u){return max(0,min(NF,int(u*F)));}
Row solve(int i){
    vector<Cell> vec;
    Row out;
    for(int b=i;b<R.h*RGRID;b+=DB){
        Geom o(i,b,i+DA,b+DB,32);
        if(o.h.h<0)break;
        vec.emplace_back(o,Ndetail);out.count++;
        out.slope=max(out.slope,hi(o.dbK.h/o.dbT.l));
    }
    int N=vec.size(); need(N>0,"empty orbit strip");
    double ar=(root(I(double(i+DA)/RGRID)/(3*R*R*R))).h;
    for(int a=0;a<2*Ndetail;a++){
        int j=(a%2==0)?1:-1, n=(a+1)/2;
        vector<Bnd> q(NF);
        double cap=0;
        vector<double> edge(N);
        double md=1e100;
        for(int l=N-1;l>=0;l--){
            auto &v=vec[l];
            if(v.hh.l<=0)cap=max(cap,v.freq(n,j).h);
            md=min(md,lo(v.slope(j)/v.U));
            edge[l]=divu(v.edge,lo(4*md));
        }
        need(cap>0,"surface");
        for(int l=0;l<N;l++){
            const Cell&v=vec[l];auto &p=v.w[a]; I f=v.freq(n,j);
            int tmax=min(NF-1,index0(cap));
            for(int t=0;t<=tmax;t++){
                double u=min(cap,double(t+1)/F),D=edge[l];
                if(f.l>u)D=min(D,(I(v.W)*u*u/((I(f.l)-u)*(I(f.l)+u))).h);
                q[t].plus({mul(D,p.AR),(D*root(I(p.AR))*p.r*ar).h});
            }
        }
        for(int z=0;z<N;z++){
            auto &u=vec[z]; I r=u.freq(n,j);
            bool upper=z==0&&r.l<=double(NF)/F;
            if(r.l>double(NF)/F)continue;
            need(!upper||n!=0,"no missing zero harmonic anchor");
            Bnd total;
            for(int sign:{1,-1}){
                Path path;path.extend(u,j,a);
                for(int l=z;0<=l&&l<N;l-=sign){
                    if(l==z&&sign<0)continue;
                    const Cell&v=vec[l];path.extend(v,j,a);
                    auto &p=v.w[a];
                    I f=v.freq(n,j);
                    bool pos=sign>0,neg=sign<0||l==z;
                    double direct=1e90;
                    if(f.l>r.h)direct=(I(r.h)*r.h/((I(f.l)-r.h)*(I(f.l)+r.h))).h;
                    else if(f.h<r.l)direct=(I(r.l)*r.l/((I(r.l)-f.h)*(I(r.l)+f.h))).h;
                    double gap=sign>0?lo(sq(u.b)-sq(v.bh)):lo(sq(v.b)-sq(u.bh));
                    if(gap>0)direct=min(direct,add(neg?1.:0.,divu(.5,lo(path.lower*gap))));
                    double scalar=mul(direct,p.AR);
                    double mixed=1e90;
                    double b=min(v.b,u.b);
                    if(b>0){
                        I B=sq(b),db=2*I(path.lower);
                        double dx=pos?hi(sq(u.bh)-sq(v.b)):hi(sq(v.bh)-sq(u.b));
                        double reduc=1;
                        if(v.inner>0 && sign>0)reduc=min(reduc,(I(v.wmax)*root(I(dx)/v.inner)).h);
                        if(u.inner>0 && sign<0)reduc=min(reduc,(I(u.wmax)*root(I(dx)/u.inner)).h);
                        I Q=root(I(sign>0?v.ratio:u.ratio)*reduc/(2*B));
                        I C=(I(path.G)*(1+pi*(n+1)*.25)+path.P+path.H/B)*root(I(path.M)/3);
                        Q.h=min(Q.h,hi(sqrt(mul(reduc,(pos?p:u.w[a]).shift))));
                        C.h=min(C.h,path.S);
                        I cut=I(Q.h)+I(C.h)*root(I(dx));
                        scalar=min(scalar,(cut*cut/db).h);
                        I sb=I(v.b)+u.b;
                        double mult=l==z?3:2;
                        I g=mult/root(sb*(v.bh-v.b));
                        double delta=pos?lo(sq(u.b)-sq(v.bh)):lo(sq(v.b)-sq(u.bh));
                        if(delta>0)g.h=min(g.h,hi(1/lo(sqrt(delta))));
                        mixed=min(mixed,((I(Q.h)*g.h+I(C.h))/db).h);
                    }
                    if(neg)mixed=add(mixed,hi(sqrt(p.AR)));
                    mixed=min(mixed,mul(direct,hi(sqrt(p.AR))));
                    need(mixed<1e50&&(scalar<1e50||!pos),"singular centre");
                    total.plus({pos?mul(v.W,scalar):0,(I(v.W)*mixed*p.r*ar).h});
                }
            }
            for(int t=index0(lo(r.l));t<=(upper?NF-1:min(NF-1,index0(r.h)));t++)q[t].grow(total);
        }
        for(int t=0;t<NF;t++)out.e[t].plus(q[t]);
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception in strip");
    return out;
}
int main(int argc,char**argv){
    need(argc==11,"usage: low k bits table DA DB angles detail NF workers destination");
    key=stoi(argv[1]);bits=stoi(argv[2]);DA=stoi(argv[4]);DB=stoi(argv[5]);NT=stoi(argv[6]);
    Ndetail=stoi(argv[7]);NF=stoi(argv[8]);NWORK=stoi(argv[9]);
    need(fegetround()==FE_TONEAREST && (key==150||key==200)&&(bits==160||bits==224),"setup");
    need(DA==32&&DB==16&&NT==1024&&Ndetail==2&&NWORK>=1&&NWORK<=16&&NF==(key==150?560:396),"settings");
    read_table(argv[3]);knots();
    int N=int(C.h*RGRID/DA)+1;
    need(double(N*DA)/RGRID>=C.h,"pericentre cover");
    vector<Row> rows(N);
    atomic<int> next(0);
    auto task=[&](){feclearexcept(FE_ALL_EXCEPT);while(true){int i=next++;if(i>=N)return;rows[i]=solve(i*DA);}};
    vector<thread> pool;
    for(int j=0;j<NWORK;j++)pool.emplace_back(task);
    for(auto&t:pool)t.join();
    need(next==N+NWORK,"worker completion");
    Row res;
    for(auto &r:rows){
        res.count+=r.count;res.slope=max(res.slope,r.slope);
        for(int t=0;t<NF;t++)res.e[t].plus(r.e[t]);
    }
    printf("k=%d bits=%d rows=%d boxes=%d slope=%.7g\n",key,bits,N,res.count,res.slope);
    ofstream out(argv[10]);
    auto emit=[&](double x){
        need(x>=0&&x<1e6,"aggregate range");
        out<<' '<<(long long)ceil(hi(x*0x1p36));};
    out<<key<<' '<<bits<<' '<<F<<' '<<NF<<' '<<Ndetail<<' '<<DA<<' '<<DB<<' '<<NT<<' '<<N<<' '<<res.count;
    emit(res.slope);out<<'\n';
    for(int t=0;t<NF;t++){
        out<<t;emit(res.e[t].d);emit(res.e[t].m);out<<'\n';
        if(t%40==39||t==NF-1)printf("w=%.7g dyn=%.7g moment=%.7g\n",double(t+1)/F,res.e[t].d*.5,res.e[t].m*.5);
    }
    out.close();need(bool(out),"output");
}
