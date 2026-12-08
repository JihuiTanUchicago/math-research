/* Auditor (run 115): independent test of Section 363 (R544) of
   proofs/MILESTONE_B_FILTERS_CLAUDE.md.
   (1) GOOD-EDGE: every graph of positive rank has an edge uv with
       rank(A - u - v) >= rank(A) - 2.
   (2) C1382: P(rank(A_S)/2 >= j) >= P(Bin(r, q^2) >= j), S q-random,
       checked in exact integer arithmetic at q = k/D, k = 1..D-1.
   (3) the mixed recursion itself at the good edge found:
       #S-counts identity  rank(A_S) = 2 + rank(B_{S-u-v}) on D (B = Schur complement).
   usage: prog exh N D        all labelled graphs on N <= 7 vertices
          prog edges N D u-v u-v ...   one graph on N <= 20 vertices
          prog rnd N D G seed p_percent   G random graphs on N <= 14 vertices
   gcc -O2 -o audit_r1501_mixed_pivot audit_r1501_mixed_pivot.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static int N;
static int rk(const unsigned *a, unsigned S){ /* rank of principal submatrix on S */
  unsigned row[24]; int n=0,r=0;
  for(int i=0;i<N;i++) if(S>>i&1) row[n++]=a[i]&S;
  for(int i=0;i<n;i++){ if(!row[i]) continue; unsigned low=row[i]&-row[i]; r++;
    for(int k=i+1;k<n;k++) if(row[k]&low) row[k]^=row[i]; }
  return r;
}
static unsigned long long rng=88172645463325252ULL;
static unsigned long long xr(void){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng; }
static long long nogood=0, domfail=0, schurfail=0, graphs=0, posrank=0, eqcases=0;
static u128 ipow(unsigned b,int e){ u128 x=1; while(e--) x*=b; return x; }
static void test(const unsigned *a, int D){
  unsigned full=(1u<<N)-1; int R=rk(a,full); graphs++;
  if(R==0) return; posrank++;
  int r=R/2;
  /* (1) good edge */
  int gu=-1,gv=-1;
  for(int u=0;u<N&&gu<0;u++) for(int v=u+1;v<N;v++) if(a[u]>>v&1)
    if(rk(a,full&~(1u<<u)&~(1u<<v))>=R-2){ gu=u; gv=v; break; }
  if(gu<0){ nogood++; }
  /* rank table */
  static unsigned char rt[1<<20];
  for(unsigned S=0;S<=full;S++) rt[S]=rk(a,S);
  /* (3) Schur identity at every edge (not only the good one) */
  for(int u=0;u<N;u++) for(int v=u+1;v<N;v++) if(a[u]>>v&1){
    unsigned b[24];
    for(int x=0;x<N;x++){ b[x]=a[x]; if(a[x]>>u&1) b[x]^=a[v]; if(a[x]>>v&1) b[x]^=a[u];
      b[x]&=~(1u<<u)&~(1u<<v); }
    b[u]=b[v]=0;
    unsigned uv=(1u<<u)|(1u<<v);
    /* b must be symmetric with zero diagonal */
    for(int x=0;x<N;x++){ if(b[x]>>x&1) schurfail++; for(int y=0;y<N;y++) if((b[x]>>y&1)!=(b[y]>>x&1)) schurfail++; }
    if(rk(b,full&~uv)!=R-2) schurfail++;
    if(N<=9 || (u==gu&&v==gv)) for(unsigned S=0;S<=full;S++) if((S&uv)==uv) if(rt[S]!=2+rk(b,S&~uv)) schurfail++;
  }
  /* (2) domination */
  long long cnt[12][24]; memset(cnt,0,sizeof cnt);
  for(unsigned S=0;S<=full;S++){ int m=__builtin_popcount(S); for(int j=1;j<=rt[S]/2;j++) cnt[j][m]++; }
  static long long C[12][12]; for(int i=0;i<12;i++){ C[i][0]=1; for(int k=1;k<=i;k++) C[i][k]=C[i-1][k-1]+(k<=i-1?C[i-1][k]:0); }
  for(int k=1;k<D;k++) for(int j=1;j<=r;j++){
    u128 L=0,Rr=0;
    for(int m=0;m<=N;m++) L+=(u128)cnt[j][m]*ipow(k,m)*ipow(D-k,N-m);
    for(int i=j;i<=r;i++) Rr+=(u128)C[r][i]*ipow(k*k,i)*ipow(D*D-k*k,r-i);
    u128 lhs=L*ipow(D,2*r), rhs=Rr*ipow(D,N);
    if(lhs<rhs){ domfail++; if(domfail<5){ printf("DOMFAIL N=%d k=%d/%d j=%d r=%d adj:",N,k,D,j,r); for(int i=0;i<N;i++) printf(" %x",a[i]); printf("\n"); } }
    if(lhs==rhs) eqcases++;
  }
}
int main(int argc,char**argv){
  N=atoi(argv[2]); int D=atoi(argv[3]); unsigned a[24];
  int ne=N*(N-1)/2;
  if(!strcmp(argv[1],"exh")){
    for(unsigned long code=0; code<(1ul<<ne); code++){
      memset(a,0,sizeof a); int b=0;
      for(int i=0;i<N;i++) for(int j=i+1;j<N;j++,b++) if(code>>b&1){ a[i]|=1u<<j; a[j]|=1u<<i; }
      test(a,D);
    }
  } else if(!strcmp(argv[1],"edges")){
    /* prog edges N D u-v u-v ...   (N <= 20; keep D^(N+2r) below 2^127, e.g. D = 8 or 10) */
    memset(a,0,sizeof a);
    for(int i=4;i<argc;i++){ int u,v; sscanf(argv[i],"%d-%d",&u,&v); a[u]|=1u<<v; a[v]|=1u<<u; }
    test(a,D);
  } else {
    long G=atol(argv[4]); rng^=strtoull(argv[5],0,10)*0x9E3779B97F4A7C15ULL; int pp=atoi(argv[6]);
    for(long g=0;g<G;g++){ memset(a,0,sizeof a);
      for(int i=0;i<N;i++) for(int j=i+1;j<N;j++) if((int)(xr()%100)<pp){ a[i]|=1u<<j; a[j]|=1u<<i; }
      test(a,D); }
  }
  printf("N=%d D=%d graphs=%lld positive_rank=%lld no_good_edge=%lld schur_fail=%lld domination_fail=%lld equality_cases=%lld\n",
    N,D,graphs,posrank,nogood,schurfail,domfail,eqcases);
  return 0;
}
