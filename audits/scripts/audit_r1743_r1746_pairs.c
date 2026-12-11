/* Audit run 148 (R783 to R786; MILESTONE_B Sections 611 to 614). Independent of r1743 ... r1746 author programs.
   Normal form over F2 stored as Bee[i][j] = B(e_i, e_j), Bee[i][i] = e_i; R_2 = {x : rank M_x <= 2} (0 included);
   N = ([B(x,y) = x])_(x,y in R_2); modified witness at x with target w in im M_x, w != x: row ([B(x,y) = w])_y.
   For every form with singular N: corank, minimal number of modified witnesses (1, 2, or more).
   For every form needing exactly two: directed 3-cycles (node sets), all repairing pairs with location and target
   type (Z: w = 0; Pc: arc w -> x that lies on a directed 3-cycle; Pn: other arc w -> x; O: other), conforming choices
   (one fibre on each of two node-disjoint 3-cycles) by type, row sums of 3-cycles, pairing lemma of R786 on ALL
   modified pairs, the type map v(x,T) = (delta . k_1, delta . k_2), and the auditor identities
     (E1) arc p -> x, x of rank 2, x + p in R_2  =>  arc x + p -> x;
     (E2) v(x,0) + v(x,p) + v(x,x+p) = 0 for every rank-2 fibre x with image {0,x,p,x+p} (any singular form).
   Modes: ex d (d = 3, 4, OpenMP) | rnd d seed n p (coefficient density p/1000) | sum seed n q (d = 6: two random
   cyclic d = 3 blocks, mixed coefficients 1 with probability q/1000). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int d, nz;
typedef struct { long forms, sing, cor[8], rep[4], zsym, e1bad, e2bad, e2n, two, twocor2, shape, pairs, pairsD, pairsSame, pairsOff,
  ty[4][4], conf[3][3], confrep[3][3], confmiss, cyc3, cyc3zero, lemT, lemInv, lemPred, lemMis, mapok, zz, twoZZ, r1two, girthnot3; } S;
static int rnk(const unsigned *r, int m){ unsigned piv[32]={0}; int k=0; for(int i=0;i<m;i++){ unsigned v=r[i]; while(v){int c=__builtin_ctz(v); if(!piv[c]){piv[c]=v;k++;break;} v^=piv[c];} } return k; }
/* left kernel of the m x m matrix with rows a[i]: returns basis (bitmasks of rows) */
static int lker(const unsigned *a, int m, unsigned *out){ u64 piv[32]={0}; int k=0;
  for(int i=0;i<m;i++){ u64 v=((u64)1<<(32+i))|a[i]; while(v&0xffffffffULL){ int c=__builtin_ctz((unsigned)v); if(!piv[c]){piv[c]=v;break;} v^=piv[c]; }
    if(!(v&0xffffffffULL)) out[k++]=(unsigned)(v>>32); } return k; }
