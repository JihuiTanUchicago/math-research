/* Audit run 200 (pass 36). Direct exact test of C1376 as stated in 363.4 (ii) of
   proofs/MILESTONE_B_FILTERS_CLAUDE.md (consequence of R544 + R503):
     |E_p[(-1)^P]| <= (1 - 2p^2)^r  for 0 <= p <= 1/2,
   P = Q + L any GF(2) polynomial of degree <= 2 on N variables, 2r = rank of the alternating part of Q.
   No coupling, no Schur complement, no random set S: the biased expectation is computed from the truth table.
   Exact integers: p = k/M (M = 20), W(L) = sum_x (-1)^(Q(x)+L.x) k^|x| (M-k)^(N-|x|) for all L at once by a
   Walsh-Hadamard transform; test |W| * M^(2r) <= (M^2 - 2k^2)^r * M^N in __int128.
   Usage: prog N            exhaustive over all 2^C(N,2) alternating parts and all 2^N linear parts (N <= 7)
          prog N cnt seed   cnt random alternating parts (each density 1/8..7/8), all linear parts (N <= 12)
   k = 1..10 is the claimed range; k = 11..19 (p > 1/2) is reported separately (hypothesis needed or not). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef __int128 i128;
#define M 20
static int N; static uint64_t rng=88172645463325252ULL;
static uint64_t rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static int rank2(const unsigned *rows){unsigned a[16];int r=0;for(int i=0;i<N;i++)a[i]=rows[i];
  for(int c=0;c<N;c++){int p=-1;for(int i=r;i<N;i++)if(a[i]>>c&1){p=i;break;}if(p<0)continue;
    unsigned t=a[p];a[p]=a[r];a[r]=t;for(int i=0;i<N;i++)if(i!=r&&(a[i]>>c&1))a[i]^=a[r];r++;}return r;}
static int64_t *wt[M]; static int64_t *buf; static unsigned char *qt;
static long long cnt_in=0,viol_in=0,eq_in=0,cnt_out=0,viol_out=0; static double worst_in=0,worst_out=0;
static long long viol_by_r_out[8];
static void do_form(const unsigned *rows){
  int n=1<<N; int r=rank2(rows)/2;
  /* Q(x) = sum_{i<j} A_ij x_i x_j, via gray-free direct evaluation */
  qt[0]=0;
  for(int x=1;x<n;x++){int i=__builtin_ctz(x);int y=x&(x-1);qt[x]=qt[y]^(__builtin_popcount(rows[i]&y)&1);}
  for(int k=1;k<M;k++){
    for(int x=0;x<n;x++)buf[x]=qt[x]?-wt[k][x]:wt[k][x];
    for(int h=1;h<n;h<<=1)for(int x=0;x<n;x+=h<<1)for(int y=x;y<x+h;y++){int64_t a=buf[y],b=buf[y+h];buf[y]=a+b;buf[y+h]=a-b;}
    i128 rhs=1;for(int i=0;i<r;i++)rhs*=(M*M-2*k*k);  /* may be negative base for k>14: handle sign by abs below */
    i128 mN=1;for(int i=0;i<N;i++)mN*=M; i128 m2r=1;for(int i=0;i<2*r;i++)m2r*=M;
    i128 R=(rhs<0?-rhs:rhs)*mN;
    for(int L=0;L<n;L++){i128 w=buf[L];if(w<0)w=-w;i128 lhs=w*m2r;
      double ratio=R?(double)lhs/(double)R:(lhs?1e99:1.0);
      if(k<=M/2){cnt_in++;if(lhs>R)viol_in++;else if(lhs==R)eq_in++;if(ratio>worst_in)worst_in=ratio;}
      else{cnt_out++;if(lhs>R){viol_out++;viol_by_r_out[r]++;}if(ratio>worst_out&&ratio<1e98)worst_out=ratio;}
    }
  }
}
int main(int argc,char**argv){
  N=atoi(argv[1]);int n=1<<N;buf=malloc(n*sizeof*buf);qt=malloc(n);
  for(int k=1;k<M;k++){wt[k]=malloc(n*sizeof(int64_t));for(int x=0;x<n;x++){int64_t v=1;int c=__builtin_popcount(x);
    for(int i=0;i<c;i++)v*=k;for(int i=c;i<N;i++)v*=(M-k);wt[k][x]=v;}}
  int pi[80],pj[80],np=0;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){pi[np]=i;pj[np]=j;np++;}
  unsigned rows[16];long long forms=0;
  if(argc==2){for(uint64_t m=0;m<(1ULL<<np);m++){for(int i=0;i<N;i++)rows[i]=0;
      for(int e=0;e<np;e++)if(m>>e&1){rows[pi[e]]|=1u<<pj[e];rows[pj[e]]|=1u<<pi[e];}do_form(rows);forms++;}}
  else{long long c=atoll(argv[2]);rng^=(uint64_t)atoll(argv[3])*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd();
    for(long long t=0;t<c;t++){int d=1+(int)(t%7);for(int i=0;i<N;i++)rows[i]=0;
      for(int e=0;e<np;e++)if((int)(rnd()%8)<d){rows[pi[e]]|=1u<<pj[e];rows[pj[e]]|=1u<<pi[e];}do_form(rows);forms++;}}
  printf("N=%d alternating parts=%lld linear parts each=%d\n",N,forms,n);
  printf("  p=k/20, k=1..10 (claimed range): triples=%lld violations=%lld equalities=%lld max ratio=%.12f\n",cnt_in,viol_in,eq_in,worst_in);
  printf("  p=k/20, k=11..19 (outside the hypothesis): triples=%lld violations=%lld by r:",cnt_out,viol_out);
  for(int r=0;r<=N/2;r++)printf(" r=%d:%lld",r,viol_by_r_out[r]);printf("\n");
  return viol_in!=0;}
