/* Read the exact local manuscript syntax. Changed conventions fail closed. */
#include "coverage.h"

Spec spec;
const Config cfg[10]={
    {32,32,512,32},{64,32,512,32},{64,64,512,32},{64,64,128,32},
    {64,64,128,32},{64,32,256,32},{64,64,256,32},{64,64,256,128},
    {64,64,128,64},{32,32,256,256}
};

static char *load(const char *file) {
    FILE *f=input("%s",file);
    check(!fseek(f,0,SEEK_END),"seek");
    long n=ftell(f);
    check(n>0 && n<1000000,"text input size");
    rewind(f);
    char *a=malloc(n+1);
    check(a && fread(a,1,n,f)==(size_t)n,"text read");
    a[n]=0;
    check(strlen(a)==(size_t)n && !fclose(f),"text format");
    return a;
}
static const char *after(const char *a, const char *s) {
    const char *p=strstr(a,s);
    if (!p) { fprintf(stderr,"missing %s\n",s); exit(2); }
    return p+strlen(s);
}

static void hypothesis(const char *m,const char *o,int dip) {
    after(m,"p=k+3/2");
    after(m,"no central mass");
    after(m,dip?"y''+2y'/r=-y_+^p,\\qquad y(0)=1,\\quad y'(0)=0":
          "y_+^p,\\qquad y''+2y'/r=-\\rho,\\qquad y(0)=1,\\quad y'(0)=0");
    after(m,"first zero");
    after(m,"E<0");
    after(o,"$h=-E$, $\\lambda=L^2$");
    after(o,"$W(s)=-2s y(\\sqrt s)$");
    after(o,"H=W''=(A+\\rho)/2");
    after(o,"$W+2hs+\\lambda=0$ are $X=a^2$, $B=b^2$, with $0<a<b<R$");
    after(o,"$W'(C^2)=0$. For a fixed $a<C$ the outer radius runs from $a$ to $b_*(a)$ at $h=0$");
    after(o,"h&=-W[X,B]/2,\\quad \\lambda=XB D_0^*");
    after(o,"$x\\in[0,\\pi/2]$");
}
static void dip_inputs(void) {
    char *m=load(DIP "/paper/main.tex");
    hypothesis(m,m,1);
    after(m,"For $k=3/2$ and $k=2$, in degree $\\ell=1$, the only solution of \\eqref{sys} for any real $\\omega>0$");
    int n,d,u,v,h,k,l,r;
    check(sscanf(after(m,"The finite cover contains "),"%d and %d closed cells",spec.dnum,spec.dnum+1)==2,"D totals");
    check(sscanf(after(m,"Here $(\\omega_s,b_0)$ equals $("),"%d/%d,%d/%d)$ and $(%d/%d,%d/%d)",
          &n,&d,&u,&v,&h,&k,&l,&r)==8,"D junctions");
    spec.dip[0][1]=ticks(n,d); spec.dip[0][2]=ticks(u,v);
    spec.dip[1][1]=ticks(h,k); spec.dip[1][2]=ticks(l,r);
    check(sscanf(after(m,"Kinetic and excess on $["),"%d/%d,%d]",&n,&d,&u)==3,"D kinetic");
    check(sscanf(after(m,"Fix $\\omega\\ge"),"%d",&v)==1,"D tail");
    for (int a=0;a<2;++a) {
        spec.dip[a][3]=ticks(n,d); spec.dip[a][4]=ticks(u,1);
        spec.dip[a][5]=ticks(v,1);
    }
    after(m,"Frequency integral on $[2,24]$");
    after(m,"$2^{-12}$ to radius 10");
    after(m,"A strip starts at its lower $a$ endpoint. Intersect the upper corner with $a\\le b$");
    after(m,"$h_X=-P/2$ and $h_B=-U/2$");
    after(m,"Closed cells share endpoints");
    after(m,"units of $1/2048$");
    after(m,"$w_0>0.2126,0.1286$");
    const char *part[]={"First static range and kinetic & $","Mixed & $","Second static range and both upper estimates & $"};
    for (int j=0;j<3;++j) {
        int *z=spec.mesh[j];
        check(sscanf(after(m,part[j]),"%d,%d$ & %d & %d",z,z+1,z+2,z+3)==4,"D grid");
        check(z[0]==cfg[j].da && z[1]==cfg[j].db,"D configuration");
    }
    free(m);
}
static void quad_inputs(void) {
    char *m=load(QUAD "/paper/main.tex"), *o=load(QUAD "/paper/orbits.tex");
    hypothesis(m,o,0);
    const char *th=after(m,"For $k=3/2$ and $2$, equation \\eqref{sys} has only the zero solution for every real $\\omega>0$ in degree $2$ and in every degree $\\ell\\ge");
    int n,d,u,v;
    check(sscanf(th,"%d\\,%d$. For every $\\ell\\ge3$ this also holds when $\\omega\\ge%d",&n,&d,&spec.cone)==3,"Q hypotheses");
    check(n==524&&d==288&&spec.cone==54,"Q degree conventions");
    spec.large=n*1000+d;
    const char *rows=after(m,"Range & Estimate & Cells");
    check(sscanf(after(rows,"$(0,"),"%d/%d]$ & Slow harmonic and static comparison & %d",&n,&d,&spec.qnum[0])==3,"Q slow");
    spec.quad[1]=ticks(n,d);
    check(sscanf(after(rows,"$[3/16,"),"%d/%d]$ & Static comparison with traces & %d",&n,&d,&spec.qnum[1])==3,"Q trace");
    spec.quad[2]=ticks(n,d);
    check(sscanf(after(rows,"$[9/8,"),"%d]$ & Kinetic comparison & %d",&u,&spec.qnum[2])==2,"Q kinetic");
    spec.quad[3]=ticks(u,1);
    check(sscanf(after(rows,"$[2,"),"%d]$ & Integration in frequency & %d",&v,&spec.qnum[3])==2,"Q far");
    spec.quad[4]=ticks(v,1);
    after(rows,"$[64,\\infty)$ & Periodic integral");
    after(m,"1/8<\\Om\\le 2/\\sqrt3");
    char *a=load(QUAD "/paper/appendix.tex"), *f=load(QUAD "/paper/finite.tex");
    after(a,"$i/4096$ through radius ten"); after(a,"Clip the upper corner by $a\\le b$");
    after(f,"two widths in radial knots are $64,32$");
    after(f,"$468$ and $625$ diagonal panels");
    char *c=load(QUAD "/paper/infinite.tex"), *g=load(QUAD "/paper/degree.tex");
    after(c,"$\\omega\\ge54\\ell$");
    after(g,"Assume $\\ell\\ge2^{19}$, $0<\\omega\\le54\\ell$");
    after(g,"Partition $[0,1]$ in $h$ into 256 equal intervals");
    check(sscanf(after(g,"Above $("),"%d/%d)\\ell$ the test",&n,&d)==2,"degree split");
    spec.split=ticks(n,d); after(g,"Below or at this split");
    free(c);free(g);free(a);free(f);free(m);free(o);
}
static void high_inputs(void) {
    char *m=load(HIGH "/paper/main.tex"), *o=load(HIGH "/paper/orbits.tex");
    hypothesis(m,o,0);
    after(m,"For $k=3/2$ and $2$, every real $\\omega>0$ and every $\\ell\\ge3$");
    char *f=load(HIGH "/paper/forms.tex"), *a=load(HIGH "/paper/intervals.tex"), *r=load(HIGH "/paper/rays.tex");
    after(f,"For a closed band $[u,v]$, $u\\ge0$, take only $\\omega>0$");
    after(f,"Finite intervals are subdivided equally");
    int n,d,u;
    check(sscanf(after(f,"3 & $[0,"),"%d/%d]$ &%d",&n,&d,&spec.hnum[0])==3,"degree 3 bands");
    spec.high[0]=ticks(n,d);
    check(sscanf(after(f,"4 to 10 & $[0,"),"%d]$ &%d",&u,&spec.hnum[1])==2,"degree 4-10 bands");
    spec.high[1]=ticks(u,1);
    after(f,"3 & $[3/4,\\infty)$ &1"); after(f,"4 to 10 & $[2,\\infty)$ &1");
    after(f,"$\\ge 11$ & $(0,\\infty)$ &1");
    after(r,"m_{j_0}&0&0&0&0&1&1&1&2&2&2&3");
    after(r,"$n/j\\ge-19/64$");
    after(a,"$i/4096$ through radius ten");
    after(a,"Clip the upper corner by $a\\le b$");
    after(a,"$32/4096$, with 468 strips and 221827 boxes");
    after(a,"and 625 strips and 401878 boxes");
    check(sscanf(after(a,"Take cells of length $8/4096$ in $r$ through the upper endpoint of $R$, numbering "),
          "%d and %d",spec.fine,spec.fine+1)==2,"coarea radius");
    free(m);free(o);free(f);free(a);free(r);
}

