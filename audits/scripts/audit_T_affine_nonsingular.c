/* Second AI audit, theorem (T) over F2.  Exhaustive search for a linear
   subspace L of M_r(F2) with dim L = D and I+N nonsingular for all N in L
   (equivalently, after left multiplication by P^{-1}, an affine space P+L'
   of nonsingular matrices of dimension D).
   Every subspace has a unique reduced echelon basis b_1..b_D with strictly
   increasing leading bits and b_j zero at the leading bits of the others.
   The search adds b_1, b_2, ... in this order.  At depth k the candidate
   list holds exactly the v with: leading bit above all pivots so far, zero
   at all pivots so far, and v + span(b_1..b_k) inside S = {N: det(I+N)=1}.
   The span of b_{k+1}..b_D consists of such v, so a completion needs at
   least 2^(D-k) - 1 candidates (prune).
   usage: t4 r D */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int r, D, NB; static unsigned char *inS; static long long nodes=0, found=0; static long long cnt[20];
static int rankm(unsigned m){ unsigned rows[6]; int i,j,rk=0; for(i=0;i<r;i++) rows[i]=(m>>(i*r))&((1u<<r)-1);
  for(j=0;j<r;j++){ int p=-1; for(i=rk;i<r;i++) if(rows[i]>>j&1){p=i;break;} if(p<0) continue; unsigned t=rows[p];rows[p]=rows[rk];rows[rk]=t;
    for(i=0;i<r;i++) if(i!=rk&&(rows[i]>>j&1)) rows[i]^=rows[rk]; rk++; } return rk; }
static void dfs(unsigned *span, int k, unsigned *cand, int nc){
  nodes++; cnt[k]++;
  if(k==D){ found++; return; }
  if((long long)nc < (1LL<<(D-k))-1) return;
  int m=1<<k; unsigned *nspan=malloc(sizeof(unsigned)*2*m); unsigned *ncand=malloc(sizeof(unsigned)*(nc+1));
  for(int a=0;a<nc;a++){ unsigned v=cand[a]; int hp=31-__builtin_clz(v);
    memcpy(nspan,span,sizeof(unsigned)*m); for(int i=0;i<m;i++) nspan[m+i]=span[i]^v;
    int n2=0; for(int b=a+1;b<nc;b++){ unsigned w=cand[b];      /* cand sorted increasing: leading bit of w >= hp */
      if((31-__builtin_clz(w))<=hp) continue; if(w>>hp&1) continue;
      int ok=1; for(int i=0;i<m;i++) if(!inS[w^v^span[i]]){ok=0;break;} if(!ok) continue;
      ncand[n2++]=w; }
    dfs(nspan,k+1,ncand,n2); }
  free(nspan); free(ncand);
}
int main(int argc,char**argv){ r=atoi(argv[1]); D=atoi(argv[2]); NB=r*r; unsigned I=0; for(int i=0;i<r;i++) I|=1u<<(i*r+i);
  inS=calloc(1u<<NB,1); unsigned *cand=malloc(sizeof(unsigned)<<NB); int nc=0;
  for(unsigned m=0;m<(1u<<NB);m++){ if(rankm(m^I)==r){ inS[m]=1; if(m) cand[nc++]=m; } }
  unsigned span[1]={0}; dfs(span,0,cand,nc);
  printf("r=%d D=%d |S|=%d nodes=%lld subspaces_of_dim_D_found=%lld\n",r,D,nc+1,nodes,found);
  for(int k=0;k<=D;k++) printf("  visited dim %d: %lld\n",k,cnt[k]); return 0; }
