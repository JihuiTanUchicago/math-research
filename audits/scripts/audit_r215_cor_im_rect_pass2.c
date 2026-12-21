/* Audit run 347 (pass 2 of row 26c-5w): consistency test of the corollary of R215 (round 883),
   Q(<n,n,n-1>) <= n(n-1) - 1, against the support lower bound: nu_ind(supp <na,nb,nc>) by exact backtracking.
   Cells (a,b,c), a < na, b < nb, c < nc, <-> e_ab (x) e_bc (x) e_ca.  Same test as audit_r213_im_nnn.c with three
   dimensions.  S_na x S_nb x S_nc is transitive on cells, so cell (0,0,0) is fixed.
   Usage: ./a.out na nb nc target   (stops at the first induced matching of size target)                    */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int na,nb,nc,N,target,best; static long long nodes;
static unsigned X[8],Y[8],Zt[8]; static int S[64],bestS[64];
static int tri(void){ int t=0; for(int a=0;a<na;a++) for(int b=0;b<nb;b++) if(X[a]>>b&1) t+=__builtin_popcount(Y[b]&Zt[a]); return t; }
static void rec(int k,int start){ nodes++; if(k>best){best=k; memcpy(bestS,S,sizeof S);} if(best>=target) return;
  for(int i=start;i<N;i++){ if(k+(N-i)<target) return; int a=i/(nb*nc), b=i/nc%nb, c=i%nc;
    if((X[a]>>b&1)||(Y[b]>>c&1)||(Zt[a]>>c&1)) continue;
    X[a]|=1u<<b; Y[b]|=1u<<c; Zt[a]|=1u<<c;
    if(tri()==k+1){ S[k]=i; rec(k+1,i+1); if(best>=target) return; }
    X[a]&=~(1u<<b); Y[b]&=~(1u<<c); Zt[a]&=~(1u<<c); } }
int main(int argc,char**argv){ na=atoi(argv[1]); nb=atoi(argv[2]); nc=atoi(argv[3]); target=atoi(argv[4]); N=na*nb*nc;
  X[0]=Y[0]=Zt[0]=1; S[0]=0; rec(1,1);
  printf("<%d,%d,%d> target=%d nodes=%lld largest found=%d:",na,nb,nc,target,nodes,best);
  for(int i=0;i<best;i++) printf(" (%d,%d,%d)",bestS[i]/(nb*nc),bestS[i]/nc%nb,bestS[i]%nc); printf("\n"); return 0; }
