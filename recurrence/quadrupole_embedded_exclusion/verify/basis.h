#include "orbital.h"
using Vec=vector<double>;
using Mat=vector<Vec>;
int N,D,FF,LL,HH,step;
Mat U;
double err;
vector<I> J;
vector<I> invs;
void basis(const char* path){
    ifstream f(path,ios::binary);
    auto input=[&](auto&x){f.read((char*)&x,sizeof(x));need(bool(f),"basis file");};
    int a,b;
    input(a);input(b);input(N);input(D);input(dr);
    need(a==key&&b==bits&&dr==128&&D==16&&N>0&&N<10*dr,"basis header");
    need(R.l>double(N)/dr&&R.h<double(N+1)/dr,"extension");
    invs.push_back(0);
    for(int i=1;i<=N;i++)
        invs.push_back(root(tailmass(double(i)/dr)-(i==N?I(0):tailmass(double(i+1)/dr))));
    J.resize(N+2);
    for(auto& x:J){input(x);need(x.l<=x.h&&isfinite(x.l)&&isfinite(x.h),"moment");}
    U.assign(D,Vec(N));
    for(int i=0;i<N;i++)for(int j=0;j<D;j++){input(U[j][i]);need(abs(U[j][i])<1,"basis range");}
    need(f.peek()==EOF,"trailing basis");
    double hs=(I(8)/(I(245)*dr*dr*dr*dr)).h;
    for(int i=0;i<N;i++){
        I A=interp(J[i+1],J[i+2])*invs[i+1];
        for(int l=i;l<N;l++){
            I r=A*invs[l+1];
            for(int j=0;j<D;j++)r=r-I(U[j][i])*U[j][l];
            hs=add(hs,(i==l?1:2)*square(mag(r)));
        }
    }
    err=hi(sqrt(hs));
    printf("basis residual %.9g\n",err);
    need(err<.07,"basis residual");
}
