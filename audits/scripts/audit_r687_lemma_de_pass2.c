/* Audit run 328 (pass 2 of rounds 686 to 690 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md).
   Lemma DE of the Auditor revision of run 173, exhaustively over a finite field GF(q).
   Two rank-2 groups p = {x, x'}, q = {y, y'} with J_p = J_q = {i, j}; everything lives in F^2.
   Data: b-vectors of the four cells, diagonals alpha (group p), beta (group q), not proportional,
   all four entries nonzero.  The c-vectors are DETERMINED by M = B C^T, here by solving
   C^T = B^{-1} diag (computed with the adjugate, then checked against the definition
   b_x c_x^T + b_x' c_x'^T = diag, so the formulas of the revision are not trusted).
   Normalisation used (all are symmetries of the statement): b -> Lambda b, c -> Lambda^{-1} c with
   Lambda diagonal gives b_x(i) = 1 and b_x'(j) = 1 after naming the cells of p so that x covers i
   (possible, checked separately in mode without normalisation for q <= 5); c -> mu c gives alpha_i = 1.
   For every configuration and every sharing pattern (a partial matching pb between {x,x'} and {y,y'}
   among pairs with equal b-vectors, a partial matching pc among pairs with equal c-vectors, no pair
   in both (linearity), not the parity pattern (pb, pc perfect and complementary)), check:
   there are tau and covers x_p of tau(p), x_q of tau(q) sharing no value.
   Also counts the configurations in which SOME pair of covers with distinct indices can share a value
   (the lemma is not vacuous), and checks 'x covers i <=> x' covers j'.
   Usage: ./lemma_de q [full]      q in 2 3 4 5 7 8 9; 'full' = no normalisation (q <= 5)
   Build: gcc -O2 -o lemma_de audit_r687_lemma_de_pass2.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int q, P, K, ad[16][16], ml[16][16], ng[16], iv[16];
static int pmul(int a,int b){ /* GF(P^K), elements base P, modulus below */
  int A[2*3]={0},x[3],y[3]; for(int k=0;k<3;k++){x[k]=a%P;a/=P;y[k]=b%P;b/=P;}
  for(int s=0;s<3;s++)for(int t=0;t<3;t++)A[s+t]=(A[s+t]+x[s]*y[t])%P;
  /* moduli: P=2,K=2: x^2=x+1 ; P=2,K=3: x^3=x+1 ; P=3,K=2: x^2=-1=2 */
  if(K==2&&P==2){ for(int e=2;e>=2;e--){int c=A[e];A[e]=0;A[e-1]=(A[e-1]+c)%P;A[e-2]=(A[e-2]+c)%P;} }
  if(K==3){ for(int e=4;e>=3;e--){int c=A[e];A[e]=0;A[e-2]=(A[e-2]+c)%P;A[e-3]=(A[e-3]+c)%P;} }
  if(K==2&&P==3){ int c=A[2];A[2]=0;A[0]=(A[0]+2*c)%P; }
  int r=0; for(int k=K-1;k>=0;k--) r=r*P+A[k]; return r; }
