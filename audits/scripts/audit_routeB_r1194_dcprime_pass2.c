/* Audit run 351 (pass 2 of row 26c-5ze): exhaustive test of the auditor variant DC' of run 191
   (proofs/MILESTONE_B_FILTERS_CLAUDE.md, Section 53) over ALL labelled rooted patterns with X extras.
   SPW: part 0 sparse (weight w_a), Q dense parts (weight w = (1 - w_a)/Q); density 0 inside a part,
   eps between part 0 and a dense part, p between distinct dense parts.  Roots v = vertex 0 (label 0),
   u = vertex 1 (label 0: planted, label 1: host); vu is not an edge.
   t_R = sum over labellings of the extras of prod(weights) prod(edge densities).  With eps = p / KAPPA and
   w_a / w = WN / WD the common factor p^e(R) w^X drops out and
       t_R  ~  sum  (WN/WD)^(n0) KAPPA^(-e_sd),   e_sd = number of edges between part 0 and a dense part,
   computed exactly in 64-bit integers after scaling by WD^X KAPPA^NP.
   Usage: prog Q X KAPPA WN WD      (X <= 5)
   Output: number of patterns with t_host > 0 and t_planted > t_host, how many of them are connected, and how many
   have R - v properly colourable by the Q dense parts (each of these is a counterexample to DC'); minimum number
   of edges and minimum d_u among the violators. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned long long u64;
int Q,X,N,NP; int pa[32],pb[32];
int main(int argc,char**argv){
  Q=atoi(argv[1]);X=atoi(argv[2]);int KAPPA=atoi(argv[3]),WN=atoi(argv[4]),WD=atoi(argv[5]);
  N=X+2;NP=0;
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){if(i==0&&j==1)continue;pa[NP]=i;pb[NP]=j;NP++;}
  int nl=1;for(int i=0;i<X;i++)nl*=(Q+1);
  uint32_t *F[2],*S[2];u64 *W[2];
  for(int m=0;m<2;m++){F[m]=malloc(4*nl);S[m]=malloc(4*nl);W[m]=malloc(8*nl);}
  u64 kp[32];kp[0]=1;for(int i=1;i<=NP;i++)kp[i]=kp[i-1]*KAPPA;
  int lab[16];
  for(int m=0;m<2;m++)for(int L=0;L<nl;L++){
    lab[0]=0;lab[1]=m;int t=L,n0=0;
    for(int i=0;i<X;i++){lab[2+i]=t%(Q+1);t/=(Q+1);if(lab[2+i]==0)n0++;}
    uint32_t f=0,s=0;
    for(int e=0;e<NP;e++){int a=lab[pa[e]],b=lab[pb[e]];if(a==b)f|=1u<<e;else if(a==0||b==0)s|=1u<<e;}
    u64 w=1;for(int i=0;i<n0;i++)w*=WN;for(int i=n0;i<X;i++)w*=WD;
    F[m][L]=f;S[m][L]=s;W[m][L]=w;
  }
  uint32_t vmask=0;for(int e=0;e<NP;e++)if(pa[e]==0)vmask|=1u<<e;
  long nviol=0,nconn=0,ncol=0,ncolconn=0;int mine=99,mindu=99;double best=0;uint32_t bestE=0;u64 bp=0,bh=0;
  for(uint32_t E=0;E<(1u<<NP);E++){
    u64 t[2];
    for(int m=0;m<2;m++){u64 s=0;uint32_t*f=F[m],*sd=S[m];u64*w=W[m];
      for(int L=0;L<nl;L++)if(!(E&f[L]))s+=w[L]*kp[NP-__builtin_popcount(E&sd[L])];
      t[m]=s;}
    if(t[1]>0&&t[0]>t[1]){
      nviol++;{int ne=__builtin_popcount(E);if(ne<mine)mine=ne;int du=0;for(int e=0;e<NP;e++)if((E>>e&1)&&(pa[e]==1||pb[e]==1))du++;if(du<mindu)mindu=du;}
      /* connectivity */
      int comp[16];for(int i=0;i<N;i++)comp[i]=i;
      for(int it=0;it<N;it++)for(int e=0;e<NP;e++)if(E>>e&1){int a=comp[pa[e]],b=comp[pb[e]];if(a<b)comp[pb[e]]=a;else comp[pa[e]]=b;}
      int conn=1;for(int i=0;i<N;i++)if(comp[i]!=0)conn=0;
      nconn+=conn;
      /* R - v colourable by dense parts: u = 1 w.l.o.g., extras dense */
      uint32_t E2=E&~vmask;int col=0;
      for(int L=0;L<nl&&!col;L++){int t2=L,ok=1;for(int i=0;i<X;i++){if(t2%(Q+1)==0)ok=0;t2/=(Q+1);}
        if(ok&&!(E2&F[1][L]))col=1;}
      if(col){ncol++;ncolconn+=conn;double r=(double)t[0]/(double)t[1];if(conn&&r>best){best=r;bestE=E;bp=t[0];bh=t[1];}}
    }
  }
  printf("Q=%d extras=%d eps/p=1/%d w_a/w=%d/%d: violators %ld (connected %ld); with R-v Q-colourable %ld (connected %ld)\n",Q,X,KAPPA,WN,WD,nviol,nconn,ncol,ncolconn);
  if(nviol)printf("  among violators: minimum e(R) = %d (C(Q+1,2) = %d), minimum d_u = %d\n",mine,Q*(Q+1)/2,mindu);
  if(ncolconn){printf("  best connected counterexample to DC': ratio %llu/%llu = %.6f, edges:",bp,bh,best);
    for(int e=0;e<NP;e++)if(bestE>>e&1)printf(" %d-%d",pa[e],pb[e]);printf("\n");}
  return 0;}
