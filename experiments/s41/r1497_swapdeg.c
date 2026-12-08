/* Round 1497 (degree variant): also reports how often the trivial degree criterion (min candidates per configuration >= max configurations per image) already gives Hall. ONE-SWAP Hall test for all j. A 4-drop configuration is (U, uv): |U| = m + 2, r(U) = 2j + 2, uv an edge
   in U, W = U - u - v with r(W) = 2j - 2. Candidates: P1 images (Z, z, w), |Z| = m, r(Z) = r(Z + w) = 2j, zw edge,
   with Z = W - x + y, x in W, y in {u, v}, w outside Z arbitrary. Hall is tested by augmenting paths per (graph, j, m).
   Usage: r1497_swapall N  (all labelled graphs)  or  r1497_swapall N codesfile  (edge codes, lexicographic pairs). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N,P,pu[36],pv[36];
static int rk(const int*adj,int U){int rows[9],k=0,idx[9];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
#define MAXB 16384
#define MAXC 256
#define KEYS (1<<17)
static int nb,ncand[MAXB],cand[MAXB][MAXC],owner[KEYS],seen[KEYS],stamp,touched[MAXB*MAXC],ntouched;
static int aug(int b){for(int i=0;i<ncand[b];i++){int k=cand[b][i];if(seen[k]==stamp)continue;seen[k]=stamp;
 if(owner[k]<0||aug(owner[k])){owner[k]=b;return 1;}}return 0;}
static int r[512]; long degok=0; int minleft1=1<<30,maxright1=0; long graphs=0,cases=0,nocand=0,hallfail=0,conf=0,overflow=0,byj[6];
static void dograph(const int*adj){ for(int U=0;U<(1<<N);U++)r[U]=rk(adj,U); if(!r[(1<<N)-1])return; graphs++;
 int R=r[(1<<N)-1]/2;
 for(int j=1;j<=R;j++) for(int m=0;m+2<=N;m++){ nb=0;
  for(int U=0;U<(1<<N);U++){ if(__builtin_popcount(U)!=m+2||r[U]!=2*j+2)continue;
   for(int u=0;u<N;u++){ if(!(U>>u&1))continue; int nbh=adj[u]&U&~((2<<u)-1);
    while(nbh){ int v=__builtin_ctz(nbh); nbh&=nbh-1; int W=U&~(1<<u)&~(1<<v); if(r[W]!=2*j-2)continue;
     if(nb>=MAXB){overflow++;continue;} int b=nb++; ncand[b]=0; conf++;
     for(int x=0;x<N;x++){ if(!(W>>x&1))continue; for(int o=0;o<2;o++){ int y=o?v:u; int Z=(W&~(1<<x))|(1<<y); if(r[Z]!=2*j)continue;
       for(int w=0;w<N;w++){ if(Z>>w&1)continue; if(r[Z|(1<<w)]!=2*j)continue; int nz=adj[w]&Z;
        while(nz){ int z=__builtin_ctz(nz); nz&=nz-1; int key=(Z<<8)|(z<<4)|w; int dup=0;
         for(int i=0;i<ncand[b];i++)if(cand[b][i]==key){dup=1;break;} if(!dup){ if(ncand[b]<MAXC)cand[b][ncand[b]++]=key; else overflow++; } } } } }
     if(!ncand[b])nocand++; } } }
  if(!nb)continue; cases++; ntouched=0;
  { static int cnt[KEYS]; int mn=1<<30,mx=0; for(int b=0;b<nb;b++){ if(ncand[b]<mn)mn=ncand[b]; for(int i=0;i<ncand[b];i++)cnt[cand[b][i]]=0; }
    for(int b=0;b<nb;b++)for(int i=0;i<ncand[b];i++){int k=cand[b][i]; if(++cnt[k]>mx)mx=cnt[k];}
    if(mn>=mx) degok++; if(j==1){ if(mn<minleft1)minleft1=mn; if(mx>maxright1)maxright1=mx; } }
  for(int b=0;b<nb;b++)for(int i=0;i<ncand[b];i++){int k=cand[b][i];owner[k]=-1;seen[k]=0;}
  stamp=0; int matched=0; for(int b=0;b<nb;b++){stamp++;matched+=aug(b);}
  if(matched<nb){ hallfail++; byj[j]++; if(hallfail<=4){printf("Hall failure j=%d m=%d bad=%d matched=%d edges:",j,m,nb,matched); for(int t=0;t<P;t++)if(adj[pu[t]]>>pv[t]&1)printf(" %d%d",pu[t],pv[t]); printf("\n");} }
 } }
int main(int argc,char**argv){N=atoi(argv[1]);P=0;for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[P]=u;pv[P]=v;P++;}
 if(argc==2){for(long code=1;code<(1L<<P);code++){int adj[9]={0};for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
 else{FILE*f=fopen(argv[2],"r");long code;while(fscanf(f,"%ld",&code)==1){int adj[9]={0};for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
printf("degree criterion holds in %ld cases; at j = 1: min candidates per configuration %d, max configurations per image %d\n",degok,minleft1,maxright1);
 printf("N=%d graphs=%ld: (graph,j,m) cases %ld, configurations %ld, without candidates %ld, Hall failures %ld (j=1: %ld, j=2: %ld, j=3: %ld), overflow %ld\n",N,graphs,cases,conf,nocand,hallfail,byj[1],byj[2],byj[3],overflow);
}
