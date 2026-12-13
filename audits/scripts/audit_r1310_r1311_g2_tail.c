/* Audit run 196: independent re-implementation of the G2 signed-tail computations of
   proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 170, 171 (rounds 1310, 1311; C1298, C1299).
   G2(W) = [exists x: deg x >= d and tri(x) >= t]; W = G(n, 1/2); K = random vertex set (each vertex with prob kappa/n);
   f(U) = G2(W + clique on U), U inside K; Tail_{v0}(f) = sum over V inside K, |V| >= v0, of the Moebius coefficient of f.
   Tail is computed by the truncated formula f(K) - sum_{|U| < v0} f(U) (-1)^(v0-1-|U|) C(k-|U|-1, v0-1-|U|), and (mode check)
   also by the full Moebius transform over all subsets of K; the two must agree.
   usage: ./a.out n S v0 seed d t [u [check]]   (n <= 128; d = t = 0: print pilot thresholds d, t as the author defines them;
   u > 0: gate G4 = [exists x: deg x >= d and tri(x) >= t and c4(x) >= u] of Section 172, c4(x) = sum_{b != x} C(codeg(x, b), 2);
   a ninth argument switches on the full-Moebius check)
   build: gcc -O2 -o g2tail audit_r1310_r1311_g2_tail.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t rnd(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static void seedr(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
static inline double urand(void){return (rnd()>>11)*(1.0/9007199254740992.0);}
static inline int pc(u128 x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
static int n,d,t,u4=0;
static u128 A[128],B[128];
static void gen(void){
  for(int i=0;i<n;i++)A[i]=0;
  for(int i=0;i<n;i++){ uint64_t r0=rnd(),r1=rnd(); u128 r=((u128)r1<<64)|r0;
    for(int j=i+1;j<n;j++) if((r>>j)&1){A[i]|=(u128)1<<j;A[j]|=(u128)1<<i;} }
}
static int tri(const u128*M,int x){int c=0;u128 nb=M[x];
  for(int y=0;y<n;y++) if((nb>>y)&1) c+=pc(nb&M[y]); return c/2;}
static int c4(const u128*M,int x){int c=0;u128 nb=M[x];
  for(int b=0;b<n;b++) if(b!=x){int z=pc(nb&M[b]); c+=z*(z-1)/2;} return c;}
static int G2(const u128*M){
  for(int x=0;x<n;x++) if(pc(M[x])>=d && tri(M,x)>=t && (u4==0 || c4(M,x)>=u4)) return 1; return 0;}
static int K[128],k;
static int f(uint32_t mask){ /* mask over positions of K */
  memcpy(B,A,sizeof(u128)*n); u128 U=0;
  for(int i=0;i<k;i++) if((mask>>i)&1) U|=(u128)1<<K[i];
  for(int i=0;i<k;i++) if((mask>>i)&1) B[K[i]]|=U&~((u128)1<<K[i]);
  return G2(B);}
static double binom(int a,int b){ if(b<0||b>a) return 0; double r=1; for(int i=1;i<=b;i++) r=r*(a-b+i)/i; return r;}
int main(int argc,char**argv){
  if(argc<7){fprintf(stderr,"usage\n");return 1;}
  n=atoi(argv[1]); long S=atol(argv[2]); int v0=atoi(argv[3]); seedr(strtoull(argv[4],0,10)); d=atoi(argv[5]); t=atoi(argv[6]);
  if(argc>7) u4=atoi(argv[7]); int check=argc>8; double kappa=6.0;
  if(d==0){ /* pilot: d = median of the 5th largest degree; t = 1 + median of max tri over vertices with deg >= d */
    int P=2001; static int v5[4001],mx[4001]; static int dg[4001][128],tr[4001][128];
    for(int p=0;p<P;p++){gen(); int ds[128]; for(int x=0;x<n;x++){dg[p][x]=ds[x]=pc(A[x]); tr[p][x]=tri(A,x);}
      for(int a=0;a<n;a++)for(int b=a+1;b<n;b++) if(ds[b]>ds[a]){int z=ds[a];ds[a]=ds[b];ds[b]=z;} v5[p]=ds[4];}
    int cmp(const void*a,const void*b){return *(int*)a-*(int*)b;}
    qsort(v5,P,sizeof(int),cmp); d=v5[P/2];
    for(int p=0;p<P;p++){int m=0; for(int x=0;x<n;x++) if(dg[p][x]>=d && tr[p][x]>m) m=tr[p][x]; mx[p]=m;}
    qsort(mx,P,sizeof(int),cmp); printf("pilot (%d graphs): d = %d, t = %d\n",P,d,mx[P/2]+1); return 0; }
  long N=(long)n*(n-1)/2, nonconst=0, nonzero=0, checked=0, mism=0; double sum=0,sum2=0,sabs=0;
  static signed char fv[1<<20];
  for(long it=0;it<S;it++){
    gen(); k=0; for(int x=0;x<n;x++) if(urand()<kappa/n) K[k++]=x;
    if(k<v0||k>20) continue;
    uint32_t full=(1u<<k)-1; int fK=f(full), f0=G2(A);
    if(fK==f0) continue;
    nonconst++;
    double tail=fK;
    for(uint32_t m=0;m<=full;m++){ int j=__builtin_popcount(m); if(j>=v0) continue;
      if(f(m)) tail-=(((v0-1-j)&1)?-1.0:1.0)*binom(k-j-1,v0-1-j); }
    if(check && k<=14){ /* full Moebius transform */
      for(uint32_t m=0;m<=full;m++) fv[m]=0;
      static int mu[1<<14]; for(uint32_t m=0;m<=full;m++) mu[m]=f(m);
      for(int i=0;i<k;i++) for(uint32_t m=0;m<=full;m++) if((m>>i)&1) mu[m]-=mu[m^(1u<<i)];
      double tl=0; for(uint32_t m=0;m<=full;m++) if(__builtin_popcount(m)>=v0) tl+=mu[m];
      checked++; if(fabs(tl-tail)>1e-6) mism++; }
    if(tail!=0) nonzero++;
    sum+=tail; sum2+=tail*tail; sabs+=fabs(tail);
  }
  double mean=sum/S, var=sum2/S-mean*mean, se=sqrt(var/S);
  printf("%s n=%d v0=%d d=%d t=%d u=%d S=%ld: Pr[non-constant]=%.4f Pr[tail!=0]=%.4f N*E[tail]=%.2f (se %.2f) N*E|tail|=%.1f signed/abs=%.4f (se %.4f)",
    u4?"G4":"G2",n,v0,d,t,u4,S,(double)nonconst/S,(double)nonzero/S,N*mean,N*se,N*sabs/S,sum/sabs,se*S/sabs);
  if(check) printf("  full-Moebius check: %ld samples, %ld mismatches",checked,mism);
  printf("\n"); return 0; }
