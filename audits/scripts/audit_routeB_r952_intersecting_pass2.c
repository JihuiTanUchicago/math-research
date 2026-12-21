/* Audit run 347 (pass 2 of row 26c-5x): data sentence of round 952 of proofs/STATUS_ROUTE_B_CLAUDE.md,
   'the threshold-2 case holds on all 45866 non-slice intersecting supports in [m]^3, m <= 4'.
   Independent enumeration (no networkx, no SAT): all sets of cells of [m]^3 that are pairwise intersecting (any two
   cells share a coordinate) and not contained in one slice, by a clique search in increasing cell order; for each,
   Q >= 2 over F_2 is decided from the definition: there are maps A, B, C with (A (x) B (x) C) T = <2> iff there are
   a1, a2 in F^m, b1, b2 in F^m such that, with v_ij = T(a_i, b_j, .), the vectors v_11, v_22 are linearly
   independent modulo span(v_12, v_21) (then C exists).  Over F_2: v_11, v_22, v_11 + v_22 not in
   {0, v_12, v_21, v_12 + v_21}.  All 2^m x 2^m pairs (a1, a2) and (b1, b2) are tried.
   Control: the same decision on sets with two cells that differ in all three coordinates plus random cells.
   Usage: ./a.out m                                                                                          */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static int m, N; static int cx[64], cy[64], cz[64]; static u64 adj[64];
static long long count, q2, bysize[65];
static int S[64];
static int qge2(const int *cells, int k){
  static unsigned char v[16][16]; int M=1<<m;
  for(int a=0;a<M;a++) for(int b=0;b<M;b++){ unsigned char w=0;
    for(int i=0;i<k;i++){ int c=cells[i]; if((a>>cx[c]&1)&&(b>>cy[c]&1)) w^=1u<<cz[c]; } v[a][b]=w; }
  for(int a1=1;a1<M;a1++) for(int a2=1;a2<M;a2++){ if(a1==a2) continue;
    for(int b1=1;b1<M;b1++){ unsigned char v11=v[a1][b1], v21=v[a2][b1]; if(!v11) continue;
      for(int b2=1;b2<M;b2++){ if(b1==b2) continue; unsigned char v22=v[a2][b2], v12=v[a1][b2];
        if(!v22||v22==v11) continue;
        unsigned char s1=v12, s2=v21, s3=v12^v21, d=v11^v22;
        if(v11==s1||v11==s2||v11==s3||v22==s1||v22==s2||v22==s3||d==s1||d==s2||d==s3) continue;
        return 1; } } }
  return 0; }
static void rec(int k,u64 cand){
  if(k>=2){ int inslice=0;
    for(int f=0;f<3;f++){ int same=1; for(int i=1;i<k;i++){ int a=S[0],b=S[i]; if((f==0?cx[a]!=cx[b]:f==1?cy[a]!=cy[b]:cz[a]!=cz[b])){same=0;break;} } if(same) inslice=1; }
    if(!inslice){ count++; bysize[k]++; if(qge2(S,k)){ q2++; if(q2<=3){ printf("Q >= 2:"); for(int i=0;i<k;i++) printf(" (%d,%d,%d)",cx[S[i]],cy[S[i]],cz[S[i]]); printf("\n"); } } } }
  while(cand){ int c=__builtin_ctzll(cand); cand&=cand-1; S[k]=c; rec(k+1,cand&adj[c]); } }
int main(int argc,char**argv){ m=atoi(argv[1]); N=m*m*m;
  for(int c=0;c<N;c++){ cx[c]=c/(m*m); cy[c]=c/m%m; cz[c]=c%m; }
  for(int c=0;c<N;c++) for(int d=0;d<N;d++) if(c!=d&&(cx[c]==cx[d]||cy[c]==cy[d]||cz[c]==cz[d])) adj[c]|=1ULL<<d;
  rec(0,N==64?~0ULL:((1ULL<<N)-1));
  printf("m=%d: non-slice intersecting sets %lld, with Q_F2 >= 2: %lld; by size:",m,count,q2);
  for(int k=0;k<=64;k++) if(bysize[k]) printf(" %d:%lld",k,bysize[k]); printf("\n");
  /* control: sets containing two cells that differ in all coordinates */
  srand(347); int pos=0, tot=0;
  for(int t=0;t<2000;t++){ int cells[8], k=2+rand()%4; cells[0]=rand()%N; do cells[1]=rand()%N; while(cx[cells[0]]==cx[cells[1]]||cy[cells[0]]==cy[cells[1]]||cz[cells[0]]==cz[cells[1]]);
    int ok=1; for(int i=2;i<k;i++){ cells[i]=rand()%N; for(int j=0;j<i;j++) if(cells[j]==cells[i]) ok=0; } if(!ok) continue;
    tot++; pos+=qge2(cells,k); }
  printf("control (sets with two disjoint cells, 2 to 5 cells): Q_F2 >= 2 in %d of %d\n",pos,tot); return 0; }
