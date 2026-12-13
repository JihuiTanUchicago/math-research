/* Audit run 200 (pass 37). Direct exact test of Theorem 377.2 (R557, NU2-CERT) of
   proofs/MILESTONE_B_FILTERS_CLAUDE.md:   |E_p[(-1)^C]|^2 <= (1 - s^3/2)^nu,  s = 2p(1-p), 0 <= p <= 1/2,
   for every GF(2) cubic form C whose maximum family of pairwise disjoint monomials has size nu <= 2.
   Earlier audits reproduced the fibre computations (R554, R556, R557); this program uses none of the chain
   (no R512, no fibre reduction, no ranks): the biased expectation is computed from the truth table.
   On N <= 8 variables every cubic has nu <= 2, so the theorem covers all of them.
   Exact integers: p = k/20, W = sum_x (-1)^(P(x)) k^|x| (20-k)^(N-|x|); with t = k(20-k) (s = t/200) test
       W^2 * (2*200^3)^nu <= (2*200^3 - t^3)^nu * 20^(2N)      in __int128.
   Also reported (NOT claimed by 377.2, which is about forms): the same inequality for P = C + Q + L with all
   linear parts L (Walsh-Hadamard transform) and quadratic parts Q.
   Usage: prog N                 all cubic forms on N <= 6 variables, Q = 0, all L
          prog N cnt seed [qd]   cnt random cubic forms (densities 1/8..7/8), all L; if qd > 0 a random quadratic
                                 part of density qd/8 is added to each */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef __int128 i128;
#define M 20
static int N,n; static uint64_t rng=88172645463325252ULL;
static uint64_t rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static int64_t *wt[M+1],*buf; static unsigned char *tt; static int tri[60],ntri; static int pr[30],npr;
static long long c_form=0,v_form=0,e_form=0,c_all=0,v_all=0; static double w_form=0,w_all=0,w_nz=0,w_allnz=0; static long long nucount[3];
static i128 ipow(i128 b,int e){i128 r=1;while(e--)r*=b;return r;}
static void do_poly(uint64_t cm,uint32_t qm){
  int nu=0;if(cm){nu=1;for(int a=0;a<ntri&&nu<2;a++)if(cm>>a&1)for(int b=a+1;b<ntri;b++)if((cm>>b&1)&&!(tri[a]&tri[b])){nu=2;break;}}
  nucount[nu]++;
  for(int x=0;x<n;x++){int v=0;for(int a=0;a<ntri;a++)if((cm>>a&1)&&(x&tri[a])==tri[a])v^=1;
    for(int a=0;a<npr;a++)if((qm>>a&1)&&(x&pr[a])==pr[a])v^=1;tt[x]=v;}
  for(int k=1;k<=M/2;k++){
    for(int x=0;x<n;x++)buf[x]=tt[x]?-wt[k][x]:wt[k][x];
    for(int h=1;h<n;h<<=1)for(int x=0;x<n;x+=h<<1)for(int y=x;y<x+h;y++){int64_t a=buf[y],b=buf[y+h];buf[y]=a+b;buf[y+h]=a-b;}
    i128 t=k*(M-k),D=2*ipow(200,3);
    i128 R=ipow(D-t*t*t,nu)*ipow(M,2*N),F=ipow(D,nu);
    for(int L=0;L<n;L++){i128 w=buf[L];i128 lhs=w*w*F;double ratio=(double)lhs/(double)R;
      c_all++;if(lhs>R)v_all++;if(ratio>w_all)w_all=ratio;if(cm&&ratio>w_allnz)w_allnz=ratio;
      if(L==0&&qm==0&&cm&&ratio>w_nz)w_nz=ratio;
      if(L==0&&qm==0){c_form++;if(lhs>R)v_form++;else if(lhs==R)e_form++;if(ratio>w_form)w_form=ratio;}
    }
  }
}
int main(int argc,char**argv){
  N=atoi(argv[1]);n=1<<N;buf=malloc(n*sizeof*buf);tt=malloc(n);
  for(int k=1;k<=M/2;k++){wt[k]=malloc(n*sizeof(int64_t));for(int x=0;x<n;x++){int64_t v=1;int c=__builtin_popcount(x);
    for(int i=0;i<c;i++)v*=k;for(int i=c;i<N;i++)v*=(M-k);wt[k][x]=v;}}
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){pr[npr++]=1<<i|1<<j;for(int l=j+1;l<N;l++)tri[ntri++]=1<<i|1<<j|1<<l;}
  int qd=argc>4?atoi(argv[4]):0;
  if(argc==2){for(uint64_t cm=0;cm<(1ULL<<ntri);cm++)do_poly(cm,0);}
  else{long long c=atoll(argv[2]);rng^=(uint64_t)atoll(argv[3])*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd();
    for(long long t=0;t<c;t++){int d=1+(int)(t%7);uint64_t cm=0;uint32_t qm=0;
      for(int a=0;a<ntri;a++)if((int)(rnd()%8)<d)cm|=1ULL<<a;
      if(qd)for(int a=0;a<npr;a++)if((int)(rnd()%8)<qd)qm|=1u<<a;
      do_poly(cm,qm);}}
  printf("N=%d monomial triples=%d cubics: nu=0:%lld nu=1:%lld nu=2:%lld  quadratic density %d/8\n",N,ntri,nucount[0],nucount[1],nucount[2],qd);
  if(!qd)printf("  forms (L = 0, Q = 0; the statement of 377.2), p=k/20, k=1..10: pairs=%lld violations=%lld equalities=%lld max ratio=%.12f (nonzero cubics: %.6f)\n",c_form,v_form,e_form,w_form,w_nz);
  printf("  with all linear parts%s (not claimed by 377.2): triples=%lld violations=%lld max ratio=%.12f (nonzero cubics: %.6f)\n",qd?" and a quadratic part":"",c_all,v_all,w_all,w_allnz);
  return v_form!=0;}
