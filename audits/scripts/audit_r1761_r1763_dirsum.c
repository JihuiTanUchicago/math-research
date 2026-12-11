/* Audit run 150 (R801 (i), (ii), (vi) and R803; MILESTONE_B Sections 629, 631). Independent of r1761, r1763.
   Normal form over F2 on d coordinates: Bee[i][j] = B(e_i, e_j) symmetric, Bee[i][i] = e_i. R_k = {x : rank M_x <= k},
   N = ([B(x, y) = x]) on R_2, N_1 the same on R_1. For every form of dimension d (3 or 4) and every coordinate r:
   zero(r) = all coefficients touching r set to 0 (dimension d), del(r) = the form on the other coordinates.
   Counts: singular forms; singular with some singular del(r) / native; pairs with corank zero(r) = corank del(r);
   forms with N_1 singular; forms where N_1 is not [[1, 1], [0, I]]; pairs where R_2(zero(r)) is not
   R_2(del) x {0} union R_1(del) x {1}.   gcc -O2 -fopenmp; argument: d. */
#include <stdio.h>
#include <string.h>
typedef unsigned long long u64;
static int rnk(u64 *r,int m){ u64 piv[64]={0}; int k=0; for(int i=0;i<m;i++){ u64 v=r[i]; while(v){ int c=__builtin_ctzll(v); if(!piv[c]){piv[c]=v;k++;break;} v^=piv[c]; } } return k; }
/* returns corank of N on R_2; *c1 = corank of N_1; *n1bad = N_1 not of the expected shape; R2m, R1m = membership masks */
static int cork(int d,unsigned char Bee[4][4],int *c1,int *n1bad,unsigned *R2m,unsigned *R1m){ int nz=1<<d; unsigned char B[16][16]; int rk[16];
  for(int y=0;y<nz;y++) B[0][y]=0;
  for(int x=1;x<nz;x++){ int lo=__builtin_ctz(x), px=x&(x-1); B[x][0]=0; for(int y=1;y<nz;y++){ int ly=__builtin_ctz(y), py=y&(y-1); B[x][y]=py?(B[x][py]^B[x][1<<ly]):(B[px][y]^Bee[lo][ly]); } }
  int R[16],m=0,Q[16],q=0; *R2m=*R1m=0;
  for(int x=0;x<nz;x++){ unsigned im=0; for(int y=0;y<nz;y++) im|=1u<<B[x][y]; int c=__builtin_popcount(im); rk[x]=c==1?0:c==2?1:c==4?2:3;
    if(rk[x]<=2){ R[m++]=x; *R2m|=1u<<x; } if(rk[x]<=1){ Q[q++]=x; *R1m|=1u<<x; } }
  u64 N[16]; for(int i=0;i<m;i++){ N[i]=0; for(int j=0;j<m;j++) if(B[R[i]][R[j]]==R[i]) N[i]|=1ULL<<j; }
  int co=m-rnk(N,m);
  u64 N1[16]; *n1bad=0; for(int i=0;i<q;i++){ N1[i]=0; for(int j=0;j<q;j++){ int e=(B[Q[i]][Q[j]]==Q[i]); if(e) N1[i]|=1ULL<<j; if(e!=((Q[i]==0)||(Q[i]==Q[j]))) *n1bad=1; } }
  *c1=q-rnk(N1,q); return co; }
