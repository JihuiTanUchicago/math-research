// first-order test for 7-dim killers, 13 free variables. stdin: per killer one line: 7 groups "n m1 .. mn" (m = 13-bit mask of a quadratic monomial)
// stdout per killer: maxdim nflag  (maxdim = max over u of dim of B-solution space modulo u^D; nflag = number of u with dim >= 3)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define W 12
typedef struct { uint64_t w[W]; } bs;
static int fidx[8192], qmask[78], nq=0;
static int IK[21], IL[21];
static inline int top(const bs*a){ for(int i=W-1;i>=0;i--) if(a->w[i]) return i*64+63-__builtin_clzll(a->w[i]); return -1; }
static inline void bx(bs*a,const bs*b){ for(int i=0;i<W;i++) a->w[i]^=b->w[i]; }
static uint32_t canon(int u,uint32_t code){
    int B[7]={0}; for(int i=0;i<21;i++) if(code>>i&1){ B[IK[i]]|=1<<IL[i]; B[IL[i]]|=1<<IK[i]; }
    int p=__builtin_ctz(u);
    for(int l=0;l<7;l++) if(l!=p && (B[p]>>l&1)) for(int k=0;k<7;k++) if((u>>k&1)&&k!=l){ B[k]^=1<<l; B[l]^=1<<k; }
    uint32_t c=0; for(int i=0;i<21;i++) if(B[IK[i]]>>IL[i]&1) c|=1u<<i; return c;
}
int main(){
    int nf=0; for(int m=0;m<8192;m++){ int c=__builtin_popcount(m); if(c==4) fidx[m]=nf++; if(c==2) qmask[nq++]=m; }
    int t=0; for(int k=0;k<7;k++) for(int l=k+1;l<7;l++){ IK[t]=k; IL[t]=l; t++; }
    static int C[7][80], nC[7]; static bs CC[21], Cq[7][78];
    while(1){
        int ok=1;
        for(int k=0;k<7;k++){ if(scanf("%d",&nC[k])!=1){ok=0;break;} for(int i=0;i<nC[k];i++) scanf("%d",&C[k][i]); }
        if(!ok) break;
        for(int i=0;i<21;i++){ memset(&CC[i],0,sizeof(bs)); int k=IK[i],l=IL[i];
            for(int a=0;a<nC[k];a++) for(int b=0;b<nC[l];b++) if(!(C[k][a]&C[l][b])){ int f=fidx[C[k][a]|C[l][b]]; CC[i].w[f>>6]^=1ull<<(f&63);} }
        for(int k=0;k<7;k++) for(int q=0;q<78;q++){ memset(&Cq[k][q],0,sizeof(bs));
            for(int a=0;a<nC[k];a++) if(!(C[k][a]&qmask[q])){ int f=fidx[C[k][a]|qmask[q]]; Cq[k][q].w[f>>6]^=1ull<<(f&63);} }
        static bs bv[800]; static uint32_t bb[800]; static int piv[800]; int nb=0; uint32_t null1[21]; int nn1=0;
        static int pos[800];
        for(int i=0;i<720;i++) pos[i]=-1;
        for(int i=0;i<21;i++){ bs v=CC[i]; uint32_t c=1u<<i; int h;
            while((h=top(&v))>=0){ if(pos[h]>=0){ bx(&v,&bv[pos[h]]); c^=bb[pos[h]]; } else { pos[h]=nb; bv[nb]=v; bb[nb]=c; piv[nb]=h; nb++; break; } }
            if(h<0) null1[nn1++]=c; }
        int nb1=nb, maxdim=0, nflag=0;
        for(int u=1;u<128;u++){
            for(int i=nb1;i<nb;i++) pos[piv[i]]=-1; nb=nb1;
            uint32_t red[21]; int nr=0; int rp[21];
            #define ADDN(c0) { uint32_t zz=canon(u,c0); for(int j=0;j<nr;j++) if(zz>>rp[j]&1) zz^=red[j]; if(zz){ rp[nr]=31-__builtin_clz(zz); red[nr]=zz; nr++; } }
            for(int i=0;i<nn1;i++) ADDN(null1[i]);
            for(int q=0;q<78;q++){ bs v; memset(&v,0,sizeof v); for(int k=0;k<7;k++) if(u>>k&1) bx(&v,&Cq[k][q]); uint32_t c=0; int h;
                while((h=top(&v))>=0){ if(pos[h]>=0){ bx(&v,&bv[pos[h]]); c^=bb[pos[h]]; } else { pos[h]=nb; bv[nb]=v; bb[nb]=c; piv[nb]=h; nb++; break; } }
                if(h<0 && c) ADDN(c); }
            if(getenv("FO7DBG")) printf("u %d dim %d\n",u,nr);
            if(nr>maxdim) maxdim=nr;
            if(nr>=3 && nr<=16){ for(uint32_t m=1;m<(1u<<nr);m++){ uint32_t code=0; for(int j=0;j<nr;j++) if(m>>j&1) code^=red[j];
                int B[7]={0}; for(int i=0;i<21;i++) if(code>>i&1){ B[IK[i]]|=1<<IL[i]; B[IL[i]]|=1<<IK[i]; }
                int rk=0; for(int c2=0;c2<7;c2++){ int pr=-1; for(int r2=rk;r2<7;r2++) if(B[r2]>>c2&1){pr=r2;break;} if(pr<0) continue; int tmp=B[pr];B[pr]=B[rk];B[rk]=tmp; for(int r2=0;r2<7;r2++) if(r2!=rk&&(B[r2]>>c2&1)) B[r2]^=B[rk]; rk++; }
                if(rk==6) nflag++; } }
            else if(nr>16) nflag+=1000000;
        }
        for(int i=nb1;i<nb;i++) pos[piv[i]]=-1;
        printf("%d %d\n",maxdim,nflag); fflush(stdout);
    }
    return 0;
}
