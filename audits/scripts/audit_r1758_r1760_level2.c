/* Audit run 150 (R798 to R800 (i); MILESTONE_B Sections 626 to 628): copy of audit_r1747_r1751_pendants.c with one
   more block for 3-cycles (report line "R798-R800"): (1_C + 1_S) N against 1_Z_odd(C); R798 (i), (ii), (iii) for
   every selected pendant; Z_odd(C) against the level-2 candidates L2 of R791; R799 for every node of Z_odd(C);
   the five images of R800 (i); closure (1_C + 1_S + 1_T2) N = 0. */
/* Audit run 149 (R787 to R791; MILESTONE_B Sections 615 to 619). Independent of the author programs r1747 ... r1751.
   Normal form over F2: Bee[i][j] = B(e_i, e_j) symmetric, Bee[i][i] = e_i; M_x w = B(x, w);
   R_2 = {x : rank M_x <= 2} (0 included); N = ([B(x,y) = x])_(x,y in R_2); arc x -> y iff y != x and B(x,y) = x.
   For every form: is there a directed 3-cycle; is N singular.
   For every singular form and every simple directed cycle C of length 3 .. 6 (as a cyclic sequence, counted once):
     row sum of C; pendant set P(C) = nodes off C with exactly one arc from C and none to C;
     number of subsets S of P(C) with 1_C + 1_S in the left kernel (by linear algebra, no subset search);
     level-1 rule S1 = {u in P(C) : u + c(u) not in R_2} (R789/R790); pendant tree T(C) (R791, literal reading);
     spans of these vectors against the corank; for 3-cycles the pendant statistics of R789 (i), (ii);
   for corank-1 forms with a 3-cycle of nonzero row sum: the extra left-kernel nodes (R787 (ii), R788 (i)).
   Modes: ex d (d = 3, 4, OpenMP) | rnd d seed n p (density p/1000, OpenMP) | sum seed n q (d = 6, two cyclic d = 3
   blocks, mixed coefficients with probability q/1000). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int d, nz;
#define ML 7
typedef struct { long forms, skipped, sing, cor[8], has3, has3nons, cyc_nons, only4, nocyc34, sing_nocycle,
  ncyc[ML], zero[ML], nsol0[ML], nsol1[ML], nsolmany[ML], ssize[ML][6], allP_ok[ML], s1_ok[ML], s1_eq[ML], tree_ok[ML], depth[ML][6],
  span3_ok, span3_forms, spanS_ok, spanS1_ok, spanT_ok, nu_ok, ind_ok, nu_forms,
  badforms[8], bad1_extra[6], bad1_noC, ex_n, ex_rank2, ex_inspan, ex_on3, ex_in1out0, ex_joined, ex_sumxyz,
  pS, pN, pS_ucR2, pN_ucR2, pS_bpred0, pN_bpred0, pS_bs0, pS_bsc, pS_bso, pN_bs0, pN_bsc, pN_bso, pS_usR2, pN_usR2, pS_upR2, pN_upR2,
  pend_shared, indeg3, backarc, maxdepth, p_rank1,
  z_cyc, z_ok, z_i_bad, z_ii_bad, z_cross, z_cross_spanC, z_cross_BC0, z_cross_im, z_distinct, z_even, z_oddp, z_rowspanC, z_nonempty, z_L2eq, z_nodes, z_onearc, z_noout, z_im, z_sel, z_five, z_imspan, z_close, z_arcs3, z_depth3,
  rc_ok, w_n, w_a, w_b0, w_b1, w_unsel, w_partP, w_partSel, w_partPred, w_badpair, co1, co2, coBig, coSel1, rowcos, rowcos_n, w_iii_bad; } S;
static int rnk(const unsigned *r, int m){ unsigned piv[32]={0}; int k=0; for(int i=0;i<m;i++){ unsigned v=r[i]; while(v){int c=__builtin_ctz(v); if(!piv[c]){piv[c]=v;k++;break;} v^=piv[c];} } return k; }
static int lker(const unsigned *a, int m, unsigned *out){ u64 piv[32]={0}; int k=0;
  for(int i=0;i<m;i++){ u64 v=((u64)1<<(32+i))|a[i]; while(v&0xffffffffULL){ int c=__builtin_ctz((unsigned)v); if(!piv[c]){piv[c]=v;break;} v^=piv[c]; }
    if(!(v&0xffffffffULL)) out[k++]=(unsigned)(v>>32); } return k; }
/* solutions S subset of P (bitmask over nodes) with XOR of rows N[u], u in S, equal to target: returns log2(count) or -1; *sol = one solution */
static int solve(const unsigned *N, int m, unsigned P, unsigned target, unsigned *sol){ u64 piv[32]={0}; int free_=0;
  for(int i=0;i<m;i++) if((P>>i)&1){ u64 v=((u64)1<<(32+i))|N[i]; while(v&0xffffffffULL){ int c=__builtin_ctz((unsigned)v); if(!piv[c]){piv[c]=v;break;} v^=piv[c]; }
    if(!(v&0xffffffffULL)) free_++; }
  u64 v=target; while(v&0xffffffffULL){ int c=__builtin_ctz((unsigned)v); if(!piv[c]) return -1; v^=piv[c]; }
  *sol=(unsigned)(v>>32); return free_; }
