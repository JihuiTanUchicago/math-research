/* Audit run 155 (R839 to R842; MILESTONE_B Sections 667 to 670). Independent of the author programs.
   All normal forms over F2, d <= 4: B symmetric, B(e_i,e_i) = e_i, R_t = {x : rank M_x <= t}, N_t[x][y] = [B(x,y) = x].
   For every corank-1 N_t: v (left kernel, support P), rho (right kernel, support S), s = sum S, p = sum P,
   E = fibres with even pushforward of 1_S; second-moment test A_x = sum over y in S of B(x,y) B(x,y)^T
   (= M_x Q M_x^T). Checks the auditor statement X1: (pushforward odd somewhere) iff A_x != 0, on every fibre.
   Usage: prog d t.   gcc -O2 -fopenmp */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d, n, T;
static int rk(const unsigned *v, int m){ unsigned p[16]={0}; int r=0; for(int i=0;i<m;i++){ unsigned x=v[i]; while(x){ int c=__builtin_ctz(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
/* one kernel vector of a corank-1 system rows[0..m-1] in m unknowns */
static unsigned ker1(const unsigned *rows, int m){ unsigned a[16]; memcpy(a,rows,m*sizeof(unsigned)); int piv[16]; for(int c=0;c<m;c++) piv[c]=-1; int r=0;
  for(int c=0;c<m;c++){ int q=-1; for(int i=r;i<m;i++) if(a[i]>>c&1){q=i;break;} if(q<0) continue; unsigned t=a[q];a[q]=a[r];a[r]=t; for(int i=0;i<m;i++) if(i!=r&&(a[i]>>c&1)) a[i]^=a[r]; piv[c]=r++; }
  for(int c=0;c<m;c++) if(piv[c]<0){ unsigned z=1u<<c; for(int c2=0;c2<m;c2++) if(piv[c2]>=0&&(a[piv[c2]]>>c&1)) z|=1u<<c2; return z; } return 0; }
int main(int argc,char**argv){ d=atoi(argv[1]); T=atoi(argv[2]); n=1<<d; int nb=d*d*(d-1)/2; long N=1L<<nb;
  long c1=0, supf=0, supE=0, offf=0, offE=0, s0=0, bps=0, phi=0, lin=0, x1bad=0, oddS=0, s0sup=0, s0odd=0, s0inS=0, allE=0, sz[17]={0}, singlebad=0, zeroInP=0;
  #pragma omp parallel for schedule(dynamic,4096) reduction(+:c1,supf,supE,offf,offE,s0,bps,phi,lin,x1bad,oddS,s0sup,s0odd,s0inS,allE,singlebad,zeroInP) reduction(+:sz[:17])
  for(long f=0;f<N;f++){ unsigned bee[4][4]; int q=0; for(int i=0;i<d;i++){ bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ bee[i][j]=bee[j][i]=(f>>(q*d))&(n-1); q++; } }
    unsigned B[16][16], inR=0;
    for(int x=0;x<n;x++){ unsigned v[4]; for(int j=0;j<d;j++){ unsigned s=0; for(int i=0;i<d;i++) if(x>>i&1) s^=bee[i][j]; v[j]=s; }
      if(rk(v,d)<=T) inR|=1u<<x;
      for(int y=0;y<n;y++){ unsigned s=0; for(int j=0;j<d;j++) if(y>>j&1) s^=v[j]; B[x][y]=s; } }
    int m=0, pts[16]; unsigned rows[16], cols[16]={0}; for(int x=0;x<n;x++) if(inR>>x&1) pts[m++]=x;
    for(int i=0;i<m;i++){ unsigned r=0; for(int j=0;j<m;j++) if(B[pts[i]][pts[j]]==(unsigned)pts[i]){ r|=1u<<j; cols[j]|=1u<<i; } rows[i]=r; }
    if(m-rk(rows,m)!=1) continue; c1++;
    unsigned rho=ker1(rows,m), v=ker1(cols,m);
    int s=0,p=0,np=0; for(int i=0;i<m;i++){ if(rho>>i&1) s^=pts[i]; if(v>>i&1){ p^=pts[i]; np++; } }
    sz[np]++; if(__builtin_popcount(rho)&1) oddS++;
    if(v&1 && pts[0]==0) zeroInP++;
    if(B[p][s]) bps++;
    int ph[16]={0}, anylin=0, anygood=0, sub=1;
    for(int i=0;i<m;i++){ int x=pts[i], cnt[16]={0}; unsigned A[4]={0};
      for(int j=0;j<m;j++) if(rho>>j&1){ unsigned w=B[x][pts[j]]; cnt[w]++; for(int k=0;k<d;k++) if(w>>k&1) A[k]^=w; }
      int odd=0; for(int w=0;w<n;w++) if(cnt[w]&1) odd=1;
      int quad=0; for(int k=0;k<d;k++) if(A[k]) quad=1;
      if(odd!=quad) x1bad++;
      int insup=v>>i&1;
      if(insup){ supf++; if(!odd) supE++; else anygood=1; if(B[x][s]) anylin=1; for(int w=0;w<n;w++) ph[w]^=cnt[w]&1; if(!(rho>>i&1)) sub=0; if(!s){ s0sup++; s0odd+=odd; } }
      else { offf++; if(!odd) offE++; }
      /* R838 at k = 1: every single modification, prediction against rank */
      if(d<=3||(f&1023)==0) for(int t=0;t<n;t++){ if(t==x) continue; int inim=0; unsigned r=0; for(int y=0;y<n;y++) if(B[x][y]==(unsigned)t) inim=1; if(!inim) continue;
        for(int j=0;j<m;j++) if(B[x][pts[j]]==(unsigned)t) r|=1u<<j; unsigned r2[16]; memcpy(r2,rows,sizeof r2); r2[i]=r;
        int pred=insup&&(__builtin_popcount((r^rows[i])&rho)&1); if(pred!=(rk(r2,m)==m)) singlebad++; } }
    int phn=0; for(int w=0;w<n;w++) if(ph[w]) phn=1;
    phi+=phn; lin+=anylin; if(!s){ s0++; s0inS+=sub; } if(!anygood) allE++; }
  printf("d=%d t=%d: corank-1 forms %ld; |S| odd in %ld; 0 in supp(v) in %ld\n",d,T,c1,oddS,zeroInP);
  printf(" support fibres %ld, in E %ld; off-support fibres %ld, in E %ld; forms with supp(v) inside E %ld\n",supf,supE,offf,offE,allE);
  printf(" B(p,s) != 0: %ld; Phi != 0: %ld; some support fibre with M_x s != 0: %ld; s = 0: %ld (supp v inside S in %ld; support fibres %ld, odd %ld)\n",bps,phi,lin,s0,s0inS,s0sup,s0odd);
  printf(" |supp v| histogram:"); for(int i=1;i<=16;i++) if(sz[i]) printf(" %d:%ld",i,sz[i]); printf("\n");
  printf(" X1 (odd pushforward iff second-moment matrix nonzero) violated at %ld fibres; R838 k = 1 mismatches (sampled forms if d = 4) %ld\n",x1bad,singlebad);
  return 0; }
