/* Second AI audit, run 211: independent test of Theorem 33.3 of
   proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md (pendant-tree theorem), written
   from the definitions of 33.1, 33.2 of the write-up ONLY (no author code,
   no earlier auditor code read).
   usage: prog d mode L q_percent nforms seed
     mode 0: random normal form, each off-diagonal product nonzero w.p. q
     mode 2: exhaustive, form number 0 .. nforms-1 (use d = 4, nforms = 16777216)
     mode 1: planted L-cycle on e_0..e_(L-1) (B(e_i,e_(i+1)) = e_i, zero on
             non-neighbours, B(e_i,f) in span(e_i,e_(i-1))), products of the
             other basis vectors f_a,f_b drawn from {0,f_a,f_b} w.p. q each
             nonzero value, else (5 percent) uniformly random.
   R_2 here = NONZERO x with rank M_x <= 2 (row 0 of N would be all ones).
   For every directed cycle of length 3..8 of the arc graph (cap per form):
     A independence of C;  B 1_C N = 1_P (P = pendants as defined in 33.2);
     P products of pendants with C (33.2);  Q cosets: 1 or 2 pendants, one
     selected, and two pendants u, u' satisfy u' = u + c_u for one of them;  F identity of 33.3 for every k;
     Z Z(k) = L(k) = T(k) for k >= 2;  I independence of the tree nodes;
     W the row statements of 33.4 (3) (level 1) and 33.4 (7) (levels >= 2).
     X (added in the second unit of run 211) Section 31.3: im M_u = span(u, c), u + c + pred(c)
     outside R_2, u + c in R_2 implies u + c is a pendant at pred(c);
     Y Section 31.4 / 33.4 (5): nodes w of level >= 2 have B(w, C) = 0 and im M_w = span(w, parent).
   Compile with -DNEG for the negative control (wrong selection rule).  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { uint64_t w[4]; } bs;
static int d, NP;
static int Bt[8][8];
static int Mx[256][8];
static unsigned char inR[256];
static bs N[256], adj[256];
static uint64_t rs = 88172645463325252ULL;
static inline uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline int tst(const bs *b, int i){ return (b->w[i>>6] >> (i&63)) & 1; }
static inline void set(bs *b, int i){ b->w[i>>6] |= 1ULL << (i&63); }
static inline void bxor(bs *a, const bs *b){ for(int i=0;i<4;i++) a->w[i]^=b->w[i]; }
static inline int beq(const bs *a, const bs *b){ return !memcmp(a,b,sizeof(bs)); }
static inline int Bf(int x, int y){ int r=0; for(int j=0;j<d;j++) if(y>>j&1) r^=Mx[x][j]; return r; }
static int rankv(const int *v, int n){ int b[8]; int r=0; memset(b,0,sizeof b);
  for(int i=0;i<n;i++){ int x=v[i]; for(int k=d-1;k>=0;k--){ if(!(x>>k&1)) continue; if(b[k]) x^=b[k]; else { b[k]=x; r++; break; } } } return r; }
static void build(void){
  for(int x=0;x<NP;x++) for(int j=0;j<d;j++){ int r=0; for(int i=0;i<d;i++) if(x>>i&1) r^=Bt[i][j]; Mx[x][j]=r; }
  for(int x=0;x<NP;x++) inR[x] = x && rankv(Mx[x],d)<=2;
  memset(N,0,sizeof N); memset(adj,0,sizeof adj);
  for(int x=1;x<NP;x++) if(inR[x]) for(int y=1;y<NP;y++) if(inR[y] && Bf(x,y)==x){ set(&N[x],y); if(y!=x) set(&adj[x],y); }
}
static long cnt[16], fail[16], depthhist[9][12], ncyc[9];
static int cyc[8], L;
static void report(const char *what, int k){
  static int shown=0; if(shown++>5) return;
  printf("FAIL %s k=%d d=%d cycle:",what,k,d); for(int i=0;i<L;i++) printf(" %d",cyc[i]);
  printf("\n table:"); for(int i=0;i<d;i++) for(int j=i+1;j<d;j++) printf(" %d",Bt[i][j]); printf("\n");
}
static void rowcheck(int w, const int *nodes, int nn, const bs *P, int lv);
static void testcycle(void){
  ncyc[L]++;
  unsigned char lev[256]; memset(lev,255,sizeof lev);
  int nodes[256], nn=0;
  for(int i=0;i<L;i++){ lev[cyc[i]]=0; nodes[nn++]=cyc[i]; }
  cnt[0]++; if(rankv(cyc,L)!=L){ fail[0]++; report("A independence of C",0); return; }
  /* pendants */
  bs P; memset(&P,0,sizeof P); int att[256];
  for(int u=1;u<NP;u++){ if(!inR[u]||lev[u]==0) continue; int from=0,to=0,a=-1;
    for(int i=0;i<L;i++){ if(tst(&N[cyc[i]],u)){from++;a=i;} if(tst(&N[u],cyc[i])) to++; }
    if(from==1&&to==0){ set(&P,u); att[u]=a; } }
  bs v; memset(&v,0,sizeof v); for(int i=0;i<L;i++) bxor(&v,&N[cyc[i]]);
  cnt[1]++; if(!beq(&v,&P)){ fail[1]++; report("B 1_C N = 1_P",0); }
  bs S; memset(&S,0,sizeof S);
  for(int u=1;u<NP;u++) if(tst(&P,u)){ int a=att[u], c=cyc[a];
    cnt[2]++; int ok=1;
    for(int i=0;i<L;i++){ int p=Bf(u,cyc[i]);
      if(i==a) ok&=(p==c); else if(i==(a+1)%L) ok&=(p==0||p==c); else ok&=(p==0); }
    if(!ok){ fail[2]++; report("P pendant products",0); }
    /* Section 31.3 (R796, R797), all L: im M_u = span(u, c); u + c + pred(c) outside R_2;
       if u + c is in R_2 it is a pendant attached to pred(c) */
    { int pc=cyc[(a+L-1)%L]; int ok2=1; for(int j=0;j<d;j++){ int m=Mx[u][j]; ok2&=(m==0||m==u||m==c||m==(u^c)); }
      ok2&=!inR[u^c^pc];
      if(inR[u^c]){ int fr=0,to=0,aa=-1; for(int i=0;i<L;i++){ if(tst(&N[cyc[i]],u^c)){fr++;aa=i;} if(tst(&N[u^c],cyc[i])) to++; } ok2&=(fr==1&&to==0&&aa==(a+L-1)%L); }
      cnt[8]++; if(!ok2){ fail[8]++; report("X pendant statements of 31.3",0); } }
#ifdef NEG  /* negative control: wrong selection rule */
    if(inR[u^c]) set(&S,u); }
