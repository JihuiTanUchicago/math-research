/* Round 1496: rule-based candidate images for C1398 (j = 1). A 4-drop configuration is (W, uv): W independent, |W| = m,
   uv an edge outside W, a = N_W(u), b = N_W(v) nonempty and different. For each orientation (u, v) of the edge:
   R1 star:     |a| >= 2, x in a:                         (W - x + u, u, x)
   R2 triangle: x in W with a - x nonempty and (b - x empty or b - x = a - x): (W - x + u, z, v), z in N_Z(v)
   R3 leaf:     a = {p}, b - p nonempty:                  (W - p + v, v, u)
   R5 (flag R5 = 1): every P1 image with Z = W - x + u, a - x nonempty (adds second-centre and triangle images with outside w)
   R4 outside leaf (enabled when argv mode flag R4 = 1): x in W with a - x nonempty, t outside W + u with N_Z(t) = {u}: (W - x + u, u, t)
   Every candidate is checked to be a P1 image (r(Z) = r(Z + w) = 2, zw edge). Reports configurations without candidates
   and Hall failures (augmenting paths) per (graph, m). Usage: r1496_rules N  or  r1496_rules N codesfile. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N,P,pu[36],pv[36];
static int rk(const int*adj,int U){int rows[9],k=0,idx[9];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
#define MAXB 8192
#define MAXC 64
static int nb,ncand[MAXB],cand[MAXB][MAXC],owner[1<<16],seen[1<<16],stamp;
static int aug(int b){for(int i=0;i<ncand[b];i++){int k=cand[b][i];if(seen[k]==stamp)continue;seen[k]=stamp;
 if(owner[k]<0||aug(owner[k])){owner[k]=b;return 1;}}return 0;}
static int r[256]; static int R4=0,R5=0; static const int*A;
static void add(int b,int Z,int z,int w){ if(r[Z]!=2||r[Z|(1<<w)]!=2||!(A[z]>>w&1)||!(Z>>z&1)||(Z>>w&1))return;
 int key=(Z<<6)|(z<<3)|w; for(int i=0;i<ncand[b];i++)if(cand[b][i]==key)return; if(ncand[b]<MAXC)cand[b][ncand[b]++]=key; }
long graphs=0,cases=0,nocand=0,hallfail=0,badtot=0,wrong=0;
static void dograph(const int*adj){ A=adj; for(int U=0;U<(1<<N);U++)r[U]=rk(adj,U); if(!r[(1<<N)-1])return; graphs++;
 for(int m=1;m+2<=N;m++){ nb=0;
  for(int W=0;W<(1<<N);W++){ if(__builtin_popcount(W)!=m||r[W]!=0)continue;
   for(int t=0;t<P;t++){ int u0=pu[t],v0=pv[t]; if(!(adj[u0]>>v0&1)||(W>>u0&1)||(W>>v0&1))continue;
    int a0=adj[u0]&W,b0=adj[v0]&W; if(!a0||!b0||a0==b0)continue;
    int b=nb++; ncand[b]=0; badtot++;
    for(int o=0;o<2;o++){ int u=o?v0:u0,v=o?u0:v0,a=adj[u]&W,bb=adj[v]&W;
     if(__builtin_popcount(a)>=2) for(int x=0;x<N;x++) if(a>>x&1) add(b,(W&~(1<<x))|(1<<u),u,x);
     for(int x=0;x<N;x++){ if(!(W>>x&1))continue; int a1=a&~(1<<x),b1=bb&~(1<<x); if(!a1)continue; if(b1&&b1!=a1)continue;
       int Z=(W&~(1<<x))|(1<<u); for(int z=0;z<N;z++) if((Z>>z&1)&&(adj[v]>>z&1)) add(b,Z,z,v); }
     if(__builtin_popcount(a)==1){ int p=__builtin_ctz(a); if(bb&~(1<<p)) add(b,(W&~(1<<p))|(1<<v),v,u); }
     if(R4) for(int x=0;x<N;x++){ if(!(W>>x&1))continue; if(!(a&~(1<<x)))continue; int Z=(W&~(1<<x))|(1<<u);
       for(int t2=0;t2<N;t2++){ if(Z>>t2&1)continue; if((adj[t2]&Z)==(1<<u)) add(b,Z,u,t2); } }
     if(R5) for(int x=0;x<N;x++){ if(!(W>>x&1))continue; if(!(a&~(1<<x)))continue; int Z=(W&~(1<<x))|(1<<u);
       for(int t2=0;t2<N;t2++){ if(Z>>t2&1)continue; for(int z=0;z<N;z++) if((Z>>z&1)&&(adj[t2]>>z&1)) add(b,Z,z,t2); } }
    }
    if(!ncand[b]) nocand++;
   } }
  if(!nb)continue; cases++;
  for(int k=0;k<(1<<(N+6));k++){owner[k]=-1;seen[k]=0;} stamp=0; int matched=0;
  for(int b=0;b<nb;b++){stamp++;matched+=aug(b);}
  if(matched<nb){ hallfail++; if(hallfail<=3){printf("Hall failure m=%d bad=%d matched=%d edges:",m,nb,matched); for(int t=0;t<P;t++)if(adj[pu[t]]>>pv[t]&1)printf(" %d%d",pu[t],pv[t]); printf("\n");} }
 } }
int main(int argc,char**argv){N=atoi(argv[1]); if(getenv("R4"))R4=1; if(getenv("R5"))R5=1;P=0;for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[P]=u;pv[P]=v;P++;}
 if(argc==2){for(long code=1;code<(1L<<P);code++){int adj[9]={0};for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
 else{FILE*f=fopen(argv[2],"r");long code;while(fscanf(f,"%ld",&code)==1){int adj[9]={0};for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
 printf("N=%d graphs=%ld: (graph,m) cases %ld, configurations %ld, without candidates %ld, Hall failures %ld\n",N,graphs,cases,badtot,nocand,hallfail);
}
