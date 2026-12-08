/* Round 1510: pure fibre problem for the j = 1 product bound. U = 3 nu vertices with family triples {3l,3l+1,3l+2};
   a 3-uniform hypergraph H on U containing the family triples and constants q_p for every pair p of U; for S inside U,
   Z(S) = 1 iff for every pair p = {x,y} inside S: q_p + #{u in S : {u,x,y} in H} = 0 (mod 2). Random sampling of (H, q)
   (and, for nu = 2, exhaustive over q for random H), maximizing sum_S w(S) Z(S) / (1 - s^3)^nu at s in {0.1,...,0.5}.
   Usage: r1510_pure nu samples seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){int nu=atoi(argv[1]);long S0=atol(argv[2]);srand(atoi(argv[3]));int N=3*nu;
 int ntr=0,tr[84][3],isfam[84]; for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)for(int c=b+1;c<N;c++){tr[ntr][0]=a;tr[ntr][1]=b;tr[ntr][2]=c;isfam[ntr]=(a%3==0&&b==a+1&&c==a+2);ntr++;}
 double ss[5]={0.1,0.2,0.3,0.4,0.5},best[5]={0}; static double w[5][512]; for(int k=0;k<5;k++)for(int S=0;S<(1<<N);S++){int c=__builtin_popcount(S);w[k][S]=pow(ss[k],c)*pow(1-ss[k],N-c);}
 for(long it=0;it<S0;it++){ static int H[9][9]; /* H[x][y] = bitmask of u with {u,x,y} in H */ for(int x=0;x<N;x++)for(int y=0;y<N;y++)H[x][y]=0;
  double dens=(rand()%5+1)/10.0;
  for(int t=0;t<ntr;t++){ if(isfam[t]||rand()<dens*RAND_MAX){int a=tr[t][0],b=tr[t][1],c=tr[t][2];H[a][b]|=1<<c;H[b][a]|=1<<c;H[a][c]|=1<<b;H[c][a]|=1<<b;H[b][c]|=1<<a;H[c][b]|=1<<a;}}
  int q[9][9]; for(int x=0;x<N;x++)for(int y=x+1;y<N;y++){q[x][y]=rand()&1;}
  double tot[5]={0};
  for(int S=0;S<(1<<N);S++){ int z=1; for(int x=0;x<N&&z;x++){if(!(S>>x&1))continue; for(int y=x+1;y<N;y++){ if(!(S>>y&1))continue; if((q[x][y]+__builtin_popcount(H[x][y]&S))&1){z=0;break;} } }
   if(z) for(int k=0;k<5;k++)tot[k]+=w[k][S]; }
  for(int k=0;k<5;k++){double r=tot[k]/pow(1-pow(ss[k],3),nu); if(r>best[k])best[k]=r;} }
 for(int k=0;k<5;k++)printf("nu=%d s=%.1f: max fibre weight / (1-s^3)^nu = %.6f\n",nu,ss[k],best[k]);}