#else
    if(!inR[u^c]) set(&S,u); }
#endif
  /* cosets */
  int spanC[256], ns=0; for(int m=0;m<(1<<L);m++){ int x=0; for(int i=0;i<L;i++) if(m>>i&1) x^=cyc[i]; spanC[ns++]=x; }
  for(int u=1;u<NP;u++) if(tst(&P,u)){ int np=0,nsel=0,other=-1;
    for(int m=0;m<ns;m++){ int y=u^spanC[m]; if(tst(&P,y)){ np++; if(tst(&S,y)) nsel++; if(y!=u) other=y; } }
    cnt[3]++; if(!(np<=2 && nsel==1 && (np==1 || other==(u^cyc[att[u]]) || u==(other^cyc[att[other]])))){ fail[3]++; report("Q cosets",0); } }
  /* levels */
  for(int u=1;u<NP;u++) if(tst(&S,u)) rowcheck(u,nodes,L,&P,1);
  int prevlev[256], np=0; for(int u=1;u<NP;u++) if(tst(&S,u)){ lev[u]=1; nodes[nn++]=u; prevlev[np++]=u; }
  bs sum=v; for(int i=0;i<np;i++) bxor(&sum,&N[prevlev[i]]);
  int k=1; int parent[256];
  while(np>0){
    /* sum = (1_T0+...+1_Tk) N ; compute Z(k+1), L(k+1), T(k+1) from the definitions */
    bs Z,Lc,T; memset(&Z,0,sizeof Z); memset(&Lc,0,sizeof Lc); memset(&T,0,sizeof T);
    for(int y=1;y<NP;y++){ if(!inR[y]||lev[y]!=255) continue;
      int early=0, last=0, lastsrc=-1, toE=0, toC=0;
      for(int i=0;i<nn;i++){ int t=nodes[i];
        if(tst(&N[t],y)){ if(lev[t]<k) early++; else { last++; lastsrc=t; } }
        if(tst(&N[y],t)){ toE++; if(lev[t]==0) toC++; } }
      if(early==0 && (last&1)) set(&Z,y);
      if(early==0 && last==1 && toE==0){ set(&Lc,y); parent[y]=lastsrc; if(!inR[y^lastsrc]) set(&T,y); } }
    cnt[4]++; if(!beq(&sum,&Z)){ fail[4]++; report("F identity of 33.3",k); }
    cnt[5]++; if(!(beq(&Z,&Lc)&&beq(&Lc,&T))){ fail[5]++; report("Z = L = T",k+1); }
    np=0; for(int y=1;y<NP;y++) if(tst(&T,y)){ prevlev[np++]=y; }
    for(int i=0;i<np;i++) rowcheck(prevlev[i],nodes,nn,&P,k+1);
    /* Section 31.4 (R799) and 33.4 (5): a node w of level >= 2 has B(w, C) = 0 and im M_w = span(w, parent) */
    for(int i=0;i<np;i++){ int w=prevlev[i], pa=parent[w], ok3=1; for(int j=0;j<L;j++) ok3&=(Bf(w,cyc[j])==0);
      for(int j=0;j<d;j++){ int m=Mx[w][j]; ok3&=(m==0||m==w||m==pa||m==(w^pa)); }
      cnt[9]++; if(!ok3){ fail[9]++; report("Y level >= 2 statements of 31.4",k+1); } }
    for(int i=0;i<np;i++){ lev[prevlev[i]]=k+1; nodes[nn++]=prevlev[i]; bxor(&sum,&N[prevlev[i]]); }
    if(np) k++;
    if(k>40) break;
  }
  cnt[6]++; if(rankv(nodes,nn<=255?nn:255)!=nn){ fail[6]++; report("I independence of tree nodes",k); }
  if(k>11) k=11; depthhist[L][ (nn==L)?0:k ]++;
}
/* row check of 33.4 (3) and (7): w a new node, nodes[0..nn) = E; lv = level of w */
static void rowcheck(int w, const int *nodes, int nn, const bs *P, int lv){
  unsigned char sp[256]; memset(sp,0,sizeof sp); sp[0]=1;
  for(int i=0;i<nn;i++){ if(sp[nodes[i]]) continue; for(int x=0;x<NP;x++) if(sp[x]==1) sp[x^nodes[i]]=2; for(int x=0;x<NP;x++) if(sp[x]) sp[x]=1; }
  int ok=1;
  for(int y=1;y<NP;y++){ if(!inR[y]) continue; int e=tst(&N[w],y);
    if(sp[y]) ok&=!e;
    else if(sp[y^w]) ok&=(e==(lv==1? tst(P,y) : (y==w)));
    else if(e) for(int i=0;i<nn;i++) ok&=!tst(&N[nodes[i]],y); }
  cnt[7]++; if(!ok){ fail[7]++; report("W row of a tree node (33.4 (3), (7))",lv); }
}
static long cap, capped;
static void dfs(int len){
  if(cap<=0) return;
  int last=cyc[len-1];
  if(len>=3 && tst(&adj[last],cyc[0])){ L=len; cap--; testcycle(); }
  if(len==8) return;
  for(int y=cyc[0]+1;y<NP;y++){ if(!tst(&adj[last],y)) continue; int used=0; for(int i=0;i<len;i++) if(cyc[i]==y) used=1; if(used) continue;
    cyc[len]=y; dfs(len+1); if(cap<=0) return; }
}
int main(int argc,char**argv){
  d=atoi(argv[1]); int mode=atoi(argv[2]); int PL=atoi(argv[3]); int q=atoi(argv[4]); long nf=atol(argv[5]); rs^=(uint64_t)atol(argv[6])*0x9E3779B97F4A7C15ULL; for(int i=0;i<20;i++) rnd();
  NP=1<<d;
  for(long f=0;f<nf;f++){
    for(int i=0;i<d;i++) Bt[i][i]=1<<i;
    for(int i=0;i<d;i++) for(int j=i+1;j<d;j++){ int val=0;
      if(mode==2){ static int pos; if(i==0&&j==1) pos=0; val=(int)((f>>pos)&(NP-1)); pos+=d; }  /* exhaustive: form number f, d <= 4 */
      else if(mode==0){ if((int)(rnd()%100)<q) val=rnd()%NP; }
      else if(j<PL){ if(j==i+1) val=1<<i; else if(i==0&&j==PL-1) val=1<<j; else val=0; }
      else if(i<PL){ if((int)(rnd()%100)<q){ int pi=(i+PL-1)%PL; int r=rnd()%4; val=((r&1)?(1<<i):0)^((r&2)?(1<<pi):0); } }
      else { int r=rnd()%100; if(r<q) val=1<<i; else if(r<2*q) val=1<<j; else if(r<2*q+5) val=rnd()%NP; }
      Bt[i][j]=Bt[j][i]=val; }
    build();
    cap=3000; for(int s=1;s<NP;s++) if(inR[s]){ cyc[0]=s; dfs(1); } if(cap<=0) capped++;
  }
  const char *nm[10]={"A indep C","B 1_C N = 1_P","P pendant products","Q cosets","F identity","Z = L = T","I indep tree","W rows of nodes","X 31.3 pendants","Y 31.4 level >= 2"};
  for(int i=0;i<10;i++) printf("%-20s checks %ld failures %ld\n",nm[i],cnt[i],fail[i]);
  printf("forms %ld (cycle cap reached in %ld)\n",nf,capped);
  for(int l=3;l<=8;l++){ if(!ncyc[l]) continue; printf("L=%d cycles %ld; by depth (0 = no selected pendant):",l,ncyc[l]); for(int k=0;k<12;k++) if(depthhist[l][k]) printf(" %d:%ld",k,depthhist[l][k]); printf("\n"); }
  return 0;
}