static int padd(int a,int b){ int r=0,m=1; for(int k=0;k<K;k++){ r+=((a%P+b%P)%P)*m; m*=P; a/=P; b/=P; } return r; }
#define A(a,b) ad[a][b]
#define M(a,b) ml[a][b]
int main(int argc,char**argv){
  q=atoi(argv[1]); int full=argc>2;
  if(q==4){P=2;K=2;} else if(q==8){P=2;K=3;} else if(q==9){P=3;K=2;} else {P=q;K=1;}
  for(int a=0;a<q;a++)for(int b=0;b<q;b++){ad[a][b]=padd(a,b);ml[a][b]=pmul(a,b);}
  for(int a=0;a<q;a++){ for(int b=0;b<q;b++){ if(ad[a][b]==0) ng[a]=b; if(ml[a][b]==1) iv[a]=b; } }
  /* field sanity: associativity, distributivity, inverses */
  for(int a=0;a<q;a++)for(int b=0;b<q;b++)for(int c=0;c<q;c++){
    if(M(M(a,b),c)!=M(a,M(b,c))||M(a,A(b,c))!=A(M(a,b),M(a,c))||A(A(a,b),c)!=A(a,A(b,c))){puts("FIELD TABLE WRONG");return 1;} }
  for(int a=1;a<q;a++) if(M(a,iv[a])!=1){puts("NO INVERSE");return 1;}
  long long conf=0, pats=0, bad=0, nonvac=0, eqfail=0, bothdc=0;
  /* b[cell][coord], cells 0=x 1=x' 2=y 3=y' ; coords 0=i 1=j */
  int b[4][2], c[4][2], al[2], be[2];
  for(int b0=0;b0<q;b0++) for(int b1=0;b1<q;b1++) for(int b2=0;b2<q;b2++) for(int b3=0;b3<q;b3++){
    if(!full && (b0!=1||b3!=1)) continue;
    b[0][0]=b0; b[0][1]=b1; b[1][0]=b2; b[1][1]=b3;
    int dp=A(M(b0,b3),ng[M(b2,b1)]); if(!dp) continue;      /* det [b_x b_x'] */
    for(int y=0;y<q*q*q*q;y++){
      int t=y; b[2][0]=t%q;t/=q; b[2][1]=t%q;t/=q; b[3][0]=t%q;t/=q; b[3][1]=t%q;
      int dq=A(M(b[2][0],b[3][1]),ng[M(b[3][0],b[2][1])]); if(!dq) continue;
      for(al[0]=1;al[0]<q;al[0]++){ if(!full&&al[0]!=1) continue;
      for(al[1]=1;al[1]<q;al[1]++) for(be[0]=1;be[0]<q;be[0]++) for(be[1]=1;be[1]<q;be[1]++){
        if(M(al[0],be[1])==M(al[1],be[0])) continue;       /* rows of D independent */
        /* c from C^T = B^{-1} diag: rows of B^{-1} = (1/det) [[b'_j, -b'_i],[-b_j, b_i]] */
        for(int g=0;g<2;g++){ int *d=g?be:al, dt=g?dq:dp, u=2*g, v=2*g+1, id=iv[dt];
          c[u][0]=M(M(b[v][1],d[0]),id); c[u][1]=M(ng[M(b[v][0],d[1])],id);
          c[v][0]=M(ng[M(b[u][1],d[0])],id); c[v][1]=M(M(b[u][0],d[1]),id);
          for(int r=0;r<2;r++)for(int s=0;s<2;s++){ int m=A(M(b[u][r],c[u][s]),M(b[v][r],c[v][s]));
            if(m!=(r==s?d[r]:0)){puts("M NOT DIAGONAL: formula wrong");return 1;} } }
        conf++;
        int cov[4][2]; for(int u=0;u<4;u++)for(int k=0;k<2;k++) cov[u][k]=(M(b[u][k],c[u][k])!=0);
        for(int g=0;g<2;g++){ int u=2*g,v=2*g+1;
          if(cov[u][0]!=cov[v][1]||cov[u][1]!=cov[v][0]) eqfail++;
          if(!(cov[u][0]||cov[u][1])) eqfail++; }
        if(cov[0][0]&&cov[0][1]&&cov[2][0]&&cov[2][1]) bothdc++;
        int eb[2][2], ec[2][2];
        for(int u=0;u<2;u++)for(int v=0;v<2;v++){
          eb[u][v]=(b[u][0]==b[2+v][0]&&b[u][1]==b[2+v][1]);
          ec[u][v]=(c[u][0]==c[2+v][0]&&c[u][1]==c[2+v][1]); }
        /* partial matchings of {0,1} x {0,1}: encode as 4-bit mask of pairs (u,v) -> bit 2u+v */
        static const int pm[7]={0,1,2,4,8,1|8,2|4};
        int any=0;
        for(int ib=0;ib<7;ib++){ int mb=pm[ib], okb=1;
          for(int e=0;e<4;e++) if((mb>>e&1)&&!eb[e>>1][e&1]) okb=0;
          if(!okb) continue;
          for(int ic=0;ic<7;ic++){ int mc=pm[ic], okc=1;
            for(int e=0;e<4;e++) if((mc>>e&1)&&!ec[e>>1][e&1]) okc=0;
            if(!okc||(mb&mc)) continue;
            if((mb==9&&mc==6)||(mb==6&&mc==9)) continue;   /* parity support, not tight */
            pats++;
            int sh=mb|mc, good=0, shares=0;
            for(int u=0;u<2;u++)for(int v=0;v<2;v++)for(int k=0;k<2;k++)
              if(cov[u][k]&&cov[2+v][1-k]){ if(sh>>(2*u+v)&1) shares=1; else good=1; }
            if(!good) bad++;
            if(shares) any=1;
          } }
        if(any) nonvac++;
      } }
    } }
  printf("GF(%d)%s: configurations %lld, (configuration, pattern) pairs %lld, violations of Lemma DE %lld,\n"
         "  configurations where some cover pair can share a value %lld, cover-equivalence failures %lld,\n"
         "  configurations with both groups direct and crossed %lld\n",
         q, full?" full":"", conf, pats, bad, nonvac, eqfail, bothdc);
  return bad||eqfail;
}
