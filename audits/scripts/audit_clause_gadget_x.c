/* Second AI audit (run 38) of proofs/CLAUSE_GADGET_CLAUDE.md (R200), Step 3.
   Exact test over F_p: is there a restriction of X (3 x 3 x 4, five cells) to <3>?
   Method (independent of the hand proof): a restriction (A, B, C) exists iff there is a
   3 x 4 matrix C and, for i = 1, 2, 3, an element Y_i of the slice space S = span(X_1, X_2, X_3)
   (leg-1 slices, 3 x 4) such that Y_i C^T has its only nonzero column at i, with the three
   columns l_1, l_2, l_3 linearly independent (then B = [l_1 l_2 l_3]^{-1} and A is read off).
   Rows of C may be scaled (scales columns of Y C^T) and permuted (permutes i), and are
   nonzero and pairwise non-proportional (C has rank 3), so C runs over unordered triples of
   points of P^3(F_p). Coefficient vectors of Y run over all nonzero vectors up to scaling.
   Usage: ./a.out p mode   (mode 0: X of R200; mode 1: positive control a.y.s + b.w.r + c.u.t;
                            mode 2: positive control X + cell c (x) u (x) r ... see cells2) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p;
static int X[3][3][4];
static void cell(int a,int b,int c){X[a][b][c]=(X[a][b][c]+1)%p;}
int main(int argc,char**argv){
  p=atoi(argv[1]); int mode=atoi(argv[2]);
  /* leg1: a=0,b=1,c=2 ; leg2: y=0,w=1,u=2 ; leg3: s=0,r=1,t=2,v=3 */
  if(mode==0){cell(0,0,0);cell(1,1,1);cell(1,0,2);cell(2,2,2);cell(2,1,3);}
  if(mode==1){cell(0,0,0);cell(1,1,1);cell(2,2,2);}
  if(mode==2){cell(0,0,0);cell(1,1,1);cell(1,0,2);cell(2,2,2);cell(2,1,3);cell(2,2,3);} /* extra cell c.u.v */
  if(mode==3){cell(0,0,0);cell(1,1,1);cell(2,2,2);cell(2,1,3);} /* X without c5 = b.y.t */
  /* projective points of P^3 */
  static int pts[4000][4]; int np=0;
  for(int lead=0;lead<4;lead++){ int rest=1; for(int k=lead+1;k<4;k++) rest*=p;
    for(int m=0;m<rest;m++){ int mm=m; for(int k=0;k<4;k++) pts[np][k]=0; pts[np][lead]=1;
      for(int k=lead+1;k<4;k++){pts[np][k]=mm%p; mm/=p;} np++; } }
  /* projective coefficient vectors */
  static int cf[4000][3]; int nc=0;
  for(int lead=0;lead<3;lead++){ int rest=1; for(int k=lead+1;k<3;k++) rest*=p;
    for(int m=0;m<rest;m++){ int mm=m; for(int k=0;k<3;k++) cf[nc][k]=0; cf[nc][lead]=1;
      for(int k=lead+1;k<3;k++){cf[nc][k]=mm%p; mm/=p;} nc++; } }
  /* Y(coef)[b][c] precomputed */
  static int Y[4000][3][4];
  for(int q=0;q<nc;q++) for(int b=0;b<3;b++) for(int c=0;c<4;c++){
    int s=0; for(int a=0;a<3;a++) s+=cf[q][a]*X[a][b][c]; Y[q][b][c]=s%p; }
  /* col[q][pt][b] = (Y_q . pt)[b] : column of Y C^T for a row pt of C */
  int (*col)[3]=malloc(sizeof(int[3])*(size_t)nc*np);
  char *zero=malloc((size_t)nc*np);
  for(int q=0;q<nc;q++) for(int j=0;j<np;j++){ int z=1;
    for(int b=0;b<3;b++){ int s=0; for(int c=0;c<4;c++) s+=Y[q][b][c]*pts[j][c]; s%=p; col[(size_t)q*np+j][b]=s; if(s) z=0; }
    zero[(size_t)q*np+j]=z; }
  long long triples=0, found=0;
  static int L[3][4000][3]; int nl[3];
  for(int j1=0;j1<np;j1++) for(int j2=j1+1;j2<np;j2++) for(int j3=j2+1;j3<np;j3++){
    triples++; int js[3]={j1,j2,j3}; nl[0]=nl[1]=nl[2]=0;
    for(int q=0;q<nc;q++){ size_t base=(size_t)q*np;
      int z1=zero[base+j1],z2=zero[base+j2],z3=zero[base+j3];
      if(z1+z2+z3!=2) continue;
      int i = !z1?0:(!z2?1:2);
      memcpy(L[i][nl[i]++],col[base+js[i]],sizeof(int[3])); }
    if(!nl[0]||!nl[1]||!nl[2]) continue;
    int ok=0;
    for(int x=0;x<nl[0]&&!ok;x++) for(int y=0;y<nl[1]&&!ok;y++) for(int z=0;z<nl[2]&&!ok;z++){
      int *u=L[0][x],*v=L[1][y],*w=L[2][z];
      long long d=(long long)u[0]*(v[1]*w[2]-v[2]*w[1])-(long long)u[1]*(v[0]*w[2]-v[2]*w[0])+(long long)u[2]*(v[0]*w[1]-v[1]*w[0]);
      d%=p; if(d) ok=1; }
    if(ok){ if(!found) printf("  first restriction: rows of C = points %d %d %d\n",j1,j2,j3); found++; }
  }
  printf("p=%d mode=%d points=%d coefficient vectors=%d row triples=%lld triples admitting a restriction to <3>=%lld\n",p,mode,np,nc,triples,found);
  return 0; }
