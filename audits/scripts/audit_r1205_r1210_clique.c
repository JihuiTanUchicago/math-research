/* Audit run 74: exact maximum clique (Tomita-style branch and bound with greedy colouring).
   Input (stdin): n, then n rows of n characters 0/1 (adjacency matrix). Output: clique number.
   Optional argv[1]: time limit in seconds (prints "TIMEOUT best" when exceeded). gcc -O2. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MAXN 400
static int n, best; static char adj[MAXN][MAXN]; static double limit=1e18; static clock_t t0; static long nodes;
static void expand(int *P, int np, int size){
  if((++nodes & 0xfffff)==0 && (double)(clock()-t0)/CLOCKS_PER_SEC>limit){printf("TIMEOUT %d\n",best);exit(0);}
  if(np==0){ if(size>best) best=size; return; }
  int *order=malloc(sizeof(int)*np), *col=malloc(sizeof(int)*np), *unc=malloc(sizeof(int)*np);
  int nu=np, k=0, c=0; memcpy(unc,P,sizeof(int)*np);
  while(nu>0){ c++; int m=0; int *cls=malloc(sizeof(int)*nu); int nc=0;
    for(int i=0;i<nu;i++){ int v=unc[i], ok=1; for(int j=0;j<nc;j++) if(adj[v][cls[j]]){ok=0;break;}
      if(ok){cls[nc++]=v; order[k]=v; col[k]=c; k++;} else unc[m++]=v; }
    nu=m; free(cls); }
  int *Q=malloc(sizeof(int)*np);
  for(int i=np-1;i>=0;i--){ if(size+col[i]<=best) break; int v=order[i], nq=0;
    for(int j=0;j<i;j++) if(adj[v][order[j]]) Q[nq++]=order[j];
    expand(Q,nq,size+1); }
  free(order);free(col);free(unc);free(Q);
}
int main(int argc,char**argv){ if(argc>1) limit=atof(argv[1]); t0=clock();
  if(scanf("%d",&n)!=1) return 1; static char row[MAXN+2];
  for(int i=0;i<n;i++){ if(scanf("%s",row)!=1) return 1; for(int j=0;j<n;j++) adj[i][j]=row[j]=='1'; }
  int *P=malloc(sizeof(int)*(n+1)); for(int i=0;i<n;i++)P[i]=i; expand(P,n,0); printf("%d\n",best); return 0; }
