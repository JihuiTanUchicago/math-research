/* Round 1501: check of Lemma GOOD-EDGE: every graph with F2-rank >= 2 has an edge uv with r(V - u - v) >= r(V) - 2.
   Usage: r1501_goodedge N (all labelled graphs) or r1501_goodedge N S seed p (random). */
#include <stdio.h>
#include <stdlib.h>
static int N,P,pu[66],pv[66];
static int rk(const int*adj,int U){int rows[12],k=0,idx[12];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
long g=0,bad=0,good_edges=0,all_edges=0;
static void test(const int*adj){int full=(1<<N)-1,R=rk(adj,full); if(R<2)return; g++; int ok=0;
 for(int t=0;t<P;t++){int u=pu[t],v=pv[t]; if(!(adj[u]>>v&1))continue; all_edges++; if(rk(adj,full&~(1<<u)&~(1<<v))>=R-2){ok=1;good_edges++;}}
 if(!ok)bad++;}
int main(int argc,char**argv){N=atoi(argv[1]);P=0;for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[P]=u;pv[P]=v;P++;}
 if(argc==2){for(long c=1;c<(1L<<P);c++){int adj[12]={0};for(int t=0;t<P;t++)if(c>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}test(adj);}}
 else{long S=atol(argv[2]);srand(atoi(argv[3]));double p=atof(argv[4]);for(long s=0;s<S;s++){int adj[12]={0};for(int t=0;t<P;t++)if(rand()<p*(double)RAND_MAX){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}test(adj);}}
 printf("N=%d: graphs with rank >= 2: %ld; without a good edge: %ld; good edges %ld of %ld\n",N,g,bad,good_edges,all_edges);}
