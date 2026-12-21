/* Audit run 347 (pass 2 of row 26c-5w): R213, nu_ind(supp <n,n,n>), exact decision "is there an induced matching
   of size exactly T", new program with a normal form (independent of audit_r213_im_nnn.c, no SAT solver).
   Cells (a,b,c) <-> e_ab (x) e_bc (x) e_ca, a in I, b in J, c in K.  S is an induced matching iff in the tripartite
   graph with edge sets X = {(a,b)}, Y = {(b,c)}, Z = {(c,a)} of the cells of S the cells use pairwise distinct
   edges and the graph has no triangle other than the cells of S.
   Normal form.  The cyclic shift (a,b,c) -> (b,c,a) and S_n x S_n x S_n preserve the support and the property.
   Let t be the maximum, over all 3n vertices, of the number of cells of S at the vertex.  After a cyclic shift the
   maximum is attained in I, after a permutation of I at a = 0; the t cells at a = 0 have distinct b and distinct
   c, so after permutations of J and K they are (0,j,j), j < t.  After a permutation of I \ {0} the degrees
   d_1 >= d_2 >= ... >= d_{n-1}.  All vertex degrees (in I, J, K) are <= t.  The search runs over a = 1, ..., n-1
   in turn, cells of one a in increasing (b,c), and prunes with  k + d_a + (n-1-a) * d_a_max >= T.
   Usage: ./a.out n T [mode]      prints for every t whether a matching of size exactly T exists, with node counts.   */
#include <stdio.h>
#include <stdlib.h>
static int n, T, t, mode; static long long nodes;  /* mode bit 1: no sorting of the degrees d_1 >= d_2 >= ...; bit 2: no cap t on the degrees in J and K (controls: weaker normal forms, larger searches) */
static unsigned X[8], Y[8], Zt[8];  /* X[a]: set of b; Y[b]: set of c; Zt[a]: set of c with (c,a) in Z */
static unsigned Xb[8], Zc[8];       /* Xb[b]: set of a; Zc[c]: set of a */
static int dJ[8], dK[8], S[64], found;
static int ok(int a,int b,int c){
  if((X[a]>>b&1)||(Y[b]>>c&1)||(Zt[a]>>c&1)) return 0;
  if(!(mode&2)&&(dJ[b]>=t||dK[c]>=t)) return 0;
  if(Y[b]&Zt[a]) return 0;                      /* new edge (a,b) would close a triangle with old edges */
  if(Xb[b]&Zc[c]) return 0;                     /* new edge (b,c) */
  for(int b2=0;b2<n;b2++) if((X[a]>>b2&1)&&(Y[b2]>>c&1)) return 0;   /* new edge (c,a) */
  return 1; }
static void add(int a,int b,int c,int k){ X[a]|=1u<<b; Y[b]|=1u<<c; Zt[a]|=1u<<c; Xb[b]|=1u<<a; Zc[c]|=1u<<a; dJ[b]++; dK[c]++; S[k]=a*n*n+b*n+c; }
static void del(int a,int b,int c){ X[a]&=~(1u<<b); Y[b]&=~(1u<<c); Zt[a]&=~(1u<<c); Xb[b]&=~(1u<<a); Zc[c]&=~(1u<<a); dJ[b]--; dK[c]--; }
/* k cells so far; vertex a has da cells so far, next cell index >= start; dmax = bound on d_a (= d_{a-1}) */
static void rec(int a,int da,int start,int k,int dmax){
  nodes++; if(found) return;
  if(k==T){ found=1; printf("  t=%d FOUND:",t); for(int i=0;i<T;i++) printf(" (%d,%d,%d)",S[i]/(n*n),S[i]/n%n,S[i]%n); printf("\n"); return; }
  if(a>=n) return;
  /* close vertex a with degree da: the later vertices have degree <= da */
  if(k+(n-1-a)*((mode&1)?t:da)>=T) rec(a+1,0,0,k,(mode&1)?t:da);
  if(found) return;
  if(da<dmax && k+1<=T){
    /* continuing at a: final d_a <= dmax, later ones <= d_a */
    if(k-da+(n-a)*dmax<T) return;
    for(int i=start;i<n*n;i++){ int b=i/n,c=i%n; if(!ok(a,b,c)) continue;
      add(a,b,c,k); rec(a,da+1,i+1,k+1,dmax); del(a,b,c); if(found) return; } } }
int main(int argc,char**argv){ n=atoi(argv[1]); T=atoi(argv[2]); mode=argc>3?atoi(argv[3]):0; int any=0;
  for(t=(T+n-1)/n;t<=n;t++){ for(int i=0;i<8;i++) X[i]=Y[i]=Zt[i]=Xb[i]=Zc[i]=dJ[i]=dK[i]=0; found=0; nodes=0;
    for(int j=0;j<t;j++) add(0,j,j,j);
    rec(1,0,0,t,t);
    printf("n=%d T=%d mode=%d t=%d: %s (nodes %lld)\n",n,T,mode,t,found?"exists":"none",nodes); fflush(stdout); any|=found; }
  printf("n=%d T=%d: %s\n",n,T,any?"an induced matching of size T EXISTS":"NO induced matching of size T"); return 0; }
