/* Audit run 150 (R807 (iii); MILESTONE_B Section 635). Independent of r1767_cyclelens.c.
   Every normal form over F2 of dimension d (3 or 4): arc graph on R_2 (x -> y iff y != x, B(x, y) = x), ALL simple
   directed cycles with NO bound on the length (the author searched lengths 2 to 8; at d = 4 there are 15 nonzero
   points). Nodes that cannot lie on a cycle are peeled first. Counts by length; dependent cycles; cycles with a
   product of two cycle points outside span(C); forms by the set of lengths present.   gcc -O2 -fopenmp; arg: d. */
#include <stdio.h>
#include <string.h>
static int d,nz;
typedef struct { long len[17], dep, outside, forms, lensets[1<<8]; } T;
static void cyc(const unsigned char B[16][16],const int *c,int L,T *t,unsigned *lset){ t->len[L]++; *lset|=1u<<(L>7?7:L);
  unsigned sp=1; for(int i=0;i<L;i++){ unsigned n=sp; for(int x=0;x<nz;x++) if((sp>>x)&1) n|=1u<<(x^c[i]); sp=n; }
  if(__builtin_popcount(sp)!=(1<<L)) t->dep++;
  int out=0; for(int i=0;i<L;i++) for(int j=0;j<L;j++) if(!((sp>>B[c[i]][c[j]])&1)) out=1; t->outside+=out; }
static void dfs(const unsigned char B[16][16],const unsigned *A,int *c,int L,unsigned used,unsigned alive,T *t,unsigned *lset){ unsigned out=A[c[L-1]]&alive;
  if(L>=2&&((out>>c[0])&1)) cyc(B,c,L,t,lset);
  for(int j=c[0]+1;j<nz;j++) if(((out>>j)&1)&&!((used>>j)&1)){ c[L]=j; dfs(B,A,c,L+1,used|(1u<<j),alive,t,lset); } }
int main(int argc,char**argv){ d=argc>1?argv[1][0]-'0':4; nz=1<<d; int np=d*(d-1)/2; long long nf=1LL<<(d*np); T tot; memset(&tot,0,sizeof tot);
  #pragma omp parallel
  { T t; memset(&t,0,sizeof t);
    #pragma omp for schedule(dynamic,4096)
    for(long long fm=0;fm<nf;fm++){ unsigned char Bee[4][4],B[16][16]; int q=0; memset(Bee,0,16);
      for(int i=0;i<d;i++){ Bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ Bee[i][j]=Bee[j][i]=(fm>>(q*d))&(nz-1); q++; } }
      for(int y=0;y<nz;y++) B[0][y]=0;
      for(int x=1;x<nz;x++){ int lo=__builtin_ctz(x),px=x&(x-1); B[x][0]=0; for(int y=1;y<nz;y++){ int ly=__builtin_ctz(y),py=y&(y-1); B[x][y]=py?(B[x][py]^B[x][1<<ly]):(B[px][y]^Bee[lo][ly]); } }
      unsigned R2=0; for(int x=1;x<nz;x++){ unsigned im=0; for(int y=0;y<nz;y++) im|=1u<<B[x][y]; if(__builtin_popcount(im)<=4) R2|=1u<<x; }
      unsigned A[16],In[16]; memset(In,0,sizeof In);
      for(int x=0;x<nz;x++){ A[x]=0; if((R2>>x)&1) for(int y=1;y<nz;y++) if(y!=x&&((R2>>y)&1)&&B[x][y]==x) A[x]|=1u<<y; }
      for(int x=0;x<nz;x++) for(int y=0;y<nz;y++) if((A[x]>>y)&1) In[y]|=1u<<x;
      unsigned alive=R2; int ch=1; while(ch){ ch=0; for(int x=1;x<nz;x++) if(((alive>>x)&1)&&(!(In[x]&alive)||!(A[x]&alive))){ alive&=~(1u<<x); ch=1; } }
      if(!alive) continue;
      unsigned lset=0; int c[17]; for(int x=1;x<nz;x++) if((alive>>x)&1){ c[0]=x; dfs(B,A,c,1,1u<<x,alive,&t,&lset); }
      if(lset){ t.forms++; t.lensets[lset]++; } }
    #pragma omp critical
    { long *a=(long*)&tot,*b=(long*)&t; for(unsigned i=0;i<sizeof(T)/sizeof(long);i++) a[i]+=b[i]; } }
  printf("d=%d: forms with a directed cycle %ld; cycles by length:",d,tot.forms); for(int L=2;L<17;L++) if(tot.len[L]) printf(" %d:%ld",L,tot.len[L]);
  printf("; dependent %ld; with a product outside span(C) %ld; forms by set of lengths (bit L, 7 = 7 or more):",tot.dep,tot.outside);
  for(int s=0;s<256;s++) if(tot.lensets[s]) printf(" 0x%x:%ld",s,tot.lensets[s]); printf("\n"); return 0; }
