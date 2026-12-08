/* Round 1496: exhaustive check of C1394 (N_bad <= P1 for all j, m) on 9-vertex graphs up to isomorphism.
   Step 1: canonical forms of the 133632 8-vertex atlas extensions (r1495_n8codes.py): vertices ordered by degree,
   minimum code over all permutations respecting that order; dedupe -> isomorphism classes of 8-vertex graphs.
   Step 2: every 9-vertex graph has a vertex of minimum degree; removing it leaves an 8-vertex graph. So it suffices to
   extend each class by a vertex 8 with neighbourhood S such that |S| <= degree of every vertex in the new graph.
   Usage: r1496_n9 codes8.txt chunk nchunks   (classes with index % nchunks == chunk). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int pu8[28],pv8[28];
static long cls[200000]; static int ncls=0;
static int cmpl(const void*a,const void*b){long x=*(long*)a,y=*(long*)b;return x<y?-1:x>y;}
static long best; static int adjc[8],perm[8],used[8],ord_deg[8],deg[8];
static long code_of(const int*pm){ /* pm[i] = old vertex placed at position i */
  int inv[8]; for(int i=0;i<8;i++)inv[pm[i]]=i; long c=0;
  for(int t=0;t<28;t++){ int a=pm[pu8[t]],b=pm[pv8[t]]; if(adjc[a]>>b&1) c|=1L<<t; } return c; }
static void rec(int pos){ if(pos==8){ long c=code_of(perm); if(c<best)best=c; return; }
  for(int v=0;v<8;v++){ if(used[v]||deg[v]!=ord_deg[pos])continue; used[v]=1;perm[pos]=v;rec(pos+1);used[v]=0;} }
static int rk(const int*adj,int U,int N){int rows[9],k=0,idx[9];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
int main(int argc,char**argv){ int c=0; for(int u=0;u<8;u++)for(int v=u+1;v<8;v++){pu8[c]=u;pv8[c]=v;c++;}
 FILE*f=fopen(argv[1],"r"); int chunk=atoi(argv[2]),nch=atoi(argv[3]); long code; static long all[140000]; int na=0;
 while(fscanf(f,"%ld",&code)==1){ memset(adjc,0,sizeof adjc); for(int t=0;t<28;t++)if(code>>t&1){adjc[pu8[t]]|=1<<pv8[t];adjc[pv8[t]]|=1<<pu8[t];}
  for(int i=0;i<8;i++)deg[i]=__builtin_popcount(adjc[i]); memcpy(ord_deg,deg,sizeof deg);
  for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)if(ord_deg[j]<ord_deg[i]){int t=ord_deg[i];ord_deg[i]=ord_deg[j];ord_deg[j]=t;}
  best=1L<<40; memset(used,0,sizeof used); rec(0); all[na++]=best; }
 qsort(all,na,sizeof(long),cmpl); for(int i=0;i<na;i++) if(!i||all[i]!=all[i-1]) cls[ncls++]=all[i];
 fprintf(stderr,"isomorphism classes of 8-vertex graphs: %d\n",ncls);
 int N=9,P=0,pu[36],pv[36]; for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[P]=u;pv[P]=v;P++;}
 long graphs=0,cases=0,fail=0,nbpos=0; static int r[512];
 for(int ci=chunk;ci<ncls;ci+=nch){ int base[9]={0}; for(int t=0;t<28;t++)if(cls[ci]>>t&1){base[pu8[t]]|=1<<pv8[t];base[pv8[t]]|=1<<pu8[t];}
  for(int S=0;S<256;S++){ int adj[9]; memcpy(adj,base,sizeof adj); adj[8]=S; for(int x=0;x<8;x++) if(S>>x&1) adj[x]|=1<<8;
   int d8=__builtin_popcount(S),ok=1; for(int x=0;x<8;x++) if(__builtin_popcount(adj[x])<d8){ok=0;break;} if(!ok)continue;
   for(int U=0;U<512;U++)r[U]=rk(adj,U,N); if(!r[511])continue; graphs++;
   long Nb[6][10]={{0}},P1[6][10]={{0}};
   for(int U=0;U<512;U++){ int s=__builtin_popcount(U),ru=r[U];
    if(ru>=4 && s>=2){ int j=ru/2-1; for(int u=0;u<N;u++){ if(!(U>>u&1))continue; int nb=adj[u]&U&~((1<<(u+1))-1);
       while(nb){ int v=__builtin_ctz(nb); nb&=nb-1; if(r[U&~(1<<u)&~(1<<v)]==ru-4) Nb[j][s-2]++; } } }
    if(ru>=2){ int j=ru/2; for(int w=0;w<N;w++){ if(U>>w&1)continue; if(r[U|(1<<w)]!=ru)continue; P1[j][s]+=__builtin_popcount(adj[w]&U); } } }
   for(int j=1;j<6;j++)for(int m=0;m<10;m++){ if(!Nb[j][m])continue; nbpos++; if(Nb[j][m]>P1[j][m]){ fail++; if(fail<=5)printf("FAIL class %d S=%d j=%d m=%d Nbad=%ld P1=%ld\n",ci,S,j,m,Nb[j][m],P1[j][m]); } }
   cases++; } }
 printf("N=9 chunk %d/%d: classes %d, graphs %ld, (j,m) cases with Nbad>0: %ld, Nbad>P1: %ld\n",chunk,nch,ncls,graphs,nbpos,fail);
}
