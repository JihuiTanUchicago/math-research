/* Auditor (run 55): exhaustive existence test for binary linear [N,k,>=d] codes.
   A k-dimensional code has a generator matrix whose columns contain a basis, so
   WLOG the first k columns are e_1..e_k; the other N-k columns form a multiset
   of F_2^k (zero allowed). Word of functional f has weight #{columns p: f.p=1}.
   DFS over nondecreasing column values with pruning w[f]+remaining >= d.
   Usage: ./a.out N k d   -> prints EXISTS (with columns) or NONE, and node count. */
#include <stdio.h>
#include <stdlib.h>
static int N,k,d,M,w[64],cols[64]; static unsigned long long nodes;
static int dfs(int pos,int start,int rem){
  nodes++;
  if(rem==0){ for(int f=1;f<M;f++) if(w[f]<d) return 0; return 1; }
  for(int p=start;p<M;p++){
    int ok=1;
    for(int f=1;f<M;f++){ if(__builtin_parity(f&p)) w[f]++; }
    for(int f=1;f<M;f++) if(w[f]+rem-1<d){ok=0;break;}
    if(ok){ cols[pos]=p; if(dfs(pos+1,p,rem-1)) return 1; }
    for(int f=1;f<M;f++){ if(__builtin_parity(f&p)) w[f]--; }
  }
  return 0;
}
int main(int c,char**v){ N=atoi(v[1]);k=atoi(v[2]);d=atoi(v[3]);M=1<<k;
  for(int f=1;f<M;f++) w[f]=__builtin_popcount(f);
  int r=dfs(0,0,N-k);
  printf("[%d,%d,>=%d]: %s nodes=%llu",N,k,d,r?"EXISTS":"NONE",nodes);
  if(r){printf(" extra columns:");for(int i=0;i<N-k;i++)printf(" %d",cols[i]);}
  printf("\n"); return 0; }
