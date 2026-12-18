/* Second AI audit, item 24c-8, PASS 2 (run 279). Copy of audit_lb_phase_c_08.c with three additions:
   (1) the count of ordered maps satisfying the four odd-weight constraints (text: 3624250608);
   (2) a dump (lines "REC ...") of every G0 class passing slice 100, of the classes passing the three
       coordinate slices and of a sparse sample, with the pass pattern on the seven slices, to be re-decided
       by audit_lb_phase_c_08_pass2.py in Lambda^3 W without any quotient;
   (3) planted positive / negative controls for the Step 3 membership routine.
   gcc -O2 -o audit_c08p2 audit_lb_phase_c_08_pass2.c && ./audit_c08p2 > out.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef uint64_t u64;
static u128 NOTI[7], HAS[7];
static inline u128 mulvar(u128 x,int i){ return (x & NOTI[i]) << (1<<i); }
static inline u128 mullin(u128 x,int l){ u128 r=0; for(int i=0;i<7;i++) if(l>>i&1) r^=mulvar(x,i); return r; }
static int pc(int x){return __builtin_popcount(x);}
static const int CV[7]={1,2,4,7,3,5,6};       /* slice order 100,010,001,111,110,101,011 */
static int Tmon[3][3];                         /* monomials of T_a (9-bit masks) */
#define NPL 43435
static int PA[NPL],PB[NPL]; static int *pid;   /* pid[a|b<<9] */
static unsigned char *acc[7];                  /* acc[s][a|b<<9] for ordered bases */
static unsigned char accP[7][NPL];
/* quotient by span(a,b): img[k] = image of basis vector k as a 7-bit form */
static void quot(int a,int b,int img[9]){
  int ta=31-__builtin_clz(a); if(b>>ta&1) b^=a; int tb=31-__builtin_clz(b); if(a>>tb&1) a^=b;
  int n=0; for(int k=0;k<9;k++) if(k!=ta&&k!=tb) img[k]=1<<n++;
  img[ta]=0; for(int k=0;k<9;k++) if(k!=ta&&(a>>k&1)) img[ta]^=img[k];
  img[tb]=0; for(int k=0;k<9;k++) if(k!=tb&&(b>>k&1)) img[tb]^=img[k];
}
static inline int lin(const int img[9],int v){int r=0; for(int k=0;k<9;k++) if(v>>k&1) r^=img[k]; return r;}
static u128 projT(int s,const int img[9]){
  u128 t=0; for(int a=0;a<3;a++) if(CV[s]>>a&1) for(int j=0;j<3;j++){
    u128 e=1; int m=Tmon[a][j]; for(int k=0;k<9;k++) if(m>>k&1) e=mullin(e,img[k]); t^=e; }
  return t;
}
static u128 gamma2(u128 t){ int ms[128],n=0; for(int m=0;m<128;m++) if(t>>m&1) ms[n++]=m;
  u128 g=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(!(ms[i]&ms[j])) g^=(u128)1<<(ms[i]|ms[j]); return g; }
static int rank128(u128 *r,int n){ int rk=0; for(int i=0;i<n;i++){ if(!r[i]) continue; u128 low=r[i]&-r[i]; rk++;
    for(int j=i+1;j<n;j++) if(r[j]&low) r[j]^=r[i]; } return rk; }
static int rank64(u64 *r,int n){ int rk=0; for(int i=0;i<n;i++){ if(!r[i]) continue; u64 low=r[i]&-r[i]; rk++;
    for(int j=i+1;j<n;j++) if(r[j]&low) r[j]^=r[i]; } return rk; }
