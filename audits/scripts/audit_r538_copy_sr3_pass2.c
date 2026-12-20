/* Audit pass 2 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md, round 538 (R094), k = 1, over F_2.
 * Exact decision of "partition rank <= 2" for 4-tensors of format 3x3x3x3 and of "slice rank <= 2"
 * for 3-tensors of format 3x3x3, so that R094 (prk(C_1(T3)) = sr(T3)) is tested where sr(T3) = 3
 * (pass 1 reached only sr <= 2).
 *
 * Decision procedure (proved in the audit file):
 *  (a) prk <= 1 iff some flattening has rank <= 1.
 *  (b) a decomposition with two terms, one of which has a singleton block {g}, exists iff the restriction
 *      of the tensor to some hyperplane of the space of group g has prk <= 1.
 *  (c) otherwise both terms have 2|2 splits: same split iff that flattening has rank <= 2; different
 *      splits s1, s2: enumerate the s1-term A (x) B (2^18 pairs) and test rank_{s2}(X - A (x) B) <= 1.
 * Controls: planted tensors of prk <= 2 of every type pair must be accepted; the instance of round 536
 * item 1 (slice cover 3, prk 2) must give 2; x_c y_c z_c w_c must give 3.
 *
 * gcc -O2 -o audit_r538 audit_r538_copy_sr3_pass2.c ; ./audit_r538 <number of random tensors> <seed> [<number of R097 supports>]
 * The second part tests R097 (round 547) at d = 4, n = 3 with the same decision procedure.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static u64 rs;
static unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11); }

/* generic tensor: nd groups, dims d[], entries t[] (row-major) */
typedef struct { int nd; int d[4]; unsigned char t[81]; } Ten;

static int size(const Ten*T){ int s=1; for(int i=0;i<T->nd;i++) s*=T->d[i]; return s; }

/* rank of flattening with row groups = mask */
static int flat_rank(const Ten*T,int mask){
  u64 rows[64]; int nr=1,nc=1;
  for(int i=0;i<T->nd;i++){ if(mask>>i&1) nr*=T->d[i]; else nc*=T->d[i]; }
  memset(rows,0,sizeof(u64)*nr);
  int n=size(T);
  for(int c=0;c<n;c++) if(T->t[c]){
    int idx[4],x=c; for(int i=T->nd-1;i>=0;i--){ idx[i]=x%T->d[i]; x/=T->d[i]; }
    int r=0,cc=0; for(int i=0;i<T->nd;i++){ if(mask>>i&1) r=r*T->d[i]+idx[i]; else cc=cc*T->d[i]+idx[i]; }
    rows[r]^=1ULL<<cc;
  }
  int rk=0;
  for(int i=0;i<nr;i++){ if(!rows[i]) continue; rk++; u64 low=rows[i]&-rows[i];
    for(int j=i+1;j<nr;j++) if(rows[j]&low) rows[j]^=rows[i]; }
  (void)nc; return rk;
}
static int is_zero(const Ten*T){ int n=size(T); for(int i=0;i<n;i++) if(T->t[i]) return 0; return 1; }
/* prk <= 1 (for nd = 3 this is slice rank <= 1) */
static int prk_le1(const Ten*T){
  int full=(1<<T->nd)-1;
  for(int m=1;m<full;m++){ if(!(m&1)) continue; /* each bipartition once: block containing group 0 */
    if(flat_rank(T,m)<=1) return 1; }
  return 0;
}
/* restriction of group g to the hyperplane spanned by u1,u2 (vectors of F_2^3 as bitmasks) */
static void restrict_h(const Ten*T,int g,int u1,int u2,Ten*R){
  *R=*T; R->d[g]=2; memset(R->t,0,sizeof R->t);
  int n=size(T); int us[2]={u1,u2};
  int strideR[4],s=1; for(int i=T->nd-1;i>=0;i--){ strideR[i]=s; s*=R->d[i]; }
  for(int c=0;c<n;c++) if(T->t[c]){
    int idx[4],x=c; for(int i=T->nd-1;i>=0;i--){ idx[i]=x%T->d[i]; x/=T->d[i]; }
    for(int j=0;j<2;j++) if(us[j]>>idx[g]&1){
      int p=0; for(int i=0;i<T->nd;i++) p+=strideR[i]*(i==g?j:idx[i]);
      R->t[p]^=1; }
  }
}
static const int HP[7][2]={{1,2},{1,4},{2,4},{1,6},{2,5},{4,3},{3,5}}; /* the 7 planes of F_2^3 */
/* a two-term decomposition with a singleton block exists */
static int two_with_singleton(const Ten*T){
  Ten R;
  for(int g=0;g<T->nd;g++) for(int h=0;h<7;h++){
    restrict_h(T,g,HP[h][0],HP[h][1],&R);
    if(is_zero(&R)||prk_le1(&R)) return 1; }
  return 0;
}
/* 3-tensor 3x3x3: slice rank in {0,1,2,3} */
static int slice_rank3(const Ten*T){
  if(is_zero(T)) return 0; if(prk_le1(T)) return 1; if(two_with_singleton(T)) return 2; return 3;
}
/* 4-tensor: 2|2 splits. split k pairs group 0 with group k (k=1,2,3). */
static int rowidx[4][81], colidx[4][81];
static void init_idx(void){
  for(int k=1;k<=3;k++) for(int c=0;c<81;c++){
    int idx[4]={c/27,(c/9)%3,(c/3)%3,c%3};
    int o[2],n=0; for(int i=1;i<4;i++) if(i!=k) o[n++]=i;
    rowidx[k][c]=idx[0]*3+idx[k]; colidx[k][c]=idx[o[0]]*3+idx[o[1]]; }
}
static int rank1_rows(const unsigned short*r){ /* rank <= 1 */
  unsigned short v=0; for(int i=0;i<9;i++) if(r[i]){ if(!v) v=r[i]; else if(r[i]!=v) return 0; } return 1; }
