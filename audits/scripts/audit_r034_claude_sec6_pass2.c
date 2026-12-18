/* Audit pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md, section 6 (data line
   "for p = 7, (1,2) is impossible", obtained by the author with a SAT solver).
   Exhaustive search without a solver, over F_2:
   find u_0..u_{p-1} nonzero in F_2^p and 2-dimensional V_0..V_{p-1} with
   e_{i+j} in <u_i> + V_j for all i, j.
   e in <u> + V  iff  e in V  or  u in e + V.
   Depth-first over j; C[i] = set of still possible u_i (bitset over F_2^p).
   Usage: ./a.out p [control]   (p = 5 or 7; dims (1,2)).
   control = 1: dims (1,2) at p = 5 must be found (known solvable).            */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static int p, N, nV;
static int Va[12000], Vb[12000];
static u128 (*M)[7];           /* M[V][k] = allowed u when the target is e_k */
static u128 C[8][7];
static unsigned long long nodes[8], sol;
static int chosen[8];
static void dfs(int j){
    if(j==p){ sol++; if(sol==1){ printf("solution: V_j ="); for(int t=0;t<p;t++) printf(" (%d,%d)",Va[chosen[t]],Vb[chosen[t]]);
        printf(" ; u_i ="); for(int i=0;i<p;i++){ int u=0; while(!((C[p][i]>>u)&1)) u++; printf(" %d",u);} printf("\n"); } return; }
    for(int v=0; v<nV; v++){
        int ok=1;
        for(int i=0;i<p;i++){ u128 c=C[j][i]&M[v][(i+j)%p]; if(!c){ok=0;break;} C[j+1][i]=c; }
        if(!ok) continue;
        nodes[j+1]++; chosen[j]=v; dfs(j+1);
        if(sol && p==5) return;
    }
}
int main(int argc,char**argv){
    p=atoi(argv[1]); N=1<<p;
    for(int a=1;a<N;a++) for(int b=a+1;b<N;b++) if((a^b)>b){ Va[nV]=a; Vb[nV]=b; nV++; }
    M=malloc(sizeof(*M)*nV);
    u128 all=0; for(int u=1;u<N;u++) all|=((u128)1)<<u;
    for(int v=0;v<nV;v++) for(int k=0;k<p;k++){
        int e=1<<k, a=Va[v], b=Vb[v];
        if(e==a||e==b||e==(a^b)) M[v][k]=all;
        else M[v][k]=(((u128)1)<<e)|(((u128)1)<<(e^a))|(((u128)1)<<(e^b))|(((u128)1)<<(e^a^b));
    }
    for(int i=0;i<p;i++) C[0][i]=all;
    dfs(0);
    printf("p = %d, dims (1,2): 2-dim subspaces %d; nodes per depth:",p,nV);
    for(int j=1;j<=p;j++) printf(" %llu",nodes[j]);
    printf("; complete assignments (V_0..V_{p-1} with a compatible u-tuple)%s: %llu\n", (p==5?" (stopped at the first)":""), sol);
    return 0;
}