static int supdim(u128 t){ u128 r[7]; for(int i=0;i<7;i++) r[i]=(t&HAS[i])>>(1<<i); return rank128(r,7); }
static int idx5[128], idx3[128];
static u64 comp(u128 x,const int *idx,int deg){ u64 r=0; for(int m=0;m<128;m++) if((x>>m&1)){ if(pc(m)!=deg){fprintf(stderr,"degree\n");exit(1);} r|=1ULL<<idx[m]; } return r; }
#define NW ((NPL+63)/64)
static u64 *allowed[7][NPL];
static long nLused[7], nLM[7];
static u64 *compute_allowed(int s,int p){
  u64 *bs=calloc(NW,8); int img[9]; quot(PA[p],PB[p],img); u128 t=projT(s,img);
  if(!t){fprintf(stderr,"zero cubic\n");exit(1);}
  u128 E1[7]; u64 E2[7][7]; for(int i=0;i<7;i++){E1[i]=mulvar(t,i); for(int j=0;j<7;j++) E2[j][i]=comp(mulvar(E1[i],j),idx5,5);}
  int sd=supdim(t);
  for(int q=0;q<NPL;q++){ int u=lin(img,PA[q]),v=lin(img,PB[q]); int ok=0;
    if(u==0&&v==0) ok=0;
    else if(u==0||v==0||u==v){ int w=u?u:v; ok = (mullin(t,w)==0) && sd==3; }
    else { u64 U[7],V[7],uv=0; for(int j=0;j<7;j++){U[j]=0;V[j]=0; for(int i=0;i<7;i++){ if(u>>i&1)U[j]^=E2[j][i]; if(v>>i&1)V[j]^=E2[j][i];}}
      for(int j=0;j<7;j++) if(v>>j&1) uv^=U[j];
      if(uv==0){ u64 rows[7]; for(int j=0;j<7;j++) rows[j]=U[j]|(V[j]<<21); ok = rank64(rows,7)<=4; } }
    if(ok){bs[q>>6]|=1ULL<<(q&63); nLM[s]++;} }
  nLused[s]++; return bs;
}
static long nplant,plantpass,nneg,negpass,dimh[15];
int main(void){
  for(int i=0;i<7;i++){ NOTI[i]=0; for(int m=0;m<128;m++) if(!(m>>i&1)) NOTI[i]|=(u128)1<<m; HAS[i]=~NOTI[i]; }
  { int n5=0,n3=0; for(int m=0;m<128;m++){ if(pc(m)==5) idx5[m]=n5++; if(pc(m)==3) idx3[m]=n3++; } }
  for(int a=0;a<3;a++) for(int b=0;b<3;b++) Tmon[a][b]=(1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3));
  pid=malloc(sizeof(int)<<18); memset(pid,-1,sizeof(int)<<18);
  int np=0; for(int a=1;a<512;a++) for(int b=a+1;b<512;b++) if((a^b)>b){ PA[np]=a;PB[np]=b; int v[3]={a,b,a^b};
      for(int i=0;i<3;i++) for(int j=0;j<3;j++) if(i!=j) pid[v[i]|v[j]<<9]=np; np++; }
  printf("planes %d\n",np);
  /* Step 1 */
  for(int s=0;s<7;s++){ acc[s]=calloc(1<<18,1); long hist[8]={0}; long nacc=0,nz=0;
    for(int p=0;p<np;p++){ int img[9]; quot(PA[p],PB[p],img);
      if(lin(img,PA[p])||lin(img,PB[p])){fprintf(stderr,"quot\n");return 1;}
      u128 t=projT(s,img); if(!t) nz++; if(gamma2(t)) continue; int sd=supdim(t); hist[sd]++;
      if(sd<=6){ accP[s][p]=1; nacc++; int v[3]={PA[p],PB[p],PA[p]^PB[p]};
        for(int i=0;i<3;i++) for(int j=0;j<3;j++) if(i!=j) acc[s][v[i]|v[j]<<9]=1; } }
    printf("slice %d (c=%d%d%d): gamma2-zero by support dim:",s,CV[s]&1,CV[s]>>1&1,CV[s]>>2&1);
    for(int d=0;d<8;d++) if(hist[d]) printf(" %d:%ld",d,hist[d]); printf("; accepted planes %ld, ordered bases %ld; zero images %ld\n",nacc,6*nacc,nz); }
  { /* pass 2, addition 1: ordered (x,y,z) with x in set0, y in set1, z in set2, x^y^z in set3 */
    int *l0=malloc(4<<18),*l1=malloc(4<<18),*l2=malloc(4<<18),*l3=malloc(4<<18); int n0=0,n1=0,n2=0,n3=0;
    for(int x=0;x<(1<<18);x++){ if(acc[0][x]) l0[n0++]=x; if(acc[1][x]) l1[n1++]=x; if(acc[2][x]) l2[n2++]=x; if(acc[3][x]) l3[n3++]=x; }
    unsigned *N=calloc(1<<18,4),*M=calloc(1<<18,4);
    for(int i=0;i<n0;i++) for(int j=0;j<n1;j++) N[l0[i]^l1[j]]++;
    for(int i=0;i<n2;i++) for(int j=0;j<n3;j++) M[l2[i]^l3[j]]++;
    unsigned long long tot=0; for(int v=0;v<(1<<18);v++) tot+=(unsigned long long)N[v]*M[v];
    printf("four odd-weight constraints: ordered maps %llu\n",tot); }
  /* all seven constraints: normalized maps */
  int *X=malloc(sizeof(int)<<18),*Y=malloc(sizeof(int)<<18),*Z=malloc(sizeof(int)<<18);
  int cap=1<<20, nm=0; int (*maps)[3]=malloc(sizeof(int)*3*cap);
  long first=0, even3=0;
  for(int p=0;p<np;p++) if(accP[0][p]){ int x=PA[p]|PB[p]<<9; int ny=0,nz=0;
    for(int y=0;y<(1<<18);y++){ if(acc[1][y]&&acc[4][x^y]) Y[ny++]=y; if(acc[2][y]&&acc[5][x^y]) Z[nz++]=y; }
    first+=ny;
    for(int i=0;i<ny;i++) for(int j=0;j<nz;j++) if(acc[6][Y[i]^Z[j]]){ even3++; if(acc[3][x^Y[i]^Z[j]]){
        if(nm==cap){fprintf(stderr,"cap\n");return 1;} maps[nm][0]=x;maps[nm][1]=Y[i];maps[nm][2]=Z[j];nm++; } } }
  printf("normalized: compatible first pairs %ld (x6 = %ld), three even constraints %ld (x6 = %ld), all seven %d (x6 = %d)\n",first,6*first,even3,6*even3,nm,6*nm);
  /* Step 2 */
  int nsurv=0,ncomb=0; int (*surv)[4]=malloc(sizeof(int)*4*100000);
  u64 *tmp=malloc(NW*8);
  for(int k=0;k<nm;k++){ for(int s=0;s<7;s++){ int pr=0; for(int a=0;a<3;a++) if(CV[s]>>a&1) pr^=maps[k][a];
      int p=pid[pr]; if(p<0||!accP[s][p]){fprintf(stderr,"bad\n");return 1;}
      if(!allowed[s][p]) allowed[s][p]=compute_allowed(s,p);
      if(s==0) memcpy(tmp,allowed[s][p],NW*8); else for(int w=0;w<NW;w++) tmp[w]&=allowed[s][p][w]; }
    int c=0; for(int q=0;q<np;q++) if(tmp[q>>6]>>(q&63)&1){ surv[ncomb][0]=maps[k][0];surv[ncomb][1]=maps[k][1];surv[ncomb][2]=maps[k][2];surv[ncomb][3]=q; ncomb++; c++; }
    if(c) nsurv++; }
  for(int s=0;s<7;s++) printf("slice %d: distinct L occurring in the maps %ld, compatible (L,M) %ld\n",s,nLused[s],nLM[s]);
  printf("maps with a common M: %d; (map,M) combinations: %d\n",nsurv,ncomb);
  /* Step 3 */
  long cnt[8]={0}; long patt[128]={0};
  for(int k=0;k<ncomb;k++){ int u=PA[surv[k][3]],v=PB[surv[k][3]];
    /* complete u,v to a basis by 7 coordinate vectors */
    int e[7],ne=0; { int basis[9],nb=0; int cand[11]; cand[0]=u;cand[1]=v; for(int i=0;i<9;i++) cand[2+i]=1<<i;
      for(int i=0;i<11;i++){ int x=cand[i]; for(int j=0;j<nb;j++){ int top=31-__builtin_clz(basis[j]); if(x>>top&1) x^=basis[j]; }
        if(x){ basis[nb++]=x; if(i>=2) e[ne++]=cand[i]; } else if(i<2){fprintf(stderr,"dep\n");return 1;} }
      if(ne!=7){fprintf(stderr,"ne\n");return 1;} }
    /* per slice data */
    u64 FB[7][7]; int nF[7]; u64 tt[7]; int up[7],vp[7],ep[7][7];
    for(int s=0;s<7;s++){ int pr=0; for(int a=0;a<3;a++) if(CV[s]>>a&1) pr^=surv[k][a]; int img[9]; quot(pr&511,pr>>9,img);
      up[s]=lin(img,u); vp[s]=lin(img,v); for(int i=0;i<7;i++) ep[s][i]=lin(img,e[i]);
      u128 F=mullin(mullin((u128)1,up[s]),vp[s]); nF[s]=0;
      for(int i=0;i<7;i++){ u64 r=comp(mulvar(F,i),idx3,3); for(int j=0;j<nF[s];j++){ u64 low=FB[s][j]&-FB[s][j]; if(r&low) r^=FB[s][j]; } if(r) FB[s][nF[s]++]=r; }
      tt[s]=comp(projT(s,img),idx3,3); }
    for(int g=1;g<(1<<14);g++){ cnt[0]++; int alive=1, pat=0;
      for(int s=0;s<7;s++){ int sp=0,tp=0; for(int i=0;i<7;i++){ if(g>>i&1) sp^=ep[s][i]; if(g>>(7+i)&1) tp^=ep[s][i]; }
        u128 G=mullin(mullin((u128)1,up[s]),sp)^mullin(mullin((u128)1,vp[s]),tp);
        u64 B[14]; int nb=nF[s]; memcpy(B,FB[s],sizeof(u64)*nb);
        for(int i=0;i<7;i++){ u64 r=comp(mulvar(G,i),idx3,3); for(int j=0;j<nb;j++){ u64 low=B[j]&-B[j]; if(r&low) r^=B[j]; } if(r) B[nb++]=r; }
        u64 r=tt[s]; for(int j=0;j<nb;j++){ u64 low=B[j]&-B[j]; if(r&low) r^=B[j]; }
        int pass=(r==0); if(pass) pat|=1<<s;
        if(alive&&pass) cnt[s+1]++; else alive=0; }
      if((pat&7)==7) patt[pat]++;
      if((pat&1)||((long)k*16384+g)%4001==0){ printf("REC %d %d %d %d %d",surv[k][0],surv[k][1],surv[k][2],u,v);
        for(int i=0;i<7;i++) printf(" %d",e[i]); printf(" %d %d\n",g,pat); } }
    /* pass 2, addition 3: planted controls for the membership routine, slice by slice */
    for(int rep=0;rep<200;rep++){ int g=1+rand()%16383; for(int s=0;s<7;s++){ int sp=0,tp=0; for(int i=0;i<7;i++){ if(g>>i&1) sp^=ep[s][i]; if(g>>(7+i)&1) tp^=ep[s][i]; }
        u128 F=mullin(mullin((u128)1,up[s]),vp[s]);
        u128 G=mullin(mullin((u128)1,up[s]),sp)^mullin(mullin((u128)1,vp[s]),tp);
        u64 B[14]; int nb=nF[s]; memcpy(B,FB[s],sizeof(u64)*nb);
        for(int i=0;i<7;i++){ u64 r=comp(mulvar(G,i),idx3,3); for(int j=0;j<nb;j++){ u64 low=B[j]&-B[j]; if(r&low) r^=B[j]; } if(r) B[nb++]=r; }
        u128 P=mullin(F,rand()&127)^mullin(G,rand()&127); u64 r=comp(P,idx3,3), r2=r^(1ULL<<(rand()%35));
        for(int j=0;j<nb;j++){ u64 low=B[j]&-B[j]; if(r&low) r^=B[j]; if(r2&low) r2^=B[j]; }
        nplant++; if(r==0) plantpass++; if(nb<35){ nneg++; if(r2==0) negpass++; } dimh[nb]++; } }
  }
  printf("planted controls: %ld of %ld pass; planted + one monomial: %ld of %ld pass; dim of W'F0'+W'G0':",plantpass,nplant,negpass,nneg);
  for(int d=0;d<15;d++) if(dimh[d]) printf(" %d:%ld",d,dimh[d]); printf("\n");
  printf("G0 classes before and after the seven successive tests:"); for(int i=0;i<8;i++) printf(" %ld",cnt[i]); printf("\n");
  printf("classes passing the three coordinate slices, by pattern on slices 111,110,101,011:\n");
  for(int p=0;p<128;p++) if(patt[p]) printf("  pattern %d%d%d%d: %ld\n",p>>3&1,p>>4&1,p>>5&1,p>>6&1,patt[p]);
  return 0;
}
