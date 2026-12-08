/* Round 1493: edge-density parameter added (usage: N S seed p). Round 1492: random-sample mode added (usage: N S seed), same sampler as r1492_hall8.c. Round 1488: closed form of c(j,m):
   c = sum_{|Z|=m} [r(Z)>=2j] (|E| - e(Z)) - 2 sum_{|U|=m+1} [r(U)>=2j+2] e(U) - sum_{|U|=m+2} [r(U)>=2j+2] e(U),
   and the decomposition c = P1 + P2 - Nbad with
   P1 = #{(Z,z,w): |Z|=m, z in Z, w notin Z, zw edge, r(Z) = r(Z+w) = 2j},
   P2 = #{(U,e): |U|=m+2, e inside U, r(U-e) = r(U) = 2j},
   Nbad = #{(U,e): |U|=m+2, e inside U, r(U) = 2j+2, r(U-e) = 2j-2}.
   Checks both identities and whether Nbad <= P1, Nbad <= P2, Nbad <= P1+P2 on all graphs with N vertices. */
#include <stdio.h>
#include <stdlib.h>
static int rk(const int*adj,int U,int N){int rows[8],k=0,idx[8];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
int main(int argc,char**argv){int N=atoi(argv[1]);int P=N*(N-1)/2,pu[32],pv[32],c=0;
 for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[c]=u;pv[c]=v;c++;}
 long g=0,mism=0,f1=0,f2=0,f12=0,cases=0,nbadpos=0; int r[256];
 double pp=argc>4?atof(argv[4]):0.5; long S=argc>2?atol(argv[2]):(1L<<P)-1; if(argc>3)srand(atoi(argv[3]));
 for(long it=1;it<=S;it++){long code=it; if(argc>2){code=0;for(int t=0;t<P;t++)if(rand()<pp*(double)RAND_MAX)code|=1L<<t;} int adj[8]={0},E=0;
  for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];E++;}
  for(int U=0;U<(1<<N);U++)r[U]=rk(adj,U,N);
  int R=r[(1<<N)-1]/2;if(!R)continue;g++;
  for(int j=1;j<=R;j++)for(int m=0;m<=N;m++){
   long cdirect=0,cclosed=0,P1=0,P2=0,Nb=0;
   for(int U=0;U<(1<<N);U++){int s=__builtin_popcount(U);int eU=0;
    for(int t=0;t<P;t++)if((code>>t&1)&&(U>>pu[t]&1)&&(U>>pv[t]&1))eU++;
    if(s==m)cclosed+=(long)(r[U]>=2*j)*(E-eU);
    if(s==m+1)cclosed-=2L*(r[U]>=2*j+2)*eU;
    if(s==m+2)cclosed-=(long)(r[U]>=2*j+2)*eU;
    /* direct c from R529 */
    long A=0,B=0;int base=(r[U]>=2*j+2);
    for(int t=0;t<P;t++){if(!(code>>t&1))continue;int u=pu[t],v=pv[t];if(!(U>>u&1)||!(U>>v&1))continue;
     A+=(r[U&~(1<<v)]>=2*j)+(r[U&~(1<<u)]>=2*j)-2*base;B+=(r[U&~(1<<u)&~(1<<v)]>=2*j)-base;
     if(s==m+2){int rr=r[U&~(1<<u)&~(1<<v)];if(rr==2*j&&r[U]==2*j)P2++;if(r[U]==2*j+2&&rr==2*j-2)Nb++;}}
    if(s==m+1)cdirect+=A; if(s==m+2)cdirect+=B;
    if(s==m && r[U]==2*j){for(int t=0;t<P;t++){if(!(code>>t&1))continue;int u=pu[t],v=pv[t];
      int inu=U>>u&1,inv=U>>v&1; if(inu&&!inv&&r[U|(1<<v)]==2*j)P1++; if(inv&&!inu&&r[U|(1<<u)]==2*j)P1++;}}
   }
   if(cdirect!=cclosed||cclosed!=P1+P2-Nb)mism++;
   if(Nb>0){nbadpos++; if(Nb>P1){f1++; printf("C1394FAIL code=%ld j=%d m=%d Nbad=%ld P1=%ld P2=%ld c=%ld\n",code,j,m,Nb,P1,P2,cclosed);} if(Nb>P2)f2++; if(Nb>P1+P2)f12++;}
   cases++;}
 }
 printf("N=%d: %ld graphs, %ld (j,m) cases; identity mismatches %ld; cases with Nbad>0: %ld; Nbad>P1: %ld; Nbad>P2: %ld; Nbad>P1+P2: %ld\n",N,g,cases,mism,nbadpos,f1,f2,f12);}
