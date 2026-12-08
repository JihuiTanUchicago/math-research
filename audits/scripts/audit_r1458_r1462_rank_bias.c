/* Auditor script (run 111): independent checks for Sections 319-323 of
   proofs/MILESTONE_B_FILTERS_CLAUDE.md (R501-R505).
   gcc -O2 -o /tmp/a111 audit_r1458_r1462_rank_bias.c -lm && /tmp/a111 [nmax=7]
   Checks, for all labelled graphs on 2..nmax vertices (A = adjacency over GF(2)):
   (a) C1377: f(A,q) = E_S 2^(-rank(A_S)/2) <= (1-q^2/2)^(rank(A)/2) on a grid of q;
   (b) n<=6: NF counts (complete no-fill pivot sequence), certified counts (R505 iii),
       existence of a good pivot at q = 2e^-2 (R504 iii), number of bad (graph,pivot) pairs. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int rk(const unsigned *row,int n,unsigned S){ /* rank of principal submatrix on S */
  unsigned m[8];int k=0,r=0;for(int i=0;i<n;i++)if(S>>i&1)m[k++]=row[i]&S;
  for(int c=0;c<n;c++){ if(!(S>>c&1))continue; int p=-1;for(int i=r;i<k;i++)if(m[i]>>c&1){p=i;break;}
    if(p<0)continue; unsigned t=m[p];m[p]=m[r];m[r]=t; for(int i=0;i<k;i++)if(i!=r&&(m[i]>>c&1))m[i]^=m[r]; r++;}
  return r;}
static double fval(const unsigned *row,int n,double q){double f=0;
  for(unsigned S=0;S<(1u<<n);S++){int s=__builtin_popcount(S);f+=pow(q,s)*pow(1-q,n-s)*pow(2,-rk(row,n,S)/2.0);}return f;}
static int nf(const unsigned *row,int n,unsigned W){ /* A_W has a complete no-fill pivot sequence */
  int any=0;for(int i=0;i<n;i++)if((W>>i&1)&&(row[i]&W))any=1; if(!any)return 1;
  for(int u=0;u<n;u++)if(W>>u&1)for(int v=u+1;v<n;v++)if((W>>v&1)&&(row[u]>>v&1)){
    unsigned a=row[u]&W&~(1u<<v),b=row[v]&W&~(1u<<u);
    if((a==0||b==0||a==b)&&nf(row,n,W&~(1u<<u)&~(1u<<v)))return 1;}
  return 0;}
int main(int argc,char**argv){int nmax=argc>1?atoi(argv[1]):7;double q0=2*exp(-2.0);
  for(int n=2;n<=nmax;n++){int E=n*(n-1)/2;long viol=0,ng=0,nnf=0,ncert=0,nogood=0,badpiv=0,npiv=0;double maxratio=0;int eu[32],ev[32],k=0;
    for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){eu[k]=u;ev[k]=v;k++;}
    for(unsigned long g=1;g<(1ul<<E);g++){unsigned row[8]={0};
      for(int e=0;e<E;e++)if(g>>e&1){row[eu[e]]|=1u<<ev[e];row[ev[e]]|=1u<<eu[e];}
      long cnt[9][5]={{0}};for(unsigned S=0;S<(1u<<n);S++)cnt[__builtin_popcount(S)][rk(row,n,S)/2]++;
      int r=rk(row,n,(1u<<n)-1);ng++;
      for(int i=1;i<=41;i++){double q=i<=40?i/40.0:q0,f=0;
        for(int s=0;s<=n;s++)for(int h=0;h<=4;h++)if(cnt[s][h])f+=cnt[s][h]*pow(q,s)*pow(1-q,n-s)*pow(2,-h);
        double ratio=f/pow(1-q*q/2,r/2.0);if(ratio>maxratio)maxratio=ratio;if(ratio>1+1e-12)viol++;}
      if(n<=6){unsigned full=(1u<<n)-1;if(nf(row,n,full))nnf++;
        int c=0;for(unsigned W=0;W<=full&&!c;W++)if(__builtin_popcount(W)==r&&rk(row,n,W)==r&&nf(row,n,W))c=1;ncert+=c;
        double fA=fval(row,n,q0);int good=0;
        for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(row[u]>>v&1){unsigned r2[8];int idx[8],m=0;
          for(int i=0;i<n;i++)if(i!=u&&i!=v)idx[m++]=i;
          for(int a=0;a<m;a++){r2[a]=0;for(int b=0;b<m;b++){int i=idx[a],j=idx[b];
            int x=(row[i]>>j&1)^((row[i]>>u&1)&(row[v]>>j&1))^((row[i]>>v&1)&(row[u]>>j&1));if(x)r2[a]|=1u<<b;}}
          npiv++;if(fA<=(1-q0*q0/2)*fval(r2,m,q0)+1e-13)good=1;else badpiv++;}
        if(!good)nogood++;}
    }
    printf("n=%d graphs=%ld C1377 violations(grid 41 q)=%ld max ratio=%.12f",n,ng,viol,maxratio);
    if(n<=6)printf(" NF=%ld certified=%ld no-good-pivot=%ld bad pivots=%ld of %ld",nnf,ncert,nogood,badpiv,npiv);
    printf("\n");fflush(stdout);}
  return 0;}
