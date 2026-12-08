/* Round 1487: exhaustive check of C1393 on all labelled graphs with N vertices (N <= 7).
   c(j,m) = sum_{|U|=m+1} A_j(U) + sum_{|U|=m+2} B_j(U); prints the number of graphs with a negative coefficient and the minimum. */
#include <stdio.h>
#include <stdlib.h>
static int rank_sub(const int *adj, int U, int N){
  int rows[8], n=0, idx[8], k=0;
  for(int i=0;i<N;i++) if(U>>i&1) idx[k++]=i;
  for(int a=0;a<k;a++){int m=0; for(int b=0;b<k;b++) if(adj[idx[a]]>>idx[b]&1) m|=1<<b; rows[n++]=m;}
  int r=0;
  for(int bit=0;bit<k;bit++){
    int p=-1; for(int i=r;i<n;i++) if(rows[i]>>bit&1){p=i;break;}
    if(p<0) continue;
    int t=rows[r]; rows[r]=rows[p]; rows[p]=t;
    for(int i=0;i<n;i++) if(i!=r && (rows[i]>>bit&1)) rows[i]^=rows[r];
    r++;
  }
  return r;
}
int main(int argc,char**argv){
  int N=atoi(argv[1]); int P=N*(N-1)/2; int pu[32],pv[32],c=0;
  for(int u=0;u<N;u++) for(int v=u+1;v<N;v++){pu[c]=u;pv[c]=v;c++;}
  long graphs=0,bad=0; long minc=0; int r[128];
  for(long code=1; code<(1L<<P); code++){
    int adj[8]={0};
    for(int t=0;t<P;t++) if(code>>t&1){adj[pu[t]]|=1<<pv[t]; adj[pv[t]]|=1<<pu[t];}
    for(int U=0;U<(1<<N);U++) r[U]=rank_sub(adj,U,N);
    int R=r[(1<<N)-1]/2; if(R==0) continue; graphs++;
    int negative=0;
    for(int j=1;j<=R;j++){
      long cm[9]={0};
      for(int U=0;U<(1<<N);U++){
        int s=__builtin_popcount(U); long A=0,B=0; int base=(r[U]>=2*j+2);
        for(int t=0;t<P;t++){ if(!(code>>t&1)) continue; int u=pu[t],v=pv[t];
          if(!(U>>u&1)||!(U>>v&1)) continue;
          A+=(r[U&~(1<<v)]>=2*j)+(r[U&~(1<<u)]>=2*j)-2*base;
          B+=(r[U&~(1<<u)&~(1<<v)]>=2*j)-base; }
        if(s>=1) cm[s-1]+=A; if(s>=2) cm[s-2]+=B;
      }
      for(int m=0;m<=N;m++){ if(cm[m]<0) negative=1; if(cm[m]<minc) minc=cm[m]; }
    }
    if(negative) bad++;
  }
  printf("N=%d: %ld labelled graphs with nonzero rank; graphs with a negative t-coefficient: %ld; minimum coefficient %ld\n",N,graphs,bad,minc);
  return 0;
}
