/* Audit run 200 (pass 37). Exhaustive test of Lemma CUBIC-BIAS (R564, Section 385.1 of
   proofs/MILESTONE_B_FILTERS_CLAUDE.md), the lemma under PLANT-BIAS, DECOMP, INDUCED-FAMILY, MULTI-STAR:
     |E_p[(-1)^Q]|^2 <= E_h (1 - pi_0)^(sigma_h(Q)/2)    for every GF(2) polynomial Q of degree <= 3, p <= 1/2,
   h iid Bernoulli(s), s = 2p(1-p), M_h = sum_i h_i C_i (C_i the slices of the cubic part), sigma_h = rank of the
   rows of M_h indexed by supp h, pi_0 = 2 p*(1 - p*), p* = p^2/(p^2 + (1-p)^2).
   Earlier checks: 60 random polynomials by the author, 60 by audit run 118. Here: ALL polynomials.
   Left side from the truth table (Walsh-Hadamard transform over all linear parts), right side from the definition
   of sigma_h (own slices, own rank). Doubles; a violation is lhs > rhs + 1e-12.
   Usage: prog N mode     mode 0: all cubic parts, quadratic part 0, all linear parts          (N <= 6)
                          mode 1: all cubic parts x all quadratic parts x all linear parts     (N <= 5)
                          mode 2: all cubic parts, one pseudo-random quadratic part each, all linear parts (N <= 6) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#define NP 12
static int N,n,ntri,npr; static int ta[20],tb[20],tc[20]; static uint64_t tmask[20],pmask[15];
static double P[NP],S[NP],B[NP],wx[NP][64],wh[NP][7],bpow[NP][7];
static uint64_t rng=88172645463325252ULL; static uint64_t rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
int main(int argc,char**argv){
  N=atoi(argv[1]);int mode=atoi(argv[2]);n=1<<N;
  for(int k=1;k<=10;k++)P[k-1]=k/20.0;P[10]=exp(-2.0);P[11]=0.01;
  for(int a=0;a<NP;a++){double p=P[a],ps=p*p/(p*p+(1-p)*(1-p));S[a]=2*p*(1-p);B[a]=1-2*ps*(1-ps);
    for(int x=0;x<n;x++)wx[a][x]=pow(p,__builtin_popcount(x))*pow(1-p,N-__builtin_popcount(x));
    for(int c=0;c<=N;c++){wh[a][c]=pow(S[a],c)*pow(1-S[a],N-c);bpow[a][c]=pow(B[a],c/2.0);}}
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){uint64_t m=0;for(int x=0;x<n;x++)if((x>>i&1)&&(x>>j&1))m|=1ULL<<x;pmask[npr++]=m;
    for(int l=j+1;l<N;l++){uint64_t t=0;for(int x=0;x<n;x++)if((x>>i&1)&&(x>>j&1)&&(x>>l&1))t|=1ULL<<x;ta[ntri]=i;tb[ntri]=j;tc[ntri]=l;tmask[ntri++]=t;}}
  long long polys=0,viol=0;double worst=0,worstnz=0;int wp=-1;uint32_t wc=0;
  for(uint32_t cm=0;cm<(1u<<ntri);cm++){
    unsigned C[6][6];for(int i=0;i<N;i++)for(int j=0;j<N;j++)C[i][j]=0;uint64_t tt=0;
    for(int t=0;t<ntri;t++)if(cm>>t&1){int a=ta[t],b=tb[t],c=tc[t];tt^=tmask[t];
      C[a][b]|=1u<<c;C[a][c]|=1u<<b;C[b][a]|=1u<<c;C[b][c]|=1u<<a;C[c][a]|=1u<<b;C[c][b]|=1u<<a;}
    int cnt[7][7];for(int i=0;i<=N;i++)for(int j=0;j<=N;j++)cnt[i][j]=0;
    for(int h=0;h<n;h++){unsigned rows[6];int nr=0;
      for(int i=0;i<N;i++)if(h>>i&1){unsigned r=0;for(int j=0;j<N;j++)if(h>>j&1)r^=C[j][i];rows[nr++]=r;}
      int rk=0;for(int c=0;c<N;c++){int pv=-1;for(int i=rk;i<nr;i++)if(rows[i]>>c&1){pv=i;break;}if(pv<0)continue;
        unsigned t=rows[pv];rows[pv]=rows[rk];rows[rk]=t;for(int i=0;i<nr;i++)if(i!=rk&&(rows[i]>>c&1))rows[i]^=rows[rk];rk++;}
      cnt[__builtin_popcount(h)][rk]++;}
    double rhs[NP];for(int a=0;a<NP;a++){double r=0;for(int c=0;c<=N;c++)for(int g=0;g<=N;g++)if(cnt[c][g])r+=cnt[c][g]*wh[a][c]*bpow[a][g];rhs[a]=r;}
    uint32_t q0=0,q1=1;if(mode==1)q1=1u<<npr;if(mode==2){q0=(uint32_t)(rnd()>>20)&((1u<<npr)-1);q1=q0+1;}
    for(uint32_t qm=q0;qm<q1;qm++){uint64_t t2=tt;for(int a=0;a<npr;a++)if(qm>>a&1)t2^=pmask[a];
      for(int a=0;a<NP;a++){double buf[64];for(int x=0;x<n;x++)buf[x]=(t2>>x&1)?-wx[a][x]:wx[a][x];
        for(int h=1;h<n;h<<=1)for(int x=0;x<n;x+=h<<1)for(int y=x;y<x+h;y++){double u=buf[y],v=buf[y+h];buf[y]=u+v;buf[y+h]=u-v;}
        for(int L=0;L<n;L++){double l=buf[L]*buf[L];if(l>rhs[a]+1e-12)viol++;double ra=l/rhs[a];
          if(ra>worst)worst=ra;if(cm&&ra>worstnz){worstnz=ra;wp=a;wc=cm;}}}
      polys+=n;}
  }
  printf("N=%d mode=%d: polynomials=%lld, values of p=%d (k/20 for k=1..10, e^-2, 0.01): violations=%lld, max ratio=%.12f, max ratio with nonzero cubic part=%.6f (p=%.4f, cubic mask %u)\n",
    N,mode,polys,NP,viol,worst,worstnz,wp>=0?P[wp]:0.0,wc);
  return viol!=0;}
