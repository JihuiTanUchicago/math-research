/* Round 1492: extremal images for the uniform load of R533, a degree-balanced weighting, and random N = 8 samples.
   Usage: r1492_load N            (exhaustive over all graphs on N vertices)
          r1492_load N S seed     (S random G(N,1/2) graphs)
   Uniform rule: U spreads b(U)/I(U) on each image. Balanced rule: U spreads b(U) on its images with weights
   proportional to 1/mult(image), mult = number of sets U with b(U) >= 1 whose image set contains it. */
#include <stdio.h>
#include <stdlib.h>
#define MAXU 256
#define MAXI 2048
static int N,P,pu[32],pv[32];
static int rk(const int*adj,int U){int rows[8],k=0,idx[8];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
static double load1[1<<14],load2[1<<14]; static int mult[1<<14];
static int bU[MAXU],nI[MAXU],img[MAXU][MAXI];
double maxu=0,maxbal=0,minratio=1e9; long orient_fail=0,orient_fail_one=0; long tight=0,printed=0,graphs=0,ratio_viol=0;
static void dograph(long code,const int*adj){
 int r[MAXU]; for(int U=0;U<(1<<N);U++)r[U]=rk(adj,U);
 int list[MAXU],L=0;
 for(int U=0;U<(1<<N);U++){ bU[U]=0; if(r[U]<4)continue; int j=r[U]/2-1;
  for(int t=0;t<P;t++){int u=pu[t],v=pv[t]; if(!(adj[u]>>v&1))continue; if(!(U>>u&1)||!(U>>v&1))continue;
   if(r[U&~(1<<u)&~(1<<v)]==2*j-2){ bU[U]++;
     /* oriented-edge images (U-u-y, v, u) and (U-v-y, u, v) */
     int okuv=0,okvu=0; for(int y=0;y<N;y++){ if(!(U>>y&1)||y==u||y==v)continue;
       if(r[U&~(1<<u)&~(1<<y)]==2*j && r[U&~(1<<y)]==2*j) okuv=1;
       if(r[U&~(1<<v)&~(1<<y)]==2*j && r[U&~(1<<y)]==2*j) okvu=1; }
     if(!okuv&&!okvu) orient_fail++; else if(!okuv||!okvu) orient_fail_one++; } }
  if(!bU[U])continue; int I=0;
  for(int x=0;x<N;x++){if(!(U>>x&1))continue;for(int y=x+1;y<N;y++){if(!(U>>y&1))continue;int Z=U&~(1<<x)&~(1<<y);
   if(r[Z]!=2*j)continue; for(int o=0;o<2;o++){int w=o?y:x; if(r[Z|(1<<w)]!=2*j)continue;
    for(int z=0;z<N;z++)if((Z>>z&1)&&(adj[z]>>w&1)) img[U][I++]=(Z<<6)|(z<<3)|w;}}}
  nI[U]=I; list[L++]=U; if((double)I/bU[U]<minratio)minratio=(double)I/bU[U]; if(I<3*bU[U])ratio_viol++; }
 for(int a=0;a<L;a++){int U=list[a];for(int i=0;i<nI[U];i++){int k=img[U][i];load1[k]=0;load2[k]=0;mult[k]=0;}}
 for(int a=0;a<L;a++){int U=list[a];for(int i=0;i<nI[U];i++)mult[img[U][i]]++;}
 for(int a=0;a<L;a++){int U=list[a]; double s=0; for(int i=0;i<nI[U];i++)s+=1.0/mult[img[U][i]];
  for(int i=0;i<nI[U];i++){int k=img[U][i]; load1[k]+=(double)bU[U]/nI[U]; load2[k]+=bU[U]*(1.0/mult[k])/s;}}
 for(int a=0;a<L;a++){int U=list[a];for(int i=0;i<nI[U];i++){int k=img[U][i];
  if(load1[k]>maxu)maxu=load1[k]; if(load2[k]>maxbal)maxbal=load2[k];
  if(load1[k]>1-1e-9){ tight++; if(printed<4){printed++;
    printf("tight: graph edges:"); for(int t=0;t<P;t++)if(adj[pu[t]]>>pv[t]&1)printf(" %d%d",pu[t],pv[t]);
    int Z=k>>6,z=(k>>3)&7,w=k&7; printf(" | image Z=%#x z=%d w=%d r(Z)=%d mult=%d | sets:",Z,z,w,r[Z],mult[k]);
    for(int c=0;c<L;c++){int V=list[c];for(int i=0;i<nI[V];i++)if(img[V][i]==k){printf(" U=%#x(b=%d,I=%d)",V,bU[V],nI[V]);break;}}
    printf("\n");}} load1[k]=-1e9; }}
 graphs++;
}
int main(int argc,char**argv){N=atoi(argv[1]);P=0;for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[P]=u;pv[P]=v;P++;}
 if(argc==2){ for(long code=1;code<(1L<<P);code++){int adj[8]={0};
   for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];} dograph(code,adj);} }
 else { long S=atol(argv[2]); srand(atoi(argv[3])); for(long s=0;s<S;s++){int adj[8]={0};
   for(int t=0;t<P;t++)if(rand()&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];} dograph(s,adj);} }
 printf("oriented-edge images: 4-drop edges with neither orientation: %ld, with only one: %ld\n",orient_fail,orient_fail_one);
 printf("N=%d graphs=%ld: min I/b=%.4f, sets with I<3b: %ld, max uniform load=%.4f (tight images %ld), max balanced load=%.4f\n",
   N,graphs,minratio,ratio_viol,maxu,tight,maxbal);
}
