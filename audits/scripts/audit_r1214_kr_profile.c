/* Audit run 192: clique-pattern orbital constants C_(K_r)(H) of MILESTONE_B_FILTERS_CLAUDE.md Section 73 (round 1214),
   recomputed from the definition and extended to the FULL profile r = 3 .. k.
   H = Cay(Z_p, Z_p^* minus the class C_0 of d-th powers).  For x in class C_i = g^i C_0 (g the smallest primitive root),
   N_i(s) = number of K_s in the common neighbourhood of 0 and x.  C_(K_r) = N_0(r-2) / avg_{i != 0} N_i(r-2).
   Written from the definition, without the s41 scripts.
   build: gcc -O2 -o /tmp/kr audit_r1214_kr_profile.c ;  usage: /tmp/kr p d [maxs] */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 B;
static B adj[128]; static unsigned long long cnt[130]; static int maxs;
static int ctz(B x){ unsigned long long lo=(unsigned long long)x; if(lo) return __builtin_ctzll(lo); return 64+__builtin_ctzll((unsigned long long)(x>>64)); }
static void rec(B cand,int s){ cnt[s]++; if(s>=maxs) return; while(cand){ int v=ctz(cand); cand&=cand-1; rec(cand&adj[v],s+1);} }
static long pw(long b,long e,long p){ long r=1; b%=p; while(e){ if(e&1) r=r*b%p; b=b*b%p; e>>=1;} return r; }
int main(int argc,char**argv){
  int p=atoi(argv[1]), d=atoi(argv[2]); maxs=argc>3?atoi(argv[3]):127; if(p>127) return 1;
  int g; for(g=2;g<p;g++){ int ok=1; for(int q=2;q<p;q++) if((p-1)%q==0 && pw(g,(p-1)/q,p)==1){ ok=0; break; } if(ok) break; }
  static char inC0[128]; for(int e=0;e<(p-1)/d;e++) inC0[pw(g,(long)d*e,p)]=1;
  static char A[128][128];
  for(int u=0;u<p;u++) for(int w=0;w<p;w++) A[u][w]=(u!=w && !inC0[((u-w)%p+p)%p]);
  static unsigned long long N[16][130]; int top=0;
  for(int i=0;i<d;i++){
    int x=(int)pw(g,i,p); int idx[128], n=0;
    for(int y=0;y<p;y++) if(A[0][y]&&A[x][y]) idx[n++]=y;
    for(int a=0;a<n;a++){ adj[a]=0; for(int b=0;b<n;b++) if(A[idx[a]][idx[b]]) adj[a]|=((B)1)<<b; }
    for(int s=0;s<130;s++) cnt[s]=0;
    B all=0; for(int a=0;a<n;a++) all|=((B)1)<<a; rec(all,0);
    for(int s=0;s<130;s++){ N[i][s]=cnt[s]; if(cnt[s]&&s>top) top=s; }
    printf("p %d d %d class %d (x = %d, %s): codeg %d, largest clique in the common neighbourhood %d\n",p,d,i,x,i?"edge":"non-edge",n,({int t=0;for(int s=0;s<130;s++) if(cnt[s]) t=s; t;}));
  }
  for(int s=1;s<=top;s++){
    double sum=0, best=0; for(int i=1;i<d;i++){ sum+=N[i][s]; if(N[i][s]>best) best=N[i][s]; }
    printf("  K_%d: planted %llu, edge classes", s+2, N[0][s]); for(int i=1;i<d;i++) printf(" %llu",N[i][s]);
    if(sum>0) printf("  C = %.4f  best-class ratio %.4f\n", N[0][s]/(sum/(d-1)), best>0?N[0][s]/best:0.0); else printf("  C = infinity\n");
  }
  return 0; }
