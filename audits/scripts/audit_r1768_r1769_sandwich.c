/* Audit run 151 (R808, R809; MILESTONE_B Sections 636, 637). Independent of r1768_sandwich.c, r1769_inarcs.c.
   Every normal form over F2 of dimension d (1 to 4): R_2 (with the origin), N = [B(x,y) = x] on R_2, corank over F2,
   ALL simple directed cycles on R_2 (no length bound) as vertex sets, nu (maximum number of pairwise disjoint
   cycles), tau (minimum feedback vertex set, brute force over subsets of cycle nodes), pairwise disjointness.
   R809 (a): for every node v of R_2 (all forms, and singular forms separately) the nonzero in-neighbours; pairs
   {u, u2}; pairs with u2 = u + v; nodes with >= 3. R809 (b): pairs of out-neighbours w, w2 of a nonzero v, and
   those with B(v, w + w2) = 0; the pairs of out-neighbours of the origin are counted separately.   gcc -O2 -fopenmp; arg: d. */
#include <stdio.h>
#include <string.h>
static int d,nz;
#define MC 256
typedef struct { long forms, sing, cycforms, singnocyc, cycnonsing, eq, notdisj, hist[8][8][8], cyc[17], over;
  long inpair[2], inpair_ok[2], in3[2], outpair[2], outpair_ok[2], opp, orig; } T;
typedef struct { unsigned m[MC]; int n; } CL;
static void dfs(const unsigned *A,int *c,int L,unsigned used,unsigned alive,T *t,CL *cl){ unsigned out=A[c[L-1]]&alive;
  if(L>=2&&((out>>c[0])&1)){ t->cyc[L]++; if(cl->n<MC) cl->m[cl->n++]=used; else t->over++; }
  for(int j=c[0]+1;j<nz;j++) if(((out>>j)&1)&&!((used>>j)&1)){ c[L]=j; dfs(A,c,L+1,used|(1u<<j),alive,t,cl); } }
