/* Audit run 146 (R767, R768; MILESTONE_B Sections 595, 596). Independent of r1727_plucker.c / r1728_slack.c.
   B(x,z)_k = x_k z_k + sum_{i<j} a[k][i][j] (x_i z_j + x_j z_i), M_x z = B(x,z), R_2 = {x : rank M_x <= 2} (x = 0 included),
   N_2 = |R_2|. For every form (d = 3: 2^9, d = 4: 2^24) computes
     T  = dim over F2 of span{ z -> h(M_x z) : x in R_2, h arbitrary } from TRUTH TABLES (indicators of the fibres of z -> M_x z),
     L  = dim of the sum of the row spaces of M_x, x in R_2,
     Q  = dim span of the wedges of the rank-2 row spaces,
   and checks T >= 1 + L + Q (lemma of R767), counts T > 1 + L + Q, T < N_2 (C1516b at t = 2), 1 + L + Q < N_2 (C1519),
   the row lemma of R768 (row_k . x = x_k; rank 2: exactly one nonzero row-space vector orthogonal to x),
   and the joint histogram of (def, exc) = (#rank2 - Q, L - #rank1).
   Usage: ./a.out d */
#include <stdio.h>
#include <stdlib.h>
static int d; static unsigned char a[4][4][4];
static int ins(unsigned long long *piv, unsigned long long v){ while(v){int c=__builtin_ctzll(v); if(!piv[c]){piv[c]=v;return 1;} v^=piv[c];} return 0; }
int main(int argc,char**argv){
  d=atoi(argv[1]); int np=d*(d-1)/2, nb=d*np, nz=1<<d;
  long forms=0, lemfail=0, Tgt=0, c1516=0, c1519=0, rowfail=0, slack0=0, hist[16][16]={{0}}; int maxT_minus=0;
  for(unsigned long long f=0; f<(1ULL<<nb); f++){
    int b=0; for(int k=0;k<d;k++) for(int i=0;i<d;i++) for(int j=i+1;j<d;j++) a[k][i][j]=(f>>b++)&1;
    unsigned long long pT[64]={0}, pL[64]={0}, pQ[64]={0}; int T=0,L=0,Q=0,n1=0,n2=0,N2=0;
    for(int x=0;x<nz;x++){
      unsigned row[4];
      for(int k=0;k<d;k++){ unsigned r=((x>>k)&1)?(1u<<k):0;
        for(int i=0;i<d;i++) for(int j=i+1;j<d;j++) if(a[k][i][j]){ if((x>>i)&1) r^=1u<<j; if((x>>j)&1) r^=1u<<i; }
        row[k]=r; if((__builtin_popcount(r&x)&1)!=((x>>k)&1)) rowfail++; }
      /* row space by enumeration of all combinations */
      unsigned char in[16]={0}; int cnt=0; unsigned vecs[16];
      for(int s=0;s<nz;s++){ unsigned v=0; for(int k=0;k<d;k++) if((s>>k)&1) v^=row[k]; if(!in[v]){in[v]=1; vecs[cnt++]=v;} }
      if(cnt>4) continue;               /* rank > 2 */
      N2++; if(cnt==2) n1++; if(cnt==4) n2++;
      for(int i=0;i<cnt;i++) if(vecs[i]) L+=ins(pL,vecs[i]);
      if(cnt==4){ unsigned u=0,v=0; for(int i=0;i<4;i++) if(vecs[i]){ if(!u) u=vecs[i]; else if(!v) v=vecs[i]; }
        unsigned long long w=0; int idx=0;
        for(int i=0;i<d;i++) for(int j=i+1;j<d;j++){ if((((u>>i)&(v>>j))^((u>>j)&(v>>i)))&1) w|=1ULL<<idx; idx++; }
        Q+=ins(pQ,w);
        int orth=0; for(int i=0;i<4;i++) if(vecs[i] && !(__builtin_popcount(vecs[i]&x)&1)) orth++; if(orth!=1) rowfail++; }
      /* truth tables: indicator of each fibre of z -> M_x z */
      unsigned long long fib[16]={0};
      for(int z=0;z<nz;z++){ unsigned w=0; for(int k=0;k<d;k++) if(__builtin_popcount(row[k]&z)&1) w|=1u<<k; fib[w]|=1ULL<<z; }
      for(int w=0;w<nz;w++) if(fib[w]) T+=ins(pT,fib[w]);
    }
    forms++;
    if(T<1+L+Q) lemfail++; if(T>1+L+Q){ Tgt++; if(T-(1+L+Q)>maxT_minus) maxT_minus=T-(1+L+Q); }
    if(T<N2) c1516++; if(1+L+Q<N2) c1519++;
    int def=n2-Q, exc=L-n1; if(exc-def==0) slack0++; hist[def][exc]++;
  }
  printf("d=%d forms %ld: lemma T >= 1+L+Q failures %ld; T > 1+L+Q in %ld forms (max excess %d); T < N_2 (C1516b) %ld; 1+L+Q < N_2 (C1519) %ld; row lemma failures %ld; slack 0 in %ld forms\n",
    d,forms,lemfail,Tgt,maxT_minus,c1516,c1519,rowfail,slack0);
  for(int i=0;i<16;i++) for(int j=0;j<16;j++) if(hist[i][j]) printf("  (def,exc)=(%d,%d): %ld\n",i,j,hist[i][j]);
  return 0; }
