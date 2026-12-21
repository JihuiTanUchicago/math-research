/* Audit run 350 (pass 2 of checklist row 26c-5zc): Lemma CNT, Section 15 of
 * proofs/MILESTONE_B_FILTERS_CLAUDE.md (round 1156).
 * Exhaustive minimal size of a family F of raise sets (distinct nonempty
 * subsets of [n] of size <= smax) with
 *      min_{|v| = w+1} c(v) > max_{|u| = w} c(u),   c(x) = #{B in F : B subset of x}.
 * Usage: ./a.out n w smax K     (search all families of size 1..K)
 * Prints, for each size, the number of families satisfying the condition.
 * Written from the statement only; experiments/s41/r1156_count_families.py not read.
 */
#include <stdio.h>
#include <stdlib.h>
static int n,w,smax,K,ns,nu,nv;
static unsigned sets[200],U[100],V[100];
static int cu[12][100],cv[12][100];
static long long cnt[12];
static int chosen[12];
static int firstprinted[12];
static void rec(int d,int start){
  if(d>0){
    int mx=-1,mn=1<<30,i;
    for(i=0;i<nu;i++) if(cu[d][i]>mx) mx=cu[d][i];
    for(i=0;i<nv;i++) if(cv[d][i]<mn) mn=cv[d][i];
    if(mn>mx){ cnt[d]++; if(!firstprinted[d]){firstprinted[d]=1; printf("  example of size %d:",d); for(i=0;i<d;i++) printf(" %x",sets[chosen[i]]); printf("  (bitmasks, hex)\n");} }
  }
  if(d==K) return;
  for(int j=start;j<ns;j++){
    unsigned B=sets[j]; int i;
    for(i=0;i<nu;i++) cu[d+1][i]=cu[d][i]+((B&~U[i])==0);
    for(i=0;i<nv;i++) cv[d+1][i]=cv[d][i]+((B&~V[i])==0);
    chosen[d]=j; rec(d+1,j+1);
  }
}
int main(int argc,char**argv){
  if(argc<5) return 1;
  n=atoi(argv[1]); w=atoi(argv[2]); smax=atoi(argv[3]); K=atoi(argv[4]);
  for(unsigned x=1;x<(1u<<n);x++){ int p=__builtin_popcount(x);
    if(p<=smax && p<=w+1) sets[ns++]=x;   /* larger sets lie in no u and no v */
    if(p==w) U[nu++]=x; if(p==w+1) V[nv++]=x; }
  printf("n=%d w=%d smax=%d candidate sets=%d\n",n,w,smax,ns);
  rec(0,0);
  for(int d=1;d<=K;d++) printf("  size %d: %lld valid families\n",d,cnt[d]);
  return 0;
}
