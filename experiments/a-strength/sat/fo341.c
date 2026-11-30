// non-split (3,4,1): for all (side-1 entry, side-2 entry): kernel of Phi on the 21 products of 7 quadrics (12 free variables), rank-6 element?
// usage: fo341 side1.txt side2.txt shard nshards ; files: first line N, then N lines with q groups "n m1..mn" (q = 3 resp. 4), masks already 12-bit.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define W 8
typedef struct { uint64_t w[W]; } bs;
static int fidx[4096], IK[21], IL[21];
typedef struct { int n[4]; int m[4][40]; } ent;
static inline int top(const bs*a){ for(int i=W-1;i>=0;i--) if(a->w[i]) return i*64+63-__builtin_clzll(a->w[i]); return -1; }
static int rank7(uint32_t code){
    int B[7]={0}; for(int i=0;i<21;i++) if(code>>i&1){ B[IK[i]]|=1<<IL[i]; B[IL[i]]|=1<<IK[i]; }
    int rk=0; for(int c=0;c<7;c++){ int pr=-1; for(int r=rk;r<7;r++) if(B[r]>>c&1){pr=r;break;} if(pr<0) continue; int t=B[pr];B[pr]=B[rk];B[rk]=t; for(int r=0;r<7;r++) if(r!=rk&&(B[r]>>c&1)) B[r]^=B[rk]; rk++; }
    return rk;
}
static ent* load(const char*fn,int q,int*N){ FILE*f=fopen(fn,"r"); if(!f||fscanf(f,"%d",N)!=1) exit(1); ent*e=calloc(*N,sizeof(ent));
    for(int i=0;i<*N;i++) for(int k=0;k<q;k++){ if(fscanf(f,"%d",&e[i].n[k])!=1) exit(2); for(int j=0;j<e[i].n[k];j++) if(fscanf(f,"%d",&e[i].m[k][j])!=1) exit(3); } fclose(f); return e; }
int main(int argc,char**argv){
    int nf=0; for(int m=0;m<4096;m++) if(__builtin_popcount(m)==4) fidx[m]=nf++;
    int t=0; for(int k=0;k<7;k++) for(int l=k+1;l<7;l++){ IK[t]=k; IL[t]=l; t++; }
    int N1,N2; ent*A=load(argv[1],3,&N1); ent*B=load(argv[2],4,&N2); int sh=atoi(argv[3]), ns=atoi(argv[4]);
    long hist[22]={0}, hits=0, total=0, big=0;
    for(int a=sh;a<N1;a+=ns) for(int b=0;b<N2;b++){
        int *Q[7], nQ[7]; for(int k=0;k<3;k++){ Q[k]=A[a].m[k]; nQ[k]=A[a].n[k]; } for(int k=0;k<4;k++){ Q[3+k]=B[b].m[k]; nQ[3+k]=B[b].n[k]; }
        bs bv[21]; uint32_t bb[21]; int piv[21], nb=0; uint32_t nul[21]; int nn=0;
        for(int i=0;i<21;i++){ bs v; memset(&v,0,sizeof v); int k=IK[i],l=IL[i];
            for(int x=0;x<nQ[k];x++) for(int y=0;y<nQ[l];y++) if(!(Q[k][x]&Q[l][y])){ int f=fidx[Q[k][x]|Q[l][y]]; v.w[f>>6]^=1ull<<(f&63);}
            uint32_t comb=1u<<i; int h;
            while((h=top(&v))>=0){ int j; for(j=0;j<nb;j++) if(piv[j]==h) break; if(j<nb){ for(int w=0;w<W;w++) v.w[w]^=bv[j].w[w]; comb^=bb[j]; } else { bv[nb]=v; bb[nb]=comb; piv[nb]=h; nb++; break; } }
            if(h<0) nul[nn++]=comb; }
        total++; hist[nn]++;
        if(nn<3) continue;
        if(nn>20){ big++; printf("BIG %d %d %d\n",a,b,nn); continue; }
        int good=0; for(uint32_t m=1;m<(1u<<nn)&&!good;m++){ uint32_t code=0; for(int j=0;j<nn;j++) if(m>>j&1) code^=nul[j]; if(rank7(code)==6) good=1; }
        if(good){ hits++; printf("HIT %d %d %d\n",a,b,nn); }
    }
    printf("TOTAL %ld HITS %ld BIG %ld HIST",total,hits,big); for(int i=0;i<22;i++) if(hist[i]) printf(" %d:%ld",i,hist[i]); printf("\n");
    return 0;
}
