/* Auditor's independent re-implementation of the LB25 enumeration
   (proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md) plus a brute-force test of
   the structural lemma. Written without reading phase_c7_zero_pure.cpp.
   Build: gcc -O2 -o /tmp/a7 audit_lb_phase_c_07.c
   Run:   /tmp/a7          (the real problem, slices T_0,T_1,T_2)
          /tmp/a7 control  (positive control: slices T_0,T_0,T_0 and the
                            single triple L_0 = span(y), L_1 = span(z),
                            L_2 = span(w); B = span of the three block
                            quadrics yz+yw+zw is a planted solution, so
                            'all three' must be positive)
   Variables 0..8 = y0 y1 y2 z0 z1 z2 w0 w1 w2. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static int pidx[9][9], tidx[9][9][9], lq[9][36]; /* var * pair -> triple or -1 */
static int pa[36], pb[36];
static void init(void){int n=0,i,j,k;
  for(i=0;i<9;i++)for(j=i+1;j<9;j++){pidx[i][j]=pidx[j][i]=n;pa[n]=i;pb[n]=j;n++;}
  n=0;for(i=0;i<9;i++)for(j=i+1;j<9;j++)for(k=j+1;k<9;k++){
    tidx[i][j][k]=tidx[i][k][j]=tidx[j][i][k]=tidx[j][k][i]=tidx[k][i][j]=tidx[k][j][i]=n++;}
  for(i=0;i<9;i++)for(j=0;j<36;j++) lq[i][j]=(i==pa[j]||i==pb[j])?-1:tidx[i][pa[j]][pb[j]];}
static u64 linlin(int a,int b){u64 r=0;int i,j;for(i=0;i<9;i++)if(a>>i&1)for(j=0;j<9;j++)if((b>>j&1)&&i!=j)r^=1ULL<<pidx[i][j];return r;}
static u128 linquad(int l,u64 B){u128 r=0;int i,j;for(i=0;i<9;i++)if(l>>i&1)for(j=0;j<36;j++)if((B>>j&1)&&lq[i][j]>=0)r^=(u128)1<<lq[i][j];return r;}
static u128 lin3(int a,int b,int c){return linquad(a,linlin(b,c));}
/* nullspace of rows (36 columns): returns dimension, basis in out */
static int nullsp(const u64*rows,int n,u64*out){u64 piv[36];int has[36]={0},i,c,d=0;
  for(i=0;i<n;i++){u64 r=rows[i];for(c=35;c>=0;c--)if(r>>c&1){if(has[c])r^=piv[c];else{has[c]=1;piv[c]=r;break;}}}
  /* reduce to RREF */
  for(c=0;c<36;c++)if(has[c])for(i=c+1;i<36;i++)if(has[i]&&(piv[i]>>c&1))piv[i]^=piv[c];
  for(c=0;c<36;c++)if(!has[c]){u64 v=1ULL<<c;for(i=0;i<36;i++)if(has[i]&&(piv[i]>>c&1))v|=1ULL<<i;out[d++]=v;}
  return d;}
typedef struct{u64 piv[36];int has[36];}Ech;
static void ech_add(Ech*e,u64 r){int c;for(c=35;c>=0;c--)if(r>>c&1){if(e->has[c])r^=e->piv[c];else{e->has[c]=1;e->piv[c]=r;return;}}}
static u64 ech_red(const Ech*e,u64 r){int c;for(c=35;c>=0;c--)if((r>>c&1)&&e->has[c])r^=e->piv[c];return r;}
static int rank128(u128*v,int n){int r=0,i,j;for(i=0;i<n;i++){if(!v[i])continue;r++;u128 low=v[i]&-v[i];for(j=i+1;j<n;j++)if(v[j]&low)v[j]^=v[i];}return r;}
static int blk[3][3][3]; /* slice, block, var */
static int Lvec[3][343][3]; static u64 perp[3][343][12]; static Ech LW[3][343]; static u64 dl[3][343][3];
static u128 T[3];
static int member(u128 t,const u64*B){u128 g[28];int n=0,v,j;for(v=0;v<9;v++)for(j=0;j<3;j++)g[n++]=linquad(1<<v,B[j]);
  u128 h[28];memcpy(h,g,sizeof g);int r0=rank128(h,27);memcpy(h,g,sizeof g);h[27]=t;return rank128(h,28)==r0;}
