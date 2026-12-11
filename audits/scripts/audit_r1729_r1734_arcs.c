/* Audit run 147 (R769 to R779; MILESTONE_B Sections 597 to 607; environment variable AUD_T = rank threshold t,
   default 2; for cyclic forms at t = 2 also girth, fibres on cycles, single repairs by location and target, rule G). Independent of the r1729 ... r1734 author programs.
   Normal form over F2: B(x,z)_k = x_k z_k + sum_{i<j} a[k][i][j] (x_i z_j + x_j z_i), M_x z = B(x,z).
   The form is stored as Bee[i][j] = B(e_i, e_j) (a d-bit vector; Bee[i][i] = e_i), B is then extended bilinearly.
   R_2 = {x : rank M_x <= 2} (x = 0 included), N_2 = |R_2|.
   Per form: n1, n2 (# rank-1, rank-2 fibres), L (dim of the sum of row spaces over R_2), Q (dim span of wedges),
   def = n2 - Q, exc = L - n1; plane loads (R770) over ALL 2-planes; capacity N_2 <= 2^L and the image lemma on all
   pairs (R771); arc matrix N = [B(x,y) = x] on R_2: opposite arcs, directed cycle, rank (R772); dependence of the
   functions f_x on all of F2^d (R755); minimal number of modified witnesses making the matrix invertible (R773).
   Modes:  ex d            exhaustive, d = 3 or 4 (OpenMP)
           rnd d seed n p  n random forms, each coefficient 1 with probability p/1000
           l2 seed n       d = 5, forms with A_k e_1 in {0, e_2}, A_k e_2 in {0, e_1}, a_3[1][2] = 1 (two rank-2 fibres
                           e_1, e_2 with the same row plane), rest random: looks for def > 0 with L < d
           ext seed n      d = 5: random cyclic d = 4 form on e_1..e_4 extended by random coefficients involving e_5
           sum d seed n q  d = 5 or 6: direct sum of a random cyclic form of dimension d0 (3, or 4 when d - 4 >= 1, at
                           random) with a random form of dimension d - d0 (random density), then every coefficient
                           that mixes the two blocks is set to 1 with probability q/1000 (q = 0: pure direct sums) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d, nz, npl; static unsigned long long plm[700];
typedef struct { long forms, defpos, bviol, c1519, loadhist[8], loadbad, r1coll, cap, cap1, img, c1500,
  cyc, sing, sing_nocyc, cyc_nonsing, opp, dep, dep_nonsing, rep[5], Lhist[8],
  girth[8], single, ruleA, ruleB, ruleD, t0, tp, txp, pnotin, ruleG; int minL, minslack; } S;
static int ins(unsigned *piv, unsigned v){ while(v){int c=__builtin_ctz(v); if(!piv[c]){piv[c]=v;return 1;} v^=piv[c];} return 0; }
static int rnk(const unsigned *r, int m){ unsigned piv[32]={0}; int k=0; for(int i=0;i<m;i++) k+=ins(piv,r[i]); return k; }
static int rnk64(const unsigned long long *r, int m){ unsigned long long piv[64]={0}; int k=0; for(int i=0;i<m;i++){ unsigned long long v=r[i]; while(v){int c=__builtin_ctzll(v); if(!piv[c]){piv[c]=v;k++;break;} v^=piv[c];} } return k; }
static int verbose=0, T=2; /* T: rank threshold (environment variable AUD_T, default 2; sections 603 to 607) */
static void analyze(unsigned char Bee[6][6], S *s){
  unsigned char B[64][64]; unsigned long long im[64], rs[64]; int R[32], m=0, n1=0, n2=0, L=0, Q=0, L1=0;
  memset(B[0],0,64);
  for(int x=1;x<nz;x++){ int lo=__builtin_ctz(x), px=x&(x-1); B[x][0]=0;
    for(int j=0;j<d;j++) B[x][1<<j]=B[px][1<<j]^Bee[lo][j];
    for(int y=1;y<nz;y++) if(y&(y-1)) B[x][y]=B[x][y&(y-1)]^B[x][y&-y]; }
  for(int x=0;x<nz;x++){ unsigned long long v=0; for(int y=0;y<nz;y++) v|=1ULL<<B[x][y]; im[x]=v; }
  unsigned pL[8]={0}, pL1[8]={0}, pQ[16]={0};
  for(int x=0;x<nz;x++){ int sz=__builtin_popcountll(im[x]); if(sz>(1<<T)) continue;
    if(m>=32){ s->c1500++; return; }
    R[m++]=x; unsigned row[6], comb[64]; 
    for(int k=0;k<d;k++){ unsigned r=0; for(int j=0;j<d;j++) if((B[x][1<<j]>>k)&1) r|=1u<<j; row[k]=r; L+=ins(pL,r); }
    comb[0]=0; unsigned long long mask=1; for(int t=1;t<nz;t++){ comb[t]=comb[t&(t-1)]^row[__builtin_ctz(t)]; mask|=1ULL<<comb[t]; }
    rs[x]=mask;
    if(sz==2){ n1++; for(int k=0;k<d;k++) L1+=ins(pL1,row[k]); }
    if(sz==4){ n2++; unsigned u=0,v=0; for(int w=1;w<nz;w++) if((mask>>w)&1){ if(!u) u=w; else if(!v) v=w; }
      unsigned wd=0; int idx=0; for(int i=0;i<d;i++) for(int j=i+1;j<d;j++){ if((((u>>i)&(v>>j))^((u>>j)&(v>>i)))&1) wd|=1u<<idx; idx++; }
      Q+=ins(pQ,wd); } }
  s->forms++; s->Lhist[L]++;
  int def=n2-Q, exc=L-n1;
  if(def>0){ s->defpos++; if(L<d){ s->bviol++; if(L<s->minL) s->minL=L; } if(exc-def<s->minslack) s->minslack=exc-def; }
  if(exc<def) s->c1519++;
  int maxload=0;
  for(int p=0;p<npl;p++){ int load=0; for(int i=0;i<m;i++) if(R[i] && !(rs[R[i]]&~plm[p])) load++;
    if(load!=0&&load!=1&&load!=3) s->loadbad++; if(load>maxload) maxload=load; }
  s->loadhist[maxload>7?7:maxload]++;
  for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) if(R[i]&&__builtin_popcountll(im[R[i]])==2&&__builtin_popcountll(im[R[j]])==2&&rs[R[i]]==rs[R[j]]) s->r1coll++;
  if(m>(1<<L)) s->cap++; if(1+n1>(1<<L1)) s->cap1++;
  { int bs=1+d+d*(d-1)/2; if(T>=3) bs+=d*(d-1)*(d-2)/6; if(T>=4) bs+=d*(d-1)*(d-2)*(d-3)/24; if(m>bs) s->c1500++; }
  for(int x=1;x<nz;x++) for(int y=x+1;y<nz;y++) if((im[x]&im[y])==1ULL && B[x][y]) s->img++;
  unsigned N[32]; unsigned long long F[32]; int opp=0;
  for(int i=0;i<m;i++){ unsigned r=0; unsigned long long f=0; for(int j=0;j<m;j++) if(B[R[i]][R[j]]==R[i]) r|=1u<<j;
    for(int z=0;z<nz;z++) if(B[R[i]][z]==R[i]) f|=1ULL<<z; N[i]=r; F[i]=f; }
  for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) if(((N[i]>>j)&1)&&((N[j]>>i)&1)) opp=1;
  if(opp) s->opp++;
  for(int i=0;i<m;i++) for(int j=0;j<m;j++) if(i!=j&&((N[i]>>j)&1)&&!((im[R[j]]>>R[i])&1)) s->pnotin++;   /* R776 (i) */
  /* directed cycle: peel vertices without incoming arcs */
  unsigned alive=(m==32)?~0u:((1u<<m)-1); int ch=1;
  while(ch){ ch=0; for(int j=0;j<m;j++) if((alive>>j)&1){ int in=0; for(int i=0;i<m;i++) if(i!=j&&((alive>>i)&1)&&((N[i]>>j)&1)) in=1; if(!in){ alive&=~(1u<<j); ch=1; } } }
  int cyc=alive!=0, sing=rnk(N,m)<m, dep=rnk64(F,m)<m;
  s->cyc+=cyc; s->sing+=sing; s->dep+=dep; if(sing&&!cyc) s->sing_nocyc++; if(cyc&&!sing){ s->cyc_nonsing++;
    if(verbose&&s->cyc_nonsing==1){ printf("  cyclic with invertible N: Bee ="); for(int i=0;i<d;i++) for(int j=i+1;j<d;j++) printf(" (%d,%d):%d",i+1,j+1,Bee[i][j]); printf("  R_2 ="); for(int i=0;i<m;i++) printf(" %d",R[i]); printf("\n"); } }
  if(dep&&!sing) s->dep_nonsing++;
  if(verbose&&def>0&&L<d&&s->bviol<=2){ printf("  def>0, L<d example: L=%d n1=%d n2=%d Q=%d Bee =",L,n1,n2,Q); for(int i=0;i<d;i++) for(int j=i+1;j<d;j++) printf(" (%d,%d):%d",i+1,j+1,Bee[i][j]); printf("  R_2 ="); for(int i=0;i<m;i++) printf(" %d",R[i]); printf("\n"); }
  if(sing){ /* minimal number of modified witnesses */
    unsigned alt[32][7]; int altw[32][7], na[32], rk2[32];
    for(int i=0;i<m;i++){ na[i]=0; int x=R[i]; rk2[i]=__builtin_popcountll(im[x])==4; if(!x) continue;
      for(int w=0;w<nz;w++) if(((im[x]>>w)&1)&&w!=x){ unsigned r=0; for(int j=0;j<m;j++) if(B[x][R[j]]==w) r|=1u<<j; altw[i][na[i]]=w; alt[i][na[i]++]=r; } }
    unsigned T_[32]; memcpy(T_,N,sizeof T_); int found=0;
    if(T==2&&cyc){ /* Sections 603 to 605: walks of exact length k, girth, fibres on (shortest) cycles */
      static __thread unsigned W[33][32]; unsigned A[32], oncyc=0, onshort=0; int g=0;
      for(int i=0;i<m;i++) W[1][i]=A[i]=N[i]&~(1u<<i);
      for(int k=2;k<=m;k++) for(int i=0;i<m;i++){ unsigned r=0; for(int j=0;j<m;j++) if((W[k-1][i]>>j)&1) r|=A[j]; W[k][i]=r; }
      for(int k=2;k<=m;k++) for(int i=0;i<m;i++) if((W[k][i]>>i)&1){ oncyc|=1u<<i; if(!g) g=k; if(k==g) onshort|=1u<<i; }
      s->girth[g>7?7:g]++;
      if(verbose&&g>=5&&s->girth[g>7?7:g]<=2){ printf("  shortest cycle of length %d: Bee =",g); for(int i=0;i<d;i++) for(int j=i+1;j<d;j++) printf(" (%d,%d):%d",i+1,j+1,Bee[i][j]); printf("  R_2 ="); for(int i=0;i<m;i++) printf(" %d",R[i]); printf("\n"); }
      int single=0,rA=0,rB=0,rD=0,t0=0,tp=0,txp=0;
      for(int i=0;i<m;i++) for(int a=0;a<na[i];a++){ T_[i]=alt[i][a];
        if(rnk(T_,m)==m){ single=1; if((oncyc>>i)&1) rA=1; if(!rk2[i]) rD=1;
          if(rk2[i]&&((onshort>>i)&1)){ rB=1; int w=altw[i][a], x=R[i]; if(!w) t0=1;
            for(int j=0;j<m;j++) if(((A[j]>>i)&1)&&((W[g-1][i]>>j)&1)){ if(w==R[j]) tp=1; if(w==(R[j]^x)) txp=1; } } }
        T_[i]=N[i]; }
      s->single+=single; s->ruleA+=rA; s->ruleB+=rB; s->ruleD+=rD; s->t0+=t0; s->tp+=tp; s->txp+=txp;
      for(int i=0;i<m;i++) if(rk2[i]&&((oncyc>>i)&1)) for(int a=0;a<na[i];a++) if(!altw[i][a]) T_[i]=alt[i][a];
      if(rnk(T_,m)==m) s->ruleG++;
      memcpy(T_,N,sizeof T_); }
    for(int i=0;i<m&&!found;i++) for(int a=0;a<na[i]&&!found;a++){ T_[i]=alt[i][a]; if(rnk(T_,m)==m) found=1; T_[i]=N[i]; }
    if(!found){ for(int i=0;i<m&&!found;i++) for(int a=0;a<na[i]&&!found;a++){ T_[i]=alt[i][a];
        for(int j=i+1;j<m&&!found;j++) for(int b=0;b<na[j]&&!found;b++){ T_[j]=alt[j][b]; if(rnk(T_,m)==m) found=2; T_[j]=N[j]; } T_[i]=N[i]; } }
    if(!found&&T==2){ for(int i=0;i<m&&!found;i++) for(int a=0;a<na[i]&&!found;a++){ T_[i]=alt[i][a];
        for(int j=i+1;j<m&&!found;j++) for(int b=0;b<na[j]&&!found;b++){ T_[j]=alt[j][b];
          for(int k=j+1;k<m&&!found;k++) for(int c=0;c<na[k]&&!found;c++){ T_[k]=alt[k][c]; if(rnk(T_,m)==m) found=3; T_[k]=N[k]; } T_[j]=N[j]; } T_[i]=N[i]; } }
    s->rep[found?found:4]++; }
}
static void merge(S *t, const S *s){ long *a=(long*)t; const long *b=(const long*)s; int nl=(int)((char*)&t->minL-(char*)t)/sizeof(long);
  for(int i=0;i<nl;i++) a[i]+=b[i]; if(s->minL<t->minL) t->minL=s->minL; if(s->minslack<t->minslack) t->minslack=s->minslack; }
