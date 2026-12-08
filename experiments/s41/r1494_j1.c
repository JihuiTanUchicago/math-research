/* Round 1494: j = 1 census for C1394. For each graph and m:
   Nbad = #{(W, uv): W independent, |W| = m, uv edge outside W, a = N_W(u), b = N_W(v) nonempty, a != b},
   P1   = #{(Z, z, w): |Z| = m, r(Z) = r(Z+w) = 2, zw edge, w outside Z},
   S    = #{(W, u, x): W independent, |W| = m, u outside W, |N_W(u)| >= 2, x in N_W(u)} (star images (W - x + u, u, x), all in P1),
   and Nbad classified by (|a|, |b|, |a cap b|) with u, v ordered so that |a| <= |b|.
   Usage: r1494_j1 N  (exhaustive) or r1494_j1 N S seed p. */
#include <stdio.h>
#include <stdlib.h>
static int N,P,pu[32],pv[32];
static int rk(const int*adj,int U){int rows[8],k=0,idx[8];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
long cases=0,fP1=0,fS=0,graphs=0; long cls[9][9][9]; long clsS[9][9][9];
static void dograph(const int*adj){ int r[256]; for(int U=0;U<(1<<N);U++)r[U]=rk(adj,U); graphs++;
 for(int m=0;m+2<=N;m++){ long Nb=0,P1=0,S=0; long loc[9][9][9]={{{0}}};
  for(int W=0;W<(1<<N);W++){ if(__builtin_popcount(W)!=m||r[W]!=0)continue;
   for(int u=0;u<N;u++){ if(W>>u&1)continue; int a=adj[u]&W; int da=__builtin_popcount(a); if(da>=2) S+=da;
    for(int v=u+1;v<N;v++){ if(W>>v&1)continue; if(!(adj[u]>>v&1))continue; int b=adj[v]&W;
     if(a&&b&&a!=b){ Nb++; int x=__builtin_popcount(a),y=__builtin_popcount(b),c=__builtin_popcount(a&b); if(x>y){int t=x;x=y;y=t;} loc[x][y][c]++; } } } }
  for(int Z=0;Z<(1<<N);Z++){ if(__builtin_popcount(Z)!=m||r[Z]!=2)continue;
   for(int w=0;w<N;w++){ if(Z>>w&1)continue; if(r[Z|(1<<w)]!=2)continue; P1+=__builtin_popcount(adj[w]&Z); } }
  if(!Nb)continue; cases++; if(Nb>P1)fP1++;
  for(int x=0;x<9;x++)for(int y=0;y<9;y++)for(int c=0;c<9;c++){cls[x][y][c]+=loc[x][y][c]; if(Nb>S)clsS[x][y][c]+=loc[x][y][c];}
  if(Nb>S){ fS++; if(fS<=3){printf("star bound fails: m=%d Nbad=%ld S=%ld P1=%ld edges:",m,Nb,S,P1);
    for(int t=0;t<P;t++)if(adj[pu[t]]>>pv[t]&1)printf(" %d%d",pu[t],pv[t]); printf("\n");} } } }
int main(int argc,char**argv){N=atoi(argv[1]);P=0;for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[P]=u;pv[P]=v;P++;}
 if(argc==2){for(long code=1;code<(1L<<P);code++){int adj[8]={0};for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
 else{long S=atol(argv[2]);srand(atoi(argv[3]));double p=atof(argv[4]);for(long s=0;s<S;s++){int adj[8]={0};
  for(int t=0;t<P;t++)if(rand()<p*(double)RAND_MAX){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
 printf("N=%d graphs=%ld: (graph,m) cases with Nbad>0: %ld; Nbad>P1: %ld; Nbad>S (star bound): %ld\n",N,graphs,cases,fP1,fS);
 printf("classes (|a|,|b|,|a cap b|): total configurations / configurations inside cases where the star bound fails\n");
 for(int x=1;x<9;x++)for(int y=x;y<9;y++)for(int c=0;c<=x;c++)if(cls[x][y][c])printf("  (%d,%d,%d): %ld / %ld\n",x,y,c,cls[x][y][c],clsS[x][y][c]);
}
