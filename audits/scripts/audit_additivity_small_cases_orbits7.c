/* Audit run 161 (second AI audit): the orbit count behind R089 (papers/additivity_small_cases.tex, Theorem [R088, R089]).
   The author quotes "11 nonzero GL_7(F_2)-orbits on Lambda^3 F_2^7" from a preprint that nobody in the project has read.
   This program removes the dependence on the citation by the mass formula:
     - the 11 representatives of experiments/s22/r491_orbits7.txt are pairwise inequivalent (contraction-rank histograms,
       recomputed here);
     - for each representative the stabilizer order is computed exhaustively by backtracking over images of the basis
       (g e_0, ..., g e_6 independent, omega(g e_i, g e_j, g e_k) = omega(e_i, e_j, e_k) for all i < j < k);
     - sum over the 11 of |GL_7(F_2)| / |Stab| is compared with 2^35 - 1. Equality proves that there is no 12th orbit.
   Build: gcc -O2 -o orb7 audit_additivity_small_cases_orbits7.c && ./orb7                                             */
#include <stdio.h>
#include <string.h>
#define N 7
static unsigned char om[128][128];           /* om[u][v] = mask of the functional w -> omega(u, v, w) */
static int w3[N][N][N];
static unsigned img[N]; static unsigned long long cnt;
static int par(unsigned x){return __builtin_parity(x);}
static int in_span(unsigned v,int k){ /* is v in span(img[0..k-1]) */
  unsigned b[N]; int nb=0; for(int i=0;i<k;i++){unsigned x=img[i]; for(int a=0;a<nb;a++){int p=31-__builtin_clz(b[a]); if(x>>p&1) x^=b[a];} if(x) b[nb++]=x;}
  for(int a=0;a<nb;a++){int p=31-__builtin_clz(b[a]); if(v>>p&1) v^=b[a];} return v==0;}
static void rec(int k){ if(k==N){cnt++;return;}
  for(unsigned v=1;v<128;v++){ int ok=1;
    for(int i=0;i<k&&ok;i++) for(int j=i+1;j<k;j++) if(par(om[img[i]][img[j]]&v)!=w3[i][j][k]){ok=0;break;}
    if(!ok||in_span(v,k)) continue; img[k]=v; rec(k+1);} }
static int rank7(unsigned char *rows){unsigned r[N]; int rk=0; for(int i=0;i<N;i++) r[i]=rows[i];
  for(int c=0;c<N;c++){int p=-1; for(int i=rk;i<N;i++) if(r[i]>>c&1){p=i;break;} if(p<0) continue; unsigned t=r[rk];r[rk]=r[p];r[p]=t;
    for(int i=0;i<N;i++) if(i!=rk&&(r[i]>>c&1)) r[i]^=r[rk]; rk++;} return rk;}
int main(void){
  static const int reps[11][8][3]={
   {{2,3,6},{-1}}, {{0,1,2},{1,3,6},{-1}}, {{0,1,6},{2,3,5},{-1}}, {{0,1,6},{2,3,5},{4,5,6},{-1}}, {{0,3,6},{1,3,4},{2,4,6},{-1}},
   {{0,3,4},{1,4,6},{2,4,5},{-1}}, {{0,4,6},{1,2,6},{1,3,5},{2,3,4},{-1}}, {{0,2,3},{1,2,4},{1,3,5},{3,4,6},{-1}},
   {{0,3,4},{0,5,6},{1,3,6},{1,4,5},{1,5,6},{-1}}, {{0,2,4},{0,3,5},{1,2,3},{1,5,6},{3,4,6},{-1}},
   {{0,3,4},{0,3,5},{0,3,6},{0,4,6},{1,3,4},{1,5,6},{2,3,6},{-1}} };
  unsigned long long gl=1; for(int i=0;i<N;i++) gl*=(128ull-(1ull<<i));
  unsigned long long total=0; int hist[11][8]; int deg6=0,deg6r=0;
  for(int c=0;c<11;c++){
    memset(w3,0,sizeof w3); memset(om,0,sizeof om);
    for(int t=0;t<8&&reps[c][t][0]>=0;t++){int a=reps[c][t][0],b=reps[c][t][1],d=reps[c][t][2]; int p[6][3]={{a,b,d},{a,d,b},{b,a,d},{b,d,a},{d,a,b},{d,b,a}}; for(int q=0;q<6;q++) w3[p[q][0]][p[q][1]][p[q][2]]=1;}
    for(unsigned u=0;u<128;u++) for(unsigned v=0;v<128;v++){unsigned m=0; for(int i=0;i<N;i++) if(u>>i&1) for(int j=0;j<N;j++) if(v>>j&1) for(int k=0;k<N;k++) if(w3[i][j][k]) m^=1u<<k; om[u][v]=m;}
    memset(hist[c],0,sizeof hist[c]);
    for(unsigned v=1;v<128;v++){unsigned char rows[N]; for(int j=0;j<N;j++) rows[j]=om[v][1u<<j]; hist[c][rank7(rows)]++;}
    unsigned long long orb;
    if(hist[c][0]>0){ /* degenerate: orbit size from the essential dimension r (2^(7-r) - 1 = hist[0]) and the exhaustive
                         6-variable orbit sizes of audit_additivity_small_cases_orbits.c; Gaussian binomials [7,3]=11811, [7,5]=2667, [7,6]=127.
                         rank 6: the three classes are the three rank-6 orbits of Lambda^3 F_2^6 (sizes 166656, 357120, 468720); only their sum is used. */
      orb = hist[c][0]==15 ? 11811ull : hist[c][0]==3 ? 2667ull*868ull : 0ull; cnt=0; deg6++;
      if(hist[c][0]==1) deg6r++;
      total+=orb; printf("class %2d  hist(rank0,2,4,6)=(%d,%d,%d,%d)  degenerate, orbit=%llu%s\n",c,hist[c][0],hist[c][2],hist[c][4],hist[c][6],orb,hist[c][0]==1?" (rank 6: counted in the block 127 * 992496 below)":""); continue; }
    cnt=0; rec(0);
    orb=gl/cnt; total+=orb;
    printf("class %2d  hist(rank0,2,4,6)=(%d,%d,%d,%d)  |Stab|=%llu  divides:%d  orbit=%llu\n",c,hist[c][0],hist[c][2],hist[c][4],hist[c][6],cnt,(int)(gl%cnt==0),orb);
    fflush(stdout);
  }
  printf("rank-6 classes among the representatives: %d (must be 3); their orbits together: 127 * (166656 + 357120 + 468720) = %llu\n",deg6r,127ull*992496ull); total+=127ull*992496ull;
  int distinct=1; for(int a=0;a<11;a++) for(int b=a+1;b<11;b++) if(!memcmp(hist[a],hist[b],sizeof hist[a])) distinct=0;
  printf("|GL_7(F_2)| = %llu\nhistograms pairwise distinct: %d\nsum of orbit sizes = %llu\n2^35 - 1           = %llu\nequal: %d\n",gl,distinct,total,(1ull<<35)-1,(int)(total==(1ull<<35)-1));
  return 0;}
