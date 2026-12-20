/* Pass 2 of the audit of proofs/RES_PARITY_CLAUDE.md (row 26c-19b), Section 5.
   Exact depth of decision trees (DT) and parity decision trees (PDT) for the falsified-clause search
   problem of Tseitin formulas (one odd charge at vertex 0) and their XOR lifts, n <= 8 variables.
   Written from scratch in C (pass 1 used a Python solver limited to n <= 6); it decides the row
   "XOR-lifted Tseitin, C4, n = 8", which timed out for the author, and tests the XOR-lift lemma there
   (prediction: PDT <= 3 + 2 = 5).
   State: an affine subspace (PDT) or subcube (DT) of F_2^n as a bitmask of 2^n points (4 x 64 bits).
   solve(A, d) = 1 iff the search problem restricted to A has a tree of depth <= d; memo: per state the
   largest d known to fail and the smallest d known to succeed.
   usage: ./a.out <graph: tri|c4|k4|k23> <lift: 0|1> */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { uint64_t w[4]; } M;
static int n, NP, nforms; static M H[256]; static int forms[256];
static M F[4096]; static int nF;
#define HS (1u<<25)
typedef struct { M k; signed char lo, hi; char used; } E;
static E *tab; static long nstates;
static inline int sub(const M*a,const M*b){ for(int i=0;i<4;i++) if(a->w[i]&~b->w[i]) return 0; return 1; }
static inline int emp(const M*a){ return !(a->w[0]|a->w[1]|a->w[2]|a->w[3]); }
static E* find(const M*a){
  uint64_t h=a->w[0]*0x9E3779B97F4A7C15ULL ^ a->w[1]*0xC2B2AE3D27D4EB4FULL ^ a->w[2]*0x165667B19E3779F9ULL ^ a->w[3]*0x27D4EB2F165667C5ULL;
  h^=h>>29; uint32_t i=(uint32_t)(h&(HS-1));
  for(;;){ E*e=&tab[i]; if(!e->used){ e->used=1; e->k=*a; e->lo=-1; e->hi=127; nstates++; if(nstates>HS*0.9){fprintf(stderr,"table full\n");exit(1);} return e; }
    if(!memcmp(&e->k,a,sizeof(M))) return e; i=(i+1)&(HS-1); }
}
static int solve(const M*a,int d){
  E*e=find(a); if(d>=e->hi) return 1; if(d<=e->lo) return 0;
  if(e->hi==127 && e->lo==-1){ for(int c=0;c<nF;c++) if(sub(a,&F[c])){ e->hi=0; return 1; } }
  if(d==0){ e->lo=0>e->lo?0:e->lo; return 0; }
  for(int f=0;f<nforms;f++){ M a0,a1; for(int i=0;i<4;i++){ a0.w[i]=a->w[i]&H[forms[f]].w[i]; a1.w[i]=a->w[i]&~H[forms[f]].w[i]; }
    if(emp(&a0)||emp(&a1)) continue;
    if(solve(&a0,d-1)&&solve(&a1,d-1)){ e=find(a); if(d<e->hi) e->hi=d; return 1; } }
  e=find(a); if(d>e->lo) e->lo=d; return 0;
}
int main(int argc,char**argv){
  int ne=0, nv=0, ed[8][2]; const char*g=argv[1]; int lift=atoi(argv[2]);
  if(!strcmp(g,"tri")){ nv=3; int t[3][2]={{0,1},{1,2},{0,2}}; ne=3; memcpy(ed,t,sizeof t);}  
  else if(!strcmp(g,"c4")){ nv=4; int t[4][2]={{0,1},{1,2},{2,3},{3,0}}; ne=4; memcpy(ed,t,sizeof t);}  
  else if(!strcmp(g,"k4")){ nv=4; int t[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}}; ne=6; memcpy(ed,t,sizeof t);}  
  else { nv=5; int t[6][2]={{0,2},{0,3},{0,4},{1,2},{1,3},{1,4}}; ne=6; memcpy(ed,t,sizeof t);}  
  n = lift? 2*ne : ne; NP=1<<n; if(n>8) return 1;
  /* clauses as falsifying sets: for each vertex v and each assignment of its incident edge variables
     violating parity, the set of points of F_2^n extending it (for the lift: each assignment of the
     incident y, z variables whose sums violate parity). This is exactly the expanded CNF. */
  nF=0;
  for(int v=0;v<nv;v++){ int inc[8],k=0; for(int e=0;e<ne;e++) if(ed[e][0]==v||ed[e][1]==v) inc[k++]=e;
    int vars[16],kv=0; for(int j=0;j<k;j++){ vars[kv++]=inc[j]; if(lift) vars[kv++]=ne+inc[j]; }
    for(int as=0;as<(1<<kv);as++){ int par=__builtin_popcount(as)&1; if(par==(v==0)) continue; /* violates: parity != charge */
      M m; memset(&m,0,sizeof m);
      for(int p=0;p<NP;p++){ int ok=1; for(int j=0;j<kv;j++) if(((p>>vars[j])&1)!=((as>>j)&1)){ok=0;break;} if(ok) m.w[p>>6]|=1ULL<<(p&63); }
      F[nF++]=m; } }
  for(int l=1;l<NP;l++){ memset(&H[l],0,sizeof(M)); for(int p=0;p<NP;p++) if(!(__builtin_popcount(p&l)&1)) H[l].w[p>>6]|=1ULL<<(p&63); }
  M full; memset(&full,0,sizeof full); for(int p=0;p<NP;p++) full.w[p>>6]|=1ULL<<(p&63);
  tab=calloc(HS,sizeof(E)); if(!tab){fprintf(stderr,"no memory\n");return 1;}
  for(int mode=0;mode<2;mode++){
    memset(tab,0,(size_t)HS*sizeof(E)); nstates=0; nforms=0;
    if(mode==0){ for(int i=0;i<n;i++) forms[nforms++]=1<<i; } else { for(int l=1;l<NP;l++) forms[nforms++]=l; }
    int d=0; while(!solve(&full,d)) d++;
    printf("%s lift=%d n=%d clauses=%d %s depth = %d (states %ld)\n",g,lift,n,nF,mode?"PDT":"DT",d,nstates); fflush(stdout);
  }
  return 0;
}
