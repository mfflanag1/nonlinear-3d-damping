/* Binary64 wave diagnostic only. No interval claims.
 * Storage uses eta>0 in the local cylinder variables.
 */
#include <stddef.h>
#include <stdint.h>
#define PI 3.141592653589793238462643383279502884
#include <complex.h>
#include <string.h>

#define MAXFFT 512
typedef double complex Z;
typedef struct {
    int n;
    int reverse[MAXFFT];
    Z root[MAXFFT];
} plan;

static double sq(Z z) {return creal(z)*creal(z)+cimag(z)*cimag(z);}

static void setup(plan *p,int n,const Z *roots){
    p->n=n;
    for(int i=0;i<n;i++){
        p->root[i]=roots[i];
        int k=0;
        for(int v=1;v<n;v*=2) k=k*2+!!(i&v);
        p->reverse[i]=k;
    }
}

/* Positive-angle sign, unnormalized; input copied in bit-reverse order. */
static inline void fft(const plan *p,Z *a,int sign){
    int n=p->n;
    for(int m=1;m<n;m*=2){
        int stride=n/(2*m);
        for(int j=0;j<n;j+=2*m){
            for(int k=0;k<m;k++){
                Z x=a[j+k],y=a[j+m+k];
                Z z=sign==1?p->root[stride*k]:conj(p->root[stride*k]);
                Z t=z*y;
                a[j+k]=x+t;
                a[j+m+k]=x-t;
            }
        }
    }
}

void kick(int labels, int slots, int n,
          const Z *roots, const Z *initial, Z *a, double *nyquist){
    plan p;
    setup(&p,n,roots);
    Z step[MAXFFT],phase[MAXFFT],temp[MAXFFT],b[MAXFFT];
    for (int r=0;r<labels;r++){
        double removed = 0;
        for (int i=0;i<n;i++){
            phase[i]=initial[r*n+i];
            step[i]=phase[i]*phase[i];
        }
        for(int k=0;k<slots;k++){
            Z *row=a+((ptrdiff_t)r*slots+k)*n;
            for(int j=0;j<n;j++) temp[j]=row[p.reverse[j]];
            fft(&p,temp,1);
            for(int j=0;j<n;j++){
                b[p.reverse[j]]=temp[j]*phase[j];
                phase[j]*=step[j];
            }
            fft(&p,b,-1);
            for(int j=0;j<n;j++) row[j]=b[j]/n;
            removed+=sq(row[n/2]);
            row[n/2]=0;
        }
        nyquist[r]=removed;
    }
}

void stream(int labels, int slots, int n, int maxq,
            const Z *q, const Z *a, Z *b, double *edge){
    for(int r=0;r<labels;r++){
        const Z *x=a+(ptrdiff_t)r*slots*n;
        Z *y=b+(ptrdiff_t)r*slots*n;
        double lost=0;
        for(int m=1;m<n/2;m++){
            Z jump= m<=maxq ? 2*PI*I*q[(m-1)*labels+r] : 0.;
            for(int k=0;k<m;k++){
                y[k*n+n-m]=conj(x[(m-1-k)*n+m]-jump);
                y[(slots-1-k)*n+m]=0;
                lost+=sq(x[(slots-1-k)*n+n-m]);
            }
        }
        for(int k=0;k<slots;k++){
            int lo=k<n/2?k:n/2-1;
            int hi=slots-1-k<n/2?slots-1-k:n/2-1;
            y[k*n]=x[k*n];
            for(int m=1;m<=hi;m++) y[k*n+m]=x[(k+m)*n+m];
            for(int m=1;m<=lo;m++) y[k*n+n-m]=x[(k-m)*n+n-m];
            y[k*n+n/2]=0;
        }
        edge[r]=lost;
    }
}
