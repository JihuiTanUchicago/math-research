// independent killer enumeration: RREF subspaces of F2^n, test C mod K == 0 by substitution. usage: kind n k m1 m2 ...
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int n,k,nm,PM=1,PR=0; long cnt0=0; int mon[200][3]; long total=0,nk=0;
int piv[16]; unsigned row[16];
static void test(void){
    unsigned sub[16]; int isp[16]={0};
    for(int i=0;i<k;i++){isp[piv[i]]=1; sub[piv[i]]=row[i]^(1u<<piv[i]);}
    for(int v=0;v<n;v++) if(!isp[v]) sub[v]=1u<<v;
    static uint64_t acc[128]; memset(acc,0,sizeof acc);
    for(int t=0;t<nm;t++){
        unsigned A=sub[mon[t][0]],B=sub[mon[t][1]],Cc=sub[mon[t][2]];
        for(int i=0;i<n;i++) if(A>>i&1) for(int j=0;j<n;j++) if((B>>j&1)&&j!=i) for(int l=0;l<n;l++) if((Cc>>l&1)&&l!=i&&l!=j){
            unsigned m=(1u<<i)|(1u<<j)|(1u<<l); acc[m>>6]^=1ull<<(m&63);}
    }
    total++;
    for(int w=0;w<128;w++) if(acc[w]) return;
    nk++; for(int i=0;i<k;i++) printf("%u ",row[i]); printf("\n");
}
static void fill(int i){ // choose free entries of row i
    if(i==k){test();return;}
    int fr[16],nf=0;
    for(int j=piv[i]+1;j<n;j++){int isp=0; for(int q=0;q<k;q++) if(piv[q]==j) isp=1; if(!isp) fr[nf++]=j;}
    for(unsigned s=0;s<(1u<<nf);s++){ unsigned r=1u<<piv[i]; for(int b=0;b<nf;b++) if(s>>b&1) r|=1u<<fr[b]; row[i]=r; if(i==0){ if((cnt0++)%PM!=PR) continue; } fill(i+1);}
}
static void choose(int i,int start){
    if(i==k){fill(0);return;}
    for(int p=start;p<n;p++){piv[i]=p; choose(i+1,p+1);}
}
int main(int argc,char**argv){
    n=atoi(argv[1]);k=atoi(argv[2]);PM=atoi(argv[3]);PR=atoi(argv[4]);argv+=2;argc-=2;nm=argc-3;
    for(int t=0;t<nm;t++){unsigned m=atoi(argv[3+t]);int c=0;for(int j=0;j<n;j++) if(m>>j&1) mon[t][c++]=j;}
    choose(0,0); fprintf(stderr,"subspaces %ld killers %ld\n",total,nk); return 0;
}
