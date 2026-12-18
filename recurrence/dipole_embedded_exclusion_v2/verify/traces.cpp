#include "basis.h"
struct Trace{
    Vec mid=Vec(N),rad=Vec(N);
    void put(int k,I v){
        double c=(v.l+v.h)/2;
        mid[k-1]=c;rad[k-1]=hi(max(c-v.l,v.h-c));
    }
};
int maxb(int i){
    int l=i,h=10*RGRID;
    while(l+1<h){
        int z=(l+h)/2;
        if(Ends(i,z).m.h<0)l=z;else h=z;
    }return l;
}
I orbit(int i,int b,int n,int j){
    Ends e(i,b);
    need(e.m.h<0,"trace energy");
    I d=e.D0(),ab=I(double(i)/RGRID)*(double(b)/RGRID),tot=0,p=0;
    I den=root(d);
    int stride=1;
    Point x(e,ts[0],d);
    for(int l=stride;l<=NT;l+=stride){
        Point y(e,ts[l],d);
        I g=interp(x.g,y.g);
        tot=tot+g;
        p=p+interp(y.f,x.f)*g*g/(1+g*den);
        x=y;
    }
    return (n+j*(.5+ab*p/(2*(NT/stride))))*(2*(NT/stride))/tot;
}
void resonance(vector<Trace>&rows,int i,int b,int n,int j,I om){
    if(!(b>i&&orbit(i,i,n,j).l>om.h&&orbit(i,b,n,j).h<om.l))return;
    int l=i,h=b;
    while(l+1<h){
        int z=(l+h)/2;
        if(orbit(i,z,n,j).l>om.h)l=z;else h=z;
    }
    int q=l;h=b;
    while(q+1<h){
        int z=(q+h)/2;
        if(orbit(i,z,n,j).h<om.l)h=z;else q=z;
    }
    Geom o(i,l,i,h,32);
    auto ang=angles(o);
    Wave g(o,ang,prepare(o,ang),n,j);
    need(g.mi>0&&g.z.size()&&o.h.l>0,"trace points");
    Trace y;
    for(int k=g.mi;k<=N;k++){
        if(k<g.ma){
            auto &d=g.z[k-g.mi];y.mid[k-1]=d.c;y.rad[k-1]=d.r;
        }else y.put(k,g.fr*invs[k]);
    }
    rows.push_back(std::move(y));
}
I Apoint(int i){Data a=tab.at(i);I s=sq(double(i)/RGRID);return (a.d-a.w/s)/s;}
bool circle(vector<Trace>& rows,I om){
    int s=RGRID/dr,e=int(C.l*RGRID)-1;
    I w=om*om;
    if(!(Apoint(s).l>w.h&&Apoint(e).h<w.l))return false;
    int l=s,h=e;
    while(l+1<h){int t=(l+h)/2;if(Apoint(t).l>w.h)l=t;else h=t;}
    int p=l;h=e;
    while(p+1<h){int t=(p+h)/2;if(Apoint(t).h<w.l)h=t;else p=t;}
    Trace y;
    I r(double(l)/RGRID,double(h)/RGRID);
    for(int k=l/(RGRID/dr);k<=N;k++)y.put(k,invs[k]*I(k*(RGRID/dr)>=h?r.l:0.,r.h));
    rows.push_back(std::move(y));return true;
}
double dot(const Vec&x,const Vec&y){double s=0;for(size_t j=0;j<x.size();j++)s+=x[j]*y[j];return s;}
Mat make(int m,int n){return Mat(m,Vec(n));}
// The next two routines propose coefficients and rotations only.
Mat regress(const vector<Trace>& Z,double lambda){
    int L=Z.size();Mat A=make(L,L),v=make(D,L);
    for(int i=0;i<L;i++){
        for(int j=0;j<=i;j++){
            double d=dot(Z[i].mid,Z[j].mid);
            if(i==j)d+=lambda*dot(Z[i].rad,Z[i].rad)+1e-9;
            for(int k=0;k<j;k++)d-=A[i][k]*A[j][k];
            A[i][j]=i==j?sqrt(d):d/A[j][j];
        }
    }
    for(int k=0;k<D;k++){
        auto& b=v[k];
        for(int i=0;i<L;i++){
            b[i]=k<7?dot(Z[i].mid,U[k]):0;
            for(int j=0;j<i;j++)b[i]-=b[j]*A[i][j];
            b[i]/=A[i][i];
        }
        for(int i=L-1;i>=0;i--){
            for(int j=i+1;j<L;j++)b[i]-=b[j]*A[j][i];
            b[i]/=A[i][i];
        }
    }return v;
}
Mat rotatebasis(const vector<Trace>&Z,const Mat&b){
    Mat x=U,G=make(D,D),O=make(D,D);
    for(int i=0;i<D;i++){
        for(size_t j=0;j<Z.size();j++)
            for(int k=0;k<N;k++)x[i][k]-=b[i][j]*Z[j].mid[k];
        O[i][i]=1;
        for(int j=0;j<=i;j++)G[i][j]=G[j][i]=dot(x[i],x[j]);
    }
    for(int q=0;q<8;q++)for(int i=0;i<D;i++)for(int j=0;j<i;j++){
        if(abs(G[i][j])<1e-14)continue;
        double phi=atan2(2*G[i][j],G[i][i]-G[j][j])*.5,c=cos(phi),s=sin(phi);
        auto rot=[&](double& a,double&b){double t=a*c+b*s;b=b*c-a*s;a=t;};
        for(int k=0;k<D;k++){rot(O[i][k],O[j][k]);rot(G[i][k],G[j][k]);}
        for(int k=0;k<D;k++)rot(G[k][i],G[k][j]);
    }return O;
}
double bound(const vector<Trace>&Z,double lambda){
    Mat b=regress(Z,lambda);
    Mat Q=rotatebasis(Z,b);
    vector<vector<I>> X(D,vector<I>(N));
    double loss=0;
    for(int i=0;i<D;i++){
        double r=0;
        for(int j=0;j<D;j++){
            I u=(i==j?-1:0);
            for(int k=0;k<D;k++)u=u+I(Q[k][i])*Q[k][j];
            r=add(r,mag(u));
        }
        loss=max(loss,r);
        for(int j=0;j<D;j++){
            I coef=Q[i][j];
            for(int k=0;k<N;k++)X[i][k]=X[i][k]+coef*U[j][k];
        }
        for(size_t s=0;s<Z.size();s++){
            double c=0;
            for(int j=0;j<D;j++)c+=Q[i][j]*b[j][s];
            need(abs(c)<1e5,"rotation");
            if(c==0)continue;
            auto &w=Z[s];
            for(int k=0;k<N;k++)X[i][k]=X[i][k]-c*(I(w.mid[k])+I(-w.rad[k],w.rad[k]));
        }
    }
    need(loss<.00001,"orthogonality");
    Mat G=make(D,D);
    for(int i=0;i<D;i++)for(int j=0;j<=i;j++){
        I z=0;
        for(int k=0;k<N;k++)z=z+X[i][k]*X[j][k];
        G[i][j]=G[j][i]=mag(z);
    }
    Vec w(D,1),v(D);
    for(int it=0;it<20;it++){
        for(int j=0;j<D;j++)v[j]=dot(G[j],w)+1e-18;
        double m=*max_element(v.begin(),v.end());
        for(int j=0;j<D;j++)w[j]=v[j]/m;
    }
    double up=0;
    for(int i=0;i<D;i++){
        need(w[i]>0&&w[i]<=2,"weight");
        double z=0;for(int j=0;j<D;j++)z=add(z,mul(w[j],G[i][j]));
        up=max(up,divu(z,w[i]));
    }
    return add(err,divu(up,lo(1-loss)));
}
struct Case{int t,count,circ;double sta;};
vector<int> ids,caps;
Case solve(int t){
    I om(double(t)/FF,double(t+1)/FF);
    vector<Trace> r;
    for(size_t k=0;k<ids.size();k++){
        int i=ids[k],b=caps[k];
        for(int m=0;m<4;m++)
            resonance(r,i,b,(m+1)/2,(m%2?-1:1),om);
    }
    int c=circle(r,om);
    need(r.size()>1,"traces");
    double a=bound(r,10);
    if(a>.24)a=min(a,bound(r,100));
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"floating exception");
    return {t,int(r.size()),c,a};
}
int main(int argc,char**argv){
    need(argc==12,"usage traces key bits table basis NT hz begin end step threads out");
    key=stoi(argv[1]);bits=stoi(argv[2]);NT=stoi(argv[5]);FF=stoi(argv[6]);LL=stoi(argv[7]);HH=stoi(argv[8]);step=stoi(argv[9]);NWORK=stoi(argv[10]);
    need((bits==160||bits==224)&&(key==150||key==200)&&FF>0&&HH>LL&&NWORK>0&&NWORK<=12&&fegetround()==FE_TONEAREST&&NT>0&&NT%32==0&&SN%NT==0&&step>0,"settings");
    read_table(argv[3]);knots();basis(argv[4]);nr=4;
    for(int i=step;double(i)/RGRID<C.l;i+=step){
        need(i%(RGRID/dr)==0,"radial mesh");
        ids.push_back(i);caps.push_back(maxb(i));
    }
    vector<Case> rows(HH-LL);
    atomic<int> next(LL);
    auto task=[&](){feclearexcept(FE_ALL_EXCEPT);while(true){int i=next++;if(i>=HH)return;rows[i-LL]=solve(i);}};
    vector<thread> pool;
    for(int j=0;j<NWORK;j++)pool.emplace_back(task);
    for(auto&t:pool)t.join();
    need(next==HH+NWORK,"worker completion");
    ofstream out(argv[11]);
    out<<key<<' '<<bits<<' '<<NT<<' '<<dr<<' '<<D<<' '<<N<<' '<<FF<<' '<<LL<<' '<<HH<<' '<<step<<' '<<(long long)ceil(hi(err*0x1p36))<<'\n';
    for(auto&r:rows){
        need(r.sta>0&&r.sta<50,"computed bound");
        out<<r.t<<' '<<r.count<<' '<<r.circ<<' '<<(long long)ceil(hi(r.sta*0x1p36))<<'\n';
        printf("w=%.7g count=%d static=%.8g\n",double(r.t)/FF,r.count,r.sta);
    }
    out.close();need(bool(out),"output");
    need(!fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO),"final arithmetic");
}
