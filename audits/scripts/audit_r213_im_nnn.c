/* Audit run 188: R213 (round 873 of proofs/STATUS_ROUTE_B_CLAUDE.md), nu_ind(supp <n,n,n>), exact backtracking,
   no SAT solver.  Cells (a,b,c) <-> e_ab (x) e_bc (x) e_ca.  S is an induced matching iff the tripartite graph
   with edge sets X = {(a,b)}, Y = {(b,c)}, Z = {(c,a)} of the cells of S has every edge in exactly one cell of S
   and has exactly |S| triangles (a triangle a-b-c of this graph is a cell of the support inside the product of
   the three projections of S).  Subsets of induced matchings are induced matchings, so backtracking over cells
   in increasing order is exhaustive.  S_n^3 acts transitively on cells, so a matching of size >= 1 may be assumed
   to contain cell (0,0,0) (mode 'fix'); mode 'all' does not use this and counts all induced matchings by size.
   Usage: ./a.out n all|fix [target]   (with a target: stop at the first matching of that size, prune by the
   number of remaining cells)                                                                                 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, N, target, best; static long long cnt[40], nodes;
static unsigned X[8], Y[8], Zt[8]; /* X[a] mask of b; Y[b] mask of c; Zt[a] mask of c with (c,a) in Z */
static int S[40], bestS[40];
static int tri(void){ int t=0; for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(X[a]>>b&1) t+=__builtin_popcount(Y[b]&Zt[a]); return t; }
static void rec(int k,int start){ nodes++; cnt[k]++; if(k>best){best=k; memcpy(bestS,S,sizeof S);} 
  if(target && best>=target) return;
  for(int i=start;i<N;i++){ if(target && k+(N-i)<target) return;
    int a=i/(n*n), b=i/n%n, c=i%n;
    if((X[a]>>b&1)||(Y[b]>>c&1)||(Zt[a]>>c&1)) continue;
    X[a]|=1u<<b; Y[b]|=1u<<c; Zt[a]|=1u<<c;
    if(tri()==k+1){ S[k]=i; rec(k+1,i+1); if(target&&best>=target){return;} }
    X[a]&=~(1u<<b); Y[b]&=~(1u<<c); Zt[a]&=~(1u<<c); } }
int main(int argc,char**argv){ n=atoi(argv[1]); N=n*n*n; int fix=!strcmp(argv[2],"fix"); target=argc>3?atoi(argv[3]):0;
  if(fix){ X[0]=Y[0]=Zt[0]=1; S[0]=0; rec(1,1);} else rec(0,0);
  printf("n=%d mode=%s target=%d nodes=%lld max=%d example:",n,argv[2],target,nodes,best);
  for(int i=0;i<best;i++) printf(" (%d,%d,%d)",bestS[i]/(n*n),bestS[i]/n%n,bestS[i]%n); printf("\n");
  if(!target){ printf("counts by size:"); for(int k=fix;k<=best;k++) printf(" %d:%lld",k,cnt[k]); printf("\n"); }
  return 0; }
