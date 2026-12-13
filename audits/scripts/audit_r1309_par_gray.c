/* Audit pass 25 (run 195): exact E(-1)^T, T = triangle count of G(n,1/2), n = 3..8, by a Gray code walk over all
   2^C(n,2) graphs (independent of the author's one-vertex reduction).  gcc -O2 -o par audit_r1309_par_gray.c */
#include <stdio.h>
#include <stdint.h>
int main(void){
  for(int n=3;n<=8;n++){
    int N=n*(n-1)/2, eu[28], ev[28], k=0;
    for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){eu[k]=u;ev[k]=v;k++;}
    unsigned adj[8]={0}; int par=0; int64_t sum=1; /* empty graph: T = 0 */
    uint64_t total=1ULL<<N;
    for(uint64_t i=1;i<total;i++){
      int e=__builtin_ctzll(i); int u=eu[e], v=ev[e];
      par^=__builtin_popcount(adj[u]&adj[v])&1;
      adj[u]^=1u<<v; adj[v]^=1u<<u;
      sum+= par? -1:1;
    }
    printf("n = %d: sum (-1)^T = %lld, E(-1)^T = %.9g, 2^(-(n-1)/2) = %.4g\n",n,(long long)sum,(double)sum/(double)total, __builtin_exp2(-(n-1)/2.0));
  }
  return 0;
}
