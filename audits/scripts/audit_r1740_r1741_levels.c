/* Audit run 148 (R780, R781; MILESTONE_B Sections 608, 609). Independent of r1740_clique2.py, r1741_markovcheck.py.
   All polynomials f over F2 of degree <= D in m <= 6 variables (constant term fixed to 0: F -> -F changes no absolute
   value), F = (-1)^f, hat F by a fast Walsh transform with integer entries (hat F(S) = T[S] / 2^m).
   W_j = sum over |S| = j of hat F(S) (signed), A_1 = sum_i |hat F({i})|, eps-degree = largest j with W_j != 0.
   Prints exact rationals: max |W_1|, max |W_2|, max |W_2| with A_1 = 0, max |W_2|/A_1 (A_1 != 0),
   max |W_2|/|W_1| (W_1 != 0), max eps-degree, and the number of polynomials with W_1 = 0 < |W_2| (resp. A_1 = 0 < |W_2|).
   usage: ./a.out m D */
#include <stdio.h>
#include <stdlib.h>
static long gcd(long a,long b){ if(a<0)a=-a; if(b<0)b=-b; while(b){long t=a%b;a=b;b=t;} return a?a:1; }
static void pr(const char *s,long a,long b){ long g=gcd(a,b); printf("%s %ld/%ld", s, a/g, b/g); }
int main(int argc,char**argv){ int m=atoi(argv[1]), D=atoi(argv[2]), n=1<<m, nm=0; unsigned long long mono[64];
  for(int S=1;S<n;S++) if(__builtin_popcount(S)<=D){ unsigned long long t=0; for(int x=0;x<n;x++) if((x&S)==S) t|=1ULL<<x; mono[nm++]=t; }
  long tot=1L<<nm, mW1=0,mW2=0,mW2A0=0, r1n=0,r1d=1, r2n=0,r2d=1, cA0=0, cW10=0; int mdeg=0; unsigned long long ex=0;
  unsigned long long tt=0;
  for(long c=0;c<tot;c++){ if(c){ tt^=mono[__builtin_ctzl(c)]; } /* Gray code */
    int T[64]; for(int x=0;x<n;x++) T[x]=((tt>>x)&1)?-1:1;
    for(int h=1;h<n;h<<=1) for(int i=0;i<n;i+=2*h) for(int j=i;j<i+h;j++){ int a=T[j],b=T[j+h]; T[j]=a+b; T[j+h]=a-b; }
    long W[7]={0}, A1=0; for(int S=0;S<n;S++) W[__builtin_popcount(S)]+=T[S];
    for(int i=0;i<m;i++) A1+=labs((long)T[1<<i]);
    long w1=labs(W[1]), w2=labs(W[2]); int dg=0; for(int j=0;j<=m;j++) if(W[j]) dg=j; if(dg>mdeg) mdeg=dg;
    if(w1>mW1) mW1=w1; if(w2>mW2) mW2=w2;
    if(!A1){ if(w2){ cA0++; } if(w2>mW2A0){ mW2A0=w2; ex=tt; } } else if(w2*r1d>r1n*A1){ r1n=w2; r1d=A1; }
    if(!w1){ if(w2) cW10++; } else if(w2*r2d>r2n*w1){ r2n=w2; r2d=w1; } }
  printf("m=%d D=%d polynomials %ld:",m,D,tot); pr(" max|W_1|",mW1,n); pr(", max|W_2|",mW2,n); pr(", max|W_2| with A_1=0",mW2A0,n);
  pr(", max|W_2|/A_1",r1n,r1d); pr(", max|W_2|/|W_1|",r2n,r2d);
  printf(", max eps-degree %d, #(A_1=0<|W_2|) %ld, #(W_1=0<|W_2|) %ld, extremal truth table (A_1=0) %llx\n",mdeg,cA0,cW10,ex); return 0; }
