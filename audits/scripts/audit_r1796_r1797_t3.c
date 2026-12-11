/* Audit run 154, second part (R836 (c) partly, R837; MILESTONE_B Sections 664, 665). Independent of the author programs.
   Normal forms over F2, d <= 4. R_t = {x : rank M_x <= t}, N_t[x][y] = [B(x,y) = x] on R_t.
   Counts: singular N_t by corank; max |R_t|; forms repaired with exactly corank modified rows
   (row of x replaced by [B(x,y) = x + c], c nonzero in im M_x); for corank 1: successful single modifications
   by fibre rank and by target 0 / other. Cycle statistics (nu, tau, overlaps) are NOT computed here.
   Usage: prog d t.   gcc -O2 -fopenmp */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d, n, T;
static int rk(const unsigned *v, int m){ unsigned p[16]={0}; int r=0; for(int i=0;i<m;i++){ unsigned x=v[i]; while(x){ int c=__builtin_ctz(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
int main(int argc,char**argv){ d=atoi(argv[1]); T=atoi(argv[2]); n=1<<d; int nb=d*d*(d-1)/2; long N=1L<<nb;
  long sing=0, cor[5]={0}, rep=0, succ=0, byrank[5]={0}, t0=0, maxR=0;
  #pragma omp parallel for schedule(dynamic,4096) reduction(+:sing,rep,succ,t0) reduction(+:cor[:5],byrank[:5]) reduction(max:maxR)
  for(long f=0;f<N;f++){ unsigned bee[4][4]; int q=0; for(int i=0;i<d;i++){ bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ bee[i][j]=bee[j][i]=(f>>(q*d))&(n-1); q++; } }
    unsigned B[16][16], rank[16], inR=0, im[16];
    for(int x=0;x<n;x++){ unsigned v[4]; for(int j=0;j<d;j++){ unsigned s=0; for(int i=0;i<d;i++) if(x>>i&1) s^=bee[i][j]; v[j]=s; }
      rank[x]=rk(v,d); if((int)rank[x]<=T) inR|=1u<<x; im[x]=0;
      for(int y=0;y<n;y++){ unsigned s=0; for(int j=0;j<d;j++) if(y>>j&1) s^=v[j]; B[x][y]=s; im[x]|=1u<<s; } }
    int m=0, pts[16]; unsigned rows[16]; for(int x=0;x<n;x++) if(inR>>x&1){ pts[m]=x; unsigned r=0; for(int y=0;y<n;y++) if((inR>>y&1)&&B[x][y]==(unsigned)x) r|=1u<<y; rows[m++]=r; }
    if(m>maxR) maxR=m;
    int k=m-rk(rows,m); if(!k) continue; sing++; cor[k]++;
    /* modifications */
    int nm=0, mi[256]; unsigned mr[256], mt[256];
    for(int i=0;i<m;i++){ int x=pts[i]; for(int t=0;t<n;t++){ if(t==x||!(im[x]>>t&1)) continue; unsigned r=0; for(int y=0;y<n;y++) if((inR>>y&1)&&B[x][y]==(unsigned)t) r|=1u<<y; mi[nm]=i; mr[nm]=r; mt[nm++]=t; } }
    unsigned r2[16]; int ok=0;
    if(k==1){ for(int a=0;a<nm;a++){ memcpy(r2,rows,sizeof r2); r2[mi[a]]=mr[a]; if(rk(r2,m)==m){ ok=1; succ++; byrank[rank[pts[mi[a]]]]++; if(mt[a]==0) t0++; } } }
    else if(k==2){ for(int a=0;a<nm&&!ok;a++) for(int b=a+1;b<nm&&!ok;b++){ if(mi[a]==mi[b]) continue; memcpy(r2,rows,sizeof r2); r2[mi[a]]=mr[a]; r2[mi[b]]=mr[b]; if(rk(r2,m)==m) ok=1; } }
    rep+=ok; }
  printf("d=%d t=%d: forms %ld, max |R_t| %ld, singular %ld, corank 1/2/3: %ld/%ld/%ld, repaired with corank modifications %ld\n",d,T,N,maxR,sing,cor[1],cor[2],cor[3],rep);
  printf(" corank-1 forms: successful single modifications %ld; fibre rank 1/2/3/4: %ld/%ld/%ld/%ld; target 0: %ld\n",succ,byrank[1],byrank[2],byrank[3],byrank[4],t0);
  return 0; }
