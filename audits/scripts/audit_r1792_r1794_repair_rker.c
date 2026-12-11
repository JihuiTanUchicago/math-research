/* Audit run 154 (R832, R833, R834; MILESTONE_B Sections 660, 661, 662). Independent of the author programs.
   Normal forms over F2, d <= 6: B(e_i,e_i) = e_i, B(e_i,e_j) arbitrary symmetric (so B(x,x) = x).
   R_2 = points with rank B(x,.) <= 2. N[x][v] = [B(x,v) = x] on R_2. Arc x -> v: x, v nonzero, distinct, N[x][v] = 1.
   All simple directed cycles of length 3 to 8. Per form with cycles: right kernel of N (basis rho_j), corank.
   R832: every choice of one node x per cycle and a shift type (target x + c with c = x, pred(x), x + pred(x), i.e.
     new row [B(x,y) = 0], [= x + pred], [= pred]); N' invertible (direct rank) against W = (delta_C . rho_j)
     invertible. Also RANDOM deltas (arbitrary vectors on R_2) at the chosen nodes: the lemma is pure linear algebra
     once v_C'(x_C) = [C' = C].
   R833 (a): for y in R_2 and W = span(C): N[x][y] = 1 forces x in W. Local matrix P = N on (R_2 meets W): corank,
     kernel vector z_C; comparison with the auditor formula z_C = 1_C + 1_A (+ 1_0 if odd), A = nonzero points of
     R_2 in W off C. Counts the cycles where R_2 of the RESTRICTED form on W is larger than R_2 meets W (then the
     "evaluation matrix of the restricted form" is not P; auditor finding V1).
   R833 (d): supports of all nonzero right-kernel vectors: cycle nodes / zero / off-cycle in-neighbours of cycle
     nodes / other.
   R833 (c): pairs of cycles with spans meeting only in 0: delta_C . z_C2 for predecessor-type shifts.
   R834: pairs with spans meeting; number of odd predecessor-type choices (out of 2L) per cycle, and of odd
     kernel-indicator choices (out of L); auditor formula for L = 3: 3 + #{nodes with exactly one of the two
     in-neighbour points in A}.
   R835 (run 154, second part): the rule "target pred(x) at one arbitrary node of every cycle": combinations and
     invertibility; cycle nodes in the span of another cycle.
   Usage: prog ex d | prog rnd d seed nforms permille | prog ds seed nforms (direct sums 3 + 3, d = 6).
   gcc -O2 -fopenmp */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
enum { MAXC = 64, NG = 40 };
static int d, n;
static const char *gname[NG] = {"forms","forms with a cycle","corank != number of cycles","R832 choices","R832 criterion agrees",
 "R832 forms with an invertible choice","R832 forms skipped (too many choices)","R832 random-delta tests","R832 random-delta agreements",
 "R833 entries N[x][y] = 1, y in span(C), x outside","cycles","cycles with local corank != 1","cycles with z_C != auditor formula",
 "cycles with z_C not in the right kernel of N","cycles where R_2(restricted form) != R_2 meets span(C)","  of these with length 3",
 "nonzero right-kernel vectors","support: cycle nodes","support: zero node","support: off-cycle in-neighbours of cycle nodes","support: other",
 "pairs of cycles","pairs with spans meeting","R833 (c) pred-type delta_C . z_C2 != 0 on non-meeting pairs","R833 (c) tests",
 "kernel-indicator delta_C . z_C2 != 0 on non-meeting pairs","L = 3 odd-count != auditor formula","local kernel vectors containing the zero node",
 "basis vectors not containing all nodes of exactly one cycle (corank 1 forms)","3-cycles with |A| = 0","3-cycles with |A| = 1","3-cycles with |A| = 2","3-cycles with |A| = 3","R835 node combinations (target pred at every chosen node)","R835 combinations with N' invertible","cycle nodes lying in the span of another cycle",0};