int main(int argc,char**argv){ int d=argc>1?argv[1][0]-'0':4; int npair=d*(d-1)/2; long long nf=1LL<<(d*npair);
  long sing=0,withcore=0,native=0,pairs=0,eq=0,n1sing=0,n1shape=0,r2bad=0,zsing=0; long long firstnative=-1;
  #pragma omp parallel for schedule(dynamic,4096) reduction(+:sing,withcore,native,pairs,eq,n1sing,n1shape,r2bad,zsing)
  for(long long fm=0;fm<nf;fm++){ unsigned char Bee[4][4]; int q=0; memset(Bee,0,16);
    for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ Bee[i][j]=Bee[j][i]=(fm>>(q*d))&((1<<d)-1); q++; } }
    int c1,bad; unsigned R2,R1; int co=cork(d,Bee,&c1,&bad,&R2,&R1); if(c1) n1sing++; if(bad) n1shape++;
    int core=0;
    for(int r=0;r<d;r++){ unsigned char Z[4][4],D[4][4]; memset(D,0,16);
      for(int i=0;i<d;i++) for(int j=0;j<d;j++) Z[i][j]=(i==j)?(1<<i):((i==r||j==r)?0:(Bee[i][j]&~(1<<r)));
      int a=0; for(int i=0;i<d;i++) if(i!=r){ int b=0; for(int j=0;j<d;j++) if(j!=r){ int v=Bee[i][j], w=0, k2=0; for(int k=0;k<d;k++) if(k!=r){ if((v>>k)&1) w|=1<<k2; k2++; } D[a][b]=(i==j)?(1<<a):w; b++; } a++; }
      int c1z,bz,c1d,bd; unsigned R2z,R1z,R2d,R1d; int cz=cork(d,Z,&c1z,&bz,&R2z,&R1z), cd=cork(d-1,D,&c1d,&bd,&R2d,&R1d);
      pairs++; if(cz==cd) eq++; if(cz) zsing++; if(cd) core=1;
      /* R_2(zero(r)) against R_2(del) x {0} union R_1(del) x {1} */
      unsigned ex=0; for(int x=0;x<(1<<d);x++){ int xp=0,k2=0; for(int k=0;k<d;k++) if(k!=r){ if((x>>k)&1) xp|=1<<k2; k2++; } int t=(x>>r)&1; if(t?((R1d>>xp)&1):((R2d>>xp)&1)) ex|=1u<<x; }
      if(ex!=R2z) r2bad++; }
    if(co){ sing++; if(core) withcore++; else { native++;
      #pragma omp critical
      if(firstnative<0||fm<firstnative) firstnative=fm; } } }
  printf("d=%d: forms %lld; singular %ld, with a singular deletion core %ld, native %ld (smallest native code %lld); pairs %ld, corank zero(r) = corank del(r) for %ld, zeroed singular %ld; forms with N_1 singular %ld, with N_1 not [[1,1],[0,I]] %ld; pairs with wrong R_2 of the direct sum %ld\n",d,nf,sing,withcore,native,firstnative,pairs,eq,zsing,n1sing,n1shape,r2bad);
  if(d==4){ /* the native example of R801 (ii): k:ij = 0:02, 0:03, 0:12, 0:23, 1:01, 1:12, 2:01 */
    unsigned char Bee[4][4]; memset(Bee,0,16); for(int i=0;i<4;i++) Bee[i][i]=1<<i;
    Bee[0][2]=Bee[2][0]=1; Bee[0][3]=Bee[3][0]=1; Bee[1][2]=Bee[2][1]=1|2; Bee[2][3]=Bee[3][2]=1; Bee[0][1]=Bee[1][0]=2|4;
    int c1,bad; unsigned R2,R1; int co=cork(4,Bee,&c1,&bad,&R2,&R1); printf("example of R801 (ii): corank %d; coranks of the four deletion cores:",co);
    for(int r=0;r<4;r++){ unsigned char D[4][4]; memset(D,0,16); int a=0; for(int i=0;i<4;i++) if(i!=r){ int b=0; for(int j=0;j<4;j++) if(j!=r){ int v=Bee[i][j], w=0,k2=0; for(int k=0;k<4;k++) if(k!=r){ if((v>>k)&1) w|=1<<k2; k2++; } D[a][b]=(i==j)?(1<<a):w; b++; } a++; }
      printf(" %d",cork(3,D,&c1,&bad,&R2,&R1)); } printf("\n"); }
  return 0; }