int main(int argc,char**argv){int control=argc>1; int a,b,i,j,k; init();
  int sl[3]={0,1,2}; if(control){sl[1]=sl[2]=0;}
  for(a=0;a<3;a++){T[a]=0;for(b=0;b<3;b++){int s=sl[a];blk[a][b][0]=b;blk[a][b][1]=3+(s+b)%3;blk[a][b][2]=6+(s+2*b)%3;
      T[a]^=(u128)1<<tidx[blk[a][b][0]][blk[a][b][1]][blk[a][b][2]];}}
  /* Part 1: structural lemma, all 3-dimensional subspaces of F_2^9 (RREF, pivot = highest bit) */
  if(!control){long nsub=0,nz[3]={0,0,0},bad=0;int v1,v2,v3;
    for(v1=1;v1<512;v1++)for(v2=v1+1;v2<512;v2++)for(v3=v2+1;v3<512;v3++){
      int h1=31-__builtin_clz(v1),h2=31-__builtin_clz(v2),h3=31-__builtin_clz(v3);
      if(h1==h2||h2==h3)continue; if((v2>>h1&1)||(v3>>h1&1)||(v3>>h2&1))continue;
      nsub++; int img[9]; for(i=0;i<9;i++)img[i]=1<<i; img[h1]=v1^(1<<h1);img[h2]=v2^(1<<h2);img[h3]=v3^(1<<h3);
      for(a=0;a<3;a++){u128 s=0;for(b=0;b<3;b++)s^=lin3(img[blk[a][b][0]],img[blk[a][b][1]],img[blk[a][b][2]]);
        if(!s){nz[a]++; int ok=1; for(b=0;b<3;b++){int m=(1<<blk[a][b][0])|(1<<blk[a][b][1])|(1<<blk[a][b][2]);
            int cnt=0,x; for(x=1;x<8;x++){int w=(x&1?v1:0)^(x&2?v2:0)^(x&4?v3:0); if((w&~m)==0)cnt++;} if(cnt!=1)ok=0;}
          if(!ok)bad++;}}}
    printf("P1 3-dim subspaces of F_2^9: %ld ; with T_a = 0 in Lambda^3(W/L): %ld %ld %ld ; of these not a sum of one line per block: %ld\n",nsub,nz[0],nz[1],nz[2],bad);}
  /* tables per slice and L */
  for(a=0;a<3;a++)for(i=0;i<343;i++){int c[3]={1+i%7,1+(i/7)%7,1+i/49}; u64 gen[24];int n=0;
    for(j=0;j<3;j++){int l=0;for(k=0;k<3;k++)if(c[j]>>k&1)l|=1<<blk[a][j][k]; Lvec[a][i][j]=l;}
    memset(&LW[a][i],0,sizeof(Ech));
    for(j=0;j<3;j++){int v;for(v=0;v<9;v++){u64 q=linlin(Lvec[a][i][j],1<<v);if(q){ech_add(&LW[a][i],q);gen[n++]=q;}}}
    n=0;for(j=0;j<3;j++){int v;for(v=0;v<9;v++)gen[n++]=linlin(Lvec[a][i][j],1<<v);}
    for(j=0;j<3;j++){int t=__builtin_ctz(c[j]);int o1=blk[a][j][(t+1)%3],o2=blk[a][j][(t+2)%3];dl[a][i][j]=1ULL<<pidx[o1][o2];gen[n++]=dl[a][i][j];}
    u64 out[36];int d=nullsp(gen,n,out);if(d!=12){printf("perp dim %d\n",d);return 1;}memcpy(perp[a][i],out,12*sizeof(u64));
    /* sanity: T_a = sum_j l_j d_j */
    u128 s=0;for(j=0;j<3;j++)s^=linquad(Lvec[a][i][j],dl[a][i][j]);if(s!=T[a]){printf("sanity fail\n");return 1;}}
  long nskip=0,npair=0,ntrip=0,nsurv=0,hist[37]={0},nbases=0,nT0=0,nall=0,nm[3]={0,0,0},nT01=0;
  static u64 rec[100000][3]; int i0,i1,i2;
  for(i0=0;i0<343;i0++)for(i1=0;i1<343;i1++){if(control&&(i0!=0||i1!=57))continue;u64 rows[36],P[36];memcpy(rows,perp[0][i0],96);memcpy(rows+12,perp[1][i1],96);
    int d=nullsp(rows,24,P); int ok=1,idx[3]={i0,i1,0};
    for(a=0;a<2&&ok;a++){Ech e;memset(&e,0,sizeof e);int r=0;for(j=0;j<d;j++){u64 x=ech_red(&LW[a][idx[a]],P[j]);x=ech_red(&e,x);if(x){ech_add(&e,x);r++;}}if(r!=3)ok=0;}
    if(!ok)continue; npair++;
    for(i2=0;i2<343;i2++){if(control&&i2!=171)continue;ntrip++;memcpy(rows+24,perp[2][i2],96);d=nullsp(rows,36,P);idx[2]=i2;ok=1;
      for(a=0;a<3&&ok;a++){Ech e;memset(&e,0,sizeof e);int r=0;for(j=0;j<d;j++){u64 x=ech_red(&LW[a][idx[a]],P[j]);x=ech_red(&e,x);if(x){ech_add(&e,x);r++;}}if(r!=3)ok=0;}
      if(!ok)continue; nsurv++;hist[d]++;
      /* tagged elimination of P modulo L_0 W */
      u64 er[36],ev[36],K[36];int ne=0,nk=0;
      for(j=0;j<d;j++){u64 r=ech_red(&LW[0][i0],P[j]),v=P[j];for(k=0;k<ne;k++){u64 low=er[k]&-er[k];if(r&low){r^=er[k];v^=ev[k];}}
        if(r){/* keep reduced: clear its low bit from earlier */ u64 low=r&-r;for(k=0;k<ne;k++)if(er[k]&low){er[k]^=r;ev[k]^=v;}er[ne]=r;ev[ne]=v;ne++;}else K[nk++]=v;}
      u64 p[3];for(j=0;j<3;j++){u64 r=ech_red(&LW[0][i0],dl[0][i0][j]),v=0;for(k=0;k<ne;k++){u64 low=er[k]&-er[k];if(r&low){r^=er[k];v^=ev[k];}}
        if(r){printf("unexpected: d_j not in image\n");return 1;}p[j]=v;}
      if(nk>6){nskip++;continue;}
      int nK=1<<nk; static u128 ct[3][512]; static u64 qt[3][512];
      for(j=0;j<3;j++)for(k=0;k<nK;k++){u64 q=p[j];int t;for(t=0;t<nk;t++)if(k>>t&1)q^=K[t];qt[j][k]=q;ct[j][k]=linquad(Lvec[0][i0][j],q);}
      int k0,k1,k2;for(k0=0;k0<nK;k0++)for(k1=0;k1<nK;k1++){u128 want=T[0]^ct[0][k0]^ct[1][k1];for(k2=0;k2<nK;k2++){nbases++;
          if(ct[2][k2]==want){u64 B[3]={qt[0][k0],qt[1][k1],qt[2][k2]};
            int m0=member(T[0],B),m1=member(T[1],B),m2=member(T[2],B);nm[0]+=m0;nm[1]+=m1;nm[2]+=m2;if(m1)nT01++;if(m0&&m1&&m2)nall++;
            if(nT0<100000){rec[nT0][0]=B[0];rec[nT0][1]=B[1];rec[nT0][2]=B[2];}nT0++;}}}}}
  printf("P2 pairs passing %ld / 117649 ; triple tests %ld ; triple survivors %ld\n",npair,ntrip,nsurv);
  printf("P2 dim histogram:");for(i=0;i<37;i++)if(hist[i])printf(" %d:%ld",i,hist[i]);printf("\n");
  printf("P2 normalized ordered bases %ld ; exact T0 %ld ; of these with T_a in W*B (full membership, 27 generators): a=0 %ld a=1 %ld a=2 %ld ; all three %ld\n",nbases,nT0,nm[0],nm[1],nm[2],nall);
  printf("P2 surviving triples skipped because dim P > 9 (only in the control): %ld\n",nskip);
  /* distinct spaces B among the T0 records */
  {long n=nT0<100000?nT0:100000,nd=0;static u64 canon[100000][3];long x,y;
   for(x=0;x<n;x++){Ech e;memset(&e,0,sizeof e);for(j=0;j<3;j++)ech_add(&e,rec[x][j]);int c,c2;
     for(c=0;c<36;c++)if(e.has[c])for(c2=c+1;c2<36;c2++)if(e.has[c2]&&(e.piv[c2]>>c&1))e.piv[c2]^=e.piv[c];
     u64 cc[3];int m=0;for(c=0;c<36;c++)if(e.has[c])cc[m++]=e.piv[c];
     int dup=0;for(y=0;y<nd;y++)if(canon[y][0]==cc[0]&&canon[y][1]==cc[1]&&canon[y][2]==cc[2]){dup=1;break;}
     if(!dup){memcpy(canon[nd++],cc,24);}}
   printf("P2 distinct spaces B among the exact-T0 records: %ld\n",nd);}
  return 0;}
