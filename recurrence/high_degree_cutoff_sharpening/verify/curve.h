// Extra lower bounds on the two inverse-coordinate curvatures.
// Endpoints use the Lane-Emden data already exported by tables.py.
struct Shape { I A,da,y,J; };
vector<Shape> shapes;
int stride=128,NC,NR;
struct Pair{double f,t;};
vector<vector<Pair>> tiles;

Shape shape(int i){
    Data z=tab.at(i); I p=key==150?I(3):I(3.5),s=sq(double(i)/RGRID);
    I A,da,y,dd,dr;
    if(i<512){
        y=I((1-s/6).l,1);
        I rho=y*y*y*(key==150?I(1):root(y));
        A=rho/3;
        dr=-p*rho*A/(2*y);
        da=dr/5;
        dd=p*(p-1)*rho*A*A/(4*y*y)-p*rho*da/(2*y);
        return {A,da,y,(dd/7+dd)*.5};
    }
    A=(z.d-z.w/s)/s;
    y=-z.w/(2*s);
    I u(max(0.,y.l),max(0.,y.h)),power=u*(key==150?I(1):root(u));
    I rho=power*u*u;
    da=(rho-3*A)/(2*s);
    dr=-p*power*u*A/2;
    dd=p*(p-1)*power*A*A/4-p*power*u*da/2;
    return {A,da,y,((dr-5*da)/(2*s)+dd)*.5};
}
array<I,6> moments(int i,int j){
    Data x=tab[i],y=tab[j];
    I d=sq(double(j)/RGRID)-sq(double(i)/RGRID);
    if(mag(d)<.02){
        I h=range(x.H,y.H),b=-range(x.m,y.m),f=range(shapes[i].J,shapes[j].J);
        return {h,h/2,b/2,b/6,f/3,f/12};
    }
    I u=d.l>0?1/d:-(1/(-d));
    I a=(y.d-x.d)*u,e=(y.w-x.w-x.d*d)*u*u;
    I b=(y.H-a)*u,t=(a-2*e)*u;
    return {a,e,b,t,(-y.m-2*b)*u,(b-3*t)*u};
}
Pair curve(int i,int j,int w){
    auto m=moments(i,j),n=moments(i+w,j+w);
    for(int k=0;k<6;k++)m[k]=range(m[k],n[k]);
    auto [a,e,b,t,f,l]=m;
    I A=range(shapes[j].A,shapes[j+w].A),d=range(shapes[j].da,shapes[j+w].da);
    I y=range(shapes[j].y,shapes[j+w].y);
    I G=(t*a-2*e*b)/(a*a*a);
    I J=(l*a*a-4*t*b*a-2*e*f*a+6*e*b*b)/(a*a*a*a);
    I g=2*root(e)/a;
    I h=(2*d*e/(a*a)+3*A*G-(2*y+range(tab[i].d,tab[i+w].d))*J)*g;
    I k=g*J;
    if(w==1||(h.l>.8*h.h&&h.l>.05&&k.h-k.l<.10))return {h.l,k.l};
    Pair z={99,99};
    for(int x:{i,i+w/2})for(int q:{j,j+w/2}){
        Pair v=curve(x,q,w/2);z.f=min(z.f,v.f);z.t=min(z.t,v.t);
    }
    return z;
}
void setupCurves(){
    for(int i=0;i<=10*RGRID;i++)shapes.push_back(shape(i));
    NC=int(C.h*RGRID/stride)+1; NR=int(R.h*RGRID/stride)+1;
    tiles.resize(NC);

}
void tile(int n){
    tiles[n].resize(NR);
    for(int k=0;k<NR;k++){
        if(2*k>3*(n+1)||2*(k+1)<n)tiles[n][k]={0,-1};
        else tiles[n][k]=curve(n*stride,k*stride,stride);
    }
}
// c is enclosed by the W' mesh. Each side of the centre has half the
// semicircle mass. Use the minimum curvature separately on each side.
Pair bounds(const Geom&o){
    int a=int(o.a*RGRID/stride),b=int(o.bh*RGRID/stride);
    b=min(b,NR-1);
    if(b>2*(a+1))return {0,0};
    int i=a,e=b;
    I slope=-2*o.h;
    while(i<e&&tab[(i+1)*stride].d.h<slope.l)++i;
    while(e>i&&tab[e*stride].d.l>slope.h)--e;
    need(i<NC,"centre");e=min(e,NC-1);
    Pair z{99,99};
    for(int m=i;m<=e;m++){
        Pair x{99,99},y=x;
        for(int q=a;q<=b;q++){
            auto v=tiles[m][q];
            if(q<=m){x.f=min(x.f,v.f);x.t=min(x.t,v.t);}
            if(q>=m){y.f=min(y.f,v.f);y.t=min(y.t,v.t);}
        }
        z.f=min(z.f,lo(lo(x.f+y.f)*.5));
        z.t=min(z.t,lo(lo(x.t+y.t)*.5));
    }
    return z;
}
