/* Audit run 302, pass 2 of proofs/R034_GENERALIZATION_04.md (LB38).
   Independent enumeration of the trace-zero seeds (F one cross monomial, G at most 4 cross
   monomials) and of the rows they cover in the model of R035:
     row a is covered  iff  T_a in Tr(W F) + Tr(W G),
   T_a = sum_b y_b z_{a+b} w_{a+lam b}, g shifts the labels of y, z, w by (1, 1, lam).
   Written from the statement, not from experiments/.../trace_exhaust.py.
   Usage: ./a.out p lam g1 g2 mode
     F = (group g1, label 0)(group g2, label 0), groups 0 = y, 1 = z, 2 = w
     mode 0: enumerate G inside the class described by the file (incident monomials + opposite pairs)
     mode 1: brute force over ALL sets G of at most 3 cross monomials (F excluded), keep Tr(FG) = 0,
             and compare their number with the class (test of the classification itself)
   gcc -O2 -o lb38 audit_lb38_pass2_enum.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#define MAXV 51
#define NW 16
int p, lam, V, sh[3];
int orb3[MAXV][MAXV][MAXV], norb;
int shiftv(int v, int s){ int g=v/p, l=v%p; return g*p + ((l + s*sh[g])%p + p)%p; }
static int cmpi(const void*a,const void*b){ return *(int*)a-*(int*)b; }
u64 canon(int *m, int k){ /* canonical key of the orbit of a squarefree monomial of degree k */
  u64 best=~0ULL; int t[4];
  for(int s=0;s<p;s++){ for(int i=0;i<k;i++) t[i]=shiftv(m[i],s); qsort(t,k,sizeof(int),cmpi);
    u64 key=0; for(int i=0;i<k;i++) key=key*64+t[i]; if(key<best) best=key; }
  return best; }
int F[2];
int inc[4*MAXV][2], ninc, prs[MAXV][2][2], nprs;
int allm[3*MAXV*MAXV][2], nall;
/* per monomial: orbit id of v*m for each variable v (-1 if v in m) */
int *orbtab(int *m){ int *t=malloc(V*sizeof(int)); for(int v=0;v<V;v++){ if(v==m[0]||v==m[1]) t[v]=-1; else t[v]=orb3[v][m[0]][m[1]]; } return t; }
int targ[MAXV]; u64 killF[NW];
long hist[8], histsz[5][8], cnt_size[5];
long maxcov=0; int best_ex[4][2], best_n=0; int printed=0;
int cover(int **tabs, int n){ /* number of rows a with T_a in Tr(WF)+Tr(WG), G = sum of n monomials */
  static u64 vec[MAXV][NW]; u64 piv[MAXV][NW]; int pb[MAXV], np=0;
  for(int v=0;v<V;v++){ u64 *x=vec[v]; memset(x,0,sizeof(u64)*NW);
    for(int i=0;i<n;i++){ int o=tabs[i][v]; if(o>=0) x[o>>6]^=1ULL<<(o&63); }
    for(int w=0;w<NW;w++) x[w]&=~killF[w];
    for(int k=0;k<np;k++) if(x[pb[k]>>6]>>(pb[k]&63)&1) for(int w=0;w<NW;w++) x[w]^=piv[k][w];
    int b=-1; for(int w=0;w<NW&&b<0;w++) if(x[w]) b=w*64+__builtin_ctzll(x[w]);
    if(b>=0){ /* keep reduced echelon form */
      for(int k=0;k<np;k++) if(piv[k][b>>6]>>(b&63)&1) for(int w=0;w<NW;w++) piv[k][w]^=x[w];
      memcpy(piv[np],x,sizeof(u64)*NW); pb[np++]=b; } }
  int c=0;
  for(int a=0;a<p;a++){ int o=targ[a]; if(killF[o>>6]>>(o&63)&1){ c++; continue; }
    /* unit vector e_o in span of reduced echelon basis iff some pivot row equals e_o */
    for(int k=0;k<np;k++) if(pb[k]==o){ int ok=1; for(int w=0;w<NW;w++){ u64 e=(w==(o>>6))?1ULL<<(o&63):0; if(piv[k][w]!=e) ok=0; } c+=ok; break; }
    /* e_o could also be in the span without being a pivot row only if o is a pivot column of a
       row with other entries: then it is NOT in the span (reduced form). */ }
  return c; }
