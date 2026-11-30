// does a quartic P (squarefree, 7 vars, 35-bit mask over 4-subsets) factor as a1*a2, a_i quadrics (21-bit masks)? exhaustive over a1.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int qm[21], fm[35], fidx[128]; uint64_t tab[21][21];
int main(int argc,char**argv){
    uint64_t P=strtoull(argv[1],0,10); int nq=0,nf=0;
    for(int m=0;m<128;m++){int c=__builtin_popcount(m); if(c==2) qm[nq++]=m; if(c==4){fidx[m]=nf; fm[nf++]=m;}}
    for(int i=0;i<21;i++) for(int j=0;j<21;j++) tab[i][j]=(qm[i]&qm[j])?0:(1ull<<fidx[qm[i]|qm[j]]);
    uint64_t col[21]={0}; long found=0; unsigned a1=0, ex1=0; uint64_t exb[35];
    for(unsigned g=1;g<(1u<<21);g++){
        int b=__builtin_ctz(g); a1^=1u<<b;
        for(int j=0;j<21;j++) col[j]^=tab[b][j];
        uint64_t basis[35]; for(int i=0;i<35;i++) basis[i]=0;
        for(int j=0;j<21;j++){ uint64_t v=col[j]; while(v){int h=63-__builtin_clzll(v); if(basis[h]) v^=basis[h]; else {basis[h]=v;break;}} }
        uint64_t v=P; while(v){int h=63-__builtin_clzll(v); if(basis[h]) v^=basis[h]; else break;}
        if(!v){ if(!found) ex1=a1; found++; }
    }
    printf("%ld %u\n",found,ex1); return 0;
}