static void report(const S *s){
  printf("forms %ld | R769: def>0 %ld, def>0 and L<d %ld (min L %d), min(exc-def | def>0) %d, C1519 violations %ld\n",s->forms,s->defpos,s->bviol,s->minL,s->minslack,s->c1519);
  printf(" L histogram:"); for(int i=0;i<8;i++) if(s->Lhist[i]) printf(" %d:%ld",i,s->Lhist[i]); printf("\n");
  printf(" R770: max plane load histogram:"); for(int i=0;i<8;i++) if(s->loadhist[i]) printf(" %d:%ld",i,s->loadhist[i]); printf("; loads not in {0,1,3}: %ld; rank-1 line collisions %ld\n",s->loadbad,s->r1coll);
  printf(" R771: N_2 > 2^L: %ld; N_1 > 2^L_1: %ld; image lemma violations %ld; N_2 > binomial (or > 32): %ld\n",s->cap,s->cap1,s->img,s->c1500);
  printf(" R772: cyclic %ld, N singular %ld, singular without cycle %ld, cyclic with invertible N %ld, opposite arcs %ld; f_x dependent on F2^d %ld (of which N invertible %ld)\n",s->cyc,s->sing,s->sing_nocyc,s->cyc_nonsing,s->opp,s->dep,s->dep_nonsing);
  printf(" R773: singular forms repaired with 1: %ld, 2: %ld, 3: %ld, not with <= 3 (<= 2 if T >= 3): %ld\n",s->rep[1],s->rep[2],s->rep[3],s->rep[4]);
  printf(" R775: shortest cycle length:"); for(int i=0;i<8;i++) if(s->girth[i]) printf(" %d:%ld",i,s->girth[i]);
  printf("; single repair exists %ld; at a fibre on a cycle (A) %ld; at a rank-2 fibre on a shortest cycle (B) %ld; at a rank-1 fibre (D) %ld\n",s->single,s->ruleA,s->ruleB,s->ruleD);
  printf(" R776: repair at a rank-2 fibre on a shortest cycle with target 0: %ld, target p: %ld, target x+p: %ld; arcs p -> x with p not in im M_x: %ld\n",s->t0,s->tp,s->txp,s->pnotin);
  printf(" R777: rule G (all rank-2 fibres on cycles to target 0) invertible in %ld forms\n",s->ruleG); }
