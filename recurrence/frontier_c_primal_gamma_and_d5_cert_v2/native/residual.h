/* Coefficients in energy and squared angular momentum at one radial node. */
#include "pencil.h"
static B pv[32],pcurve[PL],um,ud;
static int no,ne,nl;
static void ax(B b,B a,B c){for(int j=0;j<no;j++)madd(b+j,a+j,c);}
static void unitvec(B b,B a){for(int j=0;j<no;j++)arb_set(b+j,a+j);}
static void affine(B b,B a,B s,B t,int row){
    int m=used;B v=half(t);
    for(int j=0;j<nl;j++)for(int i=0;i<ne;i++){
        int k=j*ne+i,r=row?j:i,n=row?nl:ne,p=row?ne:1;
        if(s)madd(b+k,a+k,s);
        if(r+1<n)madd(b+k+p,a+k,r?v:t);
        if(r)madd(b+k-p,a+k,v);
    }
    used=m;
}
static void energy_d(B b,B a){
    for(int i=0;i<no;i+=ne){
        for(int j=ne-2;j>=0;j--){
            arb_mul_si(b+i+j,a+i+j+1,2*(j+1),BITS);
            if(j+2<ne)arb_add(b+i+j,b+i+j,b+i+j+2,BITS);
        }
        arb_mul_2exp_si(b+i,b+i,-1);
    }
}
static void unscale(B b,B a){if(pole)ax(b,a,one);else affine(b,a,mu,du,0);}
static void scaled(B b,B a){if(pole)affine(b,a,mu,du,0);else affine(b,a,um,ud,0);}
static void diffu(B b,B a,B t,B v){
    energy_d(t,a);
    if(pole){ax(b,t,integer(10));return;}
    unscale(v,t);
    affine(b,v,neg(divide(times(Su,mu),du)),neg(Su),0);
}
static void opr(B b,B a,B as,B ass,Pt *r,int h){
    B t=pv[20],v=pv[21],s=r->s;
    ax(t,a,minus(plus(r->q,r->rho),scale(h?4:1,bet)));
    ax(t,as,scale(-6,minus(scale(2,r->y),times(s,r->q))));
    ax(t,ass,scale(-8,times(s,r->y)));
    affine(t,ass,scale(4,lm),scale(4,lm),1);
    ax(v,as,integer(12));ax(v,ass,scale(8,s));
    unscale(b,t);scaled(b,v);
    _arb_vec_zero(t,no);_arb_vec_zero(v,no);
}
static B sumabs(B a){
    B b=integer(0);int m=used;
    for(int j=0;j<no;j++){
        if(!arb_is_zero(a+j))addto(b,absb(a+j));used=m;
    }
    return b;
}
static void coeffs(B a,Pt *r,int i){
    for(int j=0;j<N;j++){
        arb_set(pv[24]+j,r->t[j]);arb_set(pv[25]+j,r->v[j]);arb_set(pv[26]+j,r->a[j]);
    }
    for(int j=0;j<NZ;j++)for(int k=0;k<NU;k++)for(int h=0;h<3;h++)
        arb_dot(pv[i+h]+ne*j+k,NULL,0,pv[24+h],1,at(a,j,k),1,N,BITS);
}
static void sample(B x,int all){
    int start=used;
    Pt p;point(&p,x);
    for(int i=0;i<32;i++)_arb_vec_zero(pv[i],no);
    coeffs(Z,&p,0);
    B a=pv[0],b=pv[1],au=pv[6],bu=pv[7],ef=pv[8],ev=pv[9];
    diffu(au,a,pv[10],pv[11]);diffu(bu,b,pv[12],pv[13]);
    opr(ef,a,b,pv[2],&p,0);
    B s=p.s,v=scale(2,p.y),t=minus(v,times(s,p.q)),g=times(s,v);
    if(pole)arb_sub(ef,ef,p.h,BITS);else{arb_submul(ef,p.h,mu,BITS);arb_submul(ef+1,p.h,du,BITS);}
    note(0,sumabs(ef));
    energy_d(pv[14],ef);note(8,sumabs(pv[14]));
    note(1,sumabs(au));note(2,sumabs(bu));
    for(int i=0;i<3;i++)note(3+i,sumabs(pv[i]));
    note(6,p.h);note(7,p.hs);note(28,times(root(s),p.h));
    B targets[NCOL];fieldrows(s,targets);
    B q=pv[16],r=pv[17],f=pv[18],h=pv[19],D=pv[22];
    ax(q,a,neg(plus(times(s,p.hs),scale(3,p.h))));
    ax(q,b,scale(-5,times(s,p.h)));
    ax(q,au,plus(times(g,p.hs),scale(2,times(t,p.h))));
    ax(q,bu,scale(3,times(g,p.h)));
    ax(r,au,neg(p.hs));ax(r,bu,scale(-3,p.h));
    affine(q,r,lm,lm,1);
    ax(f,au,neg(plus(scale(2,times(s,p.hs)),scale(4,p.h))));
    ax(f,bu,scale(-6,times(s,p.h)));
    unscale(h,q);scaled(h,f);
    note(9,sumabs(h));
    for(int j=all?0:NCOL-1;j<NCOL;j++){
        _arb_vec_zero(ev,no);_arb_vec_zero(D,no);
        coeffs(col[j],&p,3);opr(ev,pv[3],pv[4],pv[5],&p,1);
        if(j<NCOL-1){
            if(pole){
                arb_submul(ev+1,targets[j],du,BITS);
                arb_submul(ev,targets[j],mu,BITS);
                for(int k=0;k<PL;k++)madd(ev+k*ne,scale(2,pcurve[k]),targets[j]);
            }else{
                arb_submul(ev,targets[j],mu,BITS);
                arb_submul(ev+1,targets[j],du,BITS);
            }
            D=ev;
        }else if(pole){
            D=pv[22];
            unitvec(D,ev);
            affine(D,h,neg(mu),neg(du),0);
            B F=h;
        for(int j=0;j<=NZ;j++)for(int k=0;k<PL;k++)for(int i=0;i<ne;i++){
            int up=j+k,down=j>k?j-k:k-j;CHECK(up<nl);
            madd(D+up*ne+i,pcurve[k],F+j*ne+i);
            madd(D+down*ne+i,pcurve[k],F+j*ne+i);
        }
    }else{
        D=ev;ax(D,h,integer(-1));
    }
        note(10+j,sumabs(D));
        for(int i=0;i<3;i++)note(25+i,sumabs(pv[3+i]));
        D=pv[22];
    }
    used=start;
}
static void residual(int count){
    ne=NU+5;nl=NZ+(pole?PL:2)+1;no=ne*nl;
    B tmp=_arb_vec_init(no*32);
    for(int i=0;i<32;i++)pv[i]=tmp+i*no;
    um=divide(minus(one,mu),Su);ud=neg(divide(du,Su));
    for(int i=0;i<PL;i++)pcurve[i]=pole?cloneb(eig[i]):zero;

    for(int i=0;i<PL;i++)pcurve[i]=half(pcurve[i]);
    resetmx();
    for(int i=0;i<count;i++){int m=used;sample(cs(i,count),i%3==1);used=m;}
    _arb_vec_clear(tmp,no*32);
}
