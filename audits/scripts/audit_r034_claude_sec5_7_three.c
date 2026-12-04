/* Auditor test, section 6 of R034_GENERALIZATION_CLAUDE_01.md: problem (star), three classes, p = 5, F_2,
   all 15 subspaces of dimension one. Local search (no SAT solver); a solution is printed and re-verified.
   gcc -O2 -o s57c audit_r034_claude_sec5_7_three.c ; ./s57c [seed] */
#include <stdio.h>
#include <stdlib.h>
#define P 5
int x[15]; /* 0..4 U_i (line i), 5..9 V_j (line j), 10..14 W_s (line i+2j=s) */
static int bad(int i,int j){ int a=x[i],b=x[5+j],c=x[10+(i+2*j)%P],t=1<<((i+j)%P);
  return !(t==a||t==b||t==c||t==(a^b)||t==(a^c)||t==(b^c)||t==(a^b^c)); }
static int total(void){ int s=0; for(int i=0;i<P;i++)for(int j=0;j<P;j++) s+=bad(i,j); return s; }
int main(int argc,char**argv){ srand(argc>1?atoi(argv[1]):1);
  for(long restart=0;restart<200000;restart++){
    for(int k=0;k<15;k++) x[k]=1+rand()%31;
    for(int step=0;step<3000;step++){ int t=total(); if(!t){
        printf("solution (restart %ld, step %d)\nU:",restart,step); for(int k=0;k<5;k++)printf(" %d",x[k]);
        printf("\nV:"); for(int k=5;k<10;k++)printf(" %d",x[k]); printf("\nW:"); for(int k=10;k<15;k++)printf(" %d",x[k]);
        printf("\nviolated points on re-check: %d\n",total()); return 0; }
      int i,j; do{ i=rand()%P; j=rand()%P; }while(!bad(i,j));
      int vars[3]={i,5+j,10+(i+2*j)%P}; int k=vars[rand()%3];
      if(rand()%10<3){ x[k]=1+rand()%31; continue; }
      int best=99,bv=x[k]; for(int v=1;v<32;v++){ x[k]=v; int s=total(); if(s<best||(s==best&&rand()%2)){best=s;bv=v;} } x[k]=bv; } }
  printf("no solution found\n"); return 0; }