int main(int argc,char**argv){ d=argc>1?argv[1][0]-'0':4; nz=1<<d; int np=d*(d-1)/2; long long nf=1LL<<(d*np); T tot; memset(&tot,0,sizeof tot);
  #pragma omp parallel
  { T t; memset(&t,0,sizeof t);
    #pragma omp for schedule(dynamic,4096)
    for(long long fm=0;fm<nf;fm++){ unsigned char Bee[4][4],B[16][16]; int q=0; memset(Bee,0,16);
      for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ Bee[i][j]=Bee[j][i]=(fm>>(q*d))&(nz-1); q++; } }
      for(int y=0;y<nz;y++) B[0][y]=0;
      for(int x=1;x<nz;x++){ int lo=__builtin_ctz(x),px=x&(x-1); B[x][0]=0; for(int y=1;y<nz;y++){ int ly=__builtin_ctz(y),py=y&(y-1); B[x][y]=py?(B[x][py]^B[x][1<<ly]):(B[px][y]^Bee[lo][ly]); } }
      unsigned R2=1; for(int x=1;x<nz;x++){ unsigned im=0; for(int y=0;y<nz;y++) im|=1u<<B[x][y]; if(__builtin_popcount(im)<=4) R2|=1u<<x; }
      /* N over F2 on R_2, rows as bit masks over columns */
      unsigned row[16]; int nr=0,rk=0; for(int x=0;x<nz;x++) if((R2>>x)&1){ unsigned r=0; for(int y=0;y<nz;y++) if(((R2>>y)&1)&&B[x][y]==x) r|=1u<<y; row[nr++]=r; }
      { unsigned w[16]; memcpy(w,row,sizeof w); for(int c=0;c<nz;c++){ int p=-1; for(int i=rk;i<nr;i++) if((w[i]>>c)&1){p=i;break;} if(p<0) continue; unsigned s=w[p]; w[p]=w[rk]; w[rk]=s; for(int i=0;i<nr;i++) if(i!=rk&&((w[i]>>c)&1)) w[i]^=w[rk]; rk++; } }
      int cork=nr-rk; t.forms++; int s=cork>0; t.sing+=s; if(s){ int k=nr-1; t.orig+=k*(k-1)/2; }
      unsigned A[16],In[16]; memset(In,0,sizeof In);
      for(int x=0;x<nz;x++){ A[x]=0; if(x&&((R2>>x)&1)) for(int y=1;y<nz;y++) if(y!=x&&((R2>>y)&1)&&B[x][y]==x) A[x]|=1u<<y; }
      for(int x=0;x<nz;x++) for(int y=0;y<nz;y++) if((A[x]>>y)&1){ In[y]|=1u<<x; if((A[y]>>x)&1) t.opp++; }
      for(int v=1;v<nz;v++) if((R2>>v)&1){ int k=__builtin_popcount(In[v]);
        for(int g=0;g<=s;g++){ if(k>=3) t.in3[g]++;
          for(int u=1;u<nz;u++) if((In[v]>>u)&1) for(int u2=u+1;u2<nz;u2++) if((In[v]>>u2)&1){ t.inpair[g]++; if(u2==(u^v)) t.inpair_ok[g]++; }
          for(int w=1;w<nz;w++) if((A[v]>>w)&1) for(int w2=w+1;w2<nz;w2++) if((A[v]>>w2)&1){ t.outpair[g]++; if(B[v][w^w2]==0) t.outpair_ok[g]++; } } }
      unsigned alive=R2&~1u; int ch=1; while(ch){ ch=0; for(int x=1;x<nz;x++) if(((alive>>x)&1)&&(!(In[x]&alive)||!(A[x]&alive))){ alive&=~(1u<<x); ch=1; } }
      CL cl; cl.n=0; int c[17]; for(int x=1;x<nz;x++) if((alive>>x)&1){ c[0]=x; dfs(A,c,1,1u<<x,alive,&t,&cl); }
      if(cl.n&&!s) t.cycnonsing++; if(!cl.n&&s) t.singnocyc++; if(!cl.n) continue; t.cycforms++;
      int dis=1; unsigned un=0; for(int i=0;i<cl.n;i++){ un|=cl.m[i]; for(int j=i+1;j<cl.n;j++) if(cl.m[i]&cl.m[j]) dis=0; } t.notdisj+=!dis;
      int tau=99,nu=0;
      for(unsigned S=un;;S=(S-1)&un){ int ok=1; for(int i=0;i<cl.n&&ok;i++) if(!(cl.m[i]&S)) ok=0; if(ok&&__builtin_popcount(S)<tau) tau=__builtin_popcount(S); if(!S) break; }
      if(cl.n<=20) for(unsigned S=1;S<(1u<<cl.n);S++){ unsigned u=0; int ok=1; for(int i=0;i<cl.n&&ok;i++) if((S>>i)&1){ if(u&cl.m[i]) ok=0; u|=cl.m[i]; } if(ok&&__builtin_popcount(S)>nu) nu=__builtin_popcount(S); } else nu=-1;
      if(nu==tau&&tau==cork) t.eq++; if(nu>=0&&nu<8&&tau<8&&cork<8) t.hist[nu][tau][cork]++; }
    #pragma omp critical
    { long *a=(long*)&tot,*b=(long*)&t; for(unsigned i=0;i<sizeof(T)/sizeof(long);i++) a[i]+=b[i]; } }
  printf("d=%d: forms %ld; N singular %ld; forms with a cycle %ld; singular without cycle %ld; cycle but nonsingular %ld; opposite arcs %ld\n",d,tot.forms,tot.sing,tot.cycforms,tot.singnocyc,tot.cycnonsing,tot.opp);
  printf("  cycles by length:"); for(int L=2;L<17;L++) if(tot.cyc[L]) printf(" %d:%ld",L,tot.cyc[L]); printf("; list overflow %ld\n",tot.over);
  printf("  nu = tau = corank in %ld forms with a cycle; forms with two cycles sharing a node %ld; (nu,tau,corank):",tot.eq,tot.notdisj);
  for(int a=0;a<8;a++) for(int b=0;b<8;b++) for(int c=0;c<8;c++) if(tot.hist[a][b][c]) printf(" (%d,%d,%d):%ld",a,b,c,tot.hist[a][b][c]); printf("\n");
  for(int g=0;g<2;g++) printf("  %s forms: nonzero in-neighbour pairs %ld, with u2 = u + v %ld, nodes with >= 3 in-neighbours %ld; out-neighbour pairs %ld, with B(v, w + w2) = 0 %ld\n",g?"singular":"all",tot.inpair[g],tot.inpair_ok[g],tot.in3[g],tot.outpair[g],tot.outpair_ok[g]);
  printf("  singular forms: pairs of out-neighbours of the origin (all nonzero points of R_2; B(0, .) = 0 trivially) %ld\n",tot.orig);
  return 0; }
