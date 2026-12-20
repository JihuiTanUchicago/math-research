/* Auditor (run 311, pass 2 of row 26c-18a). Exhaustive check, over F_p (p = 3 or 5) and h = 2 or 3, of the
   matrix-space theorem quoted in round 471 of proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md:
   a linear subspace of M_h(F_p) in which no matrix has a nonzero eigenvalue in F_p has dimension <= h(h-1)/2.
   (Equivalent to: an affine subspace A + N of nonsingular matrices has dim <= h(h-1)/2, via N -> A^{-1} N.)
   Method: G = set of matrices with det(M - cI) != 0 for all c != 0. Depth-first search over subspaces
   contained in G, bases in increasing index order with candidate filtering. Prints the largest dimension found
   and the number of (ordered-increasing) bases reached at each depth.
   Usage: ./a.out p h        (gcc -O2 -o a.out audit_quinlan_f3_pass2.c) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p,h,hh,NM; static unsigned char *isG;
static int det(const int *m){
  if(h==2) return ((m[0]*m[3]-m[1]*m[2])%p+p)%p;
  int d=m[0]*(m[4]*m[8]-m[5]*m[7])-m[1]*(m[3]*m[8]-m[5]*m[6])+m[2]*(m[3]*m[7]-m[4]*m[6]);
  return ((d%p)+p)%p;}
static void dec(int x,int *m){for(int i=0;i<hh;i++){m[i]=x%p;x/=p;}}
static int add(int a,int b){int r=0,pw=1;for(int i=0;i<hh;i++){r+=((a%p+b%p)%p)*pw;a/=p;b/=p;pw*=p;}return r;}
static long cnt[12]; static int best=0;
static void dfs(int depth,int *span,int ns,int *cand,int nc){
  cnt[depth]++; if(depth>best)best=depth;
  for(int i=0;i<nc;i++){
    int v=cand[i];
    /* new span = span + {c v + s} */
    int nns=ns*p; int *nsp=malloc(sizeof(int)*nns);
    int cv=0; int k=0;
    for(int c=0;c<p;c++){ for(int j=0;j<ns;j++) nsp[k++]=add(cv,span[j]); cv=add(cv,v);}
    int *nc2=malloc(sizeof(int)*(nc-i)); int n2=0;
    for(int j=i+1;j<nc;j++){ int w=cand[j],ok=1;
      for(int t=0;t<nns;t++) if(nsp[t]==w){ok=0;break;}   /* w already in the span */
      for(int t=ns;t<nns&&ok;t++) if(!isG[add(w,nsp[t])]) ok=0;   /* w + (elements involving v) */
      /* w + old span elements were checked at earlier levels (w survived), and w itself is in G */
      if(ok) nc2[n2++]=w; }
    dfs(depth+1,nsp,nns,nc2,n2);
    free(nsp);free(nc2);
  }
}
int main(int argc,char**argv){
  p=atoi(argv[1]);h=atoi(argv[2]);hh=h*h;NM=1;for(int i=0;i<hh;i++)NM*=p;
  isG=calloc(NM,1); int m[9],m2[9]; int ng=0;
  for(int x=0;x<NM;x++){dec(x,m);int ok=1;
    for(int c=1;c<p&&ok;c++){memcpy(m2,m,sizeof m);for(int i=0;i<h;i++)m2[i*h+i]=(m2[i*h+i]+p-c)%p; if(det(m2)==0)ok=0;}
    isG[x]=ok; ng+=ok;}
  printf("p = %d, h = %d: %d of %d matrices have no nonzero eigenvalue in F_p\n",p,h,ng,NM);
  /* candidates: nonzero elements of G whose lowest nonzero digit... we normalise each line by taking only
     vectors whose first nonzero coordinate (lowest digit) is 1, so each 1-dim space appears once */
  int *cand=malloc(sizeof(int)*NM); int nc=0;
  for(int x=1;x<NM;x++){ if(!isG[x])continue; dec(x,m); int f=0; while(m[f]==0)f++; if(m[f]!=1)continue;
    /* whole line in G? */ int ok=1,cv=x; for(int c=2;c<p;c++){cv=add(cv,x); if(!isG[cv])ok=0;} if(ok)cand[nc++]=x;}
  printf("lines inside G: %d\n",nc);
  int z=0; dfs(0,&z,1,cand,nc);
  printf("largest dimension of a subspace inside G: %d (bound h(h-1)/2 = %d)\n",best,h*(h-1)/2);
  for(int d=1;d<=best;d++)printf("  increasing normalised bases reached at depth %d: %ld\n",d,cnt[d]);
  return 0;}
