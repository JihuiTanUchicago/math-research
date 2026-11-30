// r351.c: exhaustive search (criterion R035) over P' with 1..KP monomials (first one an orbit representative) and P with 1..KQ
// cross monomials: valid if Tr(P P') = 0; count rows a with T_a in Tr(W P) + Tr(W P').  Prints the histogram and best examples.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "g351/tab.h"
typedef unsigned __int128 u128;
#define CW ((NC+127)/128)
#define QW ((NQ+63)/64)
typedef struct { u128 w[CW]; } cv;
static cv G[M][NV];
static unsigned long long QQ[M][M][QW]; // not used: too big; compute on the fly
static long long hist[P+1]; static int best=0;
static int sel1[8], sel2[8], n1, n2;
static inline int lead(const cv*v){ for(int i=CW-1;i>=0;i--) if(v->w[i]){ unsigned long long hi=(unsigned long long)(v->w[i]>>64); if(hi) return i*128+64+63-__builtin_clzll(hi); return i*128+63-__builtin_clzll((unsigned long long)v->w[i]); } return -1; }
static int rows(void){
  cv basis[2*NV]; int piv[2*NV]; int nb=0;
  for(int side=0;side<2;side++){ int *s=side?sel2:sel1; int k=side?n2:n1;
    for(int v=0;v<NV;v++){ cv x; memset(&x,0,sizeof x);
      for(int i=0;i<k;i++) for(int c=0;c<CW;c++) x.w[c]^=G[s[i]][v].w[c];
      for(int b=0;b<nb;b++){ if((x.w[piv[b]/128]>>(piv[b]%128))&1) for(int c=0;c<CW;c++) x.w[c]^=basis[b].w[c]; }
      int l=lead(&x); if(l>=0){ basis[nb]=x; piv[nb]=l; nb++; }
    } }
  int r=0;
  for(int a=0;a<P;a++){ cv x; memset(&x,0,sizeof x); x.w[targets[a]/128]|=((u128)1)<<(targets[a]%128);
    for(int b=0;b<nb;b++){ if((x.w[piv[b]/128]>>(piv[b]%128))&1) for(int c=0;c<CW;c++) x.w[c]^=basis[b].w[c]; }
    if(lead(&x)<0) r|=1<<a; }
  return r;
}
static int valid(void){
  unsigned long long acc[QW]; memset(acc,0,sizeof acc);
  for(int i=0;i<n1;i++) for(int j=0;j<n2;j++){ int q=qq[sel1[i]][sel2[j]]; if(q>=0) acc[q/64]^=1ULL<<(q%64); }
  for(int i=0;i<QW;i++) if(acc[i]) return 0; return 1;
}
static long long nvalid=0,ntot=0;
static void eval(void){
  ntot++; if(!valid()) return; nvalid++;
  int r=rows(); int c=__builtin_popcount(r); hist[c]++;
  if(c>best||(c==best&&c>=4)){ best=c; printf("rows %d (mask %d): P' =",c,r); for(int i=0;i<n1;i++) printf(" %s",names[sel1[i]]); printf(" | P ="); for(int j=0;j<n2;j++) printf(" %s",names[sel2[j]]); printf("\n"); fflush(stdout); }
}
static void recP(int start,int left){ if(n2>0) eval(); if(!left) return; for(int m=start;m<M;m++){ sel2[n2++]=m; recP(m+1,left-1); n2--; } }
static int KQ;
static void recPp(int start,int left){ n2=0; recP(0,KQ); if(!left) return; for(int m=start;m<M;m++){ sel1[n1++]=m; recPp(m+1,left-1); n1--; } }
int main(int argc,char**argv){
  int KP=atoi(argv[1]); KQ=atoi(argv[2]);
  for(int m=0;m<M;m++) for(int v=0;v<NV;v++){ memset(&G[m][v],0,sizeof(cv)); int c=gen[m][v]; if(c>=0) G[m][v].w[c/128]|=((u128)1)<<(c%128); }
  for(int r=0;r<NREP;r++){ n1=0; sel1[n1++]=reps[r]; recPp(0,KP-1); }
  printf("p %d, |P'| <= %d (first monomial an orbit representative), |P| <= %d: pairs %lld, valid %lld, histogram of covered rows:",P,KP,KQ,ntot,nvalid);
  for(int c=0;c<=P;c++) printf(" %d:%lld",c,hist[c]); printf("\n"); return 0;
}
