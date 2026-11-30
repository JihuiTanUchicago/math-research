// enumerate all k-dim subspaces of F2^10 (reduced echelon, pivot = highest bit) and list those K with T_C5 in the ideal of K,
// tested as T * k1 * ... * kk == 0 in the exterior algebra (bitset over the 1024 square-free monomials).
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef struct { uint64_t w[16]; } poly;
static uint64_t M6[6]={0xAAAAAAAAAAAAAAAAULL,0xCCCCCCCCCCCCCCCCULL,0xF0F0F0F0F0F0F0F0ULL,0xFF00FF00FF00FF00ULL,0xFFFF0000FFFF0000ULL,0xFFFFFFFF00000000ULL};
static void mulvar(const poly*P,int b,poly*R){ // R ^= P * x_b
  if(b<6){ int s=1<<b; for(int i=0;i<16;i++) R->w[i]^=(P->w[i]&~M6[b])<<s; }
  else { int off=1<<(b-6); for(int i=0;i<16;i++){ if(!((i>>(b-6))&1)) R->w[i+off]^=P->w[i]; } }
}
static void mullin(const poly*P,int l,poly*R){ memset(R,0,sizeof(poly)); for(int b=0;b<10;b++) if((l>>b)&1) mulvar(P,b,R); }
static int iszero(const poly*P){ uint64_t x=0; for(int i=0;i<16;i++) x|=P->w[i]; return x==0; }
static int K; static long cnt=0,total=0; static int rows[6]; static FILE*out;
static void rec(int depth,int minpiv,int pivmask,const poly*P){
  if(depth==K){ total++; if(iszero(P)){ cnt++; for(int i=0;i<K;i++) fprintf(out,"%d ",rows[i]); fprintf(out,"\n"); } return; }
  if(iszero(P)){ /* every extension is a killer */ }
  for(int p=minpiv;p<10;p++){ int freebits=((1<<p)-1)&~pivmask; // enumerate subsets of freebits
    int sub=0; for(;;){ int row=(1<<p)|sub; rows[depth]=row; poly R; mullin(P,row,&R); rec(depth+1,p+1,pivmask|(1<<p),&R);
      if(sub==freebits)break; sub=(sub-freebits)&freebits; } }
}
int main(int argc,char**argv){ K=atoi(argv[1]); out=fopen(argv[2],"w"); poly T; memset(&T,0,sizeof T);
  int e[5][2]={{0,1},{1,2},{2,3},{3,4},{4,0}}; for(int k=0;k<5;k++){ int m=(1<<e[k][0])|(1<<e[k][1])|(1<<(5+k)); T.w[m>>6]|=1ULL<<(m&63); }
  rec(0,0,0,&T); fclose(out); printf("k=%d subspaces %ld killers %ld\n",K,total,cnt); return 0; }
