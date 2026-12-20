/* Audit run 329 (pass 2 of rounds 704 to 707 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md).
   Full restrictions of a support Z (d a-values) over a prime field F_p, by exhaustion over B.
   Full restriction: B (d x nb), C (d x nc) with every a-slice M_q = B T_q C^T diagonal and
   D = (M_q[l][l])_{q,l} invertible.
   Method (different from the F_2 program of run 327 and from the propagation certificate R155):
   rows beta_l of B are enumerated up to scaling (first nonzero entry 1) and up to order
   (strictly increasing index: two equal rows are impossible).  For fixed B and each l the row
   gamma_l of C must lie in N_l = { v : beta_l'^T T_q v = 0 for all q, l' != l } (Gauss mod p),
   and column l of D is the image x_l of gamma_l under v -> (beta_l^T T_q v)_q, which ranges over
   the subspace X_l.  A full restriction with this B exists iff x_l in X_l can be chosen with
   det != 0; all elements of the X_l are tried.
   Input records: p d nb nc m, then m triples a b c.  Output: number of B (normalised) that work.
   Limits: d <= 4, nb <= 8, nc <= 8, p prime < 16.
   Build: gcc -O2 -o fullp audit_r704_r707_fullp_pass2.c */
#include <stdio.h>
#include <string.h>
static int P,d,nb,nc,m,ca[64],cb[64],cc[64],inv[16];
static int w[4][4][8];            /* w[l][q][c] = sum_{(q,b,c)} beta_l[b] */
static int X[4][4][4], xd[4];     /* basis of X_l */
static int beta[4][8];
static int det(int M[4][4]){ int a[4][4],s=1; memcpy(a,M,sizeof a);
  for(int c=0;c<d;c++){ int pv=-1; for(int i=c;i<d;i++) if(a[i][c]){pv=i;break;}
    if(pv<0) return 0; if(pv!=c){ for(int j=0;j<d;j++){int t=a[c][j];a[c][j]=a[pv][j];a[pv][j]=t;} s=P-s; }
    s=s*a[c][c]%P; int iv=inv[a[c][c]];
    for(int i=c+1;i<d;i++) if(a[i][c]){ int f=a[i][c]*iv%P; for(int j=c;j<d;j++) a[i][j]=(a[i][j]+(P-f)*a[c][j])%P; } }
  return s; }
static int cols[4][4];
static int rec(int l){
  if(l==d){ int M[4][4]; for(int i=0;i<d;i++)for(int j=0;j<d;j++) M[i][j]=cols[j][i]; return det(M)!=0; }
  int k=xd[l], cf[4]={0,0,0,0}; long tot=1; for(int i=0;i<k;i++) tot*=P;
  for(long t=1;t<tot;t++){ long u=t; for(int i=0;i<k;i++){cf[i]=u%P;u/=P;}
    for(int q=0;q<d;q++){ int s=0; for(int i=0;i<k;i++) s+=cf[i]*X[l][i][q]; cols[l][q]=s%P; }
    if(rec(l+1)) return 1; }
  return 0; }
static int testB(void){
  memset(w,0,sizeof w);
  for(int l=0;l<d;l++) for(int i=0;i<m;i++) w[l][ca[i]][cc[i]]=(w[l][ca[i]][cc[i]]+beta[l][cb[i]])%P;
  for(int l=0;l<d;l++){
    int K[12][8],nr=0; for(int l2=0;l2<d;l2++) if(l2!=l) for(int q=0;q<d;q++){ memcpy(K[nr],w[l2][q],sizeof(int)*8); nr++; }
    int piv[8],rk=0,isp[8]; memset(isp,0,sizeof isp);
    for(int c=0;c<nc&&rk<nr;c++){ int pv=-1; for(int i=rk;i<nr;i++) if(K[i][c]){pv=i;break;}
      if(pv<0) continue; if(pv!=rk){int t[8]; memcpy(t,K[rk],sizeof t); memcpy(K[rk],K[pv],sizeof t); memcpy(K[pv],t,sizeof t);}
      int iv=inv[K[rk][c]]; for(int j=0;j<nc;j++) K[rk][j]=K[rk][j]*iv%P;
      for(int i=0;i<nr;i++) if(i!=rk&&K[i][c]){ int f=K[i][c]; for(int j=0;j<nc;j++) K[i][j]=(K[i][j]+(P-f)*K[rk][j])%P; }
      piv[rk]=c; isp[c]=1; rk++; }
    /* null basis -> images, reduce to a basis of X_l */
    xd[l]=0;
    for(int c=0;c<nc;c++) if(!isp[c]){ int v[8]; memset(v,0,sizeof v); v[c]=1;
      for(int r=0;r<rk;r++) v[piv[r]]=(P-K[r][c])%P;
      int x[4]; for(int q=0;q<d;q++){ int s=0; for(int j=0;j<nc;j++) s+=w[l][q][j]*v[j]; x[q]=s%P; }
      /* insert x into echelon basis X[l] */
      for(int i=0;i<xd[l];i++){ int lead=-1; for(int q=0;q<d;q++) if(X[l][i][q]){lead=q;break;}
        if(x[lead]){ int f=x[lead]*inv[X[l][i][lead]]%P; for(int q=0;q<d;q++) x[q]=(x[q]+(P-f)*X[l][i][q])%P; } }
      int nz=0; for(int q=0;q<d;q++) if(x[q]) nz=1;
      if(nz){ memcpy(X[l][xd[l]],x,sizeof x); xd[l]++; } }
    if(!xd[l]) return 0; }
  return rec(0); }
int main(void){
  while(scanf("%d %d %d %d %d",&P,&d,&nb,&nc,&m)==5){
    for(int i=0;i<m;i++) scanf("%d %d %d",&ca[i],&cb[i],&cc[i]);
    for(int i=1;i<P;i++) for(int j=1;j<P;j++) if(i*j%P==1) inv[i]=j;
    /* normalised vectors of F_p^nb */
    static int nv[400000][8]; int nn=0; long tot=1; for(int i=0;i<nb;i++) tot*=P;
    for(long t=1;t<tot;t++){ int v[8]; long u=t; for(int i=0;i<nb;i++){v[i]=u%P;u/=P;}
      int f=-1; for(int i=0;i<nb;i++) if(v[i]){f=v[i];break;} if(f!=1) continue; memcpy(nv[nn],v,sizeof v); nn++; }
    long long good=0; int idx[4];
    for(idx[0]=0;idx[0]<nn;idx[0]++) for(idx[1]=idx[0]+1;idx[1]<nn;idx[1]++)
     for(idx[2]=(d>=3?idx[1]+1:nn-1);idx[2]<nn;idx[2]++) for(idx[3]=(d>=4?idx[2]+1:nn-1);idx[3]<nn;idx[3]++){
       for(int l=0;l<d;l++) memcpy(beta[l],nv[idx[l]],sizeof(int)*8);
       good+=testB(); }
    printf("%lld\n",good); fflush(stdout);
  }
  return 0; }
