/* Auditor: brute-force test of the STATEMENT of R220 over F2 for r = 3, s = 1:
   for every C = v (x)_leg M (v in F2^3 nonzero, M any 3x3 matrix, leg = 1,2,3),
   Q(<3> - C) >= 2, by exhaustive search over maps a, b : F2^3 -> F2^2 and the
   solvability of the third map.
   gcc -O2 -o audit_r220_brute audit_r220_brute.c && ./audit_r220_brute */
#include <stdio.h>
#include <string.h>
static int T[3][3][3];
static int q2(void){
  /* a: rows a0,a1 in F2^3 (3 bits each); b likewise */
  for(int a=0;a<64;a++) for(int b=0;b<64;b++){
    int a_[2]={a&7,a>>3}, b_[2]={b&7,b>>3};
    int sl[3]; /* for each k: 2x2 matrix as 4 bits */
    for(int k=0;k<3;k++){ int m=0;
      for(int p=0;p<2;p++) for(int q=0;q<2;q++){ int v=0;
        for(int i=0;i<3;i++) if(a_[p]>>i&1) for(int j=0;j<3;j++) if(b_[q]>>j&1) v^=T[i][j][k];
        m|=v<<(2*p+q);} sl[k]=m; }
    int got1=0,got2=0;
    for(int c=0;c<8;c++){ int m=0; for(int k=0;k<3;k++) if(c>>k&1) m^=sl[k];
      if(m==1) got1=1; if(m==8) got2=1; }
    if(got1&&got2) return 1;
  }
  return 0;
}
int main(void){
  long n=0,bad=0;
  for(int leg=0;leg<3;leg++) for(int v=1;v<8;v++) for(int M=0;M<512;M++){
    memset(T,0,sizeof T);
    for(int k=0;k<3;k++) T[k][k][k]=1;
    for(int a=0;a<3;a++) if(v>>a&1) for(int p=0;p<3;p++) for(int q=0;q<3;q++) if(M>>(3*p+q)&1){
      if(leg==0) T[a][p][q]^=1; else if(leg==1) T[p][a][q]^=1; else T[p][q][a]^=1; }
    n++; if(!q2()) bad++;
  }
  printf("r=3 s=1 over F2: %ld tensors <3> - C tested, %ld with Q < 2\n",n,bad);
  return bad!=0;
}
