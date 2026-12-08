/* Round 1514: profile variant: writes each distinct (size, rank) count profile to /tmp/nu2b_profiles.txt. Round 1513: bias form C1409 at nu = 2: for every (H, q) computes E_S[2^(-rank(M_S)/2)] / (1 - s^3/2)^2, where M_S is the
   alternating matrix on S with bits (q xor req_H(S)) on the pairs inside S; ranks are precomputed for all 2^15 pair patterns.
   Derived from round 1511: exhaustive check of C1407 at nu = 2. U = {0,...,5}, family triples {0,1,2}, {3,4,5}. For every hypergraph
   H containing them (2^18 choices of the other triples, reduced by the 72 symmetries that preserve the family) and every
   vector q of pair constants (2^15), Z(S) = 1 iff q restricted to the pairs inside S equals req_H(S), where
   req_H(S)_p = #{u in S : u + p in H} mod 2. Reports max over (H, q) of sum_S w(S) Z(S) / (1 - s^3)^2. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int ntr,tr[20][3],pid[6][6],famidx[2];
static int perm72[72][6];
int main(){ int c=0; for(int a=0;a<6;a++)for(int b=a+1;b<6;b++){pid[a][b]=pid[b][a]=c++;}
 ntr=0; for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)for(int d=b+1;d<6;d++){tr[ntr][0]=a;tr[ntr][1]=b;tr[ntr][2]=d;ntr++;}
 int others[18],no=0; for(int t=0;t<ntr;t++){ int f=(tr[t][0]==0&&tr[t][1]==1&&tr[t][2]==2)||(tr[t][0]==3&&tr[t][1]==4&&tr[t][2]==5); if(!f)others[no++]=t; }
 /* symmetries: permutations of {0,1,2}, of {3,4,5}, and the swap of the two triples */
 int p3[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}}; int np=0;
 for(int sw=0;sw<2;sw++)for(int i=0;i<6;i++)for(int j=0;j<6;j++){ int P[6]; for(int k=0;k<3;k++){P[k]=p3[i][k]+(sw?3:0); P[3+k]=p3[j][k]+(sw?0:3);} memcpy(perm72[np++],P,sizeof P); }
 int triidx[6][6][6]; for(int t=0;t<ntr;t++){int a=tr[t][0],b=tr[t][1],d=tr[t][2]; int v[3]={a,b,d}; for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)if(x!=y&&y!=z&&x!=z)triidx[v[x]][v[y]][v[z]]=t;}
 static int rkpat[1<<15]; for(int pat=0;pat<(1<<15);pat++){ int rows[6]={0}; for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)if(pat>>pid[a][b]&1){rows[a]|=1<<b;rows[b]|=1<<a;}
   int r=0; for(int bit=0;bit<6;bit++){int p=-1;for(int i=r;i<6;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<6;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;} rkpat[pat]=r; }
 double pw2[7]; for(int i=0;i<7;i++)pw2[i]=pow(2,-i/2.0);
 double ss[5]={0.1,0.2,0.3,0.4,0.5},best[5]={0}; double w[5][64]; for(int k=0;k<5;k++)for(int S=0;S<64;S++){int cc=__builtin_popcount(S);w[k][S]=pow(ss[k],cc)*pow(1-ss[k],6-cc);}
 int pairmask[64]; for(int S=0;S<64;S++){int m=0;for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)if((S>>a&1)&&(S>>b&1))m|=1<<pid[a][b];pairmask[S]=m;}
 long classes=0; int bestH=-1,bestq=-1;
 for(int h=0;h<(1<<18);h++){ /* canonical check */ int tri_set[20]={0}; for(int t=0;t<20;t++)tri_set[t]=0; tri_set[0]=0;
  int full=0; for(int i=0;i<18;i++)if(h>>i&1)full|=1<<others[i]; for(int t=0;t<20;t++){int f=(tr[t][0]==0&&tr[t][1]==1&&tr[t][2]==2)||(tr[t][0]==3&&tr[t][1]==4&&tr[t][2]==5); if(f)full|=1<<t;}
  int canon=1; for(int p=1;p<72&&canon;p++){ int img=0; for(int t=0;t<20;t++)if(full>>t&1){int*P=perm72[p]; img|=1<<triidx[P[tr[t][0]]][P[tr[t][1]]][P[tr[t][2]]];} if(img<full)canon=0; }
  if(!canon)continue; classes++;
  int req[64]; for(int S=0;S<64;S++){int r=0; for(int a=0;a<6;a++)for(int b=a+1;b<6;b++){ if(!((S>>a&1)&&(S>>b&1)))continue; int cnt=0; for(int u=0;u<6;u++){ if(!(S>>u&1)||u==a||u==b)continue; if(full>>triidx[u][a][b]&1)cnt++; } if(cnt&1)r|=1<<pid[a][b]; } req[S]=r;}
  for(int q=0;q<(1<<15);q++){ double tot[5]={0}; int prof[7][4]={{0}}; for(int S=0;S<64;S++){ int r=rkpat[(q^req[S])&pairmask[S]]; prof[__builtin_popcount(S)][r/2]++; for(int k=0;k<5;k++)tot[k]+=w[k][S]*pw2[r]; }
   { unsigned long long key=1469598103934665603ULL; for(int a=0;a<7;a++)for(int b=0;b<4;b++){key^=(unsigned long long)prof[a][b]+1;key*=1099511628211ULL;}
     static unsigned long long tab[1<<22]; unsigned long long h=key&((1<<22)-1); int fresh=1; while(tab[h]){ if(tab[h]==key){fresh=0;break;} h=(h+1)&((1<<22)-1);} 
     if(fresh){ tab[h]=key; FILE*pf=fopen("/tmp/nu2b_profiles.txt","a"); for(int a=0;a<7;a++)for(int b=0;b<4;b++)fprintf(pf,"%d ",prof[a][b]); fprintf(pf,"\n"); fclose(pf);} }
   for(int k=0;k<5;k++){double rr=tot[k]/pow(1-pow(ss[k],3)/2,2); if(rr>best[k]){best[k]=rr; if(k==4){bestH=full;bestq=q;}}} } }
 printf("hypergraph classes: %ld\n",classes);
 for(int k=0;k<5;k++)printf("nu=2 s=%.1f: max over (H,q) of E[2^-X] / (1-s^3/2)^2 = %.15f\n",ss[k],best[k]);
 printf("maximizer at s=0.5: triples"); for(int t=0;t<20;t++)if(bestH>>t&1)printf(" %d%d%d",tr[t][0],tr[t][1],tr[t][2]); printf(" ; q = %#x\n",bestq);}
