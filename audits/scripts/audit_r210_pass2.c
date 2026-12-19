/* Audit run 295 (pass 2 of row 26c-1, R210): exact subrank of T_G over F_2 by complete search, with no use of
   Theorem A. T_G = sum_v e_{a_1(v)} x ... x e_{a_m(v)} x e_v (last leg private). <r> <= T_G iff there are
   columns c_l(value) in F_2^r (one per leg l and per value of that leg) such that every e_i^{(x)m}, i < r, lies
   in the span of the n tensors u_v = (x)_l c_l(a_l(v)) (the matrix of the last leg is then free).
   All choices of the columns are enumerated. Graphs: all graphs with at least one edge on 3 vertices, and the
   graphs on 4 vertices for which r = alpha + 1 needs at most 30 bits. Output: Q(T_G) and alpha(G).
   gcc -O2 -o r210 audit_r210_pass2.c && ./r210 */
#include <stdio.h>
#include <string.h>
typedef unsigned long long u64;
static int n,m,eu[6],ev[6];
static int alpha(void){ int best=0,S,l; for(S=0;S<(1<<n);S++){ int ok=1; for(l=0;l<m;l++) if((S>>eu[l]&1)&&(S>>ev[l]&1)) ok=0;
  if(ok && __builtin_popcount(S)>best) best=__builtin_popcount(S);} return best; }
/* does <r> restrict? returns -1 if too large */
static int has(int r){ int bits=r*(n-1)*m; if(bits>30) return -1; int val[6][4]; int l,v,i; 
  for(l=0;l<m;l++){ int c=1; for(v=0;v<n;v++){ if(v==eu[l]||v==ev[l]) val[l][v]=0; else val[l][v]=c++; } }
  int dim=1; for(l=0;l<m;l++) dim*=r; u64 tgt[4]; for(i=0;i<r;i++){ int idx=0; for(l=0;l<m;l++) idx=idx*r+i; tgt[i]=1ULL<<idx; }
  u64 code, N=1ULL<<bits; int nv=n-1;
  for(code=0;code<N;code++){ u64 u[4];
    for(v=0;v<n;v++){ u64 t=1; int d=1; for(l=0;l<m;l++){ int col=(code>>(r*(l*nv+val[l][v])))&((1<<r)-1); if(!col){t=0;break;}
        u64 nt=0; int j; for(j=0;j<r;j++) if(col>>j&1) nt|=t<<(j*d); t=nt; d*=r; } u[v]=t; }
    int ok=1; for(i=0;i<r && ok;i++){ int S,f=0; for(S=1;S<(1<<n);S++){ u64 s=0; for(v=0;v<n;v++) if(S>>v&1) s^=u[v]; if(s==tgt[i]){f=1;break;} } ok=f; }
    if(ok) return 1; }
  return 0; }
int main(void){ int E,a,b; long cnt=0,bad=0,skip=0;
  for(n=3;n<=4;n++){ int pe[6][2],np=0; for(a=0;a<n;a++)for(b=a+1;b<n;b++){pe[np][0]=a;pe[np][1]=b;np++;}
    for(E=1;E<(1<<np);E++){ m=0; for(a=0;a<np;a++) if(E>>a&1){eu[m]=pe[a][0];ev[m]=pe[a][1];m++;}
      int al=alpha(); int lo=has(al), hi=(al+1<=4)?has(al+1):-1; 
      if(lo<0||hi<0){ skip++; continue; } cnt++; if(!(lo==1&&hi==0)) bad++;
      printf("n=%d edges=%d mask=%02x alpha=%d : <alpha> %s, <alpha+1> %s\n",n,m,E,al,lo?"yes":"NO",hi?"YES":"no"); fflush(stdout); } }
  printf("graphs decided: %ld ; Q != alpha: %ld ; skipped (search too large): %ld\n",cnt,bad,skip); return 0; }