typedef struct { int m; int *R; int *idx; unsigned *N,*A,*In; unsigned char (*B)[64]; u64 *im; S *s;
  unsigned vS[256], vS1[256], vT[256], v3[256], ind3[256], c3m[256]; int nS,nS1,nT,n3; unsigned nonzero3; int nnz3; } F;
static void cycle(F *f, const int *c, int L){ S *s=f->s; int m=f->m; const unsigned *N=f->N,*A=f->A,*In=f->In;
  unsigned Cm=0, sum=0; for(int i=0;i<L;i++){ Cm|=1u<<c[i]; sum^=N[c[i]]; }
  s->ncyc[L]++; if(!sum) s->zero[L]++;
  unsigned P=0; int att[32];
  for(int u=0;u<m;u++) if(!((Cm>>u)&1)){ unsigned in=In[u]&Cm; int k=__builtin_popcount(in);
    if(L==3&&k==3) s->indeg3++;
    if(k>=1&&(A[u]&Cm)) s->backarc++;
    if(k==1&&!(A[u]&Cm)){ P|=1u<<u; att[u]=__builtin_ctz(in); } }
  unsigned sol=0; int ns=solve(N,m,P,sum,&sol);
  if(ns<0) s->nsol0[L]++; else if(ns==0){ s->nsol1[L]++; int k=__builtin_popcount(sol); s->ssize[L][k>5?5:k]++; if(f->nS<256) f->vS[f->nS++]=Cm|sol; } else s->nsolmany[L]++;
  { unsigned t=sum; for(int u=0;u<m;u++) if((P>>u)&1) t^=N[u]; if(!t) s->allP_ok[L]++; }
  /* level-1 rule */
  unsigned S1=0; for(int u=0;u<m;u++) if((P>>u)&1){ int w=f->R[u]^f->R[att[u]]; if(f->idx[w]<0) S1|=1u<<u; }
  { unsigned t=sum; for(int u=0;u<m;u++) if((S1>>u)&1) t^=N[u]; if(!t){ s->s1_ok[L]++; if(f->nS1<256) f->vS1[f->nS1++]=Cm|S1; } if(ns==0&&S1==sol) s->s1_eq[L]++; }
  /* pendant tree, literal reading of R791 */
  unsigned sel=S1, prev=S1; int depth=S1?1:0;
  while(prev){ unsigned nw=0;
    for(int w=0;w<m;w++) if(!((Cm>>w)&1)&&!((sel>>w)&1)&&!(In[w]&Cm)&&!(A[w]&Cm)&&!(A[w]&sel)){ unsigned in=In[w]&prev;
      if(__builtin_popcount(in)==1){ int p=__builtin_ctz(in); if(f->idx[f->R[w]^f->R[p]]<0) nw|=1u<<w; } }
    if(!nw) break;
    sel|=nw; prev=nw; depth++; }
  { unsigned t=sum; for(int u=0;u<m;u++) if((sel>>u)&1) t^=N[u]; if(!t){ s->tree_ok[L]++; if(f->nT<256) f->vT[f->nT++]=Cm|sel; } s->depth[L][depth>5?5:depth]++; if(depth>s->maxdepth) s->maxdepth=depth; }
  if(L==3){ /* R795 (c), R796, R797 (added in the second part of run 149); selection by the rule u + c not in R_2 */
    if(sum==P) s->rc_ok++;
    int xs[3]={f->R[c[0]],f->R[c[1]],f->R[c[2]]}; unsigned done=0;
    { s->z_cyc++; unsigned V=sum; for(int u=0;u<m;u++) if((S1>>u)&1) V^=N[u];
      int sp[8]; for(int t=0;t<8;t++){ int e=0; for(int b2=0;b2<3;b2++) if((t>>b2)&1) e^=xs[b2]; sp[t]=e; }
      unsigned spanm=0, BC0=0;
      for(int w=0;w<m;w++){ int W=f->R[w]; if(!f->B[W][xs[0]]&&!f->B[W][xs[1]]&&!f->B[W][xs[2]]) BC0|=1u<<w; for(int t=0;t<8;t++) if(sp[t]==W) spanm|=1u<<w; }
      unsigned Zodd=0; for(int w=0;w<m;w++) if(((BC0>>w)&1)&&(__builtin_popcount(In[w]&S1)&1)) Zodd|=1u<<w;
      if(V==Zodd) s->z_ok++;
      int mult[32]={0};
      for(int u=0;u<m;u++) if((S1>>u)&1){ if(N[u]&Cm) s->z_i_bad++; if(N[u]&spanm) s->z_rowspanC++;
        unsigned inco=0; for(int v=0;v<m;v++){ int df=f->R[u]^f->R[v]; for(int t=0;t<8;t++) if(sp[t]==df) inco|=1u<<v; }
        if((N[u]&inco)!=(P&inco)) s->z_ii_bad++;
        unsigned out=N[u]&~inco;
        for(int w=0;w<m;w++) if((out>>w)&1){ s->z_cross++; mult[w]++; if((spanm>>w)&1) s->z_cross_spanC++; if((BC0>>w)&1) s->z_cross_BC0++;
          u64 e=(1ULL<<0)|(1ULL<<f->R[u])|(1ULL<<f->R[w])|(1ULL<<(f->R[u]^f->R[w])); if(f->im[f->R[w]]==e) s->z_cross_im++; } }
      for(int w=0;w<m;w++) if(mult[w]){ s->z_distinct++; if(mult[w]&1) s->z_oddp++; else s->z_even++; }
      unsigned L2=0; for(int w=0;w<m;w++) if(!((Cm>>w)&1)&&!((S1>>w)&1)&&!(In[w]&Cm)&&!(A[w]&Cm)&&!(A[w]&S1)&&__builtin_popcount(In[w]&S1)==1) L2|=1u<<w;
      if(Zodd) s->z_nonempty++; if(Zodd==L2) s->z_L2eq++;
      unsigned T2=0;
      for(int w=0;w<m;w++) if((Zodd>>w)&1){ s->z_nodes++; int k=__builtin_popcount(In[w]&S1); if(k==1) s->z_onearc++; if(k>=3) s->z_arcs3++;
        if(!(A[w]&(Cm|S1))) s->z_noout++;
        int p=__builtin_ctz(In[w]&S1), W=f->R[w], Sp=f->R[p], WS=W^Sp;
        u64 e=(1ULL<<0)|(1ULL<<Sp)|(1ULL<<W)|(1ULL<<WS); if(f->im[W]==e) s->z_im++;
        if(f->idx[WS]<0){ s->z_sel++; T2|=1u<<w; }
        int a=att[p], ia=-1; for(int i=0;i<3;i++) if(c[i]==a) ia=i; int Cc=f->R[a], Pr=f->R[c[(ia+2)%3]], Su=f->R[c[(ia+1)%3]];
        if(f->B[WS][Cc]==Cc&&f->B[WS][Sp]==0&&f->B[WS][W]==WS&&f->B[WS][Pr]==0&&(f->B[WS][Su]==0||f->B[WS][Su]==Cc)) s->z_five++;
        u64 sp3=0; for(int t=0;t<8;t++) sp3|=1ULL<<(((t&1)?W:0)^((t&2)?Sp:0)^((t&4)?Cc:0)); if(!(f->im[WS]&~sp3)) s->z_imspan++; }
      if(Zodd){ unsigned t=V; for(int w=0;w<m;w++) if((T2>>w)&1) t^=N[w]; if(!t) s->z_close++; else s->z_depth3++; } }
    for(int u=0;u<m;u++) if((P>>u)&1){ int a=att[u], ia=-1; for(int i=0;i<3;i++) if(c[i]==a) ia=i;
      int U=f->R[u], Cc=f->R[a], Pr=f->R[c[(ia+2)%3]], Su=f->R[c[(ia+1)%3]]; s->w_n++;
      if(f->idx[U^Cc^Pr]<0) s->w_a++;
      if(f->B[U][Su]==0) s->w_b0++; else if(f->B[U][Su]==Cc) s->w_b1++;
      int q=f->idx[U^Cc];
      if(q>=0){ s->w_unsel++; if((P>>q)&1){ s->w_partP++; if((S1>>q)&1) s->w_partSel++; if(att[q]==c[(ia+2)%3]) s->w_partPred++; } else s->w_iii_bad++; }
      unsigned cos=0; for(int v=0;v<m;v++) if((P>>v)&1){ int df=U^f->R[v], in=0; for(int t=0;t<8;t++){ int e=0; for(int b2=0;b2<3;b2++) if((t>>b2)&1) e^=xs[b2]; if(e==df) in=1; }
          if(in){ cos|=1u<<v; if(v!=u&&df!=Cc&&df!=f->R[att[v]]) s->w_badpair++; } }
      if(!((done>>u)&1)){ done|=cos; int k=__builtin_popcount(cos); if(k==1) s->co1++; else if(k==2) s->co2++; else s->coBig++; if(__builtin_popcount(cos&S1)==1) s->coSel1++; }
      if((S1>>u)&1){ s->rowcos_n++; if(N[u]==cos) s->rowcos++; } }
    if(f->n3<256){ f->c3m[f->n3]=Cm; f->ind3[f->n3]=Cm; if(ns==0) f->v3[f->n3]=Cm|sol; else f->v3[f->n3]=0; f->n3++; }
    if(sum){ f->nonzero3=Cm; f->nnz3++; }
    if(ns==0) for(int u=0;u<m;u++) if((P>>u)&1){ int a=att[u], ia=-1; for(int i=0;i<3;i++) if(c[i]==a) ia=i;
      int pr=c[(ia+2)%3], su=c[(ia+1)%3]; int U=f->R[u], Cc=f->R[a], Pr=f->R[pr], Su=f->R[su]; int inS=(sol>>u)&1;
      if(__builtin_popcountll(f->im[U])!=4) s->p_rank1++;
      int ucR=f->idx[U^Cc]>=0, bp=f->B[U][Pr], bs=f->B[U][Su], usR=f->idx[U^Su]>=0, upR=f->idx[U^Pr]>=0;
      if(inS){ s->pS++; s->pS_ucR2+=ucR; s->pS_bpred0+=(bp==0); if(bs==0) s->pS_bs0++; else if(bs==Cc) s->pS_bsc++; else s->pS_bso++; s->pS_usR2+=usR; s->pS_upR2+=upR; }
      else { s->pN++; s->pN_ucR2+=ucR; s->pN_bpred0+=(bp==0); if(bs==0) s->pN_bs0++; else if(bs==Cc) s->pN_bsc++; else s->pN_bso++; s->pN_usR2+=usR; s->pN_upR2+=upR; } } }
}
static void dfs(F *f, int *c, int L, unsigned used, int Lmax){ int last=c[L-1];
  unsigned out=f->A[last];
  if(L>=3&&((out>>c[0])&1)) cycle(f,c,L);
  if(L==Lmax) return;
  for(int j=c[0]+1;j<f->m;j++) if(((out>>j)&1)&&!((used>>j)&1)){ c[L]=j; dfs(f,c,L+1,used|(1u<<j),Lmax); } }
