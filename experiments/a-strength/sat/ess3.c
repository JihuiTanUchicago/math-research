// all k-dim subspaces L of F2^n (RREF): essential variables of T mod L; print those with a NONZERO cubic and <= maxess essential variables.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int n,k,nm,maxess; int mon[200][3]; long total=0,nk=0,nz=0; long hist[16];
int piv[16]; unsigned row[16];
static void test(void){
    unsigned sub[16]; int isp[16]={0};
    for(int i=0;i<k;i++){isp[piv[i]]=1; sub[piv[i]]=row[i]^(1u<<piv[i]);}
    for(int v=0;v<n;v++) if(!isp[v]) sub[v]=1u<<v;
    static uint64_t acc[16]; memset(acc,0,sizeof acc);
    for(int t=0;t<nm;t++){
        unsigned A=sub[mon[t][0]],B=sub[mon[t][1]],Cc=sub[mon[t][2]];
        for(int i=0;i<n;i++) if(A>>i&1) for(int j=0;j<n;j++) if((B>>j&1)&&j!=i) for(int l=0;l<n;l++) if((Cc>>l&1)&&l!=i&&l!=j){
            unsigned m=(1u<<i)|(1u<<j)|(1u<<l); acc[m>>6]^=1ull<<(m&63);}
    }
    total++;
    int any=0; for(int w=0;w<16;w++) if(acc[w]) any=1;
    if(!any){ nz++; return; }
    // derivatives: for each variable v a quadric = set of 2-subsets m\v ; rank over F2 (vectors of 1024 bits)
    uint64_t dv[10][16]; int nd=0; int ess=0; int pv[10];
    for(int v=0;v<n;v++){ uint64_t x[16]; memset(x,0,sizeof x);
        for(unsigned m=0;m<1024;m++) if((acc[m>>6]>>(m&63)&1)&&(m>>v&1)){ unsigned q=m&~(1u<<v); x[q>>6]^=1ull<<(q&63); }
        while(1){ int h=-1; for(int j=15;j>=0;j--) if(x[j]){ h=j*64+63-__builtin_clzll(x[j]); break; } if(h<0) break;
            int j; for(j=0;j<nd;j++) if(pv[j]==h) break; if(j<nd){ for(int q=0;q<16;q++) x[q]^=dv[j][q]; } else { memcpy(dv[nd],x,sizeof x); pv[nd]=h; nd++; ess++; break; } } }
    hist[ess]++;
    if(ess<=maxess){ nk++; for(int i=0;i<k;i++) printf("%u ",row[i]); printf("\n"); }
}
static void fill(int i){
    if(i==k){test();return;}
    int fr[16],nf=0;
    for(int j=piv[i]+1;j<n;j++){int isp=0; for(int q=0;q<k;q++) if(piv[q]==j) isp=1; if(!isp) fr[nf++]=j;}
    for(unsigned s=0;s<(1u<<nf);s++){ unsigned r=1u<<piv[i]; for(int b=0;b<nf;b++) if(s>>b&1) r|=1u<<fr[b]; row[i]=r; fill(i+1);}
}
static void choose(int i,int start){ if(i==k){fill(0);return;} for(int p=start;p<n;p++){piv[i]=p; choose(i+1,p+1);} }
int main(int argc,char**argv){
    n=atoi(argv[1]);k=atoi(argv[2]);maxess=atoi(argv[3]);nm=argc-4;
    for(int t=0;t<nm;t++){unsigned m=atoi(argv[4+t]);int c=0;for(int j=0;j<n;j++) if(m>>j&1) mon[t][c++]=j;}
    choose(0,0); fprintf(stderr,"subspaces %ld killers %ld printed %ld hist",total,nz,nk); for(int i=0;i<16;i++) if(hist[i]) fprintf(stderr," %d:%ld",i,hist[i]); fprintf(stderr,"\n"); return 0;
}
