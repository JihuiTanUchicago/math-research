// 9 variables: search quartics with gamma_2 = 0 whose codimension-2 restrictions (7 variables) are all products.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define NV 9
static int mono[126], nm=0; static unsigned char q[512];
static int sp[43435][2], nsp=0;
static int rank7(int*rows){ int piv[7],r=0; for(int i=0;i<7;i++){ int x=rows[i]; int ch=1; while(x&&ch){ ch=0; for(int j=0;j<r;j++){ int h=31-__builtin_clz(piv[j]); if((x>>h)&1){x^=piv[j];ch=1;} } } if(x)piv[r++]=x; } return r; }
static int nonproduct7(unsigned char*qq7){ int co[7][7]; memset(co,0,sizeof co); int any=0;
  for(int m=0;m<128;m++){ if(!qq7[m])continue; any=1; int w=127^m; int id[3],c=0; for(int k=0;k<7;k++) if((w>>k)&1) id[c++]=k;
    int P[3][3]={{id[0],id[1],id[2]},{id[1],id[0],id[2]},{id[2],id[0],id[1]}};
    for(int t=0;t<3;t++){ co[P[t][0]][P[t][1]]^=1<<P[t][2]; co[P[t][0]][P[t][2]]^=1<<P[t][1]; } }
  if(!any) return 0; int cnt[4]={0,0,0,0};
  for(int v=1;v<128;v++){ int rows[7]={0,0,0,0,0,0,0}; for(int i=0;i<7;i++) if((v>>i)&1) for(int a=0;a<7;a++) rows[a]^=co[i][a]; cnt[rank7(rows)/2]++; }
  if(cnt[0]==0&&cnt[1]==0&&cnt[2]==63) return 1; if(cnt[0]==0&&cnt[1]==7&&cnt[2]==56) return 1;
  if(cnt[0]==1&&cnt[1]==0) return 1; if(cnt[0]==1&&cnt[1]==28) return 1; return 0; }
static void subst(unsigned char*in,unsigned char*out,int l){ int p=31-__builtin_clz(l), r=l^(1<<p); memset(out,0,512);
  for(int m=0;m<512;m++){ if(!in[m])continue; if(!((m>>p)&1)) out[m]^=1; else { int base=m^(1<<p); int rr=r&~base; while(rr){ int b=rr&-rr; rr^=b; out[base|b]^=1; } } } }
static int restr_nonprod(int s){ unsigned char a[512],b[512]; subst(q,a,sp[s][0]); subst(a,b,sp[s][1]);
  int p1=31-__builtin_clz(sp[s][0]), p2=31-__builtin_clz(sp[s][1]); unsigned char q7[128]; memset(q7,0,128);
  for(int m=0;m<512;m++){ if(!b[m])continue; int x=m; // delete bit p1 then p2 (p1>p2)
    x=(x&((1<<p1)-1))|((x>>(p1+1))<<p1); x=(x&((1<<p2)-1))|((x>>(p2+1))<<p2); q7[x]^=1; }
  return nonproduct7(q7); }
static int g2odd(void){ int c=0; for(int i=0;i<NV;i++){ int full=511^(1<<i), par=0; for(int k=0;k<nm;k++){ int m=mono[k]; if(!q[m]||(m&~full)) continue; int mc=full^m; if(m<mc&&q[mc]) par^=1; } c+=par; } return c; }
static int raddim(void){ unsigned long long v[9][8]; memset(v,0,sizeof v);
  for(int k=0;k<nm;k++){ int m=mono[k]; if(!q[m])continue; for(int i=0;i<NV;i++) if((m>>i)&1){ int c=m^(1<<i); v[i][c>>6]^=1ULL<<(c&63); } }
  int r=0; unsigned long long b[9][8]; 
  for(int i=0;i<NV;i++){ unsigned long long x[8]; memcpy(x,v[i],sizeof x);
    for(int j=0;j<r;j++){ int w=-1; unsigned long long bit=0; for(int t=0;t<8;t++) if(b[j][t]){ w=t; bit=b[j][t]&-b[j][t]; break; } if(x[w]&bit) for(int t=0;t<8;t++) x[t]^=b[j][t]; }
    int nz=0; for(int t=0;t<8;t++) if(x[t]) nz=1; if(nz){ memcpy(b[r],x,sizeof x); r++; } }
  return NV-r; }
static int samp[2000], ns;
static int cost_s(void){ int c=1000*g2odd()+1000*raddim(); for(int i=0;i<ns;i++) c+=restr_nonprod(samp[i]); return c; }
static int cost_full(void){ int c=0; for(int s=0;s<nsp;s++) c+=restr_nonprod(s); return c; }
int main(int argc,char**argv){ for(int m=0;m<512;m++) if(__builtin_popcount(m)==4) mono[nm++]=m;
  for(int p1=1;p1<NV;p1++) for(int p2=0;p2<p1;p2++){ int f1=((1<<p1)-1)&~(1<<p2), f2=(1<<p2)-1; int a=0; for(;;){ int b=0; for(;;){ sp[nsp][0]=(1<<p1)|a; sp[nsp][1]=(1<<p2)|b; nsp++; if(b==f2)break; b=(b-f2)&f2; } if(a==f1)break; a=(a-f1)&f1; } }
  if(strcmp(argv[1],"eval")==0){ memset(q,0,512); for(int a=2;a<argc;a++) q[atoi(argv[a])]=1; printf("subspaces %d g2odd %d raddim %d full cost %d\n",nsp,g2odd(),raddim(),cost_full()); return 0; }
  double tl=atof(argv[1]); srand(atoi(argv[2])); ns=atoi(argv[3]); clock_t t0=clock(); long restarts=0; int found=0;
  while((double)(clock()-t0)/CLOCKS_PER_SEC<tl){ restarts++; memset(q,0,512); double dens=(rand()%5+2)*0.05;
    for(int k=0;k<nm;k++) if(rand()<dens*RAND_MAX) q[mono[k]]=1;
    for(int i=0;i<ns;i++) samp[i]=rand()%nsp;
    int cur=cost_s();
    for(int step=0;step<80&&cur>0;step++){ int bm=-1,bc=cur; int start=rand()%nm;
      for(int kk=0;kk<nm;kk++){ int m=mono[(start+kk)%nm]; q[m]^=1; int c=cost_s(); q[m]^=1; if(c<bc){bc=c;bm=m; if(kk>30) break;} }
      if(bm<0) break; q[bm]^=1; cur=bc; }
    if(cur==0){ int fc=cost_full(); int cnt=0; for(int k=0;k<nm;k++) cnt+=q[mono[k]];
      if(fc==0&&cnt>0){ found++; printf("ZERO %d:",cnt); for(int k=0;k<nm;k++) if(q[mono[k]]) printf(" %d",mono[k]); printf("\n"); fflush(stdout); } } }
  printf("done restarts %ld found %d\n",restarts,found); return 0; }