/* Guard the correspondence to the pinned source. These lexical tests
   complement the explicit source argument in the report. */
static void sources(void) {
    const char *g[]={DIP "/verify/geometry.h",QUAD "/verify/geometry.h",HIGH "/verify/geometry.h"};
    for (int k=0;k<3;++k) {
        char *s=load(g[k]);
        after(s,"RGRID=4096, SN=65536"); after(s,"I bound(a.p.d.l,b.p.d.h)");
        after(s,"return meet((b.p.w-a.p.w)/h,bound)");
        after(s,"Ends bot(i,j),top(min(i1,j1),j1)");
        after(s,"ah=double(min(i1,j1))/RGRID"); after(s,"bh=double(j1)/RGRID");
        after(s,"h=-interp(bot.m,top.m)*.5;");
        const char *t=after(s,"void knots(){");
        t=after(t,"for(int i=0;i<=NT;i++){");
        t=after(t,"I t=trig.at(i*(SN/NT));");
        t=after(t,"ts.push_back(i==0?I(0):i==NT?I(1):unit(t*t));");
        t=after(t,"for(int z=0;z<NT;z++){");
        t=after(t,"I t=ts[z],u=ts[z+1];");
        t=after(t,"for(int z=0;z<PN;z++){");
        after(t,"I t=ts[z*(NT/PN)],u=ts[(z+1)*(NT/PN)];");
        free(s);
    }
    const char *src[]={DIP "/verify/positive.cpp",DIP "/verify/middle.cpp",DIP "/verify/moment.cpp",
        DIP "/verify/far.cpp",DIP "/verify/infinite.cpp",QUAD "/verify/infinite.cpp",
        QUAD "/verify/ordinary.cpp",QUAD "/verify/far.cpp",QUAD "/verify/slow.cpp",
        QUAD "/verify/degree.cpp",HIGH "/verify/mesh.h"};
    for (int k=0;k<11;++k) {
        char *s=load(src[k]);
        int by_j=k==4||k==5||k==9||k==10;
        after(s,k==10?"for(int j=a;j<R.h*RGRID;j+=DB)":by_j?"for(int j=i;j<R.h*RGRID;j+=DB)":"for(int b=i;b<R.h*RGRID;b+=DB)");
        after(s,k==10?"Geom o(a,j,a+DA,j+DB,NT)":k==9?"Geom o(i,j,i+DA,j+DB,64)":
            by_j?"Geom o(i,j,i+DA,j+DB,32)":k==8?"Geom o(i,b,i+DA,b+DB,128)":"Geom o(i,b,i+DA,b+DB,32)");
        after(s,"if(o.h.h<0)break;");
        if (k<=5 || k==7 || k==10) after(s,"int(C.h*RGRID/DA)+1");
        if (k<=4) {
            after(s,"int i=next++;");
            after(s,k==2?"rows[i]=strip(i*DA)":k==3?"rows[i]=calc(i*DA)":"rows[i]=solve(i*DA)");
        }
        if (k==4 || k==5) after(s,"DA=DB=64;NT=128;");
        if (k==3 || k==7) {
            after(s,k==3?"for(int f=2*d;f<24*d;)":"for(int f=2*d;f<64*d;)");
            after(s,"f+max(1,f/96)");
        }
        if (k==5 || k==6 || k==9) after(s,"run(N,solve)");
        if (k==7) after(s,"run(N,calc)");
        if (k==8) after(s,"run(N,fillrow)");
        if (k==9) {
            after(s,"constexpr int bins=256;");
            after(s,"for(int t=0;t<bins;t++)if(o.h.h>=double(t)/bins&&o.h.l<=double(t+1)/bins)");
            after(s,"out.ch[t]=max(out.ch[t],x.h);");
        }
        if (k==10) {
            after(s,"constexpr int HN=512;");
            after(s,"il=max(0,int(max(0.,hl)*HN));ir=min(HN-1,int(h*HN));need(il<=ir,\"h\");");
            after(s,"for(int i=t.il;i<=t.ir;i++)envelope[i]=max(envelope[i],t.prices[p].N);");
            after(s,"plans[]={{0,19},{1,0},{2,0},{3,0},{4,1},{5,1},{6,1},{7,2},{8,2},{9,2},{10,3}}");
            after(s,"workers(nr,"); after(s,"int a=i*DA;");
            after(s,"rows[i].emplace_back(o);");
        }
        free(s);
    }
    char *s=load(QUAD "/verify/orbital.h");
    after(s,"int(C.h*RGRID/DA)+1"); after(s,"rows[i]=calc(i*DA)");
    after(s,"return m/3+m%3;"); after(s,"return 2-2*(m%3);"); free(s);
    s=load(HIGH "/verify/local.h");
    after(s,"constexpr int SECT=32;");
    after(s,"int lo=max(0,int(t.l*SECT)),hi=min(SECT-1,int(t.h*SECT));");
    after(s,"for(int q=lo;q<=hi;q++)local[q].take(item);"); free(s);
    s=load(HIGH "/verify/bands.cpp");
    after(s,"DA=DB=32;NT=256;"); after(s,"int ff=mode==3?256:16;");
    after(s,"double end=mode==3?.75:2.;");
    after(s,"for(int t=0;t<end*ff;t++)bands.push_back({double(t)/ff,double(t+1)/ff,co,cn})");
    after(s,"bands.push_back({end,-1"); after(s,"if(mode==11)bands.push_back({0,-1");
    after(s,"for(int i=idx;i<nr;i+=jobs)for(auto& t:rows[i])");
    after(s,"for(int q=0;q<NW;q++)"); after(s,"run(nr,-1,11,out);");
    after(s,"for(int j:{1,3})run(nr,j,3,out);"); after(s,"for(int j=0;j<=10;j++)run(nr,j,4,out);");
    after(s,"for(int id=int(a*RGRID/dr);id<n&&id*dr<h*RGRID;id++)");
    after(s,"for(int n=m+1;n<j;n++)"); after(s,"if(tail)need(nu.h<=w.left,");
    free(s);
}

void parameters(void) {
    dip_inputs(); quad_inputs(); high_inputs(); sources();
    check(spec.large==(1<<19) && spec.split==ticks(6,5) && spec.cone==54,"cone");
    check(spec.quad[1]==ticks(3,16)&&spec.quad[2]==ticks(9,8)&&spec.quad[3]==2*UNIT&&spec.quad[4]==64*UNIT,"Q joins");
    for (int k=0;k<2;++k) {
        check(spec.dip[k][3]==ticks(9,16)&&spec.dip[k][4]==2*UNIT&&spec.dip[k][5]==24*UNIT,"D joins");
        check(spec.high[k]==(k?2*UNIT:ticks(3,4)) && spec.hnum[k]==(k?32:192),"H joins");
    }
    puts("TeX domains: k=3/2,2 h=-E lambda=L^2 0<=a<=C a<=b<=R W[X,B]<=0 omega>0");
    puts("degrees: D=1 Q=2 plus ell>=3 omega>=54ell and ell>=524288 H=3..10,>=11");
}
