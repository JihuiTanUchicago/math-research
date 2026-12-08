/* Round 1512: pure fibre statement for general j (C1408): on U = 3 nu vertices with family triples, hypergraph H containing
   them and pair constants q, X_S = rank(M_S)/2 where (M_S)_xy = q_xy + #{u in S : {u,x,y} in H} for x, y in S; claim
   X_S >=_st Bin(nu, s^3) for s <= 1/2. Adversarial hill-climbing minimizing min_j P(X >= j) / P(Bin(nu, s^3) >= j).
   Usage: r1512_rankj nu s restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int nu,N,ntr,tr[84][3],isfam[84],pid[9][9],H[84],q[36]; static double w[512],bt[4];
static int rank_of(int*rows,int k){int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
static double eval(){ int hm[9][9]; for(int a=0;a<N;a++)for(int b=0;b<N;b++)hm[a][b]=0;
 for(int t=0;t<ntr;t++)if(H[t]){int a=tr[t][0],b=tr[t][1],c=tr[t][2];hm[a][b]|=1<<c;hm[b][a]|=1<<c;hm[a][c]|=1<<b;hm[c][a]|=1<<b;hm[b][c]|=1<<a;hm[c][b]|=1<<a;}
 double P[5]={0};
 for(int S=0;S<(1<<N);S++){ int idx[9],k=0; for(int x=0;x<N;x++)if(S>>x&1)idx[k++]=x; int rows[9];
  for(int i=0;i<k;i++){int m=0;for(int jj=0;jj<k;jj++){if(i==jj)continue;int a=idx[i],b=idx[jj];if((q[pid[a][b]]+__builtin_popcount(hm[a][b]&S))&1)m|=1<<jj;}rows[i]=m;}
  int X=rank_of(rows,k)/2; if(X>nu)X=nu; P[X]+=w[S]; }
 double worst=1e9; for(int j=1;j<=nu;j++){double t=0;for(int x=j;x<=nu;x++)t+=P[x]; double r=t/bt[j]; if(r<worst)worst=r;} return worst; }
int main(int argc,char**argv){ nu=atoi(argv[1]); N=3*nu; double s=atof(argv[2]); int R=atoi(argv[3]),St=atoi(argv[4]); srand(atoi(argv[5]));
 int c=0; for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)pid[a][b]=pid[b][a]=c++; int np=c;
 ntr=0; for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)for(int d=b+1;d<N;d++){tr[ntr][0]=a;tr[ntr][1]=b;tr[ntr][2]=d;isfam[ntr]=(a%3==0&&b==a+1&&d==a+2);ntr++;}
 for(int S=0;S<(1<<N);S++){int k=__builtin_popcount(S);w[S]=pow(s,k)*pow(1-s,N-k);}
 double p3=s*s*s; for(int j=1;j<=nu;j++){double t=0; for(int x=j;x<=nu;x++){double cb=1;for(int i=0;i<x;i++)cb=cb*(nu-i)/(i+1); t+=cb*pow(p3,x)*pow(1-p3,nu-x);} bt[j]=t;}
 double best=1e9;
 for(int r=0;r<R;r++){ double dens=(rand()%6)/10.0; for(int t=0;t<ntr;t++)H[t]=isfam[t]?1:(rand()<dens*RAND_MAX); for(int p=0;p<np;p++)q[p]=(r%2)?(rand()&1):0;
  double cur=eval();
  for(int st=0;st<St;st++){ int mv=rand()%(ntr+np); if(mv<ntr){ if(isfam[mv])continue; H[mv]^=1; double v=eval(); if(v<=cur)cur=v; else H[mv]^=1; }
   else { int p=mv-ntr; q[p]^=1; double v=eval(); if(v<=cur)cur=v; else q[p]^=1; } }
  if(cur<best){best=cur; if(getenv("SHOW")&&best<1e-9){ printf("witness: triples"); for(int t=0;t<ntr;t++)if(H[t])printf(" %d%d%d",tr[t][0],tr[t][1],tr[t][2]); printf(" ; pairs with q=1:"); for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)if(q[pid[a][b]])printf(" %d%d",a,b); printf("\n"); return 0; } } }
 printf("nu=%d s=%.2f: min over search of min_j P(X >= j)/P(Bin(nu,s^3) >= j) = %.12f\n",nu,s,best); }
