/* Round 1490: per-U structure for C1395. For each U with r(U) = 2j+2 (j >= 1): b(U) = number of 4-drop edges uv in U
   (r(U-u-v) = 2j-2) and I(U) = number of distinct images (Z, z, w), Z = U - x - y, w in {x,y}, z in Z adjacent to w,
   r(Z) = r(Z+w) = 2j. Reports how often b(U) > I(U) and the joint distribution of small values. */
#include <stdio.h>
#include <stdlib.h>
static int rk(const int*adj,int U,int N){int rows[8],k=0,idx[8];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
int main(int argc,char**argv){int N=atoi(argv[1]);int P=N*(N-1)/2,pu[32],pv[32],c=0;
 for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[c]=u;pv[c]=v;c++;}
 long Us=0,viol=0,withbad=0; double maxload=0; int maxb=0; double minratio=1e9; static double load[1<<16]; long hist[8][16]={{0}}; int r[256];
 for(long code=1;code<(1L<<P);code++){int adj[8]={0};
  for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}
  for(int U=0;U<(1<<N);U++)r[U]=rk(adj,U,N);
  for(int i=0;i<(1<<(N+6));i++)load[i]=0;
  for(int U=0;U<(1<<N);U++){ if(r[U]<4) continue; int j=r[U]/2-1; Us++;
   int b=0; for(int t=0;t<P;t++){ if(!(code>>t&1))continue; int u=pu[t],v=pv[t]; if(!(U>>u&1)||!(U>>v&1))continue;
     if(r[U&~(1<<u)&~(1<<v)]==2*j-2) b++; }
   if(!b) continue; withbad++;
   int I=0;
   for(int x=0;x<N;x++){ if(!(U>>x&1))continue; for(int y=x+1;y<N;y++){ if(!(U>>y&1))continue; int Z=U&~(1<<x)&~(1<<y);
     if(r[Z]!=2*j) continue;
     for(int o=0;o<2;o++){ int w=o?y:x; if(r[Z|(1<<w)]!=2*j) continue;
       for(int z=0;z<N;z++) if((Z>>z&1)&&(adj[z]>>w&1)) I++; } } }
   if(b>I) viol++; if(b>maxb)maxb=b; if((double)I/b<minratio)minratio=(double)I/b;
   for(int x=0;x<N;x++){ if(!(U>>x&1))continue; for(int y=x+1;y<N;y++){ if(!(U>>y&1))continue; int Z=U&~(1<<x)&~(1<<y);
     if(r[Z]!=2*j) continue;
     for(int o=0;o<2;o++){ int w=o?y:x; if(r[Z|(1<<w)]!=2*j) continue;
       for(int z=0;z<N;z++) if((Z>>z&1)&&(adj[z]>>w&1)){ int key=(Z<<6)|(z<<3)|w; load[key]+=(double)b/I; if(load[key]>maxload)maxload=load[key]; } } } }
   hist[b<8?b:7][I<16?I:15]++;
  }
 }
 printf("N=%d: sets U with r(U) >= 4: %ld; with at least one 4-drop edge: %ld; per-U violations b(U) > I(U): %ld\n",N,Us,withbad,viol);
 printf("max b(U): %d; min I(U)/b(U): %.4f\n",maxb,minratio);
 printf("max fractional load on one image: %.4f\n",maxload);
 printf("joint counts (b, I) for b = 1..4, I = 0..6:\n");
 for(int b=1;b<=4;b++){printf("  b=%d:",b);for(int I=0;I<=6;I++)printf(" %ld",hist[b][I]);printf("\n");}
}
