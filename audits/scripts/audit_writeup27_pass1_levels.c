/* Second AI audit, run 212 (second unit): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 27.3 and the correction
   paragraph of round 1741 (F385).  For F = (-1)^f on m variables, W_j = sum of hat F(S) over |S| = j (signed level
   sum; W_1 = p'(0), W_2 = [eps^2] p for the coin polynomial p(eps) = sum_S hat F(S) eps^|S|).
   EXHAUSTIVE over all f of F2-degree <= D on m variables (m <= 6): max |W_1|, max |W_2| (as fractions over 2^m),
   compared with the withdrawn bounds D and 2 floor(D/2)^2.  Since p_A of a function on more variables is an average
   of such polynomials over the outside bits, these maxima are the maxima over all coordinate sets A of size m.
   Usage: prog m D.   gcc -O2 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
int main(int argc,char**argv){ int m=atoi(argv[1]), D=atoi(argv[2]); int n=1<<m; int mon[64], nm=0;
  for(int s=0;s<n;s++) if(__builtin_popcount(s)<=D) mon[nm++]=s;
  u64 tt[64]; /* truth table of each monomial */
  for(int i=0;i<nm;i++){ u64 t=0; for(int z=0;z<n;z++) if((z&mon[i])==mon[i]) t|=1ULL<<z; tt[i]=t; }
  u64 wm[7]={0}; for(int z=0;z<n;z++) wm[__builtin_popcount(z)]|=1ULL<<z;
  int k1[7],k2[7]; for(int w=0;w<=m;w++){ k1[w]=m-2*w; k2[w]=w*(w-1)/2+(m-w)*(m-w-1)/2-w*(m-w); }
  long best1=0,best2=0; u64 arg1=0,arg2=0; u64 total=1ULL<<nm; u64 cur=0, g=0;
  for(u64 c=0;c<total;c++){ /* Gray code over coefficient sets */
    if(c){ int b=__builtin_ctzll(c); cur^=tt[b]; g^=1ULL<<b; }
    long s1=0,s2=0; for(int w=0;w<=m;w++){ int ones=__builtin_popcountll(cur&wm[w]); int tot=__builtin_popcountll(wm[w]); int v=tot-2*ones; s1+=(long)v*k1[w]; s2+=(long)v*k2[w]; }
    if(labs(s1)>best1){ best1=labs(s1); arg1=g; } if(labs(s2)>best2){ best2=labs(s2); arg2=g; } }
  printf("m=%d D=%d: %llu functions; max |W_1| = %ld/%d = %.4f (withdrawn bound D = %d); max |W_2| = %ld/%d = %.4f (withdrawn bound 2 floor(D/2)^2 = %d)\n",m,D,(unsigned long long)total,best1,n,(double)best1/n,D,best2,n,(double)best2/n,2*(D/2)*(D/2));
  printf("  maximizer of |W_1| (monomials as masks):"); for(int i=0;i<nm;i++) if(arg1>>i&1) printf(" %d",mon[i]); printf("\n  maximizer of |W_2|:"); for(int i=0;i<nm;i++) if(arg2>>i&1) printf(" %d",mon[i]); printf("\n");
  return 0; }
