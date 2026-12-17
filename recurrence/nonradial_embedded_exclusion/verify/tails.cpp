#include "orbital.h"
// Integral bounds for the first harmonic above omega and the slow quadrupole band.
constexpr int NS=14;
struct Row{
    int count=0;
    double shell[NS]{},farfreq[NS]{},velocity=0,drift=0,ratio=0,maxk=0,logmin=10;
    double nearvol=0,nearvar=0;
    double regular[2]{},surface[2]{},vol[2]{},var[2]{};
};
struct Band{
    double dh,press,D,omlo,omhi,zn,dx;
    I f[2];
};
Row solve(int i){
    Row out;
    vector<Band> v;
    double da=double(DA)/RGRID;
    double last[3]={};
    for(int j=i;j<R.h*RGRID;j+=DB){
        Geom o(i,j,i+DA,j+DB,32);
        if(o.h.h<0)break;
        ++out.count;
        Cell c(o,0);
        out.drift=max(out.drift,hi(o.dbK.h/o.dbT.l));
        out.ratio=max(out.ratio,o.grel);
        out.maxk=max(out.maxk,o.k.h);
        out.logmin=min(out.logmin,o.dbT.l);
        out.velocity=max(out.velocity,mul(sq(o.bh),max(o.m0,o.rel)));
        I slow=2*o.dt*o.om*I(o.a)*o.b;
        for(int t=0;t<NS;t++){
            if(slow.l<=ldexp(2.,-t-7)){
                double u=0;
                for(int k=0;k<NT;k++){
                    double part=1;
                    if(o.b>o.ah)part=min(1.,(I(o.ah)/root(sq(o.ah)+ts[k]*(sq(o.b)-sq(o.ah)))).h);
                    u=add(u,part);
                }
                out.shell[t]=add(out.shell[t],mul(o.W,hi(u/NT)));
                out.farfreq[t]=max(out.farfreq[t],o.ah);
            }
        }
        // Density after using dB, with a absorbed in the wave bound.
        I mass=coef*o.T*o.q2.h*o.L.h*o.U.h*(key==200?I(o.h.h):root(I(o.h.h)));
        I rad=root(1-I(o.a)/o.bh)/pi;
        I dip=rad+o.k/root(I(3)),quad=rad+2*o.k/root(I(5));
        I C2[2]={dip*dip, .25/(pi*pi)+.75*quad*quad};
        if(o.a>0){
            I z=rad*(1+root(I(2))/(16*I(o.a)))+root(I(o.m1)/3)/(48*o.om);
            C2[0].h=min(C2[0].h,(z*z).h);
            C2[0].l=0;
        }
        Band h;
        h.omlo=o.om.l;h.omhi=o.om.h;h.D=o.dbT.l;
        h.zn=(coef*o.T*o.L.h*o.U.h*(key==200?I(o.h.h):root(I(o.h.h)))*o.om/(.8984375*I(h.D))).h;
        h.dx=(1.1015625*I(o.dbT.h)*(I(sq(o.bh))-sq(o.b))/o.om).h;
        h.dh=lo(o.dbT.l/o.U.h);h.press=c.edge;
        for(int d=0;d<2;d++){
            h.f[d]=C2[d]*o.om*o.om;
            out.regular[d]=add(out.regular[d],mul(c.W,h.f[d].h));
            // Positive variation of a piecewise constant majorant in x.
            // The quadrupole j=0 and |j|=2 step heights must be varied separately.
            for(int mode=d;mode<=(d==0?0:2);mode++){
                I w=mode==0?C2[0]:(mode==1?.25/(pi*pi):.75*quad*quad);
                double A=(mass*w*o.om*o.om/(.8984375*I(o.dbT.l))).h;
                out.var[d]=add(out.var[d],max(0.,hi(A-last[mode])));
                last[mode]=A;
                out.vol[d]=add(out.vol[d],mul(h.dx,A));
            }
        }
        v.push_back(h);
    }
    need(out.count>0,"row empty");
    for(int d=0;d<2;d++){
        out.vol[d]=mul(da,out.vol[d]);out.var[d]=mul(da,out.var[d]);
        double md=1e100;
        for(int l=int(v.size())-1;l>=0;l--){
            md=min(md,v[l].dh);
            out.surface[d]=add(out.surface[d],(I(v[l].press)*v[l].f[d]/(3.59375*I(md))).h);
        }
    }
    double prev=0;
    for(int l=0;l<int(v.size());l++){
        double slope=v[l].D;
        for(int z=l+1;z<int(v.size());z++){
            if(hi(v[z].omhi*1.125)<v[l].omlo)break;
            slope=min(slope,v[z].D);
        }
        double bound=mul(da,divu(v[l].zn,slope));
        out.nearvar=add(out.nearvar,max(0.,hi(bound-prev)));
        out.nearvol=add(out.nearvol,mul(bound,v[l].dx));
        prev=bound;
    }
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception");
    return out;
}
int main(int argc,char**argv){
    need(argc==6,"usage: tails k bits tables workers dest");
    key=stoi(argv[1]);bits=stoi(argv[2]);DA=DB=64;NT=128;NWORK=stoi(argv[4]);
    need(fegetround()==FE_TONEAREST && (key==150||key==200)&&(bits==160||bits==224)&&NWORK>=1&&NWORK<=16,"setup");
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
    Row z;
    ofstream out(argv[5]);
    auto emit=[&](double x){need(x>=0&&x<1e7,"range");out<<' '<<(long long)ceil(hi(x*0x1p36));};
    out<<key<<' '<<bits<<' '<<N<<' '<<NS<<'\n';
    int j=0;
    for(auto&r:rows){
        z.count+=r.count;
        out<<j++<<' '<<r.count;
        z.drift=max(z.drift,r.drift);z.velocity=max(z.velocity,r.velocity);z.maxk=max(z.maxk,r.maxk);
        z.logmin=min(z.logmin,r.logmin);z.ratio=max(z.ratio,r.ratio);
        emit(r.nearvol);emit(r.nearvar);z.nearvol=add(z.nearvol,r.nearvol);z.nearvar=add(z.nearvar,r.nearvar);emit(r.drift);emit(r.velocity);emit(r.ratio);emit(r.maxk);emit(hi(1/r.logmin));
        for(int d=0;d<2;d++){
            emit(r.regular[d]);emit(r.surface[d]);emit(r.vol[d]);emit(r.var[d]);
            z.regular[d]=add(z.regular[d],r.regular[d]);z.surface[d]=add(z.surface[d],r.surface[d]);
            z.vol[d]=add(z.vol[d],r.vol[d]);z.var[d]=add(z.var[d],r.var[d]);
        }
        for(int t=0;t<NS;t++){
            emit(r.shell[t]);emit(r.farfreq[t]);
            z.shell[t]=add(z.shell[t],r.shell[t]);z.farfreq[t]=max(z.farfreq[t],r.farfreq[t]);
        }
        out<<'\n';
    }
    out.close();need(bool(out),"output");
    printf("k=%d bits=%d rows=%d boxes=%d slope=%.7g velocity=%.6g ratio=%.6g kmax=%.6g min=%.6g\n",key,bits,N,z.count,z.drift,z.velocity,z.ratio,z.maxk,z.logmin);
    printf("near vol=%.6g var=%.6g\n",z.nearvol,z.nearvar);
    for(int d=0;d<2;d++)printf("degree %d reg %.6g surf %.6g vol %.6g var %.6g\n",d+1,z.regular[d],z.surface[d],z.vol[d],z.var[d]);
    for(int t=0;t<NS;t++)printf("%d cap %.6g amax %.6g\n",t+7,z.shell[t],z.farfreq[t]);
}