static void analyze(unsigned char Bee[6][6], S *s){
  static __thread unsigned char B[64][64]; static __thread F f; u64 im[64]; int R[33], idx[64], m=0;
  memset(B[0],0,64);
  for(int x=1;x<nz;x++){ int lo=__builtin_ctz(x), px=x&(x-1); B[x][0]=0;
    for(int j=0;j<d;j++) B[x][1<<j]=B[px][1<<j]^Bee[lo][j];
    for(int y=1;y<nz;y++) if(y&(y-1)) B[x][y]=B[x][y&(y-1)]^B[x][y&-y]; }
  for(int x=0;x<nz;x++){ u64 v=0; for(int y=0;y<nz;y++) v|=1ULL<<B[x][y]; im[x]=v; idx[x]=-1;
    if(__builtin_popcountll(v)<=4){ if(m>=32){ s->skipped++; return; } idx[x]=m; R[m++]=x; } }
  s->forms++;
  unsigned N[32], A[32], In[32]={0};
  for(int i=0;i<m;i++){ unsigned r=0; for(int j=0;j<m;j++) if(B[R[i]][R[j]]==R[i]) r|=1u<<j; N[i]=r; A[i]=r&~(1u<<i); }
  for(int i=0;i<m;i++) for(int j=0;j<m;j++) if((A[i]>>j)&1) In[j]|=1u<<i;
  int has3=0; for(int i=1;i<m&&!has3;i++) for(int j=0;j<m&&!has3;j++) if((A[i]>>j)&1){ if(A[j]&In[i]&~(1u<<i)&~(1u<<j)) has3=1; }
  int rk=rnk(N,m);
  if(has3) s->has3++;
  if(rk==m){ if(has3) s->has3nons++;
    /* any directed cycle among nonzero nodes in a nonsingular form? (acyclic iff repeated removal of sources empties) */
    unsigned alive=0; for(int i=0;i<m;i++) if(R[i]) alive|=1u<<i; int ch=1; while(ch){ ch=0; for(int i=0;i<m;i++) if(((alive>>i)&1)&&!(In[i]&alive)){ alive&=~(1u<<i); ch=1; } }
    if(alive) s->cyc_nons++;
    return; }
  s->sing++; int cor=m-rk; s->cor[cor>7?7:cor]++;
  f.m=m; f.R=R; f.idx=idx; f.N=N; f.A=A; f.In=In; f.B=B; f.im=im; f.s=s; f.nS=f.nS1=f.nT=f.n3=0; f.nonzero3=0; f.nnz3=0;
  long before[ML]; memcpy(before,s->ncyc,sizeof before);
  int c[8]; for(int i=0;i<m;i++){ c[0]=i; dfs(&f,c,1,1u<<i,6); }
  long n3=s->ncyc[3]-before[3], n4=s->ncyc[4]-before[4], n56=s->ncyc[5]-before[5]+s->ncyc[6]-before[6];
  if(!n3&&n4) s->only4++;
  if(!n3&&!n4) s->nocyc34++;
  if(!n3&&!n4&&!n56) s->sing_nocycle++;
  if(rnk(f.vS,f.nS)==cor) s->spanS_ok++;
  if(rnk(f.vS1,f.nS1)==cor) s->spanS1_ok++;
  if(rnk(f.vT,f.nT)==cor) s->spanT_ok++;
  if(n3){ s->span3_forms++; unsigned t[256]; int q=0; for(int i=0;i<f.n3;i++) if(f.v3[i]) t[q++]=f.v3[i]; if(rnk(t,q)==cor) s->span3_ok++;
    s->nu_forms++; if(rnk(f.ind3,f.n3)==cor) s->ind_ok++;
    /* nu = maximum number of node-disjoint 3-cycles (greedy exact search, small) */
    int best=0; int k=f.n3>20?20:f.n3; for(unsigned sub=1;sub<(1u<<k);sub++){ unsigned u=0; int ok=1,cnt=0; for(int i=0;i<k&&ok;i++) if((sub>>i)&1){ if(u&f.c3m[i]) ok=0; u|=f.c3m[i]; cnt++; } if(ok&&cnt>best) best=cnt; }
    if(best==cor) s->nu_ok++; }
  if(f.nnz3){ s->badforms[cor>7?7:cor]++;
    if(cor==1){ unsigned LK[32]; lker(N,m,LK); unsigned v=LK[0], Cm=f.nonzero3;
      if((v&Cm)!=Cm){ s->bad1_noC++; }
      else { unsigned ex=v&~Cm; int ne=__builtin_popcount(ex); s->bad1_extra[ne>5?5:ne]++;
        int xs=0; for(int i=0;i<m;i++) if((Cm>>i)&1) xs^=R[i];
        int cn[3],q=0; for(int i=0;i<m;i++) if((Cm>>i)&1) cn[q++]=R[i];
        int exs=0;
        for(int u=0;u<m;u++) if((ex>>u)&1){ s->ex_n++; exs^=R[u]; if(__builtin_popcountll(im[R[u]])==4) s->ex_rank2++;
          int insp=0; for(int a=0;a<8;a++){ int t=0; for(int b=0;b<3;b++) if((a>>b)&1) t^=cn[b]; if(t==R[u]) insp=1; } s->ex_inspan+=insp;
          int on3=0; for(int i=0;i<f.n3;i++) if((f.c3m[i]>>u)&1) on3=1; s->ex_on3+=on3;
          if(__builtin_popcount(In[u]&Cm)==1&&!(A[u]&Cm)) s->ex_in1out0++;
          if(A[u]&ex) s->ex_joined++; }
        if(ne==2&&exs==xs) s->ex_sumxyz++; } } }
}
static void report(const S *s){
  printf("forms %ld (skipped, more than 32 nodes: %ld), with a directed 3-cycle %ld (of these N invertible: %ld); N invertible with some directed cycle: %ld\n",s->forms,s->skipped,s->has3,s->has3nons,s->cyc_nons);
  printf("N singular %ld; corank:",s->sing); for(int i=1;i<8;i++) if(s->cor[i]) printf(" %d:%ld",i,s->cor[i]);
  printf("; singular with 4-cycles but no 3-cycle %ld; with neither 3- nor 4-cycle %ld; with no cycle of length <= 6: %ld\n",s->only4,s->nocyc34,s->sing_nocycle);
  for(int L=3;L<ML;L++) if(s->ncyc[L]){ printf(" L=%d: cycles %ld, zero row sum %ld; subsets S of P(C): none %ld, unique %ld, several %ld; |S| (unique) 0/1/2/3/4/5+: %ld/%ld/%ld/%ld/%ld/%ld; 1_C+1_P(C) in kernel %ld; level-1 rule in kernel %ld (equal to the unique S: %ld); tree rule in kernel %ld; tree depth 0/1/2/3/4/5+: %ld/%ld/%ld/%ld/%ld/%ld\n",
    L,s->ncyc[L],s->zero[L],s->nsol0[L],s->nsol1[L],s->nsolmany[L],s->ssize[L][0],s->ssize[L][1],s->ssize[L][2],s->ssize[L][3],s->ssize[L][4],s->ssize[L][5],s->allP_ok[L],s->s1_ok[L],s->s1_eq[L],s->tree_ok[L],
    s->depth[L][0],s->depth[L][1],s->depth[L][2],s->depth[L][3],s->depth[L][4],s->depth[L][5]); }
  printf(" spanning the left kernel (forms): unique-S vectors of all cycles %ld, level-1 vectors %ld, tree vectors %ld of %ld; forms with 3-cycles %ld: unique-S vectors of 3-cycles span %ld, corank = rank of 3-cycle indicators %ld, corank = nu %ld\n",
    s->spanS_ok,s->spanS1_ok,s->spanT_ok,s->sing,s->span3_forms,s->span3_ok,s->ind_ok,s->nu_ok);
  printf(" forms with a 3-cycle of nonzero row sum, by corank:"); for(int i=1;i<8;i++) if(s->badforms[i]) printf(" %d:%ld",i,s->badforms[i]);
  printf("; corank 1: kernel vector does not contain the cycle %ld; extra nodes 0/1/2/3/4/5+: %ld/%ld/%ld/%ld/%ld/%ld\n",s->bad1_noC,s->bad1_extra[0],s->bad1_extra[1],s->bad1_extra[2],s->bad1_extra[3],s->bad1_extra[4],s->bad1_extra[5]);
  printf("   extra nodes %ld: rank 2 %ld, in span(C) %ld, on a 3-cycle %ld, (in,out) = (1,0) with C %ld, with an arc to another extra %ld; pairs summing to x+y+z %ld\n",s->ex_n,s->ex_rank2,s->ex_inspan,s->ex_on3,s->ex_in1out0,s->ex_joined,s->ex_sumxyz);
  printf(" pendants of 3-cycles (unique S): in S %ld / not in S %ld; u+c in R_2 %ld / %ld; B(u,pred)=0 %ld / %ld; B(u,succ) = 0, c, other: %ld,%ld,%ld / %ld,%ld,%ld; u+succ in R_2 %ld / %ld; u+pred in R_2 %ld / %ld; pendants of rank 1: %ld\n",
    s->pS,s->pN,s->pS_ucR2,s->pN_ucR2,s->pS_bpred0,s->pN_bpred0,s->pS_bs0,s->pS_bsc,s->pS_bso,s->pN_bs0,s->pN_bsc,s->pN_bso,s->pS_usR2,s->pN_usR2,s->pS_upR2,s->pN_upR2,s->p_rank1);
  printf(" R795-R797 (3-cycles): row sum = 1_P(C) for %ld; pendants %ld: u+c+pred(c) not in R_2 %ld; beta = 0 / 1: %ld / %ld; with u+c in R_2 %ld: u+c a pendant %ld (not: %ld), attached at pred(c) %ld, selected %ld; coset pairs at other offsets %ld; cosets of size 1 / 2 / more: %ld / %ld / %ld, with exactly one selected %ld; selected pendants whose row is the coset indicator %ld of %ld\n",
    s->rc_ok,s->w_n,s->w_a,s->w_b0,s->w_b1,s->w_unsel,s->w_partP,s->w_iii_bad,s->w_partPred,s->w_partSel,s->w_badpair,s->co1,s->co2,s->coBig,s->coSel1,s->rowcos,s->rowcos_n);
  printf(" R798-R800 (3-cycles %ld): (1_C+1_S)N = 1_Zodd for %ld; selected rows meeting C %ld, meeting span(C) %ld, violating (ii) %ld; cross terms %ld: at points of span(C) %ld, with B(w,C)=0 %ld, with im M_w = span(s,w) %ld; distinct cross points %ld, even / odd multiplicity %ld / %ld; cycles with Zodd nonempty %ld; Zodd = L2 for %ld cycles; nodes of Zodd %ld: exactly one arc from S %ld (three or more: %ld), no arc to C or S %ld, im M_w = span(w,s) %ld, w+s not in R_2 %ld, five images of R800 (i) %ld, im M_(w+s) in span(w,s,c) %ld; (1_C+1_S+1_T2)N = 0 for %ld of the nonempty cycles (not: %ld)\n",
    s->z_cyc,s->z_ok,s->z_i_bad,s->z_rowspanC,s->z_ii_bad,s->z_cross,s->z_cross_spanC,s->z_cross_BC0,s->z_cross_im,s->z_distinct,s->z_even,s->z_oddp,s->z_nonempty,s->z_L2eq,s->z_nodes,s->z_onearc,s->z_arcs3,s->z_noout,s->z_im,s->z_sel,s->z_five,s->z_imspan,s->z_close,s->z_depth3);
  printf(" nodes off a 3-cycle with arcs from all three cycle nodes %ld; nodes off a cycle with an arc from it and an arc back %ld; maximal tree depth %ld\n",s->indeg3,s->backarc,s->maxdepth); }
