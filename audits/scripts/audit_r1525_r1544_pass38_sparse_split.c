/* Audit run 201 (pass 38). Exhaustive tests of two theorems of proofs/MILESTONE_B_FILTERS_CLAUDE.md that carry the
   status lines of rounds 1531 to 1544 and had been checked on a handful of polynomials only (runs 119, 121):

   SPARSE-VDC (R574, Section 396.1), d = 3:  |E_p[(-1)^P]|^2 <= E 2^(-rank M_h[S,S]/2),
     every coordinate independently in h (prob p), in S - h (prob p), outside S (prob 1 - 2p); M_h = sum_{g in h} C_g.
   SPARSE-VDC, d = 2 (mode 3):               |E_p[(-1)^P]|   <= E_S 2^(-rank M[S,S]/2), S of density 2p.
   SPLIT-PIVOT (R586, Section 408.1):        |E_p[(-1)^P]|^2 <= E (1 - q'^2/2)^(rank M_h[T,T]/2),
     q1 + q2 = 2p, every coordinate independently in h (prob q1/2), in S1 - h (prob q1/2), in T (prob 1 - q1),
     q' = q2/(1 - q1).  Tested with q1 = p (the author's choice) and q1 = p/2.

   Left sides from the truth table (Walsh-Hadamard transform over all linear parts); right sides from the definition
   (own slices, own rank), exactly as integer counts by (size, rank), then evaluated in doubles.
   A violation is lhs > rhs + 1e-12.
   Usage: prog N mode [lo hi]   (cubic masks lo <= cm < hi, default all)
     mode 0: all cubic parts, quadratic part 0, all linear parts                      (N <= 6)
     mode 1: all cubic parts x all quadratic parts x all linear parts                 (N <= 5)
     mode 2: all cubic parts, one pseudo-random quadratic part each, all linear parts (N <= 6)
     mode 3: degree 2: all quadratic parts, all linear parts                          (N <= 6) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#define NP 12
static int N,n,ntri,npr; static int ta[20],tb[20],tc[20],pa[15],pb[15]; static uint64_t tmask[20],pmask[15];
static double P[NP],wx[NP][64];
static uint64_t rng=88172645463325252ULL; static uint64_t rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static int rank_sub(const unsigned*M,unsigned X){ /* rank of M[X,X], M rows as bitmasks */
  unsigned rows[6];int nr=0;for(int i=0;i<N;i++)if(X>>i&1)rows[nr++]=M[i]&X;
  int rk=0;for(int c=0;c<N&&rk<nr;c++){int pv=-1;for(int i=rk;i<nr;i++)if(rows[i]>>c&1){pv=i;break;}if(pv<0)continue;
    unsigned t=rows[pv];rows[pv]=rows[rk];rows[rk]=t;for(int i=rk+1;i<nr;i++)if(rows[i]>>c&1)rows[i]^=rows[rk];rk++;}
  return rk;}
