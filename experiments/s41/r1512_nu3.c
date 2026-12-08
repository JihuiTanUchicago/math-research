/* Round 1512: adversarial hill-climbing for C1407 at nu = 3 (9 vertices, family triples {0,1,2},{3,4,5},{6,7,8}).
   State: hypergraph H (84 triples, family forced) and pair constants q (36 pairs). Objective: fibre weight /
   (1 - s^3)^3 at a given s. Moves: flip one non-family triple or one pair constant; accept if not worse.
   Usage: r1512_nu3 s restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int tr[84][3],isfam[84],pid[9][9],pairmask[512]; static double w[512];
static int H[84],q[36];
static double eval(double target){ int hm[9][9]; for(int a=0;a<9;a++)for(int b=0;b<9;b++)hm[a][b]=0;
 for(int t=0;t<84;t++)if(H[t]){int a=tr[t][0],b=tr[t][1],c=tr[t][2];hm[a][b]|=1<<c;hm[b][a]|=1<<c;hm[a][c]|=1<<b;hm[c][a]|=1<<b;hm[b][c]|=1<<a;hm[c][b]|=1<<a;}
 double tot=0; for(int S=0;S<512;S++){ int z=1; for(int a=0;a<9&&z;a++){ if(!(S>>a&1))continue; for(int b=a+1;b<9;b++){ if(!(S>>b&1))continue; if((q[pid[a][b]]+__builtin_popcount(hm[a][b]&S))&1){z=0;break;} } } if(z)tot+=w[S]; }
 return tot/target; }
int main(int argc,char**argv){ double s=atof(argv[1]); int R=atoi(argv[2]),St=atoi(argv[3]); srand(atoi(argv[4]));
 int c=0; for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)pid[a][b]=pid[b][a]=c++;
 c=0; for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)for(int d=b+1;d<9;d++){tr[c][0]=a;tr[c][1]=b;tr[c][2]=d;isfam[c]=(a%3==0&&b==a+1&&d==a+2);c++;}
 for(int S=0;S<512;S++){int k=__builtin_popcount(S);w[S]=pow(s,k)*pow(1-s,9-k);}
 double target=pow(1-s*s*s,3),best=0;
 for(int r=0;r<R;r++){ double dens=(rand()%6)/10.0; for(int t=0;t<84;t++)H[t]=isfam[t]?1:(rand()<dens*RAND_MAX); for(int p=0;p<36;p++)q[p]=(r%2)?(rand()&1):0;
  double cur=eval(target);
  for(int st=0;st<St;st++){ int mv=rand()%120; if(mv<84){ if(isfam[mv])continue; H[mv]^=1; double v=eval(target); if(v>=cur)cur=v; else H[mv]^=1; }
   else { int p=mv-84; q[p]^=1; double v=eval(target); if(v>=cur)cur=v; else q[p]^=1; } }
  if(cur>best)best=cur; }
 printf("nu=3 s=%.2f restarts=%d steps=%d: best fibre weight / (1-s^3)^3 = %.12f\n",s,R,St,best); }