static void merge(S *t,const S *s){ long *a=(long*)t; const long *b=(const long*)s; long md=t->maxdepth>s->maxdepth?t->maxdepth:s->maxdepth; for(unsigned i=0;i<sizeof(S)/sizeof(long);i++) a[i]+=b[i]; t->maxdepth=md; }
static unsigned rnd(u64 *r){ *r^=*r<<13; *r^=*r>>7; *r^=*r<<17; return (unsigned)(*r>>20); }
static void decode(u64 fm, unsigned char Bee[6][6]){ int q=0; for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ Bee[i][j]=Bee[j][i]=(fm>>(q*d))&(nz-1); q++; } } }
int main(int argc,char**argv){ if(argc<3) return 1; const char *mode=argv[1]; S tot; memset(&tot,0,sizeof tot);
  if(!strcmp(mode,"ex")){ d=atoi(argv[2]); nz=1<<d; long long nf=1LL<<(d*d*(d-1)/2);
    #pragma omp parallel
    { S s; memset(&s,0,sizeof s); unsigned char Bee[6][6];
      #pragma omp for schedule(dynamic,4096)
      for(long long fm=0;fm<nf;fm++){ decode(fm,Bee); analyze(Bee,&s); }
      #pragma omp critical
      merge(&tot,&s); }
    printf("d=%d exhaustive\n",d); report(&tot); return 0; }
  if(!strcmp(mode,"rnd")){ d=atoi(argv[2]); nz=1<<d; u64 seed=strtoull(argv[3],0,10); long n=atol(argv[4]); unsigned p=atoi(argv[5]);
    #pragma omp parallel
    { S s; memset(&s,0,sizeof s); unsigned char Bee[6][6];
      #pragma omp for schedule(static)
      for(long blk=0;blk<n/1000;blk++){ u64 r=88172645463325252ULL^((seed*1000003ULL+blk+1)*0x9E3779B97F4A7C15ULL); for(int w=0;w<8;w++) rnd(&r);
        for(int t=0;t<1000;t++){ for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ unsigned v=0; for(int k=0;k<d;k++) if(rnd(&r)%1000<p) v|=1u<<k; Bee[i][j]=Bee[j][i]=v; } } analyze(Bee,&s); } }
      #pragma omp critical
      merge(&tot,&s); }
    printf("d=%d random, p=%u/1000, seed %s, n=%ld\n",d,p,argv[3],n/1000*1000); report(&tot); return 0; }
  if(!strcmp(mode,"sum")){ u64 r=88172645463325252ULL^(strtoull(argv[2],0,10)*0x9E3779B97F4A7C15ULL); long n=atol(argv[3]); unsigned q=atoi(argv[4]); unsigned char Bee[6][6];
    static unsigned char C3[512][3]; int n3=0; d=3; nz=8;
    for(int fm=0;fm<512;fm++){ S s; memset(&s,0,sizeof s); decode(fm,Bee); analyze(Bee,&s); if(s.sing){ C3[n3][0]=Bee[0][1]; C3[n3][1]=Bee[0][2]; C3[n3][2]=Bee[1][2]; n3++; } }
    d=6; nz=64;
    for(long t=0;t<n;t++){ int a=rnd(&r)%n3, b=rnd(&r)%n3; memset(Bee,0,36); for(int i=0;i<6;i++) Bee[i][i]=1<<i;
      Bee[0][1]=Bee[1][0]=C3[a][0]; Bee[0][2]=Bee[2][0]=C3[a][1]; Bee[1][2]=Bee[2][1]=C3[a][2];
      Bee[3][4]=Bee[4][3]=C3[b][0]<<3; Bee[3][5]=Bee[5][3]=C3[b][1]<<3; Bee[4][5]=Bee[5][4]=C3[b][2]<<3;
      for(int i=0;i<3;i++) for(int j=3;j<6;j++){ unsigned v=0; for(int k=0;k<6;k++) if(rnd(&r)%1000<q) v|=1u<<k; Bee[i][j]=Bee[j][i]=v; }
      analyze(Bee,&tot); }
    printf("d=6: C + C' (%d cyclic d=3 forms), mixing %u/1000, seed %s\n",n3,q,argv[2]); report(&tot); return 0; }
  return 1; }