static int par(unsigned v){ return __builtin_popcount(v)&1; }
static void analyze(unsigned char Bee[6][6], S *s){
  static __thread unsigned char B[64][64]; u64 im[64]; int R[33], idx[64], m=0;
  memset(B[0],0,64);
  for(int x=1;x<nz;x++){ int lo=__builtin_ctz(x), px=x&(x-1); B[x][0]=0;
    for(int j=0;j<d;j++) B[x][1<<j]=B[px][1<<j]^Bee[lo][j];
    for(int y=1;y<nz;y++) if(y&(y-1)) B[x][y]=B[x][y&(y-1)]^B[x][y&-y]; }
  for(int x=0;x<nz;x++){ u64 v=0; for(int y=0;y<nz;y++) v|=1ULL<<B[x][y]; im[x]=v; idx[x]=-1;
    if(__builtin_popcountll(v)<=4){ if(m>=32) return; idx[x]=m; R[m++]=x; } }
  s->forms++;
  unsigned N[32], Nt[32]={0};
  for(int i=0;i<m;i++){ unsigned r=0; for(int j=0;j<m;j++) if(B[R[i]][R[j]]==R[i]) r|=1u<<j; N[i]=r; }
  int rk=rnk(N,m); if(rk==m) return;
  s->sing++; int cor=m-rk; s->cor[cor>7?7:cor]++;
  for(int i=0;i<m;i++) for(int j=0;j<m;j++) if((N[i]>>j)&1) Nt[j]|=1u<<i;
  unsigned K[32], LK[32]; int nk=lker(Nt,m,K); lker(N,m,LK);   /* K: right kernel of N, LK: left kernel */
  /* alternatives */
  unsigned alt[32][3]; int altw[32][3], na[32], r2[32];
  for(int i=0;i<m;i++){ na[i]=0; int x=R[i]; r2[i]=__builtin_popcountll(im[x])==4; if(!x) continue;
    for(int w=0;w<nz;w++) if(((im[x]>>w)&1)&&w!=x){ unsigned r=0; for(int j=0;j<m;j++) if(B[x][R[j]]==w) r|=1u<<j; altw[i][na[i]]=w; alt[i][na[i]++]=r; } }
  /* R783 (i): kernel-indicator symmetry on all of R_2 x R_2 */
  for(int i=0;i<m;i++) for(int j=0;j<m;j++) if((B[R[i]][R[j]]==0)!=(B[R[j]][R[i]]==0)) s->zsym++;
  /* E1, E2 */
  for(int i=0;i<m;i++) if(r2[i]){ int x=R[i];
    for(int j=0;j<m;j++) if(j!=i&&R[j]&&B[R[j]][x]==R[j]){ int q=x^R[j]; if(idx[q]>=0&&B[q][x]!=q) s->e1bad++; }
    unsigned sum=0; for(int a=0;a<na[i];a++) sum^=alt[i][a]^N[i]; s->e2n++;
    for(int b=0;b<nk;b++) if(par(sum&K[b])) { s->e2bad++; break; } }
  /* minimal number of modifications */
  unsigned T_[32]; memcpy(T_,N,sizeof T_); int found=0; long np=0;
  if(cor==1) for(int i=0;i<m&&!found;i++) for(int a=0;a<na[i]&&!found;a++){ T_[i]=alt[i][a]; if(rnk(T_,m)==m) found=1; T_[i]=N[i]; }
  if(!found&&cor<=2){ for(int i=0;i<m;i++) for(int a=0;a<na[i];a++){ T_[i]=alt[i][a];
      for(int j=i+1;j<m;j++) for(int b=0;b<na[j];b++){ T_[j]=alt[j][b]; if(rnk(T_,m)==m) np++; T_[j]=N[j]; } T_[i]=N[i]; }
    if(np) found=2; }
  s->rep[found]++;
  if(found!=2) return;
  s->two++; if(cor==2) s->twocor2++;
  /* directed 3-cycles as node sets */
  unsigned A[32], c3[64]; int nc=0, onc[32], pred[32]; for(int i=0;i<m;i++){ A[i]=N[i]&~(1u<<i); onc[i]=-1; pred[i]=-1; }
  for(int i=0;i<m;i++) for(int j=0;j<m;j++) if((A[i]>>j)&1) for(int k=0;k<m;k++) if(((A[j]>>k)&1)&&((A[k]>>i)&1)&&i<j&&i<k&&nc<64){ c3[nc]=(1u<<i)|(1u<<j)|(1u<<k);
        onc[i]=onc[i]<0?nc:99; onc[j]=onc[j]<0?nc:99; onc[k]=onc[k]<0?nc:99; pred[i]=k; pred[j]=i; pred[k]=j; nc++; }
  if(nc==0) s->girthnot3++;
  for(int c=0;c<nc;c++){ unsigned sum=0; for(int i=0;i<m;i++) if((c3[c]>>i)&1) sum^=N[i]; s->cyc3++; if(!sum) s->cyc3zero++; }
  int shape=(nc==2&&!(c3[0]&c3[1])); if(shape) s->shape++;
  /* type of a target */
  #define TYPE(i,a) (altw[i][a]==0?0:(idx[altw[i][a]]>=0&&B[altw[i][a]][R[i]]==altw[i][a])?((onc[i]>=0&&onc[i]<99&&pred[i]==idx[altw[i][a]])?1:2):3)
  /* all pairs: lemma, repairs */
  int anyzz=0;
  for(int i=0;i<m;i++) for(int a=0;a<na[i];a++){ T_[i]=alt[i][a];
    for(int j=i+1;j<m;j++) for(int b=0;b<na[j];b++){ T_[j]=alt[j][b]; int inv=rnk(T_,m)==m; s->lemT++; s->lemInv+=inv;
      if(cor==2){ unsigned U[32]; int q=0; for(int k=0;k<m;k++) if(k!=i&&k!=j) U[q++]=N[k]; int indep=rnk(U,q)==q;
        unsigned di=alt[i][a]^N[i], dj=alt[j][b]^N[j]; int vi=par(di&K[0])|(par(di&K[1])<<1), vj=par(dj&K[0])|(par(dj&K[1])<<1);
        int pred_=indep&&vi&&vj&&vi!=vj; s->lemPred+=pred_; if(pred_!=inv) s->lemMis++; }
      if(inv){ s->pairs++; int ti=TYPE(i,a), tj=TYPE(j,b); if(ti>tj){int t=ti;ti=tj;tj=t;} s->ty[ti][tj]++; if(ti==0&&tj==0) anyzz=1;
        if(!r2[i]||!r2[j]) s->r1two++;
        if(onc[i]<0||onc[j]<0) s->pairsOff++; else if(onc[i]==onc[j]) s->pairsSame++; else s->pairsD++; }
      T_[j]=N[j]; } T_[i]=N[i]; }
  s->zz+=anyzz;
  if(shape&&cor==2){ /* conforming choices and type map */
    int v[2][3]={{-1,-1,-1},{-1,-1,-1}}, ok=1;
    for(int i=0;i<m;i++) if(onc[i]>=0){ int seen=0; for(int a=0;a<na[i];a++){ int t=TYPE(i,a); if(t>=1&&t<=2) seen|=1<<t; if(t==0) seen|=1; if(t==3){ok=0;continue;}
        unsigned di=alt[i][a]^N[i]; int vi=par(di&K[0])|(par(di&K[1])<<1); if(v[onc[i]][t]<0) v[onc[i]][t]=vi; else if(v[onc[i]][t]!=vi) ok=0; }
      if(seen!=7) s->confmiss++; }
    for(int c=0;c<2&&ok;c++){ if(v[c][0]<=0||v[c][1]<=0||v[c][2]<=0||v[c][0]==v[c][1]||v[c][0]==v[c][2]||v[c][1]==v[c][2]) ok=0; }
    if(ok&&(v[0][0]!=v[1][0]||v[0][1]!=v[1][2]||v[0][2]!=v[1][1])) ok=0;
    s->mapok+=ok;
    for(int i=0;i<m;i++) if(onc[i]==0) for(int j=0;j<m;j++) if(onc[j]==1) for(int a=0;a<na[i];a++) for(int b=0;b<na[j];b++){ int ti=TYPE(i,a), tj=TYPE(j,b); if(ti>2||tj>2) continue;
        memcpy(T_,N,sizeof T_); T_[i]=alt[i][a]; T_[j]=alt[j][b]; int inv=rnk(T_,m)==m; s->conf[ti][tj]++; s->confrep[ti][tj]+=inv; } }
}
static void report(const S *s){
  printf("forms %ld, N singular %ld; corank histogram:",s->forms,s->sing); for(int i=1;i<8;i++) if(s->cor[i]) printf(" %d:%ld",i,s->cor[i]);
  printf("\n minimal modifications: 1: %ld, 2: %ld, not with <= 2: %ld\n",s->rep[1],s->rep[2],s->rep[0]);
  printf(" R783: kernel-indicator symmetry violations %ld; two-repair forms with some ZZ repair %ld\n",s->zsym,s->zz);
  printf(" E1 violations %ld; E2 violations %ld of %ld rank-2 fibres in singular forms\n",s->e1bad,s->e2bad,s->e2n);
  printf(" R784: two-repair forms %ld (corank 2: %ld; no 3-cycle: %ld); exactly two node-disjoint 3-cycles: %ld; repairing pairs %ld: one on each cycle / same or overlapping cycle / some fibre off the 3-cycles = %ld / %ld / %ld; with a rank-1 fibre %ld\n",
    s->two,s->twocor2,s->girthnot3,s->shape,s->pairs,s->pairsD,s->pairsSame,s->pairsOff,s->r1two);
  printf("   target types (Z=0,Pc=1,Pn=2,O=3), unordered:"); for(int a=0;a<4;a++) for(int b=a;b<4;b++) if(s->ty[a][b]) printf(" %d%d:%ld",a,b,s->ty[a][b]); printf("\n");
  printf(" R785: conforming choices (cycle 1 type, cycle 2 type): choices/repairs:"); for(int a=0;a<3;a++) for(int b=0;b<3;b++) printf(" %d%d:%ld/%ld",a,b,s->conf[a][b],s->confrep[a][b]);
  printf("; cycle fibres lacking one of Z, Pc, Pn: %ld\n",s->confmiss);
  printf(" R786: 3-cycles %ld, zero row sum %ld; pairs tested %ld, invertible %ld, predicted (corank-2 forms) %ld, mismatches %ld; type map as in R786 (iii): %ld forms\n",
    s->cyc3,s->cyc3zero,s->lemT,s->lemInv,s->lemPred,s->lemMis,s->mapok); }
