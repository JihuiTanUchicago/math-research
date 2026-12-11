/* Audit run 153 (R822, R825, R826, R827; MILESTONE_B Sections 650, 653, 654, 655). Independent of the author
   programs. Normal forms over F2, d <= 6: B(e_i,e_i) = e_i, B(e_i,e_j) arbitrary symmetric (so B(x,x) = x).
   R_2 = points with rank B(x,.) <= 2. N[x][v] = [B(x,v) = x] on R_2 (diagonal ones; the row of 0 is all ones).
   Arc x -> v: x, v nonzero, distinct, N[x][v] = 1. All simple directed cycles of length 3 to 8 are enumerated.
   Per cycle C of length L (statistics by L):
     independence of the points; R_2 meets span(C) off C and 0; nodes with a second nonzero in-neighbour (654.1);
     pendants (exactly one arc from C, none back), beta, selection (u + c_u outside R_2);
     cosets of span(C): size 1 / 2 / >= 3; coset lemma 650.2 (single selected; pair u at c_a, u + c_a at c_(a-1),
     second selected, first not, beta_u = 1);
     ones of the row of a selected pendant: diagonal / partner s + succ(c_s) / annihilated by C / other (650.3);
     partner present but no one there; F(1): (1_C + 1_S) N = 1_Z(2) with the literal Z(2) (650.4);
     tree by the uniform rule (next level = support of the row sum, must avoid the tree so far); tree vector in
     the left kernel; every tree node of level >= 1 has its (unique) parent p with node + p outside R_2;
     nodes of other cycles inside the tree (653.1).
   Per form: pairs of cycles sharing a node (654.2); corank N against the number of cycles; rank of tree vectors.
   Usage: prog ex d | prog rnd d seed nforms permille.   gcc -O2 -fopenmp */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
enum { NL = 9, NS = 30, MAXC = 256 };
static int d, n;
static const char *name[NS] = {"cycles","dependent cycles","R_2 meets span(C) off C and 0","cycle nodes","  with a second nonzero in-neighbour",
 "pendants","  beta = 1","  selected","  selected with beta = 1","cosets of size 1","cosets of size 2","pendants in cosets of size >= 3",
 "single pendant not selected","pair not of the form of 650.2 item 3","row ones: diagonal","row ones: partner","row ones: annihilated by C",
 "row ones: other","partner exists but no one","F(1) fails","Z(2) nonempty","tree rule fails (row sum meets the tree)","tree vector in the left kernel",
 "tree depth >= 2","tree depth >= 3","tree node with node + parent in R_2 or parent not unique","nodes of other cycles in the tree",0};
static const char *gname[] = {"forms","forms with a cycle","pairs of cycles sharing a node","corank != number of cycles","rank of tree vectors != number of cycles",
 "forms with two cycle lengths","cycle cap reached","corank 1","corank 2","corank >= 3",0};