static int two_mixed22(const Ten*T){
  for(int s=1;s<=3;s++) if(flat_rank(T,1|(1<<s))<=2) return 1;
  for(int s1=1;s1<=3;s1++) for(int s2=1;s2<=3;s2++){ if(s1>=s2) continue;
    /* X rows in split s2 */
    unsigned short X[9]; memset(X,0,sizeof X);
    for(int c=0;c<81;c++) if(T->t[c]) X[rowidx[s2][c]]^=1<<colidx[s2][c];
    for(int A=1;A<512;A++){
      unsigned short del[9][9]; memset(del,0,sizeof del);
      for(int c=0;c<81;c++) if(A>>rowidx[s1][c]&1) del[colidx[s1][c]][rowidx[s2][c]]^=1<<colidx[s2][c];
      unsigned short cur[9]; memcpy(cur,X,sizeof X);
      for(int g=1;g<512;g++){ int bit=__builtin_ctz(g);
        for(int i=0;i<9;i++) cur[i]^=del[bit][i];
        if(rank1_rows(cur)) return 1; }
    }
  }
  return 0;
}
/* partition rank of a 3x3x3x3 tensor, capped: returns 0,1,2 or 3 (meaning >= 3) */
static int prk4(const Ten*T){
  if(is_zero(T)) return 0; if(prk_le1(T)) return 1;
  if(two_with_singleton(T)) return 2; if(two_mixed22(T)) return 2; return 3;
}
static void copy1(const Ten*T3,Ten*X){ X->nd=4; for(int i=0;i<4;i++) X->d[i]=3; memset(X->t,0,81);
  for(int c=0;c<27;c++) if(T3->t[c]) X->t[c*3+c%3]=1; }
/* random term of a given bipartition mask (block containing group 0) */
static void add_term(Ten*X,int mask){
  unsigned char A[81],B[81]; for(int i=0;i<81;i++){A[i]=rnd()&1;B[i]=rnd()&1;}
  for(int c=0;c<81;c++){ int idx[4]={c/27,(c/9)%3,(c/3)%3,c%3}; int r=0,cc=0;
    for(int i=0;i<4;i++){ if(mask>>i&1) r=r*3+idx[i]; else cc=cc*3+idx[i]; }
    X->t[c]^=A[r]&B[cc]; }
}
/* ---- R097 (round 547), d = 4, n = 3, over F_2: support Z whose projection to three coordinates is injective
 * and an antichain; claim prk = slice covering number sc(Z). Tested as min(prk,3) = min(sc,3). ---- */
