/* Audit pass 2 of proofs/HARD02_CLIQUE_HARDNESS.md, section 4 (equal-budget forcing) with K = 2.
   Exact decider of TSC_{a,b,c}(T) over F_2 for budgets <= 2: enumerate the covering subspaces in two
   directions (all subspaces of dimension min(budget, dim)); the smallest admissible third subspace is the
   image of the flattening of the quotient tensor, so the test is a rank computation.
   The padded tensor That is built from the statement of section 4 (reading of note 1 for T_B, T_C).
   Build: gcc -O2 -o tsc audit_hard02_pass2_tsc.c ; run: ./tsc
   Second AI audit; not a proof. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 20
typedef unsigned int u32;
typedef struct { int d[3]; unsigned char t[MX][MX][MX]; } Ten;

static u32 rng_s = 2463534242u;
static u32 rnd(void){ rng_s ^= rng_s<<13; rng_s ^= rng_s>>17; rng_s ^= rng_s<<5; return rng_s; }

/* annihilator basis (functionals as masks) of span(v[0..m-1]) in F_2^d; returns count or -1 if dependent */
static int annih(int d, int m, u32 *v, u32 *f){
  u32 w[2]; int p[2]; int i,j,n=0;
  for(i=0;i<m;i++) w[i]=v[i];
  if(m>=1){ if(!w[0]) return -1; p[0]=__builtin_ctz(w[0]); }
  if(m==2){ if(w[1]>>p[0]&1) w[1]^=w[0]; if(!w[1]) return -1; p[1]=__builtin_ctz(w[1]);
            if(w[0]>>p[1]&1) w[0]^=w[1]; }
  for(j=0;j<d;j++){ int piv=0; for(i=0;i<m;i++) if(p[i]==j) piv=1; if(piv) continue;
    u32 g=1u<<j; for(i=0;i<m;i++) if(w[i]>>j&1) g|=1u<<p[i]; f[n++]=g; }
  return n;
}
/* next tuple of m vectors v[0]<v[1] in [1,2^d) ; returns 0 when exhausted */
static int next_tuple(int d,int m,u32 *v,int first){
  u32 top=1u<<d;
  if(m==0) return first;
  if(first){ v[0]=1; if(m==2) v[1]=2; return (m==1)? (top>1) : (top>2); }
  if(m==1){ v[0]++; return v[0]<top; }
  v[1]++; if(v[1]<top) return 1; v[0]++; v[1]=v[0]+1; return v[1]<top;
}
static int tsc(const Ten *T0,int a,int b,int c){
  /* permute so that the largest dimension is last */
  int perm[3]={0,1,2}, bud0[3]={a,b,c}, i,j,k,s,t,big=0;
  for(i=1;i<3;i++) if(T0->d[i]>T0->d[big]) big=i;
  perm[2]=big; perm[big]=2;
  int d[3],bud[3]; for(i=0;i<3;i++){ d[i]=T0->d[perm[i]]; bud[i]=bud0[perm[i]]; if(bud[i]>d[i]) bud[i]=d[i]; }
  for(i=0;i<3;i++) if(bud[i]==d[i]) return 1;
  static u32 M[MX][MX]; int idx[3];
  for(i=0;i<d[0];i++) for(j=0;j<d[1];j++){ u32 m=0; for(k=0;k<d[2];k++){ int q[3]={i,j,k};
      idx[perm[0]]=q[0]; idx[perm[1]]=q[1]; idx[perm[2]]=q[2];
      if(T0->t[idx[0]][idx[1]][idx[2]]) m|=1u<<k; } M[i][j]=m; }
  u32 va[2],vb[2],fa[MX],fb[MX],ra[MX][MX];
  int fA=1; while(next_tuple(d[0],bud[0],va,fA)){ fA=0;
    int na=annih(d[0],bud[0],va,fa); if(na<0) continue;
    for(s=0;s<na;s++) for(j=0;j<d[1];j++){ u32 m=0; for(i=0;i<d[0];i++) if(fa[s]>>i&1) m^=M[i][j]; ra[s][j]=m; }
    int fB=1; while(next_tuple(d[1],bud[1],vb,fB)){ fB=0;
      int nb=annih(d[1],bud[1],vb,fb); if(nb<0) continue;
      u32 bas[32]; memset(bas,0,sizeof bas); int rk=0, ok=1;
      for(s=0;s<na&&ok;s++) for(t=0;t<nb;t++){ u32 w=0,g=fb[t]; while(g){ int jj=__builtin_ctz(g); g&=g-1; w^=ra[s][jj]; }
        while(w){ int h=31-__builtin_clz(w); if(!bas[h]){ bas[h]=w; rk++; break; } w^=bas[h]; }
        if(rk>bud[2]){ ok=0; break; } }
      if(ok) return 1; } }
  return 0;
}
/* padded tensor of section 4 */
static void pad(const Ten *T,int a,int b,int c,int K,int L,Ten *H){
  int dA=T->d[0],dB=T->d[1],dC=T->d[2],i,j,k;
  int pa=K-a,pb=K-b,pc=K-c;
  /* A: base | P_A | aux(T_B) | aux(T_C);  B: base | P_B | aux(T_A) | aux(T_C);  C: base | P_C | aux(T_A) | aux(T_B) */
  int A_P=dA, A_B=dA+pa, A_C=A_B+pb*L; H->d[0]=A_C+pc*L;
  int B_P=dB, B_A=dB+pb, B_C=B_A+pa*L; H->d[1]=B_C+pc*L;
  int C_P=dC, C_A=dC+pc, C_B=C_A+pa*L; H->d[2]=C_B+pb*L;
  if(H->d[0]>MX||H->d[1]>MX||H->d[2]>MX){ fprintf(stderr,"too large\n"); exit(1); }
  memset(H->t,0,sizeof H->t);
  for(i=0;i<dA;i++) for(j=0;j<dB;j++) for(k=0;k<dC;k++) H->t[i][j][k]=T->t[i][j][k];
  for(i=0;i<pa;i++) for(j=0;j<L;j++) H->t[A_P+i][B_A+i*L+j][C_A+i*L+j]=1;   /* T_A = p (x) u (x) v */
  for(i=0;i<pb;i++) for(j=0;j<L;j++) H->t[A_B+i*L+j][B_P+i][C_B+i*L+j]=1;   /* T_B = v (x) p (x) u */
  for(i=0;i<pc;i++) for(j=0;j<L;j++) H->t[A_C+i*L+j][B_C+i*L+j][C_P+i]=1;   /* T_C = u (x) v (x) p */
}
static void randten(Ten *T,int dA,int dB,int dC,int mode){
  int i,j,k; T->d[0]=dA;T->d[1]=dB;T->d[2]=dC; memset(T->t,0,sizeof T->t);
  if(mode==0){ for(i=0;i<dA;i++)for(j=0;j<dB;j++)for(k=0;k<dC;k++) T->t[i][j][k]=rnd()>>16&1; return; }
  /* mode >= 1: sum of `mode` random slices a (x) M with M of rank <= 2, to get a mix of YES and NO */
  int s; for(s=0;s<mode;s++){ int dir=rnd()%3; int dd[3]={dA,dB,dC};
    u32 v=rnd()%((1u<<dd[dir])-1)+1; unsigned char Mx[MX][MX]; memset(Mx,0,sizeof Mx);
    int o1=(dir+1)%3,o2=(dir+2)%3,r; if(o1>o2){int z=o1;o1=o2;o2=z;}
    for(r=0;r<2;r++){ u32 x=rnd()%(1u<<dd[o1]), y=rnd()%(1u<<dd[o2]);
      for(i=0;i<dd[o1];i++)for(j=0;j<dd[o2];j++) if((x>>i&1)&&(y>>j&1)) Mx[i][j]^=1; }
    int q[3]; for(q[0]=0;q[0]<dA;q[0]++)for(q[1]=0;q[1]<dB;q[1]++)for(q[2]=0;q[2]<dC;q[2]++)
      if((v>>q[dir]&1)&&Mx[q[o1]][q[o2]]) T->t[q[0]][q[1]][q[2]]^=1; }
}
static void run(const char*name,int dA,int dB,int dC,int a,int b,int c,int K,int L,int trials,int expect_equal){
  int n,yes=0,mis=0; Ten T; static Ten H;
  for(n=0;n<trials;n++){ randten(&T,dA,dB,dC,(n%4==3)?2+(n/4)%3:0);
    int o=tsc(&T,a,b,c); pad(&T,a,b,c,K,L,&H); int h=tsc(&H,K,K,K); yes+=o; if(o!=h) mis++; }
  pad(&T,a,b,c,K,L,&H);
  printf("%s: base %dx%dx%d budgets (%d,%d,%d) K=%d L=%d padded %dx%dx%d: %d tensors, %d YES, %d NO, mismatches %d%s\n",
    name,dA,dB,dC,a,b,c,K,L,H.d[0],H.d[1],H.d[2],trials,yes,trials-yes,mis,
    expect_equal? (mis? "  *** FAIL":"  ok") : (mis? "  (control: fails as expected)":"  (control did not trigger)"));
  if(expect_equal&&mis) exit(1);
}
int main(void){
  /* TSC_{1,2,2} of a 2 x d x d tensor is YES iff some nonzero combination of the two slices has rank <= 4,
     so d = 5 is the smallest format with NO instances. */
  run("S4 K=2 pad A",2,5,5, 1,2,2, 2,5, 400,1);
  run("S4 K=2 pad B",5,2,5, 2,1,2, 2,5, 400,1);
  run("S4 K=2 pad C",5,5,2, 2,2,1, 2,5, 400,1);
  run("S4 K=2 pad A",3,5,5, 1,2,2, 2,5, 40,1);
  run("S4 K=2 pad B",5,3,5, 2,1,2, 2,5, 40,1);
  run("S4 K=2 pad C",5,5,3, 2,2,1, 2,5, 40,1);
  run("control L=2K=4",2,5,5, 1,2,2, 2,4, 400,0);
  return 0;
}
