// independent count of killers via the dual picture: K (dim k) kills the squarefree cubic T iff the associated symmetric
// trilinear form tau vanishes on U = K-perp (dim n-k). Counts tau-isotropic subspaces of every dimension by RREF depth-first search
// (rows added from the highest pivot down), pruning as soon as tau(new, b_i, b_j) != 0.
#include <stdio.h>
#include <stdlib.h>
int n=10, nm; int mon[64][3]; long cnt[16]; unsigned rows[16]; int piv[16];
static inline int tau(unsigned a,unsigned b,unsigned c){ int s=0;
    for(int t=0;t<nm;t++){ int x=mon[t][0],y=mon[t][1],z=mon[t][2];
        s^=((a>>x)&(b>>y)&(c>>z)&1)^((a>>x)&(b>>z)&(c>>y)&1)^((a>>y)&(b>>x)&(c>>z)&1)^((a>>y)&(b>>z)&(c>>x)&1)^((a>>z)&(b>>x)&(c>>y)&1)^((a>>z)&(b>>y)&(c>>x)&1); }
    return s; }
static void dfs(int d,int maxpiv){
    cnt[d]++;
    for(int p=maxpiv-1;p>=0;p--){
        int fr[16],nf=0; for(int j=p+1;j<n;j++){ int isp=0; for(int q=0;q<d;q++) if(piv[q]==j) isp=1; if(!isp) fr[nf++]=j; }
        for(unsigned s=0;s<(1u<<nf);s++){ unsigned r=1u<<p; for(int b=0;b<nf;b++) if(s>>b&1) r|=1u<<fr[b];
            int ok=1; for(int i=0;i<d&&ok;i++) for(int j=i+1;j<d;j++) if(tau(r,rows[i],rows[j])){ ok=0; break; }
            if(!ok) continue; rows[d]=r; piv[d]=p; dfs(d+1,p); }
    }
}
int main(int argc,char**argv){ nm=argc-1; for(int t=0;t<nm;t++){ unsigned m=atoi(argv[1+t]); int c=0; for(int j=0;j<n;j++) if(m>>j&1) mon[t][c++]=j; }
    dfs(0,n); for(int d=0;d<=n;d++) printf("isotropic subspaces of dim %d (killers of dim %d): %ld\n",d,n-d,cnt[d]); return 0; }
