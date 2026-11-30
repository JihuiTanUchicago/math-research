// dim-8 killers: first order (kernel of Phi, rank-8 elements) + joint second-order symmetric syzygy test.
// stdin per killer: 8 groups "n m1..mn" (12-bit quadratic monomial masks), then "nt" and nt triples "k l v" (k<l K-indices, v free variable index).
// stdout: "kdim zdim nclasses nrank8classes npass firstpasscode"   (classes = kernel elements modulo those with all D_k = 0)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#ifndef NK
#define NK 8
#endif
#ifndef NF
#define NF 12
#endif
#define NP (NK*(NK-1)/2)
#define FS (1<<NF)
#define W 8
#define CW 4
#define V (NK*CW)
#define NQ (NF*(NF-1)/2)
#define QW 2
typedef struct { uint64_t w[W]; } bs;
typedef struct { uint64_t w[V]; } vec;
static int fidx[FS], qidx[FS], cidx[FS], qmask[NQ], IK[NP], IL[NP], tabc[NQ][NF];
static inline int top(const bs*a){ for(int i=W-1;i>=0;i--) if(a->w[i]) return i*64+63-__builtin_clzll(a->w[i]); return -1; }
static inline void bx(bs*a,const bs*b){ for(int i=0;i<W;i++) a->w[i]^=b->w[i]; }
static inline int vtop(const vec*a){ for(int i=V-1;i>=0;i--) if(a->w[i]) return i*64+63-__builtin_clzll(a->w[i]); return -1; }
static void code2B(uint32_t code,int*B){ for(int i=0;i<NK;i++) B[i]=0; for(int i=0;i<NP;i++) if(code>>i&1){ B[IK[i]]|=1<<IL[i]; B[IL[i]]|=1<<IK[i]; } }
static int rank8(uint32_t code){
    int B[NK]; code2B(code,B);
    int rk=0; for(int c=0;c<NK;c++){ int pr=-1; for(int r=rk;r<NK;r++) if(B[r]>>c&1){pr=r;break;} if(pr<0) continue; int t=B[pr];B[pr]=B[rk];B[rk]=t; for(int r=0;r<NK;r++) if(r!=rk&&(B[r]>>c&1)) B[r]^=B[rk]; rk++; }
    return rk;
}
static uint64_t Cq[NK][2]; static int T2[800][3], nt;
static void Dof(uint32_t code,uint64_t D[NK][2]){ int B[NK]; code2B(code,B); for(int k=0;k<NK;k++){ D[k][0]=D[k][1]=0; for(int a=0;a<NK;a++) if(B[a]>>k&1){ D[k][0]^=Cq[a][0]; D[k][1]^=Cq[a][1]; } } }
static int second(uint32_t code){
    uint64_t D[NK][2]; Dof(code,D);
    static uint64_t MD[NK][NF][4];
    for(int k=0;k<NK;k++) for(int m=0;m<NF;m++){ uint64_t*x=MD[k][m]; x[0]=x[1]=x[2]=x[3]=0;
        for(int q=0;q<NQ;q++) if(D[k][q>>6]>>(q&63)&1){ int c=tabc[q][m]; if(c>=0) x[c>>6]^=1ull<<(c&63); } }
    static vec bv[NK*(NK+1)/2*NF+8]; static int pos[V*64]; int nb=0; static int used[NK*(NK+1)/2*NF+8];
    for(int k=0;k<NK;k++) for(int l=k;l<NK;l++) for(int m=0;m<NF;m++){
        vec v; memset(&v,0,sizeof v);
        if(k==l){ for(int i=0;i<4;i++) v.w[4*k+i]^=MD[k][m][i]; }
        else { for(int i=0;i<4;i++){ v.w[4*l+i]^=MD[k][m][i]; v.w[4*k+i]^=MD[l][m][i]; } }
        int h; while((h=vtop(&v))>=0){ int p=pos[h]; if(p>0){ for(int i=0;i<V;i++) v.w[i]^=bv[p-1].w[i]; } else { bv[nb]=v; pos[h]=nb+1; used[nb]=h; nb++; break; } }
    }
    vec t; memset(&t,0,sizeof t);
    for(int i=0;i<nt;i++){ int k=T2[i][0],l=T2[i][1],m=T2[i][2]; for(int j=0;j<4;j++) t.w[4*l+j]^=MD[k][m][j]; }
    int h, ok=1; while((h=vtop(&t))>=0){ int p=pos[h]; if(p>0){ for(int i=0;i<V;i++) t.w[i]^=bv[p-1].w[i]; } else { ok=0; break; } }
    for(int i=0;i<nb;i++) pos[used[i]]=0;
    return ok;
}
int main(){
    int nf=0,nq=0,nc=0; for(int m=0;m<FS;m++){ int c=__builtin_popcount(m); if(c==4) fidx[m]=nf++; if(c==2){ qidx[m]=nq; qmask[nq++]=m; } if(c==3) cidx[m]=nc++; }
    for(int q=0;q<NQ;q++) for(int m=0;m<NF;m++) tabc[q][m]=(qmask[q]>>m&1)?-1:cidx[qmask[q]|(1<<m)];
    int t=0; for(int k=0;k<NK;k++) for(int l=k+1;l<NK;l++){ IK[t]=k; IL[t]=l; t++; }
    static int C[NK][NQ+4], nC[NK];
    while(1){
        int ok=1;
        for(int k=0;k<NK;k++){ if(scanf("%d",&nC[k])!=1){ok=0;break;} for(int i=0;i<nC[k];i++) if(scanf("%d",&C[k][i])!=1) return 1; }
        if(!ok) break;
        if(scanf("%d",&nt)!=1) return 1; for(int i=0;i<nt;i++) if(scanf("%d %d %d",&T2[i][0],&T2[i][1],&T2[i][2])!=3) return 1;
        for(int k=0;k<NK;k++){ Cq[k][0]=Cq[k][1]=0; for(int i=0;i<nC[k];i++){ int q=qidx[C[k][i]]; Cq[k][q>>6]^=1ull<<(q&63); } }
        bs bv[NP]; uint32_t bb[NP]; int piv[NP], nb=0; uint32_t nul[NP]; int nn=0;
        for(int i=0;i<NP;i++){ bs v; memset(&v,0,sizeof v); int k=IK[i],l=IL[i];
            for(int a=0;a<nC[k];a++) for(int b=0;b<nC[l];b++) if(!(C[k][a]&C[l][b])){ int f=fidx[C[k][a]|C[l][b]]; v.w[f>>6]^=1ull<<(f&63);}
            uint32_t comb=1u<<i; int h;
            while((h=top(&v))>=0){ int j; for(j=0;j<nb;j++) if(piv[j]==h) break; if(j<nb){ bx(&v,&bv[j]); comb^=bb[j]; } else { bv[nb]=v; bb[nb]=comb; piv[nb]=h; nb++; break; } }
            if(h<0) nul[nn++]=comb; }
        // split kernel into Z (all D = 0) and a complement: eliminate D-tuples (16 words) of the null basis
        uint64_t dv[NP][2*NK]; uint32_t dc[NP]; int dp[NP], nd=0; uint32_t Z[NP]; int nz=0; uint32_t comp[NP]; int ncomp=0;
        for(int i=0;i<nn;i++){ uint64_t D[NK][2]; Dof(nul[i],D); uint64_t x[2*NK]; for(int k=0;k<NK;k++){ x[2*k]=D[k][0]; x[2*k+1]=D[k][1]; } uint32_t cc=nul[i];
            while(1){ int h=-1; for(int j=2*NK-1;j>=0;j--) if(x[j]){ h=j*64+63-__builtin_clzll(x[j]); break; } if(h<0){ Z[nz++]=cc; break; }
                int j; for(j=0;j<nd;j++) if(dp[j]==h) break; if(j<nd){ for(int q=0;q<2*NK;q++) x[q]^=dv[j][q]; cc^=dc[j]; } else { memcpy(dv[nd],x,sizeof x); dc[nd]=cc; dp[nd]=h; nd++; comp[ncomp++]=nul[i]; break; } } }
        if(ncomp>24||nz>12){ printf("%d %d -1 -1 -1 0\n",nn,nz); fflush(stdout); continue; }
        long ncls=0,nr=0,np=0; uint32_t first=0; static uint32_t allc[200000]; long nall=0; int all=getenv("SO8ALL")!=NULL;
        for(uint32_t m=1;m<(1u<<ncomp);m++){ uint32_t code=0; for(int j=0;j<ncomp;j++) if(m>>j&1) code^=comp[j]; ncls++;
            int good=0; uint32_t gc=0; for(uint32_t z=0;z<(1u<<nz);z++){ uint32_t c2=code; for(int j=0;j<nz;j++) if(z>>j&1) c2^=Z[j]; if(rank8(c2)==NK){ good=1; gc=c2; break; } }
            if(!good) continue; nr++;
            if(second(gc)){ if(!np) first=gc; np++;
                if(all && nall<200000){ for(uint32_t z=0;z<(1u<<nz);z++){ uint32_t c2=code; for(int j=0;j<nz;j++) if(z>>j&1) c2^=Z[j]; if(rank8(c2)==NK && nall<200000) allc[nall++]=c2; } } } }
        printf("%d %d %ld %ld %ld %u",nn,nz,ncls,nr,np,first); for(long i=0;i<nall;i++) printf(" %u",allc[i]); printf("\n"); fflush(stdout);
    }
    return 0;
}
