// Rational lower sum and a separate upper bound on ALL radial periods.
// Unit Q^{-1}, except a,b in units 1/H and p indices j=0,...,N.
// Only the initial guess for an integer square root uses floating point.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
using namespace std;
using I = long long;
using W = __int128;
constexpr I Q=10000000000LL, H=2000, N=192, J=50000;
constexpr W cube=W(Q)*Q*Q;
struct Ball { I l,u; };
istream& operator>>(istream& s, Ball& b){ return s>>b.l>>b.u; }
struct Row { Ball A,D,h; } row[30*H+1];
I p[N+1],sn[J/2+1],normHi,wtLo,wt[28];
Ball piB;
I down(W n, W d){ assert(d>0); W q=n/d-(n<0 && n%d!=0); assert(-100000*Q<q && q<100000*Q);return I(q); }
I up(W n,W d){return -down(-n,d);}
I mul(I a,I b){return down(W(a)*b,Q);}
I invsqrt(I c){
    assert(c>=Q/1000 && c<=Q);
    I r=I(Q*sqrt(double(Q)/c));
    assert(r>0 && r<40*Q);
    auto valid=[&](I k){return W(k)*k*c<=cube;};
    while(!valid(r)) --r;
    while(valid(r+1)) ++r;
    return r;
}
Ball lerp(Ball x,Ball y,I f){
    return {down(W(Q-f)*x.l+W(f)*y.l,Q),up(W(Q-f)*x.u+W(f)*y.u,Q)};
}
Ball slope(I a,I b){
    if(a==b) return row[a].D;
    return {down(W(H)*(row[b].A.l-row[a].A.u),b-a),
              up(W(H)*(row[b].A.u-row[a].A.l),b-a)};
}
// C at angular nodes. A and h have |second derivative| <= 1.
// Chord interpolation error <= 1/(8 H^2), p error <= 1/Q.
// Each of the two arguments of the subtraction moves by at most 60/Q.
struct Orbit {
    I dtlo[N],dthi[N],drop[N],left,right;
    Orbit(I a,I b){
        I d=b-a; assert(d>=H && a>=0 && b<=29*H);
        auto s=slope(a,b);
        I prev=0;
        for(I j=0;j<=N;j++){
            I x=a+d*p[j]/Q, f=d*p[j]%Q;
            auto h=lerp(row[x].h,row[x+1].h,f);
            if(j) drop[j-1]=max(I(0),prev-h.u-2*400);
            prev=h.l;
            I L,U;
            if(!j || j==N){
                Ball r=j==0? Ball{row[a].D.l-s.u,row[a].D.u-s.l}
                            : Ball{s.l-row[b].D.u,s.u-row[b].D.l};
                L=down(W(H)*r.l,d); U=up(W(H)*r.u,d);
                if(!j) left=L; else right=L;
            }else{
                auto z=lerp(row[x].A,row[x+1].A,f);
                auto line=lerp(row[a].A,row[b].A,p[j]);
                I l=z.l-line.u-450, u=z.u-line.l+450;
                // form d^2/H^2 * p*(1-p) in units Q^{-1} first
                I dl=down(W(d)*d*p[j]*(Q-p[j]-1),W(H)*H*Q);
                I du=up(W(d)*d*(p[j]+1)*(Q-p[j]),W(H)*H*Q);
                assert(l>0 && dl>0);
                L=down(W(l)*Q,du); U=up(W(u)*Q,dl);
            }
            if(j<N) dtlo[j]=invsqrt(U);
            if(j>0) dthi[j-1]=invsqrt(L)+1;
        }
    }
    I upper() const{
        I hi=0;
        for(I x:dthi) hi+=x;
        return up(W(piB.u)*hi,N*Q);
    }
};
int main(int argc,char**argv){
    I q,h,n,j; cin>>q>>h>>n>>j;
    assert(q==Q && h==H && n==N && j==J);
    for(auto &r:row) cin>>r.A>>r.D>>r.h;
    for(I&x:p) cin>>x;
    for(I&x:sn) cin>>x;
    cin>>normHi>>wtLo>>piB;
    for(auto &x:wt) cin>>x;
    assert(cin && row[28*H].A.l>0 && row[29*H].A.u<0 && row[9*H].D.u<0);
    const I target=argc==1?2000:atoll(argv[1]); // also used to test weaker bounds
    assert(target>=1900 && target<=3000);
    constexpr I frontier=10; // 1/200
    I top=0,count=0;
    for(I a=0;a<9*H;a+=frontier){
        // Discard a b strip only if even its lower corner has negative slope.
        I b=29*H-frontier;
        while(b>a && slope(a,b).u<0) b-=frontier;
        I t;
        if(b-a<H){
            // -A'' decreasing, lower bound by derivative drop to the right
            I x=b+frontier;
            assert(x+H<=30*H);
            I cm=(row[x].D.l-row[x+H].D.u)/2;
            assert(cm>0);
            t=up(W(piB.u)*(invsqrt(cm)+1),Q);
        }else t=Orbit(a+frontier,b+frontier).upper();
        top=max(top,t);
    }
    cout<<"period ceiling x 1e10 = "<<top<<"   test period x 100 = "<<target<<endl;
    if(top>=target*Q/100) {cout<<"FAIL period comparison\n";return 2;}
    constexpr I step=50; // 1/40
    I sum=0;
    for(I a=0;a<9*H;a+=step){
        for(I b=a+H;b<29*H;b+=step){
            if(slope(a+step,b+step).l<200) break; // binding >= 10^-8
            I m=0, r=slope(a+step,b+step).l;
            while(r*(1LL<<m)<2*Q) {++m;assert(m<28);}
            Orbit lo(a,b),hi(a+step,b+step);
            I total=0,area=0,upper=0;
            for(I x:lo.dtlo)total+=x;
            for(I x:hi.dthi)upper+=x;
            I prefix=0;
            for(I i=0;i<N;i++){
                I index=min(J*prefix/upper,J*(N-1-i)/N);
                assert(index>=0 && index<=J/2);
                area+=mul(hi.drop[i],sn[index]);
                prefix+=lo.dtlo[i];
            }
            I coef=down(W(area)*Q,piB.u);
            coef=down(W(coef)*(b-a-step),b-a);
            I jac=down(W(mul(hi.left,hi.right))*(b-a-step),2*H);
            I T=down(W(piB.l)*total,N*Q);
            assert(T>0 && T<target*Q/100 && coef>=0 && jac>0);
            I den=Q-down(W(T)*T*10000,W(Q)*target*target);
            I term=down(W(2*mul(coef,coef))*Q,den);
            I part=mul(mul(mul(term,jac),T),wt[m]);
            assert(part>=0 && part<100*Q);
            sum+=part; count++;
        }
    }
    I lower=down(W(sum)*step*step,H*H);
    cout<<"included cells = "<<count<<"   response lower x 1e10 = "<<lower
        <<"   norm squared upper x 1e10 = "<<normHi<<endl;
    if(lower<=normHi){cout<<"FAIL lower sum\n";return 3;}
    cout<<"PASS strict gap witness\n";
}
