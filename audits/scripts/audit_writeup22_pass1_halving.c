/* Audit run 215, write-up Section 22 (22.2, 22.3): end-to-end test of the chain
   C1496 (per y)  =>  bias(T) <= bias(Phi T)^c, c = log2(4/3)   (R709)
   on symmetric 4-linear forms T over F2^N, Phi(T)(x,y,z) = T(x,x,y,z), B_y(x,z) = T(x,z,y,.).
   Usage: prog N mode [samples seed]
     mode 0: ALL realizable T (entry depends only on the support set of the index tuple), N <= 4
     mode 1: random realizable T;  mode 2: random symmetric T (entries indexed by multisets)
   For N <= 4 the per-y inequality is a theorem modulo R713 + R710 (ii); for N >= 5 it is a hostile test of C1496.
   gcc -O2 -o wr22 audit_writeup22_pass1_halving.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXN 6
static int N; static unsigned T4[MAXN][MAXN][MAXN][MAXN];
static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (unsigned)(rs>>11); }
static int rankv(unsigned *v,int k){ int r=0; unsigned b[MAXN]; for(int i=0;i<k;i++){ unsigned x=v[i]; for(int j=0;j<r;j++){ unsigned y=x^b[j]; if(y<x) x=y; } if(x) b[r++]=x; } return r; }
static long long nviol_y=0, nviol_j=0, neq_y=0, nforms=0; static int maxrk=0; static double maxratio=0; static long long hist_rk[MAXN+1];
static void process(void){
  unsigned M[MAXN][MAXN][MAXN]; /* M[w][a][b] = mask over c */
  for(int w=0;w<N;w++)for(int a=0;a<N;a++)for(int b=0;b<N;b++){ unsigned m=0; for(int c=0;c<N;c++) if(T4[a][b][c][w]) m|=1u<<c; M[w][a][b]=m; }
  int S=1<<N; static unsigned char cnt_ok; (void)cnt_ok;
  long long cnt[1<<MAXN]; memset(cnt,0,sizeof cnt);
  long long numT=0, numP=0;
  for(int x=0;x<S;x++){
    unsigned P[MAXN][MAXN]; for(int w=0;w<N;w++)for(int b=0;b<N;b++){ unsigned m=0; for(int a=0;a<N;a++) if(x>>a&1) m^=M[w][a][b]; P[w][b]=m; }
    for(int z=0;z<S;z++){
      unsigned V[MAXN]; for(int w=0;w<N;w++){ unsigned m=0; for(int b=0;b<N;b++) if(z>>b&1) m^=P[w][b]; V[w]=m; }
      int r=rankv(V,N); numT += 1LL<<(N-r); if(x==z) numP += 1LL<<(N-r);
      for(int y=0;y<S;y++){ int ok=1; for(int w=0;w<N;w++) if(__builtin_parity(V[w]&y)){ok=0;break;} cnt[y]+=ok; }
    }
  }
  long long s=0; for(int y=0;y<S;y++) s+=cnt[y];
  if(s!=numT){ printf("INTERNAL MISMATCH\n"); exit(1); }
  for(int y=0;y<S;y++){
    unsigned d[MAXN]; for(int a=0;a<N;a++){ unsigned v=0; for(int w=0;w<N;w++) if(__builtin_parity(M[w][a][a]&y)) v|=1u<<w; d[a]=v; }
    int rk=rankv(d,N); if(rk>maxrk) maxrk=rk; hist_rk[rk]++;
    long long lhs=cnt[y], rhs=1LL<<(2*N); for(int i=0;i<rk;i++){ lhs*=4; rhs*=3; }
    if(lhs>rhs) nviol_y++; else if(lhs==rhs && rk>0) neq_y++;
  }
  double aT=3.0*N-log2((double)numT), aP=2.0*N-log2((double)numP);
  if(aT>1e-12){ double q=aP/aT; if(q>maxratio) maxratio=q; if(q>1.0/log2(4.0/3.0)+1e-9) nviol_j++; }
  else if(aP>1e-12) nviol_j++;
  nforms++;
}
int main(int argc,char**argv){
  N=atoi(argv[1]); int mode=atoi(argv[2]); long long samples=argc>3?atoll(argv[3]):0; rs=argc>4?atoll(argv[4])*2654435761ULL+88172645463325252ULL:88172645463325252ULL;
  int S=1<<N;
  if(mode==0||mode==1){
    int idx[1<<MAXN], k=0; for(int m=1;m<S;m++) idx[m]=(__builtin_popcount(m)<=4)?k++:-1;
    long long total = mode==0 ? (1LL<<k) : samples;
    for(long long it=0; it<total; it++){
      unsigned long long bits = mode==0 ? (unsigned long long)it : (((unsigned long long)rnd()<<32) ^ ((unsigned long long)rnd()<<11) ^ rnd());
      if(mode==1 && k>53){ bits ^= (unsigned long long)rnd()<<40; }
      for(int a=0;a<N;a++)for(int b=0;b<N;b++)for(int c=0;c<N;c++)for(int w=0;w<N;w++){ int m=(1<<a)|(1<<b)|(1<<c)|(1<<w); T4[a][b][c][w]=(bits>>idx[m])&1; }
      process();
    }
    printf("N=%d mode=%d (realizable, %d coordinates) ",N,mode,k);
  } else {
    for(long long it=0; it<samples; it++){
      for(int a=0;a<N;a++)for(int b=a;b<N;b++)for(int c=b;c<N;c++)for(int w=c;w<N;w++){ unsigned v=rnd()&1; int p[4]={a,b,c,w};
        for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int l=0;l<4;l++)for(int q=0;q<4;q++) if(i!=j&&i!=l&&i!=q&&j!=l&&j!=q&&l!=q) T4[p[i]][p[j]][p[l]][p[q]]=v; }
      process();
    }
    printf("N=%d mode=2 (general symmetric) ",N);
  }
  printf("forms=%lld  per-y violations of C1496=%lld  per-y equality cases (rank D_y > 0)=%lld  max rank D_y=%d  Jensen violations=%lld  max arank(Phi T)/arank(T)=%.4f (C=%.4f)\n",
    nforms,nviol_y,neq_y,maxrk,nviol_j,maxratio,1.0/log2(4.0/3.0));
  printf("   histogram of rank D_y over (T, y): "); for(int i=0;i<=N;i++) printf("%d:%lld ",i,hist_rk[i]); printf("\n");
  return 0; }
