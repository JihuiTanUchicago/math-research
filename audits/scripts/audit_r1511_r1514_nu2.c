/* Auditor (run 117): independent exhaustive enumeration of the pure fibres at nu = 2
   (Sections 374, 376, 377 of MILESTONE_B_FILTERS_CLAUDE.md).
   U = {0..5}, family triples 012, 345. H = family + any subset of the other 18 triples,
   q = any of the 2^15 pair constants. For S inside U the matrix on S has entry at a pair p inside S:
   q_p + #{u in S : {u} + p in H} mod 2.   X_S = rank/2.
   Classes of H under the 72 vertex permutations preserving the family (own canonical form: minimum
   image); for each class representative all q. Output: number of classes (and Burnside count),
   number of (H, q), every distinct (size, rank) profile, one line each:
   n2_1 n3_1 n4_1 n4_2 n5_1 n5_2 x6   (n_k_x = number of S of size k with X_S = x; x6 = X_U).
   gcc -O2 -o nu2 audit_r1511_r1514_nu2.c ; ./nu2 > profiles.txt   (summary on stderr) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int pidx[6][6], tri[20][3], ntri, tidx[6][6][6];
static unsigned char rk[1<<15];
static int pm[64];
static unsigned char *seen;
static int rank6(int pat){ int a[6],i,j,r=0; for(i=0;i<6;i++){a[i]=0;for(j=0;j<6;j++) if(i!=j && (pat>>pidx[i][j]&1)) a[i]|=1<<j;}
  for(j=0;j<6;j++){ int p=-1; for(i=r;i<6;i++) if(a[i]>>j&1){p=i;break;} if(p<0) continue; int t=a[p];a[p]=a[r];a[r]=t;
    for(i=0;i<6;i++) if(i!=r && (a[i]>>j&1)) a[i]^=a[r]; r++; } return r; }
int main(void){
  int i,j,k,n=0; for(i=0;i<6;i++)for(j=i+1;j<6;j++){pidx[i][j]=pidx[j][i]=n++;}
  ntri=0; for(i=0;i<6;i++)for(j=i+1;j<6;j++)for(k=j+1;k<6;k++){tri[ntri][0]=i;tri[ntri][1]=j;tri[ntri][2]=k;
    tidx[i][j][k]=tidx[i][k][j]=tidx[j][i][k]=tidx[j][k][i]=tidx[k][i][j]=tidx[k][j][i]=ntri; ntri++;}
  int f1=tidx[0][1][2], f2=tidx[3][4][5];
  for(i=0;i<(1<<15);i++) rk[i]=rank6(i)/2;
  for(int S=0;S<64;S++){pm[S]=0;for(i=0;i<6;i++)for(j=i+1;j<6;j++) if((S>>i&1)&&(S>>j&1)) pm[S]|=1<<pidx[i][j];}
  /* group of 72 */
  int perms[72][6], np=0, p3[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int sw=0;sw<2;sw++){ for(i=0;i<3;i++){ int x=p3[a][i], y=3+p3[b][i];
      if(!sw){perms[np][i]=x;perms[np][3+i]=y;} else {perms[np][i]=y;perms[np][3+i]=x;} } np++; }
  static int tperm[72][20]; for(int g=0;g<72;g++)for(i=0;i<20;i++) tperm[g][i]=tidx[perms[g][tri[i][0]]][perms[g][tri[i][1]]][perms[g][tri[i][2]]];
  /* Burnside over H containing the family: fixed points = 2^(cycles on the other 18 triples) */
  double burn=0; for(int g=0;g<72;g++){ int vis[20]={0},c=0; for(i=0;i<20;i++){ if(i==f1||i==f2||vis[i])continue; c++; j=i; while(!vis[j]){vis[j]=1;j=tperm[g][j];} } burn+=(double)(1<<c); }
  fprintf(stderr,"Burnside class count: %.0f\n",burn/72);
  seen=calloc(1<<25,1); long nclass=0,npairs=0,nprof=0; long zmax=0;
  for(int Hm=0;Hm<(1<<20);Hm++){ if(!(Hm>>f1&1)||!(Hm>>f2&1)) continue;
    int canon=1; for(int g=1;g<72&&canon;g++){ int im=0; for(i=0;i<20;i++) if(Hm>>i&1) im|=1<<tperm[g][i]; if(im<Hm) canon=0; }
    if(!canon) continue; nclass++;
    int c[64]; for(int S=0;S<64;S++){ c[S]=0; for(i=0;i<20;i++) if(Hm>>i&1){ int a=tri[i][0],b=tri[i][1],d=tri[i][2];
        if(S>>a&1) c[S]^=1<<pidx[b][d]; if(S>>b&1) c[S]^=1<<pidx[a][d]; if(S>>d&1) c[S]^=1<<pidx[a][b]; } }
    for(int q=0;q<(1<<15);q++){ int cnt[7][4]; memset(cnt,0,sizeof cnt);
      for(int S=0;S<64;S++){ cnt[__builtin_popcount(S)][rk[(q^c[S])&pm[S]]]++; }
      if(cnt[2][2]||cnt[2][3]||cnt[3][2]||cnt[3][3]||cnt[4][3]||cnt[5][3]){fprintf(stderr,"impossible rank\n");return 1;}
      int x6=cnt[6][0]?0:cnt[6][1]?1:cnt[6][2]?2:3;
      int key=cnt[2][1]|cnt[3][1]<<4|cnt[4][1]<<9|cnt[4][2]<<13|cnt[5][1]<<17|cnt[5][2]<<20|x6<<23;
      npairs++; if(!seen[key]){seen[key]=1;nprof++; printf("%d %d %d %d %d %d %d\n",cnt[2][1],cnt[3][1],cnt[4][1],cnt[4][2],cnt[5][1],cnt[5][2],x6);} } }
  fprintf(stderr,"classes %ld  pairs (H,q) %ld  distinct (size,rank) profiles %ld\n",nclass,npairs,nprof); return 0; }
