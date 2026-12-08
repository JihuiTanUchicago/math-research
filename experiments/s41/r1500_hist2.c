/* Round 1500: histograms (size, rank) of q-random principal submatrices for A and for all two-step Schur complements
   C = Schur(Schur(A, e), e') (e an edge of A, e' an edge of the first complement). Input: one line of edges "u-v ...".
   Output: "A n" then rows "size rank count"; per pair "C n" and rows. Used by r1500_lp2.py. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int rk(const int*adj,int n,int U){int rows[24],k=0,idx[24];for(int i=0;i<n;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
static int schur(const int*a,int n,int u,int v,int*b){int rest[24],m=0;for(int i=0;i<n;i++)if(i!=u&&i!=v)rest[m++]=i;
 for(int x=0;x<m;x++){b[x]=0;for(int y=0;y<m;y++){if(x==y)continue;int i=rest[x],j=rest[y];
  int val=(a[i]>>j&1)^((a[i]>>u&1)&(a[v]>>j&1))^((a[i]>>v&1)&(a[u]>>j&1)); if(val)b[x]|=1<<y;}} return m;}
static void hist(const int*a,int n,const char*tag){ static long H[25][25]; memset(H,0,sizeof H);
 for(int U=0;U<(1<<n);U++)H[__builtin_popcount(U)][rk(a,n,U)]++;
 printf("%s %d\n",tag,n); for(int s=0;s<=n;s++)for(int r=0;r<=n;r++)if(H[s][r])printf("%d %d %ld\n",s,r,H[s][r]); printf("END\n"); }
int main(int argc,char**argv){ char line[8192]; FILE*f=fopen(argv[1],"r"); int target=atoi(argv[2]),ln=0;
 while(fgets(line,sizeof line,f)){ ln++; if(ln!=target)continue; int a[24]={0},n=0,u,v,k; char*p=line;
  while(sscanf(p,"%d-%d%n",&u,&v,&k)==2){a[u]|=1<<v;a[v]|=1<<u; if(u+1>n)n=u+1; if(v+1>n)n=v+1; p+=k;}
  hist(a,n,"A");
  for(int x=0;x<n;x++)for(int y=x+1;y<n;y++){ if(!(a[x]>>y&1))continue; int b[24]; int nb=schur(a,n,x,y,b);
   for(int s=0;s<nb;s++)for(int t=s+1;t<nb;t++){ if(!(b[s]>>t&1))continue; int c[24]; int nc=schur(b,nb,s,t,c); char tag[64]; sprintf(tag,"C %d-%d %d-%d",x,y,s,t); hist(c,nc,tag); } } }
}