static int rk8(const unsigned char *v, int m){ unsigned char p[8]={0}; int r=0; for(int i=0;i<m;i++){ unsigned x=v[i]; while(x){ int c=__builtin_ctz(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
static int rk64(const u64 *v, int m){ u64 p[64]; memset(p,0,sizeof p); int r=0; for(int i=0;i<m;i++){ u64 x=v[i]; while(x){ int c=__builtin_ctzll(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
/* kernel {z subset of cols : every row has even intersection}; returns dimension, basis in ker[] */
static int kernel(const u64 *rows, int m, u64 cols, u64 *ker){
  u64 piv[64]; int pc[64], np=0; u64 used=0;
  for(int i=0;i<m;i++){ u64 x=rows[i]&cols; for(int j=0;j<np;j++) if(x>>pc[j]&1) x^=piv[j];
    if(!x) continue; int c=__builtin_ctzll(x);
    for(int j=0;j<np;j++) if(piv[j]>>c&1) piv[j]^=x;
    piv[np]=x; pc[np++]=c; used|=1ULL<<c; }
  int k=0;
  for(u64 f=cols&~used;f;f&=f-1){ int c=__builtin_ctzll(f); u64 z=1ULL<<c; for(int j=0;j<np;j++) if(piv[j]>>c&1) z|=1ULL<<pc[j]; ker[k++]=z; }
  return k; }
typedef struct { unsigned char B[64][64]; u64 out[64], in[64], row[64], inR; unsigned char rank[64]; int cyc[MAXC][8], len[MAXC], nc; } W;
static void dfs(W *w, int start, int *path, int k, u64 used){
  int x=path[k-1];
  for(u64 o=w->out[x];o;o&=o-1){ int y=__builtin_ctzll(o);
    if(y==start){ if(k>=3&&w->nc<MAXC){ memcpy(w->cyc[w->nc],path,k*sizeof(int)); w->len[w->nc++]=k; } continue; }
    if(y<start||(used>>y&1)||k>=8) continue;
    path[k]=y; dfs(w,start,path,k+1,used|1ULL<<y); } }
static unsigned rnd(u64 *r){ *r^=*r<<13; *r^=*r>>7; *r^=*r<<17; return (unsigned)(*r>>20); }
static u64 newrow(W *w, int x, int target){ u64 r=0; for(u64 o=w->inR;o;o&=o-1){ int y=__builtin_ctzll(o); if(w->B[x][y]==target) r|=1ULL<<y; } return r; }
#define PAR(x) (__builtin_popcountll(x)&1)
static void analyze(unsigned char bee[6][6], long *g, long odd[9][20], long oddk[9][20], W *w, u64 *rs){
  unsigned char img[64][6]; memset(img[0],0,6); w->inR=0;
  for(int x=1;x<n;x++){ int lo=__builtin_ctz(x), px=x&(x-1); for(int i=0;i<d;i++) img[x][i]=img[px][i]^bee[lo][i]; }
  for(int x=0;x<n;x++){ w->rank[x]=rk8(img[x],d); if(w->rank[x]<=2) w->inR|=1ULL<<x; }
  g[0]++; memset(w->in,0,sizeof w->in);
  for(int x=0;x<n;x++){ w->out[x]=0; w->row[x]=0;
    for(int y=0;y<n;y++){ unsigned v=0; for(int t=y;t;t&=t-1) v^=img[x][__builtin_ctz(t)]; w->B[x][y]=v; }
    if(!(w->inR>>x&1)) continue;
    for(int y=0;y<n;y++) if((w->inR>>y&1)&&w->B[x][y]==x){ w->row[x]|=1ULL<<y; if(x&&y&&x!=y){ w->out[x]|=1ULL<<y; w->in[y]|=1ULL<<x; } } }
  w->nc=0; int path[8];
  for(int x=1;x<n;x++) if(w->out[x]){ path[0]=x; dfs(w,x,path,1,1ULL<<x); }
  if(!w->nc) return;
  g[1]++; int nc=w->nc;
  u64 rows[64]; int pts[64], m=0; for(int x=0;x<n;x++) if(w->inR>>x&1){ pts[m]=x; rows[m++]=w->row[x]; }
  u64 rho[64]; int k=kernel(rows,m,w->inR,rho);
  if(k!=nc){ g[2]++; return; }
  u64 cm[MAXC], sp[MAXC], zc[MAXC], allc=0, innb=0;
  for(int a=0;a<nc;a++){ cm[a]=0; for(int i=0;i<w->len[a];i++) cm[a]|=1ULL<<w->cyc[a][i]; allc|=cm[a]; }
  for(u64 o=allc;o;o&=o-1) innb|=w->in[__builtin_ctzll(o)];
  innb&=~allc;
  /* per cycle */
  for(int a=0;a<nc;a++){ int L=w->len[a], *C=w->cyc[a]; g[10]++;
    u64 s=1; for(int i=0;i<L;i++){ u64 s2=s; for(int e=0;e<n;e++) if(s>>e&1) s2|=1ULL<<(e^C[i]); s=s2; }
    sp[a]=s; u64 SW=w->inR&s;
    for(int i=0;i<m;i++) if(!(s>>pts[i]&1)&&(rows[i]&s)) g[9]+=__builtin_popcountll(rows[i]&s);
    /* restricted rank */
    int bigger=0; for(int x=0;x<n;x++){ if(!(s>>x&1)||(w->inR>>x&1)) continue; unsigned char v[8]; for(int i=0;i<L;i++) v[i]=w->B[x][C[i]]; if(rk8(v,L)<=2) bigger=1; }
    if(bigger){ g[14]++; if(L==3) g[15]++; }
    u64 lr[64]; int lm=0; for(u64 o=SW;o;o&=o-1) lr[lm++]=w->row[__builtin_ctzll(o)]&SW;
    u64 lk[64]; int kd=kernel(lr,lm,SW,lk);
    if(kd!=1){ g[11]++; zc[a]=0; continue; }
    zc[a]=lk[0]; u64 A=SW&~cm[a]&~1ULL; u64 f=cm[a]|A; if(PAR(f)) f|=1;
    if(f!=zc[a]) g[12]++;
    if(zc[a]&1) g[27]++;
    int bad=0; for(int i=0;i<m;i++) if(PAR(rows[i]&zc[a])) bad=1; if(bad) g[13]++;
    if(L==3) g[29+__builtin_popcountll(A)]++;
    int no=0, nk=0, pred3=0;
    for(int i=0;i<L;i++){ int x=C[i], p=C[(i+L-1)%L];
      int o1=PAR((w->row[x]^newrow(w,x,p))&zc[a]), o2=PAR((w->row[x]^newrow(w,x,x^p))&zc[a]);
      no+=o1+o2; nk+=PAR((w->row[x]^newrow(w,x,0))&zc[a]);
      if(L==3){ /* in-neighbour points next to x = C[i]: with x, y = C[i+1], z = C[i+2]: y+z and z+x */
        int y=C[(i+1)%3], z=C[(i+2)%3]; pred3+=((A>>(y^z)&1)+(A>>(z^x)&1))==1; } }
    if(L==3&&no!=3+pred3) g[26]++;
    odd[L][no]++; oddk[L][nk]++; }
  /* supports of all nonzero right-kernel vectors */
  if(k<=10) for(unsigned c=1;c<(1u<<k);c++){ u64 z=0; for(int j=0;j<k;j++) if(c>>j&1) z^=rho[j];
    g[16]++; g[17]+=__builtin_popcountll(z&allc); g[18]+=z&1; g[19]+=__builtin_popcountll(z&innb&~1ULL); g[20]+=__builtin_popcountll(z&~allc&~innb&~1ULL); }
  if(k==1){ int ok=0; for(int a=0;a<nc;a++) if((rho[0]&cm[a])==cm[a]) ok++; if(ok!=1) g[28]++; }
  /* pairs */
  for(int a=0;a<nc;a++) for(int b=0;b<nc;b++){ if(a==b) continue; if(a<b){ g[21]++; if(sp[a]&sp[b]&~1ULL) g[22]++; }
    if((sp[a]&sp[b]&~1ULL)||!zc[b]) continue; int L=w->len[a], *C=w->cyc[a];
    for(int i=0;i<L;i++){ int x=C[i], p=C[(i+L-1)%L]; g[24]+=2;
      g[23]+=PAR((w->row[x]^newrow(w,x,p))&zc[b])+PAR((w->row[x]^newrow(w,x,x^p))&zc[b]);
      g[25]+=PAR((w->row[x]^newrow(w,x,0))&zc[b]); } }
  for(int a=0;a<nc;a++) for(int b=0;b<nc;b++) if(a!=b) g[35]+=__builtin_popcountll(cm[a]&sp[b]);
  /* R832: all choices */
  double tot=1; for(int a=0;a<nc;a++) tot*=3*w->len[a];
  if(tot>200000){ g[6]++; }
  else { int ch[MAXC]; memset(ch,0,sizeof ch); int any=0; u64 r2[64]; int idx[64]; for(int i=0;i<m;i++) idx[pts[i]]=i;
    for(;;){ memcpy(r2,rows,m*sizeof(u64)); u64 Wm[MAXC];
      for(int a=0;a<nc;a++){ int L=w->len[a], i=ch[a]/3, t=ch[a]%3, x=w->cyc[a][i], p=w->cyc[a][(i+L-1)%L];
        u64 nr=newrow(w,x,t==0?0:t==1?(x^p):p), del=w->row[x]^nr; r2[idx[x]]=nr;
        Wm[a]=0; for(int j=0;j<k;j++) if(PAR(del&rho[j])) Wm[a]|=1ULL<<j; }
      int inv=rk64(r2,m)==m, crit=rk64(Wm,nc)==nc; g[3]++; if(inv==crit) g[4]++; if(inv) any=1;
      { int allp=1; for(int a=0;a<nc;a++) if(ch[a]%3!=2) allp=0; if(allp){ g[33]++; g[34]+=inv; } }
      int a=0; while(a<nc&&++ch[a]==3*w->len[a]) ch[a++]=0; if(a==nc) break; }
    if(any) g[5]++; }
  /* R832: random deltas */
  { u64 r2[64]; int idx[64]; for(int i=0;i<m;i++) idx[pts[i]]=i;
    for(int rep=0;rep<8;rep++){ memcpy(r2,rows,m*sizeof(u64)); u64 Wm[MAXC];
      for(int a=0;a<nc;a++){ int x=w->cyc[a][rnd(rs)%w->len[a]]; u64 del=(((u64)rnd(rs)<<40)^((u64)rnd(rs)<<20)^rnd(rs))&w->inR;
        if(rep<4&&nc>1&&a) del=PAR(rnd(rs))?del:0; /* some zero deltas, to exercise the singular side */
        r2[idx[x]]^=del; Wm[a]=0; for(int j=0;j<k;j++) if(PAR(del&rho[j])) Wm[a]|=1ULL<<j; }
      g[7]++; if((rk64(r2,m)==m)==(rk64(Wm,nc)==nc)) g[8]++; } } }
int main(int argc,char**argv){ if(argc<3) return 1; static long gt[NG], todd[9][20], toddk[9][20];
  int mode=argv[1][0]; long N; unsigned pm=0; u64 seed=0;
  if(mode=='e'){ d=atoi(argv[2]); int nb=d*d*(d-1)/2; N=1L<<nb; }
  else if(mode=='r'){ d=atoi(argv[2]); seed=strtoull(argv[3],0,10); N=atol(argv[4]); pm=atoi(argv[5]); }
  else { d=6; seed=strtoull(argv[2],0,10); N=atol(argv[3]); }
  n=1<<d;
  #pragma omp parallel
  { static __thread long g[NG], odd[9][20], oddk[9][20]; W *w=malloc(sizeof(W));
    #pragma omp for schedule(dynamic,4096)
    for(long f=0;f<N;f++){ unsigned char bee[6][6]; u64 r=seed*0x9E3779B97F4A7C15ULL+f*0xD1B54A32D192ED03ULL+1; for(int i=0;i<8;i++) rnd(&r);
      if(mode=='e'){ int q=0; for(int i=0;i<d;i++){ bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ bee[i][j]=bee[j][i]=(f>>(q*d))&(n-1); q++; } } }
      else if(mode=='r'){ for(int i=0;i<d;i++){ bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ unsigned v=0; for(int t=0;t<d;t++) if(rnd(&r)%1000<pm) v|=1<<t; bee[i][j]=bee[j][i]=v; } } }
      else { /* direct sum of two d = 3 forms; half of the blocks are the 3-cycle form x -> y -> z -> x */
        for(int i=0;i<6;i++) for(int j=0;j<6;j++) bee[i][j]=i==j?1<<i:0;
        for(int blk=0;blk<2;blk++){ int o=3*blk; if(rnd(&r)&1){ bee[o][o+1]=bee[o+1][o]=1<<o; bee[o+1][o+2]=bee[o+2][o+1]=1<<(o+1); bee[o][o+2]=bee[o+2][o]=1<<(o+2); }
          else for(int i=0;i<3;i++) for(int j=i+1;j<3;j++) bee[o+i][o+j]=bee[o+j][o+i]=(rnd(&r)&7)<<o; } }
      analyze(bee,g,odd,oddk,w,&r); }
    #pragma omp critical
    { for(int i=0;i<NG;i++) gt[i]+=g[i]; for(int L=0;L<9;L++) for(int i=0;i<20;i++){ todd[L][i]+=odd[L][i]; toddk[L][i]+=oddk[L][i]; } }
    free(w); }
  if(mode=='e') printf("d=%d exhaustive\n",d); else if(mode=='r') printf("d=%d random, seed %s, n=%ld, density %u/1000\n",d,argv[3],N,pm); else printf("direct sums 3+3, seed %s, n=%ld\n",argv[2],N);
  for(int i=0;gname[i];i++) printf(" %-80s %ld\n",gname[i],gt[i]);
  for(int L=3;L<=8;L++) for(int i=0;i<20;i++) if(todd[L][i]) printf(" L=%d: cycles with %d odd predecessor-type choices (of %d): %ld\n",L,i,2*L,todd[L][i]);
  for(int L=3;L<=8;L++) for(int i=0;i<20;i++) if(toddk[L][i]) printf(" L=%d: cycles with %d odd kernel-indicator choices (of %d): %ld\n",L,i,L,toddk[L][i]);
  return 0; }