static int slice_cover(const Ten*X){ /* 12 slices; smallest number covering the support */
  int best=13;
  for(int m=0;m<4096;m++){ int k=__builtin_popcount(m); if(k>=best) continue; int ok=1;
    for(int c=0;c<81&&ok;c++) if(X->t[c]){ int idx[4]={c/27,(c/9)%3,(c/3)%3,c%3}; int cov=0;
      for(int g=0;g<4;g++) if(m>>(3*g+idx[g])&1) cov=1; if(!cov) ok=0; }
    if(ok) best=k; }
  return best;
}
static void r097(int N){
  int cnt[4][4]; memset(cnt,0,sizeof cnt); int mism=0,done=0,ctl_gap=0,ctl=0;
  while(done<N){
    int drop=rnd()%4; int tr[3],n=0; for(int g=0;g<4;g++) if(g!=drop) tr[n++]=g;
    Ten X; X.nd=4; for(int i=0;i<4;i++)X.d[i]=3; memset(X.t,0,81);
    int pts[12][4],np=0,want=2+rnd()%6;
    for(int tries=0;tries<200&&np<want;tries++){ int q[4]={rnd()%3,rnd()%3,rnd()%3,rnd()%3}; int ok=1;
      for(int j=0;j<np&&ok;j++){ int le=1,ge=1; for(int i=0;i<3;i++){ if(q[tr[i]]>pts[j][tr[i]]) le=0; if(q[tr[i]]<pts[j][tr[i]]) ge=0; }
        if(le||ge) ok=0; } /* comparable (includes equal triples): rejected */
      if(ok){ memcpy(pts[np++],q,sizeof q); } }
    for(int j=0;j<np;j++) X.t[pts[j][0]*27+pts[j][1]*9+pts[j][2]*3+pts[j][3]]=1;
    int sc=slice_cover(&X); if(sc>3) sc=3; int p=prk4(&X); cnt[sc][p]++; if(sc!=p) mism++; done++;
  }
  printf("R097, d = 4, n = 3, %d supports with injective antichain 3-projection: (min(sc,3), min(prk,3)) counts:",N);
  for(int s=0;s<4;s++)for(int p=0;p<4;p++) if(cnt[s][p]) printf(" (%d,%d) x %d",s,p,cnt[s][p]);
  printf("; mismatches %d\n",mism);
  /* control: antichain 3-projection WITHOUT injectivity (round 548 sharpness): gaps must occur */
  for(int it=0;it<400;it++){ Ten X; X.nd=4; for(int i=0;i<4;i++)X.d[i]=3; memset(X.t,0,81);
    int pts[12][3],np=0; for(int tries=0;tries<60&&np<3;tries++){ int q[3]={rnd()%3,rnd()%3,rnd()%3}; int ok=1;
      for(int j=0;j<np&&ok;j++){ int le=1,ge=1; for(int i=0;i<3;i++){ if(q[i]>pts[j][i]) le=0; if(q[i]<pts[j][i]) ge=0; } if(le||ge) ok=0; }
      if(ok) memcpy(pts[np++],q,sizeof q); }
    for(int j=0;j<np;j++){ int m=1+rnd()%7; for(int w=0;w<3;w++) if(m>>w&1) X.t[pts[j][0]*27+pts[j][1]*9+pts[j][2]*3+w]=1; }
    int sc=slice_cover(&X); if(sc>3) sc=3; int p=prk4(&X); ctl++; if(p<sc) ctl_gap++; if(p>sc) printf("  CONTROL ERROR prk > sc\n"); }
  printf("control 5: antichain 3-projection, repeated triples allowed: prk < sc in %d of %d\n",ctl_gap,ctl);
  { Ten X; X.nd=4; for(int i=0;i<4;i++)X.d[i]=3; memset(X.t,0,81);
    X.t[0*27+0*9+1*3+0]=1; X.t[0*27+0*9+1*3+2]=1; X.t[1*27+2*9+0*3+0]=1; X.t[1*27+2*9+0*3+2]=1;
    printf("control 6: example of round 548: sc = %d, prk = %d\n",slice_cover(&X),prk4(&X)); }
}
int main(int argc,char**argv){
  int N=argc>1?atoi(argv[1]):300; rs=argc>2?strtoull(argv[2],0,10):12345; rs=rs*2654435761ULL+88172645463325252ULL;
  init_idx();
  /* controls */
  { Ten X; X.nd=4; for(int i=0;i<4;i++)X.d[i]=3; int masks[7]={1,3,5,9,7,11,13}; int bad=0,tot=0,r2=0;
    for(int a=0;a<7;a++) for(int b=a;b<7;b++) for(int rep=0;rep<20;rep++){ memset(X.t,0,81);
      add_term(&X,masks[a]); add_term(&X,masks[b]); int p=prk4(&X); tot++; if(p>2) bad++; if(p==2) r2++; }
    printf("control 1: planted two-term tensors, 28 type pairs x 20: %d of %d accepted (prk exactly 2: %d)\n",tot-bad,tot,r2);
    memset(X.t,0,81); for(int a=0;a<3;a++)for(int b=0;b<3;b++) if(a!=b) X.t[a*27+b*9+(2-a)*3+(2-b)]=1;
    printf("control 2: round 536 item 1 support (slice cover 3): prk = %d\n",prk4(&X));
    memset(X.t,0,81); for(int c=0;c<3;c++) X.t[c*27+c*9+c*3+c]=1;
    printf("control 3: sum_c x_c y_c z_c w_c: prk = %d (3 means >= 3)\n",prk4(&X));
    /* control 4: generic random tensors must mostly have prk >= 3 */
    int c3=0; for(int rep=0;rep<50;rep++){ for(int i=0;i<81;i++) X.t[i]=rnd()&1; if(prk4(&X)==3) c3++; }
    printf("control 4: 50 uniformly random 3x3x3x3 tensors: prk >= 3 in %d\n",c3);
  }
  int cnt[4][4]; memset(cnt,0,sizeof cnt); int mism=0;
  for(int it=0;it<N;it++){ Ten T; T.nd=3; T.d[0]=T.d[1]=T.d[2]=3; memset(T.t,0,81);
    int mode=it%4;
    if(mode==0) for(int i=0;i<27;i++) T.t[i]=rnd()&1;                       /* dense */
    else if(mode==1){ int k=3+rnd()%7; for(int j=0;j<k;j++) T.t[rnd()%27]=1; } /* sparse */
    else if(mode==2){ /* Hadamard shape: l(z) o R, entries T_abc = l_c R_abc on a random support of z plus noise */
      int l=1+rnd()%7; for(int i=0;i<27;i++) T.t[i]=(l>>(i%3)&1)&(rnd()&1); T.t[rnd()%27]^=1; }
    else { /* sum of three random slice terms of random types */
      for(int j=0;j<3;j++){ int g=rnd()%3; int l=1+rnd()%7; unsigned q=rnd();
        for(int c=0;c<27;c++){ int idx[3]={c/9,(c/3)%3,c%3}; int o=0,m=0; for(int i=0;i<3;i++) if(i!=g){o=o*3+idx[i];m++;}
          T.t[c]^=(l>>idx[g]&1)&(q>>o&1); } } }
    Ten X; copy1(&T,&X); int s=slice_rank3(&T), p=prk4(&X); cnt[s][p]++; if(s!=p) mism++;
  }
  printf("R094, k = 1, %d tensors T3 of format 3x3x3 over F_2: (sr, prk(C_1)) counts:",N);
  for(int s=0;s<4;s++)for(int p=0;p<4;p++) if(cnt[s][p]) printf(" (%d,%d) x %d",s,p,cnt[s][p]);
  printf("; mismatches %d\n",mism);
  r097(argc>3?atoi(argv[3]):N);
  return 0;
}
