// first order for 8-dim killers: kernel of Phi on the 28 products of 8 quadrics in 12 free variables.
// stdin per killer: 8 groups "n m1 .. mn" (12-bit masks). stdout: "dim nrank8" then, if env FO8LIST, the rank-8 codes (max FO8LIST of them).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define W 8
typedef struct { uint64_t w[W]; } bs;
static int fidx[4096]; static int IK[28], IL[28];
static inline int top(const bs*a){ for(int i=W-1;i>=0;i--) if(a->w[i]) return i*64+63-__builtin_clzll(a->w[i]); return -1; }
static inline void bx(bs*a,const bs*b){ for(int i=0;i<W;i++) a->w[i]^=b->w[i]; }
static int rank8(uint32_t code){
    int B[8]={0}; for(int i=0;i<28;i++) if(code>>i&1){ B[IK[i]]|=1<<IL[i]; B[IL[i]]|=1<<IK[i]; }
    int rk=0; for(int c=0;c<8;c++){ int pr=-1; for(int r=rk;r<8;r++) if(B[r]>>c&1){pr=r;break;} if(pr<0) continue; int t=B[pr];B[pr]=B[rk];B[rk]=t; for(int r=0;r<8;r++) if(r!=rk&&(B[r]>>c&1)) B[r]^=B[rk]; rk++; }
    return rk;
}
int main(){
    int nf=0; for(int m=0;m<4096;m++) if(__builtin_popcount(m)==4) fidx[m]=nf++;
    int t=0; for(int k=0;k<8;k++) for(int l=k+1;l<8;l++){ IK[t]=k; IL[t]=l; t++; }
    long maxlist=getenv("FO8LIST")?atol(getenv("FO8LIST")):0;
    static int C[8][70], nC[8];
    while(1){
        int ok=1;
        for(int k=0;k<8;k++){ if(scanf("%d",&nC[k])!=1){ok=0;break;} for(int i=0;i<nC[k];i++) if(scanf("%d",&C[k][i])!=1) return 1; }
        if(!ok) break;
        bs bv[28]; uint32_t bb[28]; int piv[28], nb=0; uint32_t nul[28]; int nn=0;
        for(int i=0;i<28;i++){ bs v; memset(&v,0,sizeof v); int k=IK[i],l=IL[i];
            for(int a=0;a<nC[k];a++) for(int b=0;b<nC[l];b++) if(!(C[k][a]&C[l][b])){ int f=fidx[C[k][a]|C[l][b]]; v.w[f>>6]^=1ull<<(f&63);}
            uint32_t comb=1u<<i; int h;
            while((h=top(&v))>=0){ int j; for(j=0;j<nb;j++) if(piv[j]==h) break; if(j<nb){ bx(&v,&bv[j]); comb^=bb[j]; } else { bv[nb]=v; bb[nb]=comb; piv[nb]=h; nb++; break; } }
            if(h<0) nul[nn++]=comb; }
        long cnt=0;
        if(nn>22){ printf("%d -1\n",nn); continue; }
        static uint32_t list[100000]; long nl=0;
        for(uint32_t m=1;m<(1u<<nn);m++){ uint32_t code=0; for(int j=0;j<nn;j++) if(m>>j&1) code^=nul[j]; if(rank8(code)==8){ if(nl<maxlist&&nl<100000) list[nl++]=code; cnt++; } }
        printf("%d %ld",nn,cnt); for(long i=0;i<nl;i++) printf(" %u",list[i]); printf("\n"); fflush(stdout);
    }
    return 0;
}
