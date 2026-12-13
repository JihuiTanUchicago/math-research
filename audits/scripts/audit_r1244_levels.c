/* Audit run 192: all monotone Boolean functions on M <= 6 variables, reduced to their level-count vectors
   (a_0, ..., a_M), a_w = number of true points of Hamming weight w  (MILESTONE_B_FILTERS_CLAUDE.md Section 104, r1244).
   Functions on M + 1 variables are the pairs f0 <= f1 of functions on M variables.
   Output: for each M, the number of functions and the distinct vectors.  gcc -O2 ; usage: ./lv > levels.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static u64 *F[7]; static long nF[7];
static int binom[7][7];
int main(void){
  for(int n=0;n<7;n++){ binom[n][0]=1; for(int k=1;k<=n;k++) binom[n][k]=binom[n-1][k-1]+(k<n?binom[n-1][k]:0); }
  F[0]=malloc(2*sizeof(u64)); F[0][0]=0; F[0][1]=1; nF[0]=2;
  for(int M=0;M<6;M++){
    long cap=nF[M]*nF[M]; if(cap>8000000) cap=8000000; F[M+1]=malloc(cap*sizeof(u64)); long c=0;
    for(long i=0;i<nF[M];i++) for(long j=0;j<nF[M];j++) if((F[M][i]&~F[M][j])==0) F[M+1][c++]=F[M][i]|(F[M][j]<<(1<<M));
    nF[M+1]=c; }
  for(int M=1;M<=6;M++){
    long rad=1; for(int w=0;w<=M;w++) rad*=binom[M][w]+1;
    unsigned char *seen=calloc(rad,1); long distinct=0;
    for(long i=0;i<nF[M];i++){ int a[7]={0}; u64 f=F[M][i];
      for(int x=0;x<(1<<M);x++) if(f>>x&1) a[__builtin_popcount(x)]++;
      long key=0; for(int w=0;w<=M;w++) key=key*(binom[M][w]+1)+a[w];
      if(!seen[key]){ seen[key]=1; distinct++; printf("%d",M); for(int w=0;w<=M;w++) printf(" %d",a[w]); printf("\n"); } }
    fprintf(stderr,"M = %d: %ld monotone functions, %ld distinct level-count vectors\n",M,nF[M],distinct); free(seen); }
  return 0; }
