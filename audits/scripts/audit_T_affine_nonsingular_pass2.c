/* Second AI audit, pass 2 (run 267): INDEPENDENT second implementation of the
   exhaustive search behind theorem (T) over F2, plus positive controls.
   Question: is there a linear subspace L of M_r(F2), dim L = D, with I+N
   nonsingular for every N in L?
   Differences from audit_T_affine_nonsingular.c (pass 1):
   - membership in S = {N : I+N nonsingular} is decided by brute force on
     vectors: N is in S iff no nonzero v has N v = v (no elimination code);
   - subspaces are enumerated by the basis reduced with respect to LOWEST set
     bits: pivots p_1 < ... < p_D, p_j = lowest set bit of b_j, and b_i has a
     zero at p_j for i != j.  (Pass 1 used highest bits.)  A new vector w is
     admissible at depth k iff lowbit(w) > p_k, no earlier b_i has the bit
     lowbit(w), and w + span(b_1..b_k) lies in S.  All nonzero elements of
     span(b_{k+1}..b_D) are admissible at depth k, hence the prune
     "at least 2^(D-k) - 1 admissible vectors";
   - optional planted control: usage  t r D plant  adds to S the span of 7
     fixed independent matrices (plant = 1) so that a 7-dimensional subspace
     inside S exists by construction and must be reported.
   usage: t r D [plant] */
#include <stdio.h>
#include <stdlib.h>
static int r, D, NB; static unsigned char *inS; static long long found=0, cnt[20];
static int fixes(unsigned m){ /* 1 iff some nonzero v has m v = v */
  for(unsigned v=1; v<(1u<<r); v++){ unsigned o=0;
    for(int i=0;i<r;i++){ unsigned row=(m>>(i*r))&((1u<<r)-1); o|=(unsigned)(__builtin_parity(row&v))<<i; }
    if(o==v) return 1; }
  return 0; }
static void dfs(unsigned *span, int k, unsigned usedmask, unsigned *cand, int nc){
  cnt[k]++;
  if(k==D){ found++; return; }
  if((long long)nc < (1LL<<(D-k))-1) return;
  int m=1<<k; unsigned *ns=malloc(sizeof(unsigned)*2*m); unsigned *nca=malloc(sizeof(unsigned)*(nc+1));
  for(int a=0;a<nc;a++){ unsigned v=cand[a]; int p=__builtin_ctz(v);
    if(usedmask>>p&1) continue;              /* an earlier basis vector has this bit */
    for(int i=0;i<m;i++){ ns[i]=span[i]; ns[m+i]=span[i]^v; }
    unsigned um=usedmask|v; int n2=0;
    for(int b=0;b<nc;b++){ unsigned w=cand[b]; int q=__builtin_ctz(w);
      if(q<=p) continue; if(um>>q&1) continue;
      int ok=1; for(int i=0;i<m;i++) if(!inS[w^v^span[i]]){ok=0;break;}
      if(ok) nca[n2++]=w; }
    dfs(ns,k+1,um,nca,n2); }
  free(ns); free(nca);
}
int main(int argc,char**argv){ r=atoi(argv[1]); D=atoi(argv[2]); int plant=argc>3?atoi(argv[3]):0; NB=r*r;
  inS=calloc(1u<<NB,1); long long sz=0;
  for(unsigned m=0;m<(1u<<NB);m++) if(!fixes(m)){ inS[m]=1; }
  if(plant){ unsigned g[7]={0x9A31,0x4C07,0x2B58,0x17E2,0x0D94,0x06A9,0x0353};
    for(int s=0;s<128;s++){ unsigned x=0; for(int j=0;j<7;j++) if(s>>j&1) x^=g[j]; if(s&&!x){printf("planted vectors dependent\n");return 1;} inS[x&((1u<<NB)-1)]=1; } }
  unsigned *cand=malloc(sizeof(unsigned)<<NB); int nc=0;
  for(unsigned m=0;m<(1u<<NB);m++) if(inS[m]){ sz++; if(m) cand[nc++]=m; }
  unsigned span[1]={0}; dfs(span,0,0,cand,nc);
  printf("pass2 r=%d D=%d plant=%d |S|=%lld subspaces_of_dim_D_found=%lld\n",r,D,plant,sz,found);
  for(int k=0;k<=D;k++) printf("  visited dim %d: %lld\n",k,cnt[k]); return 0; }
