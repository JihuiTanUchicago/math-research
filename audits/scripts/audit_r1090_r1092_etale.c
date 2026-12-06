/* Audit run 57 (second AI audit). Independent check of rounds 1090-1092 (R239, R240, C1090 data).
   Exact subrank over F_2 of Mult_A, A = product of fields F_{2^k}, by the restriction criterion:
   pairs (x_i,y_i) with {x_i y_i} independent modulo span{x_i y_j : i != j}.
   Mode "naive": NO unit pruning, NO canonical first pair: plain increasing-order backtracking over all
   pairs with x*y != 0. Reports, for every size s, whether a witness exists and whether one containing a unit
   exists (tests the unit lemma: none for s > (n+1)/2).
   Mode "nonunit R": exhaustive search for a size-R witness among pairs of non-units (valid for R > (n+1)/2
   by the unit lemma, which is proved by hand).
   Mode "canon R": as "nonunit R" but the first pair is an idempotent pair (all nonzero components equal to 1;
   every pair is brought to this form by the unit-group action (x,y) -> (ux,vy), which preserves witnesses),
   the other pairs in increasing order.
   usage: ./a.out canon R k1,...   |   ./a.out naive k1,k2,...   |   ./a.out nonunit R k1,k2,...
   gcc -O2 -o audit_etale audit_r1090_r1092_etale.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int IRR[7]={0,3,7,11,19,37,67};
static int ks[8],m,n,N,offs[8];
static unsigned char M[128][128],unit[128];
static int fmul(int a,int b,int k){int r=0;while(b){if(b&1)r^=a;b>>=1;a<<=1;if((a>>k)&1)a^=IRR[k];}return r;}
static int mul(int a,int b){int r=0;for(int i=0;i<m;i++){int mk=(1<<ks[i])-1;r|=fmul((a>>offs[i])&mk,(b>>offs[i])&mk,ks[i])<<offs[i];}return r;}
static int px[8],py[8],np;
static int *PX,*PY,NP;
static int rk(int *v,int c){int piv[8];int r=0;memset(piv,0,sizeof piv);
  for(int i=0;i<c;i++){int w=v[i];for(int b=n-1;b>=0&&w;b--){if(!((w>>b)&1))continue;if(piv[b])w^=piv[b];else{piv[b]=w;r++;w=0;}}}return r;}
static int ok(void){int off[64],c=0,all[72];
  for(int i=0;i<np;i++)for(int j=0;j<np;j++)if(i!=j)off[c++]=M[px[i]][py[j]];
  int r0=rk(off,c);memcpy(all,off,c*sizeof(int));for(int i=0;i<np;i++)all[c+i]=M[px[i]][py[i]];
  return rk(all,c+np)==r0+np;}
static long long cnt[9],cntu[9];static int target,found,wx[8],wy[8];
static void rec(int start,int hasu){
  cnt[np]++;if(hasu)cntu[np]++;
  if(target&&np==target){found=1;memcpy(wx,px,sizeof px);memcpy(wy,py,sizeof py);return;}
  if(np>=n)return;
  for(int i=start;i<NP;i++){px[np]=PX[i];py[np]=PY[i];np++;
    if(np>=2&&px[np-1]==px[0]&&py[np-1]==py[0]){np--;continue;}
    if(ok())rec(i+1,hasu||unit[PX[i]]||unit[PY[i]]);
    np--;if(found)return;}
}
int main(int argc,char**argv){
  int naive=!strcmp(argv[1],"naive");char*s=argv[naive?2:3];target=naive?0:atoi(argv[2]);
  for(char*t=strtok(s,",");t;t=strtok(0,","))ks[m++]=atoi(t);
  for(int i=0;i<m;i++){offs[i]=n;n+=ks[i];}N=1<<n;
  for(int a=0;a<N;a++){unit[a]=1;for(int i=0;i<m;i++)if(!((a>>offs[i])&((1<<ks[i])-1)))unit[a]=0;for(int b=0;b<N;b++)M[a][b]=mul(a,b);}
  PX=malloc(N*N*sizeof(int));PY=malloc(N*N*sizeof(int));
  for(int a=1;a<N;a++)for(int b=1;b<N;b++)if(M[a][b]&&(naive||(!unit[a]&&!unit[b]))){PX[NP]=a;PY[NP]=b;NP++;}
  if(!strcmp(argv[1],"canon")){int one=0;for(int i=0;i<m;i++)one|=1<<offs[i];
    for(int i=0;i<NP&&!found;i++){if((PX[i]&~one)||(PY[i]&~one))continue;px[0]=PX[i];py[0]=PY[i];np=1;rec(0,0);}
    np=0;}
  else rec(0,0);
  printf("A =");for(int i=0;i<m;i++)printf(" F_2^%d",ks[i]);printf(": n = %d, %d candidate pairs\n",n,NP);
  if(naive){for(int s2=1;s2<=n;s2++)printf("  size %d: %lld ordered-increasing witnesses, %lld containing a unit\n",s2,cnt[s2],cntu[s2]);}
  else{printf("  size-%d witness among non-unit pairs: %s",target,found?"YES":"NO (exhaustive)");
    if(found)for(int i=0;i<target;i++)printf(" (%d,%d)",wx[i],wy[i]);printf("\n");}
  return 0;}
