/* Auditor test for sections 5 to 7 of proofs/R034_GENERALIZATION_CLAUDE_01.md
   Problem (star) over F_2 at p = 5, independent of r352.py / r353.py (no SAT solver).
   gcc -O2 -o s57 audit_r034_claude_sec5_7.c ; ./s57
   A: two classes, all dimensions one: exhaustive, expects no solution.
   B: two classes, dim U_i = 1, dim V_j = 2: first solution found is printed.
   (three classes: see audit_r034_claude_sec5_7_three.c) */
#include <stdio.h>
#include <stdlib.h>
#define P 5
static int e(int k){ return 1<<(((k%P)+P)%P); }
/* 2-dim subspaces of F_2^5 as membership masks */
static unsigned sub2[200]; static int sa[200], sb[200], n2=0;
int main(void){
  int u[P];
  /* A */
  long solA=0, cnt=0;
  for(u[0]=1;u[0]<32;u[0]++)for(u[1]=1;u[1]<32;u[1]++)for(u[2]=1;u[2]<32;u[2]++)
  for(u[3]=1;u[3]<32;u[3]++)for(u[4]=1;u[4]<32;u[4]++){
    cnt++; int ok=1;
    for(int j=0;j<P&&ok;j++){ int found=0;
      for(int v=1;v<32&&!found;v++){ int g=1;
        for(int i=0;i<P&&g;i++){ int t=e(i+j); if(!(u[i]==t||v==t||v==(t^u[i]))) g=0; }
        found=g; }
      ok=found; }
    solA+=ok; }
  printf("A two classes dims (1,1): u-tuples %ld, solutions %ld\n",cnt,solA);
  /* also allow some dimensions zero: a zero U_i forces e_{i+j} in V_j for all j, impossible with dim V_j<=1, p>1 */
  for(int a=1;a<32;a++)for(int b=a+1;b<32;b++){ unsigned m=1u|(1u<<a)|(1u<<b)|(1u<<(a^b)); int dup=0;
    for(int k=0;k<n2;k++) if(sub2[k]==m) dup=1;
    if(!dup){ sub2[n2]=m; sa[n2]=a; sb[n2]=b; n2++; } }
  printf("two-dimensional subspaces of F_2^5: %d\n",n2);
  /* B: random u-tuples */
  srand(12345); int doneB=0; long tries=0;
  while(!doneB && tries<200000000L){ tries++;
    for(int i=0;i<P;i++) u[i]=1+rand()%31;
    int V[P], ok=1;
    for(int j=0;j<P&&ok;j++){ int found=-1;
      for(int k=0;k<n2&&found<0;k++){ int g=1;
        for(int i=0;i<P&&g;i++){ int t=e(i+j); if(!((sub2[k]>>t)&1) && !((sub2[k]>>(t^u[i]))&1)) g=0; }
        if(g) found=k; }
      if(found<0) ok=0; else V[j]=found; }
    if(ok){ doneB=1; printf("B two classes dims (1,2): solution after %ld random u-tuples\nB u:",tries);
      for(int i=0;i<P;i++) printf(" %d",u[i]); printf("\nB V:");
      for(int j=0;j<P;j++) printf(" (%d,%d)",sa[V[j]],sb[V[j]]); printf("\n"); } }
  if(!doneB) printf("B: no solution found in %ld tries\n",tries);
  return 0; }
