/* Round 1493: extended family (usage: N S seed p mode). mode 0: local images Z = U - x - y; mode 1: also Z = U - x - y - s + t with t outside U, w in U - Z. p < 0 reproduces the round 1492 sampler (rand()&1). Round 1492: random-sample mode added. Round 1489 (variant): candidates Z inside U (two vertices x, y of U removed), z in Z, w in {x, y} adjacent to z. For a 4-drop configuration (U, uv) with W = U - u - v (|W| = m, r(U) = 2j+2, r(W) = 2j-2),
   candidate images are P1 triples (Z, z, w) = (W - x + u, u, v) or (W - x + v, v, u), x in W, valid when r(Z) = r(Z + w) = 2j.
   Report: (a) bad configurations with no valid candidate; (b) failure of a canonical single map (smallest x, prefer z = u);
   (c) Hall failures of the bipartite graph (exact matching). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int rk(const int*adj,int U,int N){int rows[8],k=0,idx[8];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
#define MAXB 4096
#define MAXC 2048
static int nb, ncand[MAXB], cand[MAXB][MAXC], owner[1<<16], seen[1<<16], stamp;
static int aug(int b){for(int i=0;i<ncand[b];i++){int k=cand[b][i];if(seen[k]==stamp)continue;seen[k]=stamp;
  if(owner[k]<0||aug(owner[k])){owner[k]=b;return 1;}}return 0;}
int main(int argc,char**argv){int N=atoi(argv[1]);int P=N*(N-1)/2,pu[32],pv[32],c=0;
 for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[c]=u;pv[c]=v;c++;}
 long g=0,nocand=0,canonfail=0,hallfail=0,cases=0; int r[256];
 double pp=argc>4?atof(argv[4]):-1; int mode=argc>5?atoi(argv[5]):0; long S=argc>2?atol(argv[2]):(1L<<P)-1; if(argc>3)srand(atoi(argv[3]));
 for(long it=1;it<=S;it++){long code=it; if(argc>2){code=0;for(int t=0;t<P;t++)if(pp<0?(rand()&1):(rand()<pp*(double)RAND_MAX))code|=1L<<t;} int adj[8]={0};
  for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}
  for(int U=0;U<(1<<N);U++)r[U]=rk(adj,U,N);
  int R=r[(1<<N)-1]/2;if(!R)continue;g++;
  for(int j=1;j<=R;j++){
   /* collect bad configurations for all m at once (m = |U|-2) */
   for(int m=0;m+2<=N;m++){
    nb=0; static int used[1<<16]; memset(used,0,sizeof(int)*(1<<(N+6))); int canon_ok=1;
    for(int U=0;U<(1<<N);U++){ if(__builtin_popcount(U)!=m+2||r[U]!=2*j+2)continue;
     for(int t=0;t<P;t++){ if(!(code>>t&1))continue; int u=pu[t],v=pv[t]; if(!(U>>u&1)||!(U>>v&1))continue;
      int W=U&~(1<<u)&~(1<<v); if(r[W]!=2*j-2)continue;
      int b=nb++; ncand[b]=0; int canon=-1;
      for(int x=0;x<N;x++){ if(!(U>>x&1))continue; for(int y=x+1;y<N;y++){ if(!(U>>y&1))continue;
       int Z=U&~(1<<x)&~(1<<y); for(int o=0;o<2;o++){ int w=o?y:x; for(int z=0;z<N;z++){ if(!(Z>>z&1)||!(adj[z]>>w&1))continue;
        if(r[Z]==2*j && r[Z|(1<<w)]==2*j){ int key=(Z<<6)|(z<<3)|w; cand[b][ncand[b]++]=key; if(canon<0)canon=key; } } } } }
      if(mode==1){ for(int x=0;x<N;x++){ if(!(U>>x&1))continue; for(int y=x+1;y<N;y++){ if(!(U>>y&1))continue;
        for(int s2=y+1;s2<N;s2++){ if(!(U>>s2&1))continue; for(int t=0;t<N;t++){ if(U>>t&1)continue;
         int Z=(U&~(1<<x)&~(1<<y)&~(1<<s2))|(1<<t); if(r[Z]!=2*j)continue;
         int ws[3]={x,y,s2}; for(int o=0;o<3;o++){int w=ws[o]; if(r[Z|(1<<w)]!=2*j)continue;
          for(int z=0;z<N;z++){ if(!(Z>>z&1)||!(adj[z]>>w&1))continue; if(ncand[b]<MAXC) cand[b][ncand[b]++]=(Z<<6)|(z<<3)|w; } } } } } } }
      if(ncand[b]==0) nocand++;
      if(canon<0||used[canon]) canon_ok=0; else used[canon]=1;
     }}
    if(nb==0) continue; cases++;
    if(!canon_ok) canonfail++;
    for(int k=0;k<(1<<(N+6));k++){owner[k]=-1;seen[k]=0;} stamp=0; int matched=0;
    for(int b=0;b<nb;b++){stamp++; matched+=aug(b);}
    if(matched<nb){ hallfail++; if(hallfail<=12)printf("HALLFAIL code=%ld j=%d m=%d bad=%d matched=%d\n",code,j,m,nb,matched); }
   }}
 }
 printf("N=%d: %ld graphs; (graph,j,m) cases with 4-drop configurations: %ld; configurations without any candidate: %ld; canonical map not injective/valid: %ld cases; Hall failures: %ld\n",N,g,cases,nocand,canonfail,hallfail);}