int main(int argc,char**argv){
  N=atoi(argv[1]);int mode=atoi(argv[2]);n=1<<N;unsigned full=n-1;
  for(int k=1;k<=10;k++)P[k-1]=k/20.0;P[10]=exp(-2.0);P[11]=0.01;
  for(int a=0;a<NP;a++){double p=P[a];
    for(int x=0;x<n;x++)wx[a][x]=pow(p,__builtin_popcount(x))*pow(1-p,N-__builtin_popcount(x));}
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){uint64_t m=0;for(int x=0;x<n;x++)if((x>>i&1)&&(x>>j&1))m|=1ULL<<x;pa[npr]=i;pb[npr]=j;pmask[npr++]=m;
    for(int l=j+1;l<N;l++){uint64_t t=0;for(int x=0;x<n;x++)if((x>>i&1)&&(x>>j&1)&&(x>>l&1))t|=1ULL<<x;ta[ntri]=i;tb[ntri]=j;tc[ntri]=l;tmask[ntri++]=t;}}
  if(mode==3){ /* degree 2 */
    long long polys=0,viol=0;double worst=0,worstnz=0;
    for(uint32_t qm=0;qm<(1u<<npr);qm++){unsigned M[6]={0,0,0,0,0,0};uint64_t tt=0;
      for(int a=0;a<npr;a++)if(qm>>a&1){tt^=pmask[a];M[pa[a]]|=1u<<pb[a];M[pb[a]]|=1u<<pa[a];}
      int cnt[7][7]={{0}};for(unsigned X=0;X<(unsigned)n;X++)cnt[__builtin_popcount(X)][rank_sub(M,X)]++;
      for(int a=0;a<NP;a++){double p=P[a],r=0;for(int c=0;c<=N;c++)for(int g=0;g<=N;g++)if(cnt[c][g])r+=cnt[c][g]*pow(2*p,c)*pow(1-2*p,N-c)*pow(2.0,-g/2.0);
        double buf[64];for(int x=0;x<n;x++)buf[x]=(tt>>x&1)?-wx[a][x]:wx[a][x];
        for(int h=1;h<n;h<<=1)for(int x=0;x<n;x+=h<<1)for(int y=x;y<x+h;y++){double u=buf[y],v=buf[y+h];buf[y]=u+v;buf[y+h]=u-v;}
        for(int L=0;L<n;L++){double l=fabs(buf[L]);if(l>r+1e-12)viol++;double ra=l/r;if(ra>worst)worst=ra;if(qm&&ra>worstnz)worstnz=ra;}}
      polys+=n;}
    printf("N=%d mode=3 (SPARSE-VDC, d = 2): polynomials=%lld, values of p=%d: violations=%lld, max ratio=%.12f, with nonzero quadratic part=%.12f\n",N,polys,NP,viol,worst,worstnz);
    return viol!=0;}
  uint32_t lo=0,hi=1u<<ntri;if(argc>4){lo=strtoul(argv[3],0,10);hi=strtoul(argv[4],0,10);}
  long long polys=0,viol[3]={0,0,0};double worst[3]={0,0,0},worstnz[3]={0,0,0};int wp[3]={-1,-1,-1};uint32_t wc[3]={0,0,0};
  if(mode==2)for(uint32_t cm=0;cm<lo;cm++)rnd();
  for(uint32_t cm=lo;cm<hi;cm++){
    unsigned C[6][6];for(int i=0;i<N;i++)for(int j=0;j<N;j++)C[i][j]=0;uint64_t tt=0;
    for(int t=0;t<ntri;t++)if(cm>>t&1){int a=ta[t],b=tb[t],c=tc[t];tt^=tmask[t];
      C[a][b]|=1u<<c;C[a][c]|=1u<<b;C[b][a]|=1u<<c;C[b][c]|=1u<<a;C[c][a]|=1u<<b;C[c][b]|=1u<<a;}
    int cs[7][7],ct[7][7];for(int i=0;i<=N;i++)for(int j=0;j<=N;j++)cs[i][j]=ct[i][j]=0;
    for(unsigned d=0;d<(unsigned)n;d++){unsigned M[6];
      for(int i=0;i<N;i++){unsigned r=0;for(int j=0;j<N;j++)if(__builtin_popcount(C[i][j]&d)&1)r|=1u<<j;M[i]=r;}
      unsigned rest=full&~d;
      for(unsigned a=rest;;a=(a-1)&rest){unsigned S=d|a;
        cs[__builtin_popcount(S)][rank_sub(M,S)]++;      /* SPARSE-VDC: block on S = h + (S - h) */
        ct[__builtin_popcount(S)][rank_sub(M,full&~S)]++; /* SPLIT-PIVOT: S1 = d + a, block on T = complement */
        if(!a)break;}}
    double rhs[3][NP];
    for(int a=0;a<NP;a++){double p=P[a],r=0;
      for(int c=0;c<=N;c++)for(int g=0;g<=N;g++)if(cs[c][g])r+=cs[c][g]*pow(p,c)*pow(1-2*p,N-c)*pow(2.0,-g/2.0);
      rhs[0][a]=r;
      for(int v=1;v<=2;v++){double q1=(v==1)?p:p/2,q2=2*p-q1,qq=q2/(1-q1),base=1-qq*qq/2;r=0;
        for(int c=0;c<=N;c++)for(int g=0;g<=N;g++)if(ct[c][g])r+=ct[c][g]*pow(q1/2,c)*pow(1-q1,N-c)*pow(base,g/2.0);
        rhs[v][a]=r;}}
    uint32_t q0=0,q1=1;if(mode==1)q1=1u<<npr;if(mode==2){q0=(uint32_t)(rnd()>>20)&((1u<<npr)-1);q1=q0+1;}
    for(uint32_t qm=q0;qm<q1;qm++){uint64_t t2=tt;for(int a=0;a<npr;a++)if(qm>>a&1)t2^=pmask[a];
      for(int a=0;a<NP;a++){double buf[64];for(int x=0;x<n;x++)buf[x]=(t2>>x&1)?-wx[a][x]:wx[a][x];
        for(int h=1;h<n;h<<=1)for(int x=0;x<n;x+=h<<1)for(int y=x;y<x+h;y++){double u=buf[y],v=buf[y+h];buf[y]=u+v;buf[y+h]=u-v;}
        for(int L=0;L<n;L++){double l=buf[L]*buf[L];
          for(int v=0;v<3;v++){if(l>rhs[v][a]+1e-12)viol[v]++;double ra=l/rhs[v][a];
            if(ra>worst[v])worst[v]=ra;if(cm&&ra>worstnz[v]){worstnz[v]=ra;wp[v]=a;wc[v]=cm;}}}}
      polys+=n;}
  }
  const char*nm[3]={"SPARSE-VDC d=3","SPLIT-PIVOT q1=p","SPLIT-PIVOT q1=p/2"};
  printf("N=%d mode=%d cubic masks [%u,%u): polynomials=%lld, values of p=%d (k/20 for k=1..10, e^-2, 0.01)\n",N,mode,lo,hi,polys,NP);
  for(int v=0;v<3;v++)printf("  %-18s violations=%lld, max ratio=%.12f, max ratio with nonzero cubic part=%.6f (p=%.4f, cubic mask %u)\n",
    nm[v],viol[v],worst[v],worstnz[v],wp[v]>=0?P[wp[v]]:0.0,wc[v]);
  return (viol[0]||viol[1]||viol[2])!=0;}
