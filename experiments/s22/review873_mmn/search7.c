/* Exhaustive search over F_2 for a restriction <3,3,3> -> <7>.
   Formulation: M(X,Z)=X Z^T (3x3 over F_2, matrices as 9-bit ints, bit 3r+c).
   Need 2-dim K (=V^perp) and pairs (X_i,Z_i), i=1..7, with X_i Z_j^T in K (i!=j)
   and X_i Z_i^T (i=1..7) together with K spanning F_2^9 (independent mod K). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define E(m,r,c) (((m)>>(3*(r)+(c)))&1)
static unsigned short prodT[512*512];
static int mul(int A,int B){int r,c,k,o=0;for(r=0;r<3;r++)for(c=0;c<3;c++){int s=0;for(k=0;k<3;k++)s^=E(A,r,k)&E(B,k,c);o|=s<<(3*r+c);}return o;}
static int tr(int A){int r,c,o=0;for(r=0;r<3;r++)for(c=0;c<3;c++)o|=E(A,c,r)<<(3*r+c);return o;}
static int det(int m){int d=0;
 d^=E(m,0,0)&E(m,1,1)&E(m,2,2); d^=E(m,0,1)&E(m,1,2)&E(m,2,0); d^=E(m,0,2)&E(m,1,0)&E(m,2,1);
 d^=E(m,0,2)&E(m,1,1)&E(m,2,0); d^=E(m,0,0)&E(m,1,2)&E(m,2,1); d^=E(m,0,1)&E(m,1,0)&E(m,2,2); return d;}
static int inK[512]; static int kb[2];
static long nodes=0, found=0;
/* basis reduction: echelon basis indexed by top bit */
typedef struct {int b[9];} Basis;
static int reduce(const Basis*B,int v){int i;for(i=8;i>=0;i--) if((v>>i)&1 && B->b[i]) v^=B->b[i]; return v;}
static int insert(Basis*B,int v){v=reduce(B,v); if(!v) return 0; int i=31-__builtin_clz(v); B->b[i]=v; return 1;}
static int rankspan(const Basis*B,int*cand,int nc){Basis C=*B; int i,r=0; for(i=0;i<9;i++) if(C.b[i]) r++; for(i=0;i<nc&&r<9;i++){int p=cand[i]; r+=insert(&C,prodT[p]);} return r;}
static int RT=7; static int sol[9][2];
static void rec(int depth,int*cand,int nc,Basis*B){
 nodes++;
 if(depth==RT){found++; if(found<=3){int i;printf("FOUND:");for(i=0;i<RT;i++)printf(" (%d,%d)",sol[i][0],sol[i][1]);printf("\n");} return;}
 if(depth+nc<RT) return;
 if(rankspan(B,cand,nc)<9) return;
 int *nxt=malloc(sizeof(int)*(nc+1)); int i,j;
 for(i=0;i<nc;i++){int q=cand[i]; int X=q>>9,Z=q&511;
   Basis B2=*B; if(!insert(&B2,prodT[q])) continue;
   int nn=0; for(j=i+1;j<nc;j++){int p=cand[j]; int X2=p>>9,Z2=p&511;
     if(inK[prodT[(X<<9)|Z2]] && inK[prodT[(X2<<9)|Z]]) nxt[nn++]=p;}
   sol[depth][0]=X; sol[depth][1]=Z;
   rec(depth+1,nxt,nn,&B2);
   if(found) {free(nxt);return;}
 }
 free(nxt);
}
int main(int argc,char**argv){
 int X,Z,i;
 for(X=0;X<512;X++)for(Z=0;Z<512;Z++) prodT[(X<<9)|Z]=mul(X,tr(Z));
 int gl[168],ng=0; for(X=0;X<512;X++) if(det(X)) gl[ng++]=X;
 /* enumerate 2-dim subspaces, canonical (a<b, a^b>b) */
 static int orbit[512*512]; memset(orbit,-1,sizeof(orbit));
 int reps[200][2],nreps=0,orbsize[200];
 int a,b;
 for(a=1;a<512;a++)for(b=a+1;b<512;b++){ if((a^b)<b) continue; if(orbit[a*512+b]>=0) continue;
   int id=nreps++; reps[id][0]=a;reps[id][1]=b; int cnt=0;
   int gi,hi; for(gi=0;gi<ng;gi++)for(hi=0;hi<ng;hi++){int g=gl[gi],h=tr(gl[hi]);
     int x=mul(mul(g,a),h),y=mul(mul(g,b),h),z=x^y; int v[3]={x,y,z},t,s;
     for(t=0;t<3;t++)for(s=t+1;s<3;s++)if(v[s]<v[t]){int w=v[s];v[s]=v[t];v[t]=w;}
     if(orbit[v[0]*512+v[1]]<0){orbit[v[0]*512+v[1]]=id;cnt++;}}
   orbsize[id]=cnt; }
 int tot=0; for(i=0;i<nreps;i++) tot+=orbsize[i];
 printf("number of K orbits under GL3xGL3: %d (total subspaces %d)\n",nreps,tot); fflush(stdout);
 int only=-1; if(argc>1) only=atoi(argv[1]); if(argc>2) RT=atoi(argv[2]);
 int *cand=malloc(sizeof(int)*262144);
 for(i=0;i<nreps;i++){ if(only>=0&&i!=only) continue;
   memset(inK,0,sizeof(inK)); kb[0]=reps[i][0];kb[1]=reps[i][1]; inK[0]=inK[kb[0]]=inK[kb[1]]=inK[kb[0]^kb[1]]=1;
   Basis B; memset(&B,0,sizeof B); insert(&B,kb[0]); insert(&B,kb[1]);
   if(argc>3){ int kk[9],nk=argc-3,t,mm; for(t=0;t<nk;t++) kk[t]=atoi(argv[3+t]); memset(inK,0,sizeof(inK)); memset(&B,0,sizeof B);
     for(mm=0;mm<(1<<nk);mm++){int v=0; for(t=0;t<nk;t++) if((mm>>t)&1) v^=kk[t]; inK[v]=1;} for(t=0;t<nk;t++) insert(&B,kk[t]); }
   int nc=0; for(X=0;X<512;X++)for(Z=0;Z<512;Z++) if(!inK[prodT[(X<<9)|Z]]) cand[nc++]=(X<<9)|Z;
   nodes=0; found=0;
   { static int Xs[512],Zs[512]; int *nxt=malloc(sizeof(int)*262144); int ci;
     for(ci=0;ci<nc&&!found;ci++){int q=cand[ci]; int X1=q>>9,Z1=q&511; int nx=0,nz=0,u,v;
       for(u=0;u<512;u++){ if(inK[prodT[(X1<<9)|u]]) Zs[nz++]=u; if(inK[prodT[(u<<9)|Z1]]) Xs[nx++]=u; }
       int nn=0; for(u=0;u<nx;u++)for(v=0;v<nz;v++){int p=(Xs[u]<<9)|Zs[v]; if(p>q && !inK[prodT[p]]) nxt[nn++]=p;}
       /* sort nxt ascending (already ascending since Xs,Zs ascending) */
       Basis B2=B; insert(&B2,prodT[q]); sol[0][0]=X1;sol[0][1]=Z1; nodes++;
       rec(1,nxt,nn,&B2);
     } free(nxt);}
   printf("K orbit %d rep (%d,%d) size %d: candidates %d, nodes %ld, solutions found %ld\n",i,kb[0],kb[1],orbsize[i],nc,nodes,found); fflush(stdout);
 }
 return 0;
}
