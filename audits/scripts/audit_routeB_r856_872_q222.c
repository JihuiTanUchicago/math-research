/* Audit run 188 (rounds 868, 869 of proofs/STATUS_ROUTE_B_CLAUDE.md; Theorem thm:mm of papers/subrank_complexity.tex).
   Independent test of Q(<2,2,2>) = 2 over F_p, NOT using the uniform form R186.
   <2,2,2> = sum e_ab (x) e_bc (x) e_ca.  A restriction to <3> is a triple of linear maps; writing the rows of the
   first two maps as 2x2 matrices A_1..A_3, B_1..B_3 and those of the third as C_1..C_3, the restricted tensor is
   tr(A_i B_j C_k).  A third map with tr(A_i B_j C_k) = [i=j=k] exists iff for every k the product A_k B_k is not in
   the span of the other eight products A_i B_j.  So Q >= 3 iff such A_i, B_j exist; everything is projective in
   each A_i and B_j.  Mode 'full': all unordered triples of projective A's.  Mode 'sym': A_1 in {E_11, I}
   (representatives of the two orbits of X -> g X h^{-1} on projective 2x2 matrices), A_2 < A_3 arbitrary.
   Mode 'ctl': the same search with the product replaced by the coordinatewise product of F^4 (unit tensor <4>,
   which restricts to <3>): positive control, must report witnesses.
   Usage: ./a.out p mode      (p prime)                                                                         */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p, ctl;
static int inv[64];
typedef struct { int v[4]; } V;
static V mul(V a, V b){ V c;
  if (ctl) { for(int i=0;i<4;i++) c.v[i]=a.v[i]*b.v[i]%p; return c; }
  c.v[0]=(a.v[0]*b.v[0]+a.v[1]*b.v[2])%p; c.v[1]=(a.v[0]*b.v[1]+a.v[1]*b.v[3])%p;
  c.v[2]=(a.v[2]*b.v[0]+a.v[3]*b.v[2])%p; c.v[3]=(a.v[2]*b.v[1]+a.v[3]*b.v[3])%p; return c; }
/* rank of n vectors in F_p^4 */
static int rank(V *w, int n){ int m[9][4]; for(int i=0;i<n;i++) memcpy(m[i],w[i].v,sizeof m[i]);
  int r=0; for(int c=0;c<4&&r<n;c++){ int piv=-1; for(int i=r;i<n;i++) if(m[i][c]){piv=i;break;}
    if(piv<0) continue; if(piv!=r){int t[4]; memcpy(t,m[piv],sizeof t); memcpy(m[piv],m[r],sizeof t); memcpy(m[r],t,sizeof t);}
    int iv=inv[m[r][c]]; for(int i=r+1;i<n;i++) if(m[i][c]){ int f=m[i][c]*iv%p; for(int k=c;k<4;k++) m[i][k]=((m[i][k]-f*m[r][k])%p+p)%p; }
    r++; } return r; }
int main(int argc,char**argv){ p=atoi(argv[1]); const char*mode=argv[2]; ctl=!strcmp(mode,"ctl");
  int sym=!strcmp(mode,"sym");
  for(int a=1;a<p;a++) for(int b=1;b<p;b++) if(a*b%p==1) inv[a]=b;
  int N=0; V *P=malloc(sizeof(V)*(p*p*p*p));
  for(int x=1;x<p*p*p*p;x++){ V u; int y=x; for(int i=3;i>=0;i--){u.v[i]=y%p;y/=p;}
    int f=0; while(!u.v[f]) f++; if(u.v[f]==1) P[N++]=u; }
  int *L[3]; for(int j=0;j<3;j++) L[j]=malloc(sizeof(int)*N); int n[3];
  long long triples=0, cand=0, wit=0; long long maxl=0;
  int first[2]; int nfirst;
  V E11={{1,0,0,0}}, I={{1,0,0,1}};
  if(sym){ nfirst=2; for(int t=0;t<N;t++){ if(!memcmp(P[t].v,E11.v,sizeof E11.v)) first[0]=t; if(!memcmp(P[t].v,I.v,sizeof I.v)) first[1]=t; } }
  else nfirst=N;
  for(int f=0;f<nfirst;f++){ int i1= sym? first[f] : f;
   for(int i2= sym?0:i1+1;i2<N;i2++) for(int i3=i2+1;i3<N;i3++){ triples++;
    V A[3]={P[i1],P[i2],P[i3]};
    for(int j=0;j<3;j++){ n[j]=0; for(int b=0;b<N;b++){ V w[3]; int c=0; for(int i=0;i<3;i++) if(i!=j) w[c++]=mul(A[i],P[b]);
        int r=rank(w,2); if(r>1) continue; w[2]=mul(A[j],P[b]); if(rank(w,3)==r) continue; L[j][n[j]++]=b; } }
    long long prod=(long long)n[0]*n[1]*n[2]; if(prod>maxl) maxl=prod;
    for(int a=0;a<n[0];a++) for(int b=0;b<n[1];b++){
      V o[8]; o[0]=mul(A[1],P[L[0][a]]); o[1]=mul(A[2],P[L[0][a]]); o[2]=mul(A[0],P[L[1][b]]); o[3]=mul(A[2],P[L[1][b]]);
      if(rank(o,4)>1) continue;
      for(int c=0;c<n[2];c++){ cand++; int B[3]={L[0][a],L[1][b],L[2][c]}; int ok=1;
        for(int k=0;k<3&&ok;k++){ V w[9]; int m=0; for(int i=0;i<3;i++) for(int j=0;j<3;j++) if(!(i==k&&j==k)) w[m++]=mul(A[i],P[B[j]]);
          int r=rank(w,8); w[8]=mul(A[k],P[B[k]]); if(rank(w,9)==r) ok=0; }
        if(ok){ wit++; if(wit==1){ printf("witness A:"); for(int i=0;i<3;i++) printf(" (%d%d%d%d)",A[i].v[0],A[i].v[1],A[i].v[2],A[i].v[3]);
            printf(" B:"); for(int j=0;j<3;j++) printf(" (%d%d%d%d)",P[B[j]].v[0],P[B[j]].v[1],P[B[j]].v[2],P[B[j]].v[3]); printf("\n"); } } } } } }
  printf("p=%d mode=%s projective points=%d A-triples=%lld full checks=%lld max |L1||L2||L3|=%lld witnesses=%lld\n",p,mode,N,triples,cand,maxl,wit);
  return 0; }
