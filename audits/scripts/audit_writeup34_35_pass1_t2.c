/* Audit run 210, second unit: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 34, 35 (theorem 34.1 = R831, repair
   theorem 35.1 = R835, bound 35.2 = R836) on RANDOM normal forms at d = 5, 6 with a density parameter. Independent
   of the author programs. t = 2.
   Normal form: B symmetric bilinear on F2^d, B(e_i,e_i) = e_i; M_x y = B(x,y); R_2 = {x : rank M_x <= 2};
   N[x][y] = [B(x,y) = x] on R_2; arc x -> y iff y != x, x != 0 and B(x,y) = x (the node 0 has arcs to every node and
   no arc into it, so it lies on no cycle and is left out of the graph).
   Checks per form:
     (ii)  every strongly connected component with more than one node is a simple directed cycle (every node has
           exactly one in-arc and one out-arc inside the component); equivalent to: directed cycles are node-disjoint;
     (i)   the points of each cycle are linearly independent;
     (iv)  corank N = number of cycles;
     35.1  predecessor rule: for each cycle C and a chosen node x in C replace row x by [B(x,y) = pred(x)]; tested
           for the choice 'first node of every cycle' and for every single change of one choice; N' must be invertible;
           also checked: pred(x) lies in im M_x;
     35.1  second bullet: for a cycle of length L >= 4 the vector z_C = 1_C + eps 1_0 (eps = L mod 2; the point 0 has
           index 0) lies in the right kernel of N;
     35.2  |R_2| <= 1 + d + C(d,2).
   Optional planting (L >= 3): B(e_i,e_(i+1)) = e_i cyclically on e_0..e_(L-1), B(e_i,e_j) = 0 for non-adjacent cycle
   indices, B(e_i,e_j) random in span(e_i,e_(i-1)) for j >= L, the rest random with the given density; then every e_i
   (i < L) has rank 2 and the e_i form a directed L-cycle.
   Usage: prog d seed forms pc [L].   gcc -O2 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static u64 st; static uint32_t rnd(void){ st^=st<<13; st^=st>>7; st^=st<<17; return (uint32_t)(st>>16); }
static int rk(const u64 *v,int m){ u64 p[64]; memset(p,0,sizeof p); int r=0; for(int i=0;i<m;i++){ u64 x=v[i]; while(x){ int c=__builtin_ctzll(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
int main(int argc,char**argv){ int d=atoi(argv[1]); st=strtoull(argv[2],0,10)*0x9E3779B97F4A7C15ULL+777; long F=atol(argv[3]); int pc=atoi(argv[4]); int L=argc>5?atoi(argv[5]):0; int n=1<<d;
  long sing=0, ncyc=0, lenh[65]={0}, bad_scc=0, bad_indep=0, bad_corank=0, bad_rule=0, rules=0, bad_im=0, bad_bound=0, maxR=0, msum=0, multi=0, zc=0, bad_z=0;
  static uint32_t B[64][64];
  for(long f=0;f<F;f++){ uint32_t bee[6][6]; for(int i=0;i<d;i++){ bee[i][i]=1u<<i; for(int j=i+1;j<d;j++){ uint32_t w=0; for(int k=0;k<d;k++) if((int)(rnd()%100)<pc) w|=1u<<k; bee[i][j]=bee[j][i]=w; } }
    if(L>0){ /* planted directed cycle e_0 -> e_1 -> ... -> e_(L-1) -> e_0 with all e_i of rank 2 */
      for(int i=0;i<L;i++){ int j=(i+1)%L; bee[i][j]=bee[j][i]=1u<<i; }
      for(int i=0;i<L;i++) for(int j=i+2;j<L;j++) if(!(i==0&&j==L-1)) bee[i][j]=bee[j][i]=0;
      for(int i=0;i<L;i++) for(int j=L;j<d;j++){ uint32_t w=0; if(rnd()&1) w^=1u<<i; if(rnd()&1) w^=1u<<((i+L-1)%L); bee[i][j]=bee[j][i]=w; } }
    int pts[64], m=0;
    for(int x=0;x<n;x++){ u64 v[6]; for(int j=0;j<d;j++){ uint32_t s=0; for(int i=0;i<d;i++) if(x>>i&1) s^=bee[i][j]; v[j]=s; }
      int r=rk(v,d); for(int y=0;y<n;y++){ uint32_t s=0; for(int j=0;j<d;j++) if(y>>j&1) s^=(uint32_t)v[j]; B[x][y]=s; } if(r<=2) pts[m++]=x; }
    msum+=m; if(m>maxR) maxR=m; if(m>1+d+d*(d-1)/2) bad_bound++;
    u64 rows[64], arc[64], reach[64];
    for(int i=0;i<m;i++){ u64 r=0; for(int j=0;j<m;j++) if(B[pts[i]][pts[j]]==(uint32_t)pts[i]) r|=1ULL<<j; rows[i]=r; arc[i]=(pts[i]==0)?0:(r&~(1ULL<<i)); }
    int cor=m-rk(rows,m);
    /* transitive closure */
    memcpy(reach,arc,sizeof(u64)*m); for(int k=0;k<m;k++) for(int i=0;i<m;i++) if(reach[i]>>k&1) reach[i]|=reach[k];
    u64 seen=0; int nc=0; int cnode[64], cfirst[64], clen[64], pred[64]; for(int i=0;i<m;i++) pred[i]=-1;
    for(int i=0;i<m;i++){ if(seen>>i&1) continue; if(!(reach[i]>>i&1)) continue; /* i on a closed walk */
      u64 comp=0; for(int j=0;j<m;j++) if((reach[i]>>j&1)&&(reach[j]>>i&1)) comp|=1ULL<<j; seen|=comp;
      int sz=__builtin_popcountll(comp), ok=1; u64 vec[64]; int q=0;
      for(int j=0;j<m;j++) if(comp>>j&1){ if(__builtin_popcountll(arc[j]&comp)!=1) ok=0; int indeg=0,pp=-1; for(int l=0;l<m;l++) if((comp>>l&1)&&(arc[l]>>j&1)){ indeg++; pp=l; } if(indeg!=1) ok=0; pred[j]=pp; vec[q++]=pts[j]; }
      if(!ok||sz<3) bad_scc++;
      if(rk(vec,sz)!=sz) bad_indep++;
      if(sz>=4){ u64 z=comp|((sz&1)?1ULL:0); zc++; for(int j=0;j<m;j++) if(__builtin_popcountll(rows[j]&z)&1){ bad_z++; break; } }
      cfirst[nc]=__builtin_ctzll(comp); clen[nc]=sz; cnode[nc]=cfirst[nc]; nc++; lenh[sz]++; (void)clen; }
    if(nc!=cor) bad_corank++;
    if(!cor&&!nc) continue; sing++; ncyc+=nc; if(nc>1) multi++;
    /* predecessor rule */
    for(int var=-1; var<nc; var++){ /* var = -1: first nodes; else: cycle var walks through all its nodes */
      int steps=(var<0)?1:64, cur=(var<0)?0:cfirst[var];
      for(int s2=0;s2<steps;s2++){ if(var>=0){ cur=pred[cur]; if(cur==cfirst[var]) break; }
        u64 w[64]; memcpy(w,rows,sizeof(u64)*m);
        for(int c=0;c<nc;c++){ int x=(c==var)?cur:cfirst[c]; int p=pred[x]; if(p<0){ bad_rule++; continue; }
          int inim=0; for(int y=0;y<n;y++) if(B[pts[x]][y]==(uint32_t)pts[p]) inim=1; if(!inim) bad_im++;
          u64 r=0; for(int j=0;j<m;j++) if(B[pts[x]][pts[j]]==(uint32_t)pts[p]) r|=1ULL<<j; w[x]=r; }
        rules++; if(rk(w,m)!=m) bad_rule++; } } }
  printf("d=%d seed %s, %ld forms, density %d%%, planted L=%d: mean |R_2| %.2f, max |R_2| %ld (bound %d, violations %ld); forms with a cycle or singular N %ld (two or more cycles: %ld); cycles %ld, by length:",d,argv[2],F,pc,L,(double)msum/F,maxR,1+d+d*(d-1)/2,bad_bound,sing,multi,ncyc);
  for(int l=0;l<=64;l++) if(lenh[l]) printf(" %d:%ld",l,lenh[l]);
  printf("\n violations: component not a simple cycle %ld; dependent cycle %ld; corank != number of cycles %ld; pred(x) not in im M_x %ld; predecessor rule not invertible %ld of %ld rule choices; z_C = 1_C + eps 1_0 not in the right kernel %ld of %ld cycles of length >= 4\n",bad_scc,bad_indep,bad_corank,bad_im,bad_rule,rules,bad_z,zc);
  return 0; }
