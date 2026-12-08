/* Round 1501: numerical check of the mixed recursion (Schur complement when both pivot vertices are chosen, induced
   subgraph A - u - v otherwise): P(X_A >= j) >= q^2 P(X_B >= j - 1) + (1 - q^2) P(X_{A-u-v} >= j), at a good edge
   (r(A - u - v) >= r(A) - 2), and of the resulting domination P(X_A >= j) >= P(Bin(r, q^2) >= j).
   Usage: r1501_mixrec edgesfile line. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int rk(const int*adj,int n,int U){int rows[24],k=0,idx[24];for(int i=0;i<n;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
static void hist(const int*a,int n,long H[25][25]){memset(H,0,sizeof(long)*625);for(int U=0;U<(1<<n);U++)H[__builtin_popcount(U)][rk(a,n,U)]++;}
static void tails(long H[25][25],int n,double q,double*t){double P[26]={0};for(int s=0;s<=n;s++)for(int r=0;r<=n;r++)if(H[s][r])P[r/2]+=H[s][r]*pow(q,s)*pow(1-q,n-s);
 for(int j=13;j>=0;j--)t[j]=P[j]+(j<13?t[j+1]:0);}
int main(int argc,char**argv){char line[8192];FILE*f=fopen(argv[1],"r");int target=atoi(argv[2]),ln=0;
 while(fgets(line,sizeof line,f)){ln++;if(ln!=target)continue;int a[24]={0},n=0,u,v,k;char*p=line;
  while(sscanf(p,"%d-%d%n",&u,&v,&k)==2){a[u]|=1<<v;a[v]|=1<<u;if(u+1>n)n=u+1;if(v+1>n)n=v+1;p+=k;}
  int full=(1<<n)-1,R=rk(a,n,full)/2; int gu=-1,gv=-1;
  for(int x=0;x<n&&gu<0;x++)for(int y=x+1;y<n;y++)if((a[x]>>y&1)&&rk(a,n,full&~(1<<x)&~(1<<y))>=2*R-2){gu=x;gv=y;break;}
  int b[24],c[24],m=0,rest[24]; for(int i=0;i<n;i++)if(i!=gu&&i!=gv)rest[m++]=i;
  for(int x=0;x<m;x++){b[x]=0;c[x]=0;for(int y=0;y<m;y++){if(x==y)continue;int i=rest[x],j=rest[y];int e=a[i]>>j&1;
    int val=e^((a[i]>>gu&1)&(a[gv]>>j&1))^((a[i]>>gv&1)&(a[gu]>>j&1)); if(val)b[x]|=1<<y; if(e)c[x]|=1<<y;}}
  static long HA[25][25],HB[25][25],HC[25][25]; hist(a,n,HA);hist(b,m,HB);hist(c,m,HC);
  printf("graph line %d: n=%d rank=%d good edge %d-%d, rank(A-u-v)=%d\n",target,n,2*R,gu,gv,rk(c,m,(1<<m)-1));
  double worstrec=1e9,worstdom=1e9;
  for(int it=1;it<=200;it++){double q=it*0.005,tA[14],tB[14],tC[14];tails(HA,n,q,tA);tails(HB,m,q,tB);tails(HC,m,q,tC);
   for(int j=1;j<=R;j++){double rhs=q*q*tB[j-1]+(1-q*q)*tC[j];double mg=tA[j]-rhs; if(mg<worstrec)worstrec=mg;
    double bt=0; for(int kk=j;kk<=R;kk++){double cb=1;for(int i=0;i<kk;i++)cb=cb*(R-i)/(i+1);bt+=cb*pow(q*q,kk)*pow(1-q*q,R-kk);} if(tA[j]-bt<worstdom)worstdom=tA[j]-bt;}}
  printf("  min margin of the mixed recursion over q in (0,1], all j: %.3e; min margin of domination by Bin(r,q^2): %.3e\n",worstrec,worstdom);}}