static int rk8(const unsigned char *v, int m){ unsigned char p[8]={0}; int r=0; for(int i=0;i<m;i++){ unsigned x=v[i]; while(x){ int c=__builtin_ctz(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
static int rk64(const u64 *v, int m){ u64 p[64]; memset(p,0,sizeof p); int r=0; for(int i=0;i<m;i++){ u64 x=v[i]; while(x){ int c=__builtin_ctzll(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
typedef struct { unsigned char B[64][64]; u64 out[64], in[64], row[64], inR; unsigned char rank[64]; int cyc[MAXC][8], len[MAXC], nc; } W;
static void dfs(W *w, int start, int *path, int k, u64 used){
  int x=path[k-1];
  for(u64 o=w->out[x];o;o&=o-1){ int y=__builtin_ctzll(o);
    if(y==start){ if(k>=3&&w->nc<MAXC){ memcpy(w->cyc[w->nc],path,k*sizeof(int)); w->len[w->nc++]=k; } continue; }
    if(y<start||(used>>y&1)||k>=8) continue;
    path[k]=y; dfs(w,start,path,k+1,used|1ULL<<y); } }
static void analyze(unsigned char bee[6][6], long st[NL][NS], long *g, W *w){
  unsigned char img[64][6]; memset(img[0],0,6); w->inR=0;
  for(int x=1;x<n;x++){ int lo=__builtin_ctz(x), px=x&(x-1); for(int i=0;i<d;i++) img[x][i]=img[px][i]^bee[lo][i]; }
  for(int x=0;x<n;x++){ w->rank[x]=rk8(img[x],d); if(w->rank[x]<=2) w->inR|=1ULL<<x; }
  g[0]++; memset(w->in,0,sizeof w->in);
  for(int x=0;x<n;x++){ w->out[x]=0; w->row[x]=0; if(!(w->inR>>x&1)) continue;
    for(int y=0;y<n;y++){ unsigned v=0; for(int t=y;t;t&=t-1) v^=img[x][__builtin_ctz(t)]; w->B[x][y]=v;
      if((w->inR>>y&1)&&v==(unsigned)x){ w->row[x]|=1ULL<<y; if(x&&y&&x!=y){ w->out[x]|=1ULL<<y; w->in[y]|=1ULL<<x; } } } }
  w->nc=0; int path[8];
  for(int x=1;x<n;x++) if(w->out[x]){ path[0]=x; dfs(w,x,path,1,1ULL<<x); }
  if(!w->nc) return;
  g[1]++; if(w->nc>=MAXC) g[6]++;
  u64 cm[MAXC], tv[MAXC], allc=0; int lens=0;
  for(int a=0;a<w->nc;a++){ cm[a]=0; for(int i=0;i<w->len[a];i++) cm[a]|=1ULL<<w->cyc[a][i]; allc|=cm[a]; lens|=1<<w->len[a]; }
  if(lens&(lens-1)) g[5]++;
  for(int a=0;a<w->nc;a++) for(int b=a+1;b<w->nc;b++) if(cm[a]&cm[b]) g[2]++;
  for(int a=0;a<w->nc;a++){ int L=w->len[a], *C=w->cyc[a]; long *s=st[L]; s[0]++;
    unsigned char cv[8]; for(int i=0;i<L;i++) cv[i]=C[i];
    int indep=rk8(cv,L)==L; if(!indep) s[1]++;
    u64 sp=1; for(int i=0;i<L;i++){ u64 s2=sp; for(int e=0;e<n;e++) if(sp>>e&1) s2|=1ULL<<(e^C[i]); sp=s2; }
    if(w->inR&sp&~cm[a]&~1ULL) s[2]++;
    for(int i=0;i<L;i++){ s[3]++; if(w->in[C[i]]&(w->in[C[i]]-1)) s[4]++; }
    /* pendants */
    int pend[64], np=0, pc[64], beta[64], sel[64]; u64 isP=0, S=0;
    for(int u=1;u<n;u++){ if(!(w->inR>>u&1)||(cm[a]>>u&1)) continue; int cnt=0, ci=-1;
      for(int i=0;i<L;i++) if(w->out[C[i]]>>u&1){ cnt++; ci=i; }
      if(cnt==1&&!(w->out[u]&cm[a])){ pend[np++]=u; isP|=1ULL<<u; pc[u]=ci; beta[u]=w->B[u][C[(ci+1)%L]]!=0; sel[u]=w->rank[u^C[ci]]>=3;
        s[5]++; s[6]+=beta[u]; s[7]+=sel[u]; s[8]+=sel[u]&&beta[u]; if(sel[u]) S|=1ULL<<u; } }
    for(int i=0;i<np;i++){ int u=pend[i], mates=0, mate=-1;
      for(int j=0;j<np;j++) if(j!=i&&(sp>>(u^pend[j])&1)){ mates++; mate=pend[j]; }
      if(mates==0){ s[9]++; if(!sel[u]) s[12]++; }
      else if(mates>=2) s[11]++;
      else if(u<mate){ s[10]++; int p=u, q=mate, ok=0;
        for(int r=0;r<2;r++){ /* p at c_a, q = p + c_a at c_(a-1) */
          if((p^q)==C[pc[p]]&&pc[q]==(pc[p]+L-1)%L&&sel[q]&&!sel[p]&&beta[p]) ok=1; int t=p; p=q; q=t; }
        if(!ok) s[13]++; } }
    /* rows of selected pendants */
    for(int i=0;i<np;i++){ int u=pend[i]; if(!sel[u]) continue; int partner=u^C[(pc[u]+1)%L];
      if((isP>>partner&1)&&!(w->row[u]>>partner&1)) s[18]++;
      for(u64 o=w->row[u];o;o&=o-1){ int v=__builtin_ctzll(o);
        if(v==u) s[14]++; else if(v==partner&&(isP>>v&1)) s[15]++;
        else { int ann=1; for(int j=0;j<L;j++) if(w->B[v][C[j]]) ann=0; if(ann&&!(cm[a]>>v&1)) s[16]++; else s[17]++; } } }
    /* F(1) with the literal Z(2) */
    u64 E=cm[a]|S, rs=0, Z=0; for(u64 o=E;o;o&=o-1) rs^=w->row[__builtin_ctzll(o)];
    for(int v=1;v<n;v++){ if(!(w->inR>>v&1)||(E>>v&1)||(isP>>v&1)) continue; int ann=1; for(int j=0;j<L;j++) if(w->B[v][C[j]]) ann=0;
      if(ann&&(__builtin_popcountll(w->in[v]&S)&1)) Z|=1ULL<<v; }
    if(rs!=Z) s[19]++; if(Z) s[20]++;
    /* tree by the uniform rule */
    u64 prev=S, lower=cm[a]; int depth=S?1:0, fail=0, badpar=0;
    for(u64 o=S;o;o&=o-1){ int v=__builtin_ctzll(o); if(w->rank[v^C[pc[v]]]<3) badpar=1; }
    while(rs){ if(rs&E){ fail=1; break; }
      for(u64 o=rs;o;o&=o-1){ int v=__builtin_ctzll(o); u64 par=w->in[v]&prev; if(!par||(par&(par-1))||w->rank[v^__builtin_ctzll(par)]<3) badpar=1; }
      lower=E; prev=rs; E|=rs; depth++; rs=0; for(u64 o=E;o;o&=o-1) rs^=w->row[__builtin_ctzll(o)]; }
    (void)lower;
    if(fail) s[21]++; else s[22]++;
    if(depth>=2) s[23]++; if(depth>=3) s[24]++; if(badpar) s[25]++;
    if(E&~cm[a]&allc) s[26]+=__builtin_popcountll(E&~cm[a]&allc);
    tv[a]=E; }
  /* corank of N on R_2 and rank of the tree vectors, one per cycle */
  u64 rows[64]; int m=0; for(int x=0;x<n;x++) if(w->inR>>x&1) rows[m++]=w->row[x];
  int cork=m-rk64(rows,m);
  if(cork!=w->nc) g[3]++; if(rk64(tv,w->nc)!=w->nc) g[4]++;
  g[cork>=3?9:6+cork]++; }
static unsigned rnd(u64 *r){ *r^=*r<<13; *r^=*r>>7; *r^=*r<<17; return (unsigned)(*r>>20); }
int main(int argc,char**argv){ if(argc<3) return 1; d=atoi(argv[2]); n=1<<d; static long tot[NL][NS], gt[16];
  int ex=argv[1][0]=='e'; long N; unsigned pm=0; u64 seed=0;
  if(ex){ int nb=d*d*(d-1)/2; N=1L<<nb; } else { seed=strtoull(argv[3],0,10); N=atol(argv[4]); pm=atoi(argv[5]); }
  #pragma omp parallel
  { static __thread long st[NL][NS], g[16]; W *w=malloc(sizeof(W));
    #pragma omp for schedule(dynamic,4096)
    for(long f=0;f<N;f++){ unsigned char bee[6][6];
      if(ex){ int q=0; for(int i=0;i<d;i++){ bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ bee[i][j]=bee[j][i]=(f>>(q*d))&(n-1); q++; } } }
      else { u64 r=seed*0x9E3779B97F4A7C15ULL+f*0xD1B54A32D192ED03ULL+1; for(int i=0;i<8;i++) rnd(&r);
        for(int i=0;i<d;i++){ bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ unsigned v=0; for(int t=0;t<d;t++) if(rnd(&r)%1000<pm) v|=1<<t; bee[i][j]=bee[j][i]=v; } } }
      analyze(bee,st,g,w); }
    #pragma omp critical
    { for(int L=0;L<NL;L++) for(int i=0;i<NS;i++) tot[L][i]+=st[L][i]; for(int i=0;i<16;i++) gt[i]+=g[i]; }
    free(w); }
  if(ex) printf("d=%d exhaustive\n",d); else printf("d=%d random, seed %s, n=%ld, density %u/1000\n",d,argv[3],N,pm);
  for(int i=0;gname[i];i++) printf(" %-50s %ld\n",gname[i],gt[i]);
  printf(" %-50s","by cycle length L"); for(int L=3;L<=8;L++) printf(" %9d",L); printf("\n");
  for(int i=0;name[i];i++){ printf(" %-50s",name[i]); for(int L=3;L<=8;L++) printf(" %9ld",tot[L][i]); printf("\n"); }
  return 0; }
