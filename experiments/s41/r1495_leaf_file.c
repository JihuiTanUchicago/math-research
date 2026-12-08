/* Round 1495 file mode: usage N F, reads edge codes (one per line) from file F. Round 1495: adds leaf images L = #{(Z, z, w) in P1(1, m): G[Z] is a star with centre z (plus isolated vertices), N_Z(w) = {z}} and the split of P1 by the shape of G[Z] (star, bipartite with both sides >= 2, tripartite). Round 1494: j = 1 census for C1394. For each graph and m:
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
long cases=0,fP1=0,fS=0,fL=0,fSt=0,graphs=0; long totP1[3],totL; long cls[9][9][9]; long clsS[9][9][9];
static void dograph(const int*adj){ int r[256]; for(int U=0;U<(1<<N);U++)r[U]=rk(adj,U); graphs++;
 for(int m=0;m+2<=N;m++){ long Nb=0,P1=0,S=0,Lf=0,Pst=0; long loc[9][9][9]={{{0}}};
  for(int W=0;W<(1<<N);W++){ if(__builtin_popcount(W)!=m||r[W]!=0)continue;
   for(int u=0;u<N;u++){ if(W>>u&1)continue; int a=adj[u]&W; int da=__builtin_popcount(a); if(da>=2) S+=da;
    for(int v=u+1;v<N;v++){ if(W>>v&1)continue; if(!(adj[u]>>v&1))continue; int b=adj[v]&W;
     if(a&&b&&a!=b){ Nb++; int x=__builtin_popcount(a),y=__builtin_popcount(b),c=__builtin_popcount(a&b); if(x>y){int t=x;x=y;y=t;} loc[x][y][c]++; } } } }
  for(int Z=0;Z<(1<<N);Z++){ if(__builtin_popcount(Z)!=m||r[Z]!=2)continue;
   /* classes of the non-isolated part: vertices with equal neighbourhood inside Z */
   int cls_n=0,cls_rep[8],cls_sz[8];
   for(int q=0;q<N;q++){ if(!(Z>>q&1)||!(adj[q]&Z))continue; int f=-1; for(int c=0;c<cls_n;c++)if((adj[cls_rep[c]]&Z)==(adj[q]&Z)){f=c;break;}
     if(f<0){cls_rep[cls_n]=q;cls_sz[cls_n]=1;cls_n++;} else cls_sz[f]++; }
   int shape = (cls_n==3)?2:((cls_sz[0]==1||cls_sz[1]==1)?0:1);
   for(int w=0;w<N;w++){ if(Z>>w&1)continue; if(r[Z|(1<<w)]!=2)continue; int nz=adj[w]&Z; int d=__builtin_popcount(nz); P1+=d; totP1[shape]+=d; if(shape==0)Pst+=d;
     if(d==1 && shape==0){ int z=__builtin_ctz(nz); for(int c=0;c<2;c++) if(cls_sz[c]==1 && cls_rep[c]==z){ Lf++; totL++; break; } } } }
  if(!Nb)continue; cases++; if(Nb>P1)fP1++; if(Nb>Pst){ fSt++; if(fSt<=3){printf("star-shape bound fails: m=%d Nbad=%ld Pstar=%ld P1=%ld edges:",m,Nb,Pst,P1); for(int t=0;t<P;t++)if(adj[pu[t]]>>pv[t]&1)printf(" %d%d",pu[t],pv[t]); printf("\n");} } if(Nb>Lf){ fL++; if(fL<=3){printf("leaf bound fails: m=%d Nbad=%ld L=%ld S=%ld P1=%ld edges:",m,Nb,Lf,S,P1); for(int t=0;t<P;t++)if(adj[pu[t]]>>pv[t]&1)printf(" %d%d",pu[t],pv[t]); printf("\n");} }
  for(int x=0;x<9;x++)for(int y=0;y<9;y++)for(int c=0;c<9;c++){cls[x][y][c]+=loc[x][y][c]; if(Nb>S)clsS[x][y][c]+=loc[x][y][c];}
  if(Nb>S){ fS++; if(fS<=3){printf("star bound fails: m=%d Nbad=%ld S=%ld P1=%ld edges:",m,Nb,S,P1);
    for(int t=0;t<P;t++)if(adj[pu[t]]>>pv[t]&1)printf(" %d%d",pu[t],pv[t]); printf("\n");} } } }
int main(int argc,char**argv){N=atoi(argv[1]);P=0;for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[P]=u;pv[P]=v;P++;}
 if(argc==2){for(long code=1;code<(1L<<P);code++){int adj[8]={0};for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
 else{FILE*fin=fopen(argv[2],"r"); long code; while(fscanf(fin,"%ld",&code)==1){int adj[8]={0};
  for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
 printf("N=%d graphs=%ld: (graph,m) cases with Nbad>0: %ld; Nbad>P1: %ld; Nbad>S (star bound): %ld\n",N,graphs,cases,fP1,fS);
printf("star-shape bound Nbad > P1_star: %ld cases\n",fSt);
 printf("leaf bound Nbad > L: %ld cases; P1 split star/bipartite/tripartite: %ld %ld %ld; leaf images %ld\n",fL,totP1[0],totP1[1],totP1[2],totL);
 printf("classes (|a|,|b|,|a cap b|): total configurations / configurations inside cases where the star bound fails\n");
 for(int x=1;x<9;x++)for(int y=x;y<9;y++)for(int c=0;c<=x;c++)if(cls[x][y][c])printf("  (%d,%d,%d): %ld / %ld\n",x,y,c,cls[x][y][c],clsS[x][y][c]);
}
