#include "orbital.h"
// Positive variation is taken before summing the two absolute azimuths.
struct Row{
    int count=0;
    double velocity=0,drift=0,ratio=0,maxk=0,logmin=10;
    double nearvol=0,nearvar=0;
    double regular=0,surface=0,vol=0,var=0;
};
struct Band{
    double dh,press,D,omlo,omhi,zn,dx;
    I f;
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
        // Density after using dB, with a absorbed in the wave bound.
        I mass=coef*o.T*o.q2.h*o.L.h*o.U.h*(key==200?I(o.h.h):root(I(o.h.h)));
        I rad=root(1-I(o.a)/o.bh)/pi;
        I quad=rad+2*o.k/root(I(5));
        I C2=.25/(pi*pi)+.75*quad*quad;
        Band h;
        h.omlo=o.om.l;h.omhi=o.om.h;h.D=o.dbT.l;
        h.zn=(coef*o.T*o.L.h*o.U.h*(key==200?I(o.h.h):root(I(o.h.h)))*o.om/(.8984375*I(h.D))).h;
        h.dx=(1.1015625*I(o.dbT.h)*(I(sq(o.bh))-sq(o.b))/o.om).h;
        h.dh=lo(o.dbT.l/o.U.h);h.press=c.edge;
        h.f=C2*o.om*o.om;
        out.regular=add(out.regular,mul(c.W,h.f.h));
        for(int mode=1;mode<=2;mode++){
            I w=mode==1?.25/(pi*pi):.75*quad*quad;
            double A=(mass*w*o.om*o.om/(.8984375*I(o.dbT.l))).h;
            out.var=add(out.var,max(0.,hi(A-last[mode])));
            last[mode]=A;
            out.vol=add(out.vol,mul(h.dx,A));
        }
        v.push_back(h);
    }
    need(out.count>0,"row empty");
    {
        out.vol=mul(da,out.vol);out.var=mul(da,out.var);
        double md=1e100;
        for(int l=int(v.size())-1;l>=0;l--){
            md=min(md,v[l].dh);
            out.surface=add(out.surface,(I(v[l].press)*v[l].f/(3.59375*I(md))).h);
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
    auto rows=run(N,solve);
    ofstream out(argv[5]);
    out<<key<<' '<<bits<<' '<<N<<' '<<DA<<' '<<NT<<'\n';
    int j=0,total=0;
    for(auto&r:rows){
        total+=r.count;
        out<<j++<<' '<<r.count;
        for(double x:{r.nearvol,r.nearvar,r.drift,r.velocity,r.ratio,r.maxk,hi(1/r.logmin),
                     r.regular,r.surface,r.vol,r.var})put(out,x);
        out<<'\n';
    }
    out.close();need(bool(out),"output");noflags();
    printf("k=%d bits=%d rows=%d boxes=%d\n",key,bits,N,total);
}