int main(int argc,char**argv){
  p=atoi(argv[1]); lam=atoi(argv[2]); int g1=atoi(argv[3]), g2=atoi(argv[4]), mode=atoi(argv[5]);
  V=3*p; sh[0]=1; sh[1]=1; sh[2]=lam%p;
  /* orbit ids of cubics */
  { u64 *keys=malloc(sizeof(u64)*V*V*V); int nk=0; memset(orb3,-1,sizeof orb3);
    for(int a=0;a<V;a++)for(int b=a+1;b<V;b++)for(int c=b+1;c<V;c++){ int m[3]={a,b,c}; u64 k=canon(m,3); int id=-1;
      /* canonical key is its own representative: assign id when key equals own sorted key */
      u64 own=((u64)a*64+b)*64+c; if(k==own){ id=nk; keys[nk++]=k; }
      orb3[a][b][c]=id; }
    for(int a=0;a<V;a++)for(int b=a+1;b<V;b++)for(int c=b+1;c<V;c++) if(orb3[a][b][c]<0){ int m[3]={a,b,c}; u64 k=canon(m,3);
      int x=k/4096, y=(k/64)%64, z=k%64; orb3[a][b][c]=orb3[x][y][z]; }
    for(int a=0;a<V;a++)for(int b=a+1;b<V;b++)for(int c=b+1;c<V;c++){ int o=orb3[a][b][c];
      orb3[a][c][b]=orb3[b][a][c]=orb3[b][c][a]=orb3[c][a][b]=orb3[c][b][a]=o; }
    norb=nk; if(norb>NW*64){ printf("too many orbits\n"); return 1; } free(keys); }
  if(norb*p != V*(V-1)*(V-2)/6){ printf("orbit length check FAILED\n"); return 1; }
  for(int a=0;a<p;a++) targ[a]=orb3[0][p+a][2*p+a];   /* y_0 z_a w_a */
  F[0]=g1*p; F[1]=g2*p;
  memset(killF,0,sizeof killF);
  for(int v=0;v<V;v++) if(v!=F[0]&&v!=F[1]){ int o=orb3[v][F[0]][F[1]]; killF[o>>6]|=1ULL<<(o&63); }
  /* all cross monomials except F */
  nall=0; ninc=0;
  for(int a=0;a<V;a++)for(int b=a+1;b<V;b++) if(a/p!=b/p && !(a==F[0]&&b==F[1])){ allm[nall][0]=a; allm[nall][1]=b; nall++;
      if(a==F[0]||a==F[1]||b==F[0]||b==F[1]){ inc[ninc][0]=a; inc[ninc][1]=b; ninc++; } }
  nprs=0; for(int s=1;s<=(p-1)/2;s++){ prs[nprs][0][0]=shiftv(F[0],s); prs[nprs][0][1]=shiftv(F[1],s);
      prs[nprs][1][0]=shiftv(F[0],-s); prs[nprs][1][1]=shiftv(F[1],-s); nprs++; }
  printf("p=%d lam=%d F=(g%d,0)(g%d,0): cubic orbits %d, incident %d (4p-2=%d), opposite pairs %d\n",p,lam,g1,g2,norb,ninc,4*p-2,nprs);
  if(mode==1){ /* brute force classification test, |G| <= 3 */
    u64 *q=malloc(sizeof(u64)*nall); int *isinc=calloc(nall,sizeof(int)); int *pairof=malloc(nall*sizeof(int));
    for(int i=0;i<nall;i++){ int *m=allm[i]; pairof[i]=-1;
      if(m[0]==F[0]||m[0]==F[1]||m[1]==F[0]||m[1]==F[1]){ q[i]=0; isinc[i]=1; }
      else { int t[4]={F[0],F[1],m[0],m[1]}; q[i]=canon(t,4); }
      for(int k=0;k<nprs;k++)for(int e=0;e<2;e++){ int a=prs[k][e][0], b=prs[k][e][1]; if(a>b){int t=a;a=b;b=t;} if(m[0]==a&&m[1]==b) pairof[i]=2*k+e; } }
    long tz[4]={0,0,0,0}, bad=0;
    for(int i=0;i<nall;i++){ if(q[i]==0){ tz[1]++; }
      for(int j=i+1;j<nall;j++){ /* trace zero iff nonzero keys cancel in pairs */
        int z2 = (q[i]==q[j]); /* both zero or equal nonzero */
        if(z2){ tz[2]++; int inclass = (isinc[i]&&isinc[j]) || (pairof[i]>=0&&pairof[j]>=0&&(pairof[i]^pairof[j])==1); if(!inclass) bad++; }
        for(int k=j+1;k<nall;k++){ u64 a=q[i],b=q[j],c=q[k]; int z=0;
          if(a==0&&b==0&&c==0) z=1; else if(a==0&&b==c&&b) z=1; else if(b==0&&a==c&&a) z=1; else if(c==0&&a==b&&a) z=1;
          if(z){ tz[3]++; int ni=isinc[i]+isinc[j]+isinc[k]; int inclass=0;
            if(ni==3) inclass=1;
            else if(ni==1){ int x=isinc[i]?j:i, y=isinc[k]?j:k; if(pairof[x]>=0&&pairof[y]>=0&&(pairof[x]^pairof[y])==1) inclass=1; }
            if(!inclass) bad++; } } } }
    long N=ninc,P=nprs;
    printf("  brute force trace-zero sets of size 1,2,3: %ld %ld %ld; class formula: %ld %ld %ld; trace-zero sets outside the class: %ld\n",
      tz[1],tz[2],tz[3], N, N*(N-1)/2+P, N*(N-1)*(N-2)/6+N*P, bad);
    return 0; }
  /* mode 0: enumerate the class, sizes 1..4 */
  int **ti=malloc(ninc*sizeof(int*)); for(int i=0;i<ninc;i++) ti[i]=orbtab(inc[i]);
  int **tp=malloc(2*nprs*sizeof(int*)); for(int k=0;k<nprs;k++){ tp[2*k]=orbtab(prs[k][0]); tp[2*k+1]=orbtab(prs[k][1]); }
  int *T[4];
#define REC(n,sz) { int c=cover(T,n); hist[c]++; histsz[sz][c]++; cnt_size[sz]++; }
  for(int a=0;a<ninc;a++){ T[0]=ti[a]; REC(1,1)
    for(int b=a+1;b<ninc;b++){ T[1]=ti[b]; REC(2,2)
      for(int c=b+1;c<ninc;c++){ T[2]=ti[c]; REC(3,3)
        for(int d=c+1;d<ninc;d++){ T[3]=ti[d]; REC(4,4) } }
      for(int k=0;k<nprs;k++){ T[2]=tp[2*k]; T[3]=tp[2*k+1]; REC(4,4) } }
    for(int k=0;k<nprs;k++){ T[1]=tp[2*k]; T[2]=tp[2*k+1]; REC(3,3) } }
  for(int k=0;k<nprs;k++){ T[0]=tp[2*k]; T[1]=tp[2*k+1]; REC(2,2)
    for(int l=k+1;l<nprs;l++){ T[2]=tp[2*l]; T[3]=tp[2*l+1]; REC(4,4) } }
  long tot=0; for(int s=1;s<=4;s++) tot+=cnt_size[s];
  printf("  counts by size 1..4: %ld %ld %ld %ld (total %ld)\n",cnt_size[1],cnt_size[2],cnt_size[3],cnt_size[4],tot);
  printf("  records by number of covered rows 0..6: %ld %ld %ld %ld %ld %ld %ld\n",hist[0],hist[1],hist[2],hist[3],hist[4],hist[5],hist[6]);
  return 0; }