static void merge(S *t,const S *s){ long *a=(long*)t; const long *b=(const long*)s; for(unsigned i=0;i<sizeof(S)/sizeof(long);i++) a[i]+=b[i]; }
static u64 rs_=88172645463325252ULL; static unsigned rnd(void){ rs_^=rs_<<13; rs_^=rs_>>7; rs_^=rs_<<17; return (unsigned)(rs_>>20); }
static void decode(u64 f, unsigned char Bee[6][6]){ int q=0; for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ Bee[i][j]=Bee[j][i]=(f>>(q*d))&(nz-1); q++; } } }
int main(int argc,char**argv){ if(argc<3) return 1; const char *mode=argv[1]; S tot; memset(&tot,0,sizeof tot);
  if(!strcmp(mode,"ex")){ d=atoi(argv[2]); nz=1<<d; long long nf=1LL<<(d*d*(d-1)/2);
    #pragma omp parallel
    { S s; memset(&s,0,sizeof s); unsigned char Bee[6][6];
      #pragma omp for schedule(dynamic,4096)
      for(long long f=0;f<nf;f++){ decode(f,Bee); analyze(Bee,&s); }
      #pragma omp critical
      merge(&tot,&s); }
    printf("d=%d exhaustive\n",d); report(&tot); return 0; }
  unsigned char Bee[6][6];
  if(!strcmp(mode,"rnd")){ d=atoi(argv[2]); nz=1<<d; rs_^=strtoull(argv[3],0,10)*0x9E3779B97F4A7C15ULL; long n=atol(argv[4]); unsigned p=atoi(argv[5]);
    for(long t=0;t<n;t++){ for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ unsigned v=0; for(int k=0;k<d;k++) if(rnd()%1000<p) v|=1u<<k; Bee[i][j]=Bee[j][i]=v; } } analyze(Bee,&tot); }
    printf("d=%d random, p=%u/1000, seed %s\n",d,p,argv[3]); report(&tot); return 0; }
  if(!strcmp(mode,"sum")){ d=6; nz=64; rs_^=strtoull(argv[2],0,10)*0x9E3779B97F4A7C15ULL; long n=atol(argv[3]); unsigned q=atoi(argv[4]);
    /* list of cyclic d = 3 forms */
    static unsigned char C3[512][3]; int n3=0; d=3; nz=8;
    for(int f=0;f<512;f++){ S s; memset(&s,0,sizeof s); decode(f,Bee); analyze(Bee,&s); if(s.sing){ C3[n3][0]=Bee[0][1]; C3[n3][1]=Bee[0][2]; C3[n3][2]=Bee[1][2]; n3++; } }
    d=6; nz=64;
    for(long t=0;t<n;t++){ int a=rnd()%n3, b=rnd()%n3; memset(Bee,0,sizeof(unsigned char)*36); for(int i=0;i<6;i++) Bee[i][i]=1<<i;
      Bee[0][1]=Bee[1][0]=C3[a][0]; Bee[0][2]=Bee[2][0]=C3[a][1]; Bee[1][2]=Bee[2][1]=C3[a][2];
      Bee[3][4]=Bee[4][3]=C3[b][0]<<3; Bee[3][5]=Bee[5][3]=C3[b][1]<<3; Bee[4][5]=Bee[5][4]=C3[b][2]<<3;
      for(int i=0;i<3;i++) for(int j=3;j<6;j++){ unsigned v=0; for(int k=0;k<6;k++) if(rnd()%1000<q) v|=1u<<k; Bee[i][j]=Bee[j][i]=v; }
      analyze(Bee,&tot); }
    printf("d=6: C + C' (%d cyclic d=3 forms), mixing %u/1000, seed %s\n",n3,q,argv[2]); report(&tot); return 0; }
  return 1; }
