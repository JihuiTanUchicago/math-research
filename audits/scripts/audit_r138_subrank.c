/* Auditor: exhaustive decision of Q(T) >= q over F2 for 5x5x5 tensors, used for the
   tensor A = <5> - S of Proposition R138 (g(W) = 2 over F2 in SUBRANK_GAIN_CLAUDE.md
   needs Q(A) <= 3).  Method (independent of the archived SAT scripts): Q(T) >= q iff
   there are independent c_1..c_q in F2^5 (third leg), rows a_1..a_q and b_1..b_q with
   a_p N_k b_m^T = [p = k = m], N_k = sum_l c_k[l] T[.][.][l].  Enumerate the sets
   {c_k} (order irrelevant up to renaming p, m), backtrack over a_1, a_2, ...; for fixed
   a's each b_m is the solution of a linear system, tested for consistency incrementally.
   gcc -O2 -o audit_r138_subrank audit_r138_subrank.c && ./audit_r138_subrank */
#include <stdio.h>
#include <string.h>
static int T[5][5][5], q, N[5][5];
typedef struct { int v[5], r[5]; } Sys;           /* echelon rows by pivot bit */
static int ins(Sys *s, int v, int r){
  for(int b=4;b>=0;b--) if(v>>b&1){ if(s->v[b]){ v^=s->v[b]; r^=s->r[b]; } else { s->v[b]=v; s->r[b]=r; return 1; } }
  return r==0;
}
static long nodes;
static int rec(int p, Sys *sys){
  if(p==q) return 1;
  for(int a=1;a<32;a++){
    Sys s2[5]; memcpy(s2,sys,sizeof(Sys)*q); int ok=1;
    for(int k=0;k<q&&ok;k++){ int vec=0; for(int i=0;i<5;i++) if(a>>i&1) vec^=N[k][i];
      for(int m=0;m<q&&ok;m++) ok=ins(&s2[m],vec,(p==k&&k==m)); }
    nodes++;
    if(ok && rec(p+1,s2)) return 1;
  }
  return 0;
}
static int indep(int *c,int n){ int piv[5]={0},rk=0; for(int t=0;t<n;t++){ int v=c[t];
  for(int b=4;b>=0;b--) if(v>>b&1){ if(piv[b]) v^=piv[b]; else { piv[b]=v; rk++; break; } } } return rk==n; }
static int decide(int qq){
  q=qq; int c[5]; long sets=0;
  int idx[5]; for(int i=0;i<q;i++) idx[i]=i+1;
  for(;;){
    for(int i=0;i<q;i++) c[i]=idx[i];
    if(indep(c,q)){ sets++;
      for(int k=0;k<q;k++) for(int i=0;i<5;i++){ int row=0; for(int j=0;j<5;j++){ int v=0;
        for(int l=0;l<5;l++) if(c[k]>>l&1) v^=T[i][j][l]; row|=v<<j; } N[k][i]=row; }
      Sys s[5]; memset(s,0,sizeof s);
      if(rec(0,s)){ printf("  q=%d: restriction FOUND (after %ld sets)\n",q,sets); return 1; } }
    int i=q-1; while(i>=0 && idx[i]==31-(q-1-i)) i--; if(i<0) break;
    idx[i]++; for(int j=i+1;j<q;j++) idx[j]=idx[j-1]+1;
  }
  printf("  q=%d: NO restriction (%ld independent sets, %ld nodes)\n",q,sets,nodes); return 0;
}
static void diag(void){ memset(T,0,sizeof T); for(int k=0;k<5;k++) T[k][k][k]=1; }
static void sub(const int *x,const int *y,const int *z){ for(int i=0;i<5;i++) for(int j=0;j<5;j++) for(int k=0;k<5;k++) T[i][j][k]^=x[i]&y[j]&z[k]; }
int main(void){
  int u[5]={1,0,0,0,0}, v[5]={1,0,1,1,1}, u1[5]={0,0,1,0,1}, v1[5]={0,1,1,0,1}, w[5]={0,0,1,1,1}, w1[5]={0,1,0,1,0};
  printf("control <5>:\n"); diag(); decide(5);
  printf("control <5> minus e0^3 (subrank 4):\n"); diag(); T[0][0][0]=0; decide(4); decide(5);
  printf("A = <5> - S of R138:\n"); diag(); sub(u,u1,w); sub(u,v1,w1); sub(v,u1,w1);
  int a3=decide(3), a4=decide(4);
  printf("Q(A) over F2 = %s\n", a3&&!a4 ? "3" : "NOT 3");
  return !(a3&&!a4);
}
