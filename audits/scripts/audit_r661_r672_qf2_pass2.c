/* Audit run 326 (pass 2 of rounds 661 to 672). Exact decision of Q(T) >= r over F_2
   for a 3-tensor given by its support (all coefficients 1), written from the definition:
   T >= <r> iff there are linear maps A: F^na -> F^r, B: F^nb -> F^r, C: F^nc -> F^r with
   (A x B x C) T = <r>.  For fixed A, B the c-slices M_c = sum_{(a,b,c) in Z} A e_a (B e_b)^T
   are r x r matrices, and C exists iff every E_kk lies in span{M_c}.  Enumerates all A, B.
   Input (stdin), one tensor per record:  na nb nc r m  then m triples a b c.
   Output: one line per record: 1 if Q >= r, else 0.   Limit: r*(na+nb) <= 30.
   Build: gcc -O2 -o qf2 audit_r661_r672_qf2_pass2.c */
#include <stdio.h>
#include <string.h>
int main(void){
  int na,nb,nc,r,m;
  while(scanf("%d %d %d %d %d",&na,&nb,&nc,&r,&m)==5){
    int ca[64],cb[64],cc[64];
    for(int i=0;i<m;i++) scanf("%d %d %d",&ca[i],&cb[i],&cc[i]);
    if(r*(na+nb)>30||r>4){printf("-1\n");continue;}
    unsigned outer[16][16];
    for(int u=0;u<(1<<r);u++)for(int v=0;v<(1<<r);v++){
      unsigned x=0; for(int i=0;i<r;i++) if(u>>i&1) x|=(unsigned)v<<(i*r); outer[u][v]=x; }
    unsigned tgt[4]; for(int k=0;k<r;k++) tgt[k]=1u<<(k*r+k);
    unsigned long long NA=1ULL<<(r*na), NB=1ULL<<(r*nb);
    int found=0; unsigned mask=(1u<<r)-1;
    for(unsigned long long A=0;A<NA&&!found;A++){
      int av[8]; for(int i=0;i<na;i++) av[i]=(A>>(r*i))&mask;
      /* A must be onto F^r */
      { unsigned bas[4]={0,0,0,0}; int rk=0;
        for(int i=0;i<na;i++){unsigned x=av[i]; for(int b=r-1;b>=0&&x;b--) if(x>>b&1){ if(bas[b]) x^=bas[b]; else {bas[b]=x;rk++;x=0;} } }
        if(rk<r) continue; }
      for(unsigned long long B=0;B<NB;B++){
        int bv[8]; for(int i=0;i<nb;i++) bv[i]=(B>>(r*i))&mask;
        unsigned M[8]; memset(M,0,sizeof M);
        for(int i=0;i<m;i++) M[cc[i]]^=outer[av[ca[i]]][bv[cb[i]]];
        unsigned bas[16]; memset(bas,0,sizeof bas);
        for(int c=0;c<nc;c++){unsigned x=M[c]; for(int b=r*r-1;b>=0&&x;b--) if(x>>b&1){ if(bas[b]) x^=bas[b]; else {bas[b]=x;x=0;} } }
        int ok=1;
        for(int k=0;k<r&&ok;k++){unsigned x=tgt[k]; for(int b=r*r-1;b>=0&&x;b--) if(x>>b&1){ if(bas[b]) x^=bas[b]; else break; } if(x) ok=0; }
        if(ok){found=1;break;}
      }
    }
    printf("%d\n",found); fflush(stdout);
  }
  return 0;
}
