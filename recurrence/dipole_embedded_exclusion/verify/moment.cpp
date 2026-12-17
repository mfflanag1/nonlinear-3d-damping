#include "basis.h"
struct Test {
    vector<I> z=vector<I>(N+1);
    I ext=0;
    double d=0,m=0;
    int count=0;
    void addto(const Test &t){
        for(int k=1;k<=N;k++)z[k]=z[k]+t.z[k];
        ext=ext+t.ext;
        d=add(d,t.d);m=add(m,t.m);count+=t.count;
    }
};
vector<int> endslist;
vector<Test> strip(int i){
    vector<Cell> v;
    vector<Test> res(endslist.size()-1);
    vector<double> lower;
    for(int b=i;b<R.h*RGRID;b+=DB){
        Geom o(i,b,i+DA,b+DB,32);if(o.h.h<0)break;
        v.emplace_back(o,2);
        double low=0;
        if(o.h.l>0&&b>=i+DA)
            low=(coef*o.T*o.area*(key==150?root(o.h):o.h)*2*o.b*o.q2.l*o.L*o.U).l;
        lower.push_back(max(0.,low));
    }
    int K=v.size();need(K>0,"empty");
    double ah=double(i+DA)/RGRID,al=double(i)/RGRID;
    double ar=(root(I(ah)/ns)).h;
    for(size_t slot=0;slot<res.size();slot++){
        auto&out=res[slot];out.count=K;
        I band(double(endslist[slot])/2048,double(endslist[slot+1])/2048);
        bool smooth=endslist[slot]>=(key==150?216:152);
        for(int m=0;m<4;m++){
            int n=(m+1)/2,j=(m%2?-1:1);
            vector<I> freq(K);
            vector<double> slope(K),left(K,1);
            double cap=0,md=1e100,du=0,mu=0;
            for(int l=K-1;l>=0;l--){
                auto &a=v[l];auto &p=a.w[m];
                I f=a.freq(n,j);freq[l]=f;
                I q=smooth?f*f/(band*band)-1:I(0);
                if(i>0&&m<nr&&(q.l>0||q.h<0)){
                    double coef0=clamp(2/(q.l+q.h),-12.,12.);
                    left[l]=mag(1-coef0*q);
                    I fac=.5*coef0*I(lower[l],a.W)*I(al,ah)*p.fr/root(ns);
                    need(p.mi>=1&&int(p.z.size())==p.ma-p.mi,"mixed coefficients");
                    for(int k=p.mi;k<=N;k++){
                        I c;
                        if(k<p.ma){
                            Block w=p.z[k-p.mi];
                            c=I(w.c)+I(-w.r,w.r);
                        }else c=p.fr*invs[k];
                        out.z[k]=out.z[k]+fac*c;
                    }
                    out.ext=out.ext+fac*p.fr/root(ns);
                }
                if(a.hh.l<=0)cap=max(cap,f.h);
                slope[l]=a.slope(n,j);md=min(md,lo(slope[l]/a.U));
                double w=min(cap,band.h);
                double price=divu(a.edge,lo(4*md));
                if(f.l>w)price=min(price,(I(a.W)*w*w/((I(f.l)-w)*(I(f.l)+w))).h);
                du=add(du,mul(price,p.AR));
                mu=add(mu,(I(price)*root(p.AR)*p.r*ar*left[l]).h);
            }
            need(cap>0,"surface"); if(cap<band.l)du=mu=0;
            for(int z=0;z<K;z++){
                auto &u=v[z];I r=freq[z];
                bool circle=u.b<ah&&r.l<=band.h;
                need(!circle||n>0,"n0 circle");
                if(r.l>band.h||(!circle&&r.h<band.l))continue;
                if(!circle)r=meet(r,band);
                double d0=0,m0=0;
                for(int sign:{1,-1}){
                    double lb=slope[z],M=u.m1,G=u.glim,P=u.psi,T=u.w[m].rate,H=u.hot;
                    for(int l=z;l>=0&&l<K;l-=sign){
                        if(sign<0&&l==z)continue;
                        auto &a=v[l];auto &p=a.w[m];I f=freq[l];
                        lb=min(lb,slope[l]);M=max(M,a.m1);G=max(G,a.glim);
                        P=max(P,a.psi);H=max(H,a.hot);T=max(T,p.rate);
                        bool pos=sign>0,neg=!pos||z==l;
                        double price=1e90;
                        if(!circle&&f.l>r.h)price=(I(r.h)*r.h/((I(f.l)-r.h)*(I(f.l)+r.h))).h;
                        if(f.h<r.l)price=(I(r.l)*r.l/((I(r.l)-f.h)*(I(r.l)+f.h))).h;
                        auto &s=pos?a:u;
                        auto &t=pos?u:a;
                        double gap=lo(sq(t.b)-sq(s.bh));
                        if(gap>0)price=min(price,add(neg?1.:0.,divu(.5,lo(lb*gap))));
                        double dy=price>=1e50?1e90:mul(price,p.AR),mix=1e90;
                        if(s.b>0){
                            double dx=hi(sq(t.bh)-sq(s.b));
                            double prob=s.inner>0?min(1.,(I(s.wmax)*root(I(dx)/s.inner)).h):1.;
                            I Q=root(I(s.ratio)*prob/(2*I(sq(s.b))));
                            Q.h=min(Q.h,hi(sqrt(mul(prob,s.w[m].shift))));
                            double rate=min(T,((I(G)*(1+pi*(n+1)*.25)+P+I(H)/sq(s.b))*root(I(M)/3)).h);
                            I bound=I(Q.h)+rate*root(I(dx));
                            dy=min(dy,(bound*bound/(2*I(lb))).h);
                            double w=((l==z?3.:2.)/root((I(a.b)+u.b)*(a.bh-a.b))).h;
                            if(gap>0)w=min(w,(1/root(I(gap))).h);
                            mix=((I(Q.h)*w+rate)/(2*I(lb))).h;
                        }
                        if(neg)mix=add(mix,hi(sqrt(p.AR)));
                        if(price<1e50)mix=min(mix,mul(price,hi(sqrt(p.AR))));
                        need(mix<1e50&&(dy<1e50||!pos),"pole");
                        if(pos)d0=add(d0,mul(a.W,dy));
                        m0=add(m0,(I(a.W)*mix*p.r*ar*left[l]).h);
                    }
                }
                du=max(du,d0);mu=max(mu,m0);
            }
            out.d=add(out.d,du);out.m=add(out.m,mu);
        }
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception");
    return res;
}
I translate(int k){
    int i=k*(RGRID/dr);
    I r=double(k)/dr,s=r*r;
    return r*s*(4*(tab[i].d-tab[i].w/s)/s-2*tab[i].H);
}
int main(int argc,char**argv){
    need(argc==11,"usage moment key bits table basis da db nt end workers dest");
    key=stoi(argv[1]);bits=stoi(argv[2]);DA=stoi(argv[5]);DB=stoi(argv[6]);NT=stoi(argv[7]);HH=stoi(argv[8]);NWORK=stoi(argv[9]);
    need(fegetround()==FE_TONEAREST&&(key==150||key==200)&&(bits==160||bits==224)&&NWORK>=1&&NWORK<=12,"config");
    read_table(argv[3]);knots();basis(argv[4]);nr=4;
    endslist=key==150?vector<int>{0,128,152,168,184,200,208,216,224,232,240,246,250}
        :vector<int>{0,80,104,120,136,144,152,160,168,173,177,180};
    need(DA==64&&DB==32&&NT==512&&HH==endslist.back()&&double(HH)/2048<.14&&DA%(RGRID/dr)==0&&DB>0&&NT%32==0&&SN%NT==0,"calculation range");
    int K=int(C.h*RGRID/DA)+1;
    need(double(K*DA)/RGRID>=C.h,"pericentre cover");
    vector<vector<Test>> rows(K);
    atomic<int> next(0);
    auto task=[&](){feclearexcept(FE_ALL_EXCEPT);while(true){int i=next++;if(i>=K)return;rows[i]=strip(i*DA);}};
    vector<thread> pool;
    for(int j=0;j<NWORK;j++)pool.emplace_back(task);
    for(auto&t:pool)t.join();
    need(next==K+NWORK,"worker completion");
    ofstream out(argv[10]);
    out<<key<<' '<<bits<<' '<<DA<<' '<<DB<<' '<<NT<<' '<<HH<<' '<<K<<' '<<rows[0].size()<<'\n';
    for(size_t slot=0;slot+1<endslist.size();slot++){
        LL=endslist[slot];HH=endslist[slot+1];
        Test a;
        for(auto&r:rows){need(r.size()+1==endslist.size(),"slots");a.addto(r[slot]);}
        I ce=interp(J[N],J[N+1])/ns+a.ext-I(1)/10;
        I te=AR*root(ns);
        double num=0,den=0;
        vector<I> y(N+1);
        for(int i=1;i<=N;i++){
            y[i]=interp(translate(i),translate(i+1))*invs[i];
            a.z[i]=a.z[i]+interp(J[i],J[i+1])*invs[i]/root(ns);
            double u=(y[i].l+y[i].h)/2;
            num+=u*(a.z[i].l+a.z[i].h)/2;den+=sq(u);
        }
        double c=(num+ce.l*te.l)/(den+sq(te.l));
        double norm=square(mag(ce-c*te));
        for(int i=1;i<=N;i++)norm=add(norm,square(mag(a.z[i]-c*y[i])));
        I h=I(1)/dr;
        I w=I(abs(c))+h*h/root(ns);
        norm=add(norm,(w*w*h*h*h/3).h);
        double projected=hi(sqrt(norm));
        out<<LL<<' '<<HH<<' '<<a.count;
        for(double u:{a.d,a.m,projected}){need(u>0&&u<5,"result");out<<' '<<(long long)ceil(hi(u*0x1p36));}
        out<<'\n';
        printf("moment k=%d through %.9g positive=%.7g remainder=%.7g projected=%.7g c=%.7g\n",key,double(HH)/2048,a.d/2,a.m/2,projected,c);
    }
    out.close();need(bool(out),"output");
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"final arithmetic");
}
