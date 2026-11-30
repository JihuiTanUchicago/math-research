// search for 8-variable quartics with divided-power height >= 2 (odd number of complementary monomial pairs: certified non-product)
// all of whose 255 hyperplane restrictions are products (7-variable signature not in the 4 non-product classes).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int mono[70], nm=0; static unsigned char q[256];
static int rank7(int*rows){ int piv[7],r=0; for(int i=0;i<7;i++){ int x=rows[i]; int ch=1; while(x&&ch){ ch=0; for(int j=0;j<r;j++){ int h=31-__builtin_clz(piv[j]); if((x>>h)&1){x^=piv[j];ch=1;} } } if(x)piv[r++]=x; } return r; }
static int lastkey;
static int nonproduct7(unsigned char*qq7){ // qq7[128]: quartic on 7 vars. dual 3-form monomials = complements
  int co[7][7]; memset(co,0,sizeof co);
  for(int m=0;m<128;m++){ if(!qq7[m])continue; int w=127^m; int id[3],c=0; for(int k=0;k<7;k++) if((w>>k)&1) id[c++]=k;
    int P[3][3]={{id[0],id[1],id[2]},{id[1],id[0],id[2]},{id[2],id[0],id[1]}};
    for(int t=0;t<3;t++){ co[P[t][0]][P[t][1]]^=1<<P[t][2]; co[P[t][0]][P[t][2]]^=1<<P[t][1]; } }
  int cnt[4]={0,0,0,0};
  for(int v=1;v<128;v++){ int rows[7]={0,0,0,0,0,0,0}; for(int i=0;i<7;i++) if((v>>i)&1) for(int a=0;a<7;a++) rows[a]^=co[i][a]; cnt[rank7(rows)/2]++; }
  lastkey=cnt[0]*16384+cnt[1]*128+cnt[2];
  if(cnt[0]==0&&cnt[1]==0&&cnt[2]==63) return 1; if(cnt[0]==0&&cnt[1]==7&&cnt[2]==56) return 1;
  if(cnt[0]==1&&cnt[1]==0) return 1; if(cnt[0]==1&&cnt[1]==28) return 1; return 0; }
static int keys[255]; static int cost(void){ int c=0;
  for(int l=1;l<256;l++){ int p=31-__builtin_clz(l); int r=l^(1<<p); unsigned char qq[256]; memset(qq,0,256);
    for(int k=0;k<nm;k++){ int m=mono[k]; if(!q[m])continue; if(!((m>>p)&1)) qq[m]^=1; else { int base=m^(1<<p); int rr=r&~base; while(rr){ int b=rr&-rr; rr^=b; qq[base|b]^=1; } } }
    unsigned char q7[128]; memset(q7,0,128);
    for(int m=0;m<256;m++){ if(!qq[m])continue; int lo=m&((1<<p)-1), hi=m>>(p+1); q7[lo|(hi<<p)]^=1; }
    c+=nonproduct7(q7); keys[l-1]=lastkey; }
  return c; }
static int raddim(void){ unsigned long long v[8][4],b[8][4]; memset(v,0,sizeof v); int r=0;
  for(int k=0;k<nm;k++){ int m=mono[k]; if(!q[m])continue; for(int i=0;i<8;i++) if((m>>i)&1){ int c=m^(1<<i); v[i][c>>6]^=1ULL<<(c&63); } }
  for(int i=0;i<8;i++){ unsigned long long x[4]; memcpy(x,v[i],sizeof x);
    for(int j=0;j<r;j++){ int w=-1; unsigned long long bit=0; for(int t=0;t<4;t++) if(b[j][t]){ w=t; bit=b[j][t]&-b[j][t]; break; } if(x[w]&bit) for(int t=0;t<4;t++) x[t]^=b[j][t]; }
    int nz=0; for(int t=0;t<4;t++) if(x[t]) nz=1; if(nz){ memcpy(b[r],x,sizeof x); r++; } }
  return 8-r; }
static int cmpi(const void*a,const void*b){ return *(int*)a-*(int*)b; }
static void report(void){ cost(); int k2[255]; memcpy(k2,keys,sizeof k2); qsort(k2,255,sizeof(int),cmpi); printf("FP");
  for(int i=0;i<255;){ int j=i; while(j<255&&k2[j]==k2[i]) j++; printf(" %d:%d",k2[i],j-i); i=j; } printf(" | Q"); for(int k=0;k<nm;k++) if(q[mono[k]]) printf(" %d",mono[k]); printf("\n"); fflush(stdout); }
int main(int argc,char**argv){ for(int m=0;m<256;m++) if(__builtin_popcount(m)==4) mono[nm++]=m;
  if(argc>2 && strcmp(argv[1],"eval")==0){ memset(q,0,256); for(int a=2;a<argc;a++) q[atoi(argv[a])]=1; printf("%d\n",cost()); return 0; }
  if(argc>2 && strcmp(argv[1],"fp")==0){ memset(q,0,256); for(int a=2;a<argc;a++) q[atoi(argv[a])]=1; printf("cost %d rad %d ",cost(),raddim()); report(); return 0; }
  double tl=atof(argv[1]); srand(atoi(argv[2])); int want=atoi(argv[3]); clock_t t0=clock(); long restarts=0; int found=0;
  while((double)(clock()-t0)/CLOCKS_PER_SEC<tl){ restarts++; memset(q,0,256); double dens=(rand()%5+1)*0.06;
    for(int k=0;k<nm;k++) if(rand()<dens*RAND_MAX) q[mono[k]]=1;
    int pairs=0; for(int k=0;k<nm;k++){ int m=mono[k]; if(m<(255^m)&&q[m]&&q[255^m]) pairs++; }
    if((pairs&1)!=want){ int m; do{ m=mono[rand()%nm]; }while(q[m]&&q[255^m]); q[m]=1; q[255^m]=1; }
    int cur=cost()+1000*raddim();
    for(int step=0;step<60&&cur>0;step++){ int bm=-1,bc=cur,ties=0;
      for(int k=0;k<nm;k++){ int m=mono[k]; if(q[255^m]) continue; q[m]^=1; int c=cost()+1000*raddim(); q[m]^=1;
        if(c<bc){bc=c;bm=m;ties=1;} else if(c==bc&&bm>=0){ ties++; if(rand()%ties==0) bm=m; } }
      if(bm<0) break; q[bm]^=1; cur=bc; }
    if(cur==0){ found++; report(); } }
  printf("done restarts %ld found %d\n",restarts,found); return 0; }
