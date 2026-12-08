/* Round 1524: support rank sigma_h(P) = rank over F2 of the rows of M_h = sum_i h_i C_i indexed by supp h, for random
   cubics with m = c N monomials on N coordinates, h iid Bernoulli(s), s = 2p(1-p), p = e^(-2). Reports sigma_h / |supp h|.
   Usage: r1524_sigma N c reps seed */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){ int N=atoi(argv[1]); double c=atof(argv[2]); int reps=atoi(argv[3]); srand(atoi(argv[4]));
 long m=(long)(c*N); int W=(N+63)/64; double p=exp(-2.0), s=2*p*(1-p);
 int (*mon)[3]=malloc(sizeof(int[3])*m);
 for(long t=0;t<m;t++){ int a,b,d; do{a=rand()%N;b=rand()%N;d=rand()%N;}while(a==b||b==d||a==d); mon[t][0]=a;mon[t][1]=b;mon[t][2]=d; }
 uint64_t *rows=malloc(sizeof(uint64_t)*(size_t)N*W); char*h=malloc(N);
 double sumratio=0, minratio=9;
 for(int r=0;r<reps;r++){ memset(rows,0,sizeof(uint64_t)*(size_t)N*W); int R=0; for(int i=0;i<N;i++){h[i]=(rand()<s*RAND_MAX); R+=h[i];}
  for(long t=0;t<m;t++){ int v[3]={mon[t][0],mon[t][1],mon[t][2]};
   for(int o=0;o<3;o++){ int a=v[o],b=v[(o+1)%3],d=v[(o+2)%3]; if(!h[a])continue;
    rows[(size_t)b*W+d/64]^=1ULL<<(d%64); rows[(size_t)d*W+b/64]^=1ULL<<(b%64); } }
  /* gaussian elimination on rows in supp h */
  uint64_t *A=malloc(sizeof(uint64_t)*(size_t)R*W); int k=0; for(int i=0;i<N;i++) if(h[i]) memcpy(A+(size_t)(k++)*W,rows+(size_t)i*W,8*W);
  int rank=0; for(int col=0;col<N&&rank<R;col++){ int piv=-1; for(int i=rank;i<R;i++) if(A[(size_t)i*W+col/64]>>(col%64)&1){piv=i;break;}
   if(piv<0)continue; if(piv!=rank) for(int w=0;w<W;w++){uint64_t t2=A[(size_t)piv*W+w];A[(size_t)piv*W+w]=A[(size_t)rank*W+w];A[(size_t)rank*W+w]=t2;}
   for(int i=0;i<R;i++) if(i!=rank && (A[(size_t)i*W+col/64]>>(col%64)&1)) for(int w=0;w<W;w++) A[(size_t)i*W+w]^=A[(size_t)rank*W+w];
   rank++; }
  free(A); double ratio=R?(double)rank/R:1; sumratio+=ratio; if(ratio<minratio)minratio=ratio; }
 printf("N=%d, monomials=%ld (c=%.1f): mean sigma_h/|supp h| = %.4f, min = %.4f over %d samples\n",N,m,c,sumratio/reps,minratio,reps); }