static unsigned long long rs_=88172645463325252ULL; static unsigned rnd(void){ rs_^=rs_<<13; rs_^=rs_>>7; rs_^=rs_<<17; return (unsigned)(rs_>>20); }
static void decode(unsigned long long f, unsigned char Bee[6][6]){ int q=0; for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ Bee[i][j]=Bee[j][i]=(f>>(q*d))&(nz-1); q++; } } }
int main(int argc,char**argv){
  if(argc<2) return 1; const char *mode=argv[1];
  d = (!strcmp(mode,"ex")||!strcmp(mode,"rnd")||!strcmp(mode,"sum")) ? atoi(argv[2]) : 5; nz=1<<d;
  for(int u=1;u<nz;u++) for(int v=u+1;v<nz;v++) if((u^v)>v) plm[npl++]=1ULL|(1ULL<<u)|(1ULL<<v)|(1ULL<<(u^v));
  if(getenv("AUD_T")) T=atoi(getenv("AUD_T"));
  S tot; memset(&tot,0,sizeof tot); tot.minL=99; tot.minslack=99;
  if(!strcmp(mode,"ex")){ int nb=d*d*(d-1)/2; long long nf=1LL<<nb;
    #pragma omp parallel
    { S s; memset(&s,0,sizeof s); s.minL=99; s.minslack=99; unsigned char Bee[6][6];
      #pragma omp for schedule(static)
      for(long long f=0;f<nf;f++){ decode(f,Bee); analyze(Bee,&s); }
      #pragma omp critical
      merge(&tot,&s); }
    printf("d=%d exhaustive, %d planes, T=%d\n",d,npl,T); report(&tot); return 0; }
  verbose=1; unsigned char Bee[6][6];
  if(!strcmp(mode,"rnd")){ rs_^=strtoull(argv[3],0,10)*0x9E3779B97F4A7C15ULL; long n=atol(argv[4]); unsigned p=atoi(argv[5]);
    for(long t=0;t<n;t++){ for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ unsigned v=0; for(int k=0;k<d;k++) if(rnd()%1000<p) v|=1u<<k; Bee[i][j]=Bee[j][i]=v; } } analyze(Bee,&tot); }
    printf("d=%d random, p=%u/1000, seed %s\n",d,p,argv[3]); report(&tot); return 0; }
  if(!strcmp(mode,"l2")){ rs_^=strtoull(argv[2],0,10)*0x9E3779B97F4A7C15ULL; long n=atol(argv[3]);
    for(long t=0;t<n;t++){ for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++) Bee[i][j]=Bee[j][i]=(i<2&&j>=2)?0:(rnd()&31); } Bee[0][1]=Bee[1][0]=Bee[0][1]|4; analyze(Bee,&tot); }
    printf("d=5 structured (two rank-2 fibres e_1, e_2 sharing the row plane <e_1,e_2>), seed %s\n",argv[2]); report(&tot); return 0; }
  if(!strcmp(mode,"ext")){ rs_^=strtoull(argv[2],0,10)*0x9E3779B97F4A7C15ULL; long n=atol(argv[3]); long base=0;
    while(tot.forms<n){ unsigned char B4[6][6]; S s4; memset(&s4,0,sizeof s4); s4.minL=99; s4.minslack=99;
      d=4; nz=16; int np5=npl; npl=0; verbose=0;
      for(int i=0;i<4;i++){ B4[i][i]=1<<i; for(int j=i+1;j<4;j++) B4[i][j]=B4[j][i]=rnd()&15; }
      /* bias towards cyclic d = 4 forms: sparse or dense at random */
      if(rnd()&1) for(int i=0;i<4;i++) for(int j=i+1;j<4;j++) B4[i][j]=B4[j][i]=B4[i][j]&(rnd()&15);
      analyze(B4,&s4); d=5; nz=32; npl=np5; verbose=1; if(!s4.cyc) continue; base++;
      for(int rep=0;rep<50;rep++){ memcpy(Bee,B4,sizeof Bee); Bee[4][4]=16;
        unsigned dens=rnd()%3;
        for(int i=0;i<4;i++){ unsigned v=rnd()&31; if(dens>=1) v&=rnd()&31; if(dens>=2) v&=rnd()&31; Bee[i][4]=Bee[4][i]=v;
          for(int j=i+1;j<4;j++){ unsigned e=(rnd()&1)<<4; if(dens>=1) e&=(rnd()&1)<<4; Bee[i][j]=Bee[j][i]=B4[i][j]|e; } }
        analyze(Bee,&tot); } }
    printf("d=5 extensions of %ld cyclic d=4 forms, seed %s\n",base,argv[2]); report(&tot); return 0; }
  if(!strcmp(mode,"sum")){ rs_^=strtoull(argv[3],0,10)*0x9E3779B97F4A7C15ULL; long n=atol(argv[4]); unsigned q=atoi(argv[5]); int D=d, NPL=npl;
    while(tot.forms<n){ unsigned char B0[6][6]; S s0; memset(&s0,0,sizeof s0); s0.minL=99; s0.minslack=99;
      int d0=(D>=5&&(rnd()&1))?4:3; d=d0; nz=1<<d0; npl=0; verbose=0;
      for(int i=0;i<d0;i++){ B0[i][i]=1<<i; for(int j=i+1;j<d0;j++){ unsigned v=rnd()&(nz-1); if(rnd()&1) v&=rnd(); B0[i][j]=B0[j][i]=v; } }
      analyze(B0,&s0); d=D; nz=1<<D; npl=NPL; verbose=1; if(!s0.cyc) continue;
      for(int r=0;r<20;r++){ unsigned dens=rnd()%3;
        for(int i=0;i<D;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<D;j++){ unsigned v;
          if(j<d0) v=B0[i][j]; else if(i>=d0){ v=rnd(); if(dens>=1) v&=rnd(); if(dens>=2) v&=rnd(); v&=(nz-1)&~((1u<<d0)-1); } else v=0;
          for(int k=0;k<D;k++){ int mixed=!((i<d0&&j<d0&&k<d0)||(i>=d0&&j>=d0&&k>=d0)); if(mixed&&rnd()%1000<q) v|=1u<<k; }
          Bee[i][j]=Bee[j][i]=v; } }
        analyze(Bee,&tot); } }
    printf("d=%d: cyclic block plus random block, mixing probability %u/1000, seed %s\n",D,q,argv[3]); report(&tot); return 0; }
  return 1; }
