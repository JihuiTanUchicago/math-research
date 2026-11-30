// order of the stabiliser in GL7(F2) of a 3-form on F2^7 (monomial masks as arguments), by backtracking over images of e1..e7.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n=7, C[128][7], R[128], tg[7][7][7], imgs[7]; static unsigned char par[128]; static long long cnt=0;
static char inspan[8][128];
static int Wm(int a,int b){ int x=0; for(int i=0;i<n;i++) if((b>>i)&1) x^=C[a][i]; return x; }
static void rec(int k){
  if(k==n){ cnt++; return; }
  int np=0, Wx[21], t[21];
  for(int i=0;i<k;i++) for(int j=i+1;j<k;j++){ Wx[np]=Wm(imgs[i],imgs[j]); t[np]=tg[i][j][k]; np++; }
  for(int v=1;v<128;v++){ if(R[v]!=R[1<<k]||inspan[k][v]) continue; int ok=1; for(int q=0;q<np;q++) if(par[Wx[q]&v]!=t[q]){ok=0;break;}
    if(!ok) continue; imgs[k]=v; for(int s=0;s<128;s++) inspan[k+1][s]=inspan[k][s]|inspan[k][s^v]; rec(k+1); }
}
int main(int argc,char**argv){ int co[7][7]; memset(co,0,sizeof co); memset(tg,0,sizeof tg);
  for(int a=1;a<argc;a++){ int m=atoi(argv[a]); int id[3],c=0; for(int k=0;k<n;k++) if((m>>k)&1) id[c++]=k;
    tg[id[0]][id[1]][id[2]]=1;
    int P[3][3]={{id[0],id[1],id[2]},{id[1],id[0],id[2]},{id[2],id[0],id[1]}};
    for(int q=0;q<3;q++){ co[P[q][0]][P[q][1]]^=1<<P[q][2]; co[P[q][0]][P[q][2]]^=1<<P[q][1]; } }
  for(int v=0;v<128;v++){ par[v]=__builtin_popcount(v)&1; for(int a=0;a<n;a++){ C[v][a]=0; for(int i=0;i<n;i++) if((v>>i)&1) C[v][a]^=co[i][a]; }
    int rows[7],piv[7],r=0; memcpy(rows,C[v],sizeof rows); int used[7]={0};
    for(int i=0;i<n;i++){ int x=rows[i]; for(int j=0;j<r;j++){ int h=31-__builtin_clz(piv[j]); if((x>>h)&1) x^=piv[j]; } if(x){ piv[r++]=x; } }
    // proper elimination: redo with reduction by highest bit order
    r=0; for(int i=0;i<n;i++){ int x=rows[i]; int changed=1; while(x&&changed){ changed=0; for(int j=0;j<r;j++){ int h=31-__builtin_clz(piv[j]); if((x>>h)&1){ x^=piv[j]; changed=1; } } } if(x) piv[r++]=x; }
    R[v]=r; (void)used; }
  memset(inspan,0,sizeof inspan); inspan[0][0]=1; rec(0); printf("%lld\n",cnt); return 0; }
