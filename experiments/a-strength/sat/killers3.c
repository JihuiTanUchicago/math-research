// generic: NV variables (<= 13). mode 0: count killers of T of dim K. mode 1 (NV = 10 only meaningful): list K with T mod K nonzero decomposable.
// T: C5 tensor on vars 0..9; if NV == 13 add x u v = vars 10,11,12.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#define W 128
typedef struct { uint64_t w[W]; } poly;
static int NV, NW;
static uint64_t M6[6]={0xAAAAAAAAAAAAAAAAULL,0xCCCCCCCCCCCCCCCCULL,0xF0F0F0F0F0F0F0F0ULL,0xFF00FF00FF00FF00ULL,0xFFFF0000FFFF0000ULL,0xFFFFFFFF00000000ULL};
static void mulvar(const poly*P,int b,poly*R){
  if(b<6){ int s=1<<b; for(int i=0;i<NW;i++) R->w[i]^=(P->w[i]&~M6[b])<<s; }
  else { int off=1<<(b-6); for(int i=0;i<NW;i++){ if(!((i>>(b-6))&1)) R->w[i+off]^=P->w[i]; } }
}
static void mullin(const poly*P,int l,poly*R){ memset(R,0,sizeof(uint64_t)*NW); for(int b=0;b<NV;b++) if((l>>b)&1) mulvar(P,b,R); }
static int iszero(const poly*P){ uint64_t x=0; for(int i=0;i<NW;i++) x|=P->w[i]; return x==0; }
static int K,mode,P0=-1,MODM=1,MODR=0; static long idx0=0; static long cnt=0,total=0; static int rows[6]; static FILE*out;
static int anndim(const poly*P){ // dim of { l : P*l = 0 }
  static poly v[13]; int r=0; poly tmp[13]; int n=0;
  for(int b=0;b<NV;b++){ memset(&v[b],0,sizeof(uint64_t)*NW); mulvar(P,b,&v[b]); }
  // rank of the NV vectors
  for(int b=0;b<NV;b++){ poly cur=v[b];
    for(int j=0;j<n;j++){ // reduce by tmp[j] using its lowest set bit
      int wi=-1; uint64_t bit=0; for(int i=0;i<NW;i++) if(tmp[j].w[i]){ wi=i; bit=tmp[j].w[i]&-tmp[j].w[i]; break; }
      if(cur.w[wi]&bit) for(int i=0;i<NW;i++) cur.w[i]^=tmp[j].w[i]; }
    if(!iszero(&cur)){ tmp[n++]=cur; r++; } }
  return NV-r; }
static void rec(int depth,int minpiv,int pivmask,const poly*P){
  if(depth==K){ total++;
    if(mode==0){ if(iszero(P)){ cnt++; if(out){ for(int i=0;i<K;i++) fprintf(out,"%d ",rows[i]); fprintf(out,"\n"); } } }
    else { if(!iszero(P) && anndim(P)==K+3){ cnt++; for(int i=0;i<K;i++) fprintf(out,"%d ",rows[i]); fprintf(out,"\n"); } }
    return; }
  for(int p=minpiv;p<NV;p++){ if(depth==0&&P0>=0&&p!=P0)continue; int freebits=((1<<p)-1)&~pivmask; int sub=0;
    for(;;){ int row=(1<<p)|sub; rows[depth]=row; if(depth==0){ long id=idx0++; if(id%MODM!=MODR){ if(sub==freebits)break; sub=(sub-freebits)&freebits; continue; } } poly R; mullin(P,row,&R); rec(depth+1,p+1,pivmask|(1<<p),&R);
      if(sub==freebits)break; sub=(sub-freebits)&freebits; } }
}
int main(int argc,char**argv){ NV=atoi(argv[1]); K=atoi(argv[2]); mode=atoi(argv[3]); out=argc>4?fopen(argv[4],"w"):NULL; NW=1<<(NV-6); if(argc>5){P0=atoi(argv[5]);MODM=atoi(argv[6]);MODR=atoi(argv[7]);}
  poly T; memset(&T,0,sizeof T);
  int e[5][2]={{0,1},{1,2},{2,3},{3,4},{4,0}}; for(int k=0;k<5;k++){ int m=(1<<e[k][0])|(1<<e[k][1])|(1<<(5+k)); T.w[m>>6]|=1ULL<<(m&63); }
  if(NV==13){ int m=(1<<10)|(1<<11)|(1<<12); T.w[m>>6]|=1ULL<<(m&63); }
  rec(0,0,0,&T); if(out)fclose(out); printf("NV=%d k=%d mode=%d subspaces %ld hits %ld\n",NV,K,mode,total,cnt); return 0; }
