/* Audit run 323 (pass 2 of row 26c-21n). Exact point counts |V(F_p)| = sum_x p^(nb - rank M(x)),
   M(x)[c][b] = sum_{a : (a,b,c) in H} x_a, for supports read from stdin.
   Input: number of cases; per case: na nb nc tau m, then m cells a b c.
   Output per case and prime: N - log_p |V| and the ratio |V| / p^(N - tau), N = na + nb.
   x runs over projective representatives (first nonzero coordinate 1); rank is scale invariant. */
#include <stdio.h>
#include <math.h>
static int inv[64];
static int rankp(int M[8][8], int R, int C, int p){
    int r=0;
    for(int c=0;c<C&&r<R;c++){
        int pv=-1; for(int i=r;i<R;i++) if(M[i][c]){pv=i;break;}
        if(pv<0) continue;
        if(pv!=r) for(int j=0;j<C;j++){int t=M[r][j];M[r][j]=M[pv][j];M[pv][j]=t;}
        int iv=inv[M[r][c]];
        for(int i=r+1;i<R;i++) if(M[i][c]){ int f=(M[i][c]*iv)%p; for(int j=c;j<C;j++) M[i][j]=((M[i][j]-f*M[r][j])%p+p)%p; }
        r++;
    }
    return r;
}
int main(void){
    int ncase; if(scanf("%d",&ncase)!=1) return 1;
    int primes[]={7,11,13,17,19,23}; int np=6;
    for(int cs=0;cs<ncase;cs++){
        int na,nb,nc,tau,m; int H[64][3];
        scanf("%d %d %d %d %d",&na,&nb,&nc,&tau,&m);
        for(int i=0;i<m;i++) scanf("%d %d %d",&H[i][0],&H[i][1],&H[i][2]);
        printf("case %d N=%d tau=%d:",cs,na+nb,tau);
        for(int pi=0;pi<np;pi++){
            int p=primes[pi];
            for(int v=1;v<p;v++) for(int w=1;w<p;w++) if((v*w)%p==1) inv[v]=w;
            /* cnt[r] = number of projective x with rank r */
            long long cnt[8]={0};
            int x[8];
            for(int lead=0;lead<na;lead++){
                long long tot=1; for(int i=lead+1;i<na;i++) tot*=p;
                for(long long code=0;code<tot;code++){
                    long long t=code;
                    for(int i=0;i<lead;i++) x[i]=0;
                    x[lead]=1;
                    for(int i=lead+1;i<na;i++){x[i]=t%p;t/=p;}
                    int M[8][8]={{0}};
                    for(int i=0;i<m;i++){ int *e=H[i]; M[e[2]][e[1]]=(M[e[2]][e[1]]+x[e[0]])%p; }
                    cnt[rankp(M,nc,nb,p)]++;
                }
            }
            double V=pow((double)p,nb); /* x = 0 */
            for(int r=0;r<=7;r++) if(cnt[r]) V+=(double)cnt[r]*(p-1)*pow((double)p,nb-r);
            double ar=(na+nb)-log(V)/log((double)p);
            printf(" p=%d %.3f r=%.3f",p,ar,V/pow((double)p,na+nb-tau));
        }
        printf("\n");
    }
    return 0;
}
