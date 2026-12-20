#ifndef ARB_COVERAGE_H
#define ARB_COVERAGE_H
#include <flint/arb.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { PREC=128, NMAX=1280 };
#define check(cond,msg) do { if (!(cond)) { \
    fprintf(stderr, "ERROR %s line %d: %s\n", __FILE__, __LINE__, msg); exit(2); \
} } while (0)
typedef struct {
    arb_ptr w, d;
    arb_t R, C;
    int last, circle;
} Profile;
void integrate(Profile *p, int star);
void dispose(Profile *p);
#define DIP "../dipole_embedded_exclusion_v2"
#define QUAD "../quadrupole_embedded_exclusion"
#define HIGH "../high_degree_cutoff_sharpening"
#define OLD "../independent_arb_orbit_verifier_20261218"
/* Every manuscript grid, 6/5, 10^-12, and 10^-15 divide this lattice. */
#define UNIT INT64_C(1000000000000000)
#define INFTY INT64_MAX
#define STEP (UNIT/128)
#define U36 (INT64_C(1)<<36)
typedef int64_t Tick;
typedef struct {
    Tick lo,hi;
    int openlo,openhi;
} Interval;
typedef struct {
    int star,bits,rows,boxes,diag,n[NMAX+1],fine,coarse;
} Counts;
typedef struct {
    Tick dip[2][6], quad[5], high[2], split;
    int cone, large, qnum[4], hnum[2], dnum[2], fine[2], mesh[3][4];
} Spec;
typedef struct {int da,db,nt,pn;} Config;
extern const Config cfg[10];
extern Spec spec;
extern int plant;
extern const char *work;
extern FILE *certificate;
FILE *input(const char *fmt, ...);
void done(FILE *f);
int64_t val(FILE *f);
void expect(FILE *f, int64_t field);
int integer_end(FILE *f);
Tick ticks(int64_t n, int64_t den);
void gap(const char *why, int i, Tick left, Tick right);
void spectrum(const Interval *v, int n);
void parameters(void);
void orbits(Counts *pop, const Profile *p, int star, int bits);
void dipole(const Counts *pop);
void quadrupole(const Counts *pop);
void high_degree(const Counts *pop);
#endif
