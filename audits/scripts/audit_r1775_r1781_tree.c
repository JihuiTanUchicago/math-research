/* Audit run 152 (R815 to R821; MILESTONE_B Sections 643 to 649). Independent of the author programs.
   Normal forms over F2 in dimension d <= 6: B(e_i,e_i) = e_i, B(e_i,e_j) arbitrary symmetric. R_2 = points x with
   rank B(x,.) <= 2; arc x -> y iff x, y in R_2, x != y, x != 0, B(x,y) = x. For every directed 3-cycle C:
   pendants (one arc from C, none to C), beta, selection (u + c not in R_2), and the levels
     Z(k): points of R_2 off E(k), not pendants, annihilated by the levels <= k-2, odd number of arcs from T(k-1);
     L(k): candidates (off E(k), not pendants, no arc to E(k), no arc from levels <= k-2, exactly one arc from
           T(k-1)); T(k): candidates with w + parent outside R_2.
   Reported: the counterexample to 648.1 as stated (two pendants with sum in span(C)), the false step
   B(u,c) = n_c c (beta = 1), independence of C + S, (N_k), (I_k), Z(k) = T(k), F(k), and the auditor lemma P1
   (a selected candidate is annihilated by the earlier levels; candidates inside span(E(k))).
   Usage: prog ex d | prog rnd d seed nforms permille.   gcc -O2 -fopenmp */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
enum { NS = 40 };
static int d, n;
static const char *name[NS] = {"forms","forms with a 3-cycle","3-cycles","pendants","pendants beta=1","selected pendants","selected beta=1",
 "pendant pairs with sum in span(C)","  of these both selected","  of these sum = c_u or c_u'","pendants in span(C)","C+S dependent",
 "F(1) fails","levels k>=2 examined","  Z(k) nonempty","Z(k) != T(k)","unselected candidates (L(k) minus T(k))","  of these not annihilated by earlier levels",
 "selected candidates not annihilated (P1 violated)","candidates inside span(E(k))","  of these selected","Z(k) meets span(E(k)) ((N_k) fails)",
 "E(k)+T(k) dependent ((I_k) fails)","F(k) fails","nodes of T(k), k>=2","(unused)","extra candidate v=p+q+succ(c_p) present",
 "  with q selected","cycles of depth 1","cycles of depth 2","cycles of depth >=3","step-1 claim B(p,g2)=0 false (k=2)","Z(k) node with 2 arcs from T(k-1)","tree vector in left kernel","tree vector NOT in left kernel",0};
static int rk(const unsigned char *v, int m){ unsigned char p[8]={0}; int r=0; for(int i=0;i<m;i++){ unsigned x=v[i]; while(x){ int c=__builtin_ctz(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
static void analyze(unsigned char bee[6][6], long *st){
  unsigned char img[64][6], rank[64]; int R[64], m=0; u64 inR=0;
  memset(img[0],0,6);
  for(int x=1;x<n;x++){ int lo=__builtin_ctz(x), px=x&(x-1); for(int i=0;i<d;i++) img[x][i]=img[px][i]^bee[lo][i]; }
  for(int x=0;x<n;x++){ rank[x]=rk(img[x],d); if(rank[x]<=2){ R[m++]=x; inR|=1ULL<<x; } }
  st[0]++;
  static __thread unsigned char B[64][64]; u64 out[64]; memset(out,0,sizeof out);
  for(int a=0;a<m;a++){ int x=R[a]; for(int b=0;b<m;b++){ int y=R[b]; unsigned v=0; for(int t=y;t;t&=t-1) v^=img[x][__builtin_ctz(t)]; B[x][y]=v; if(x&&y&&x!=y&&v==(unsigned)x) out[x]|=1ULL<<y; } }
  int any=0;
  for(int a=0;a<m;a++){ int x=R[a]; if(!x) continue;
   for(u64 oy=out[x];oy;oy&=oy-1){ int y=__builtin_ctzll(oy); if(y<x) continue;
    for(u64 oz=out[y];oz;oz&=oz-1){ int z=__builtin_ctzll(oz); if(z<x||!(out[z]>>x&1)) continue;
     /* cycle x -> y -> z -> x */
     int C[3]={x,y,z}; any=1; st[2]++;
     u64 spC=0; for(int s=0;s<8;s++) spC|=1ULL<<(((s&1)?x:0)^((s&2)?y:0)^((s&4)?z:0));
     int lev[64]; memset(lev,-1,sizeof lev); lev[x]=lev[y]=lev[z]=0;
     int par[64]; par[x]=z; par[y]=x; par[z]=y;
     int pend[64], np=0, pc[64], beta[64], sel[64]; u64 isP=0;
     for(int b=0;b<m;b++){ int u=R[b]; if(!u||lev[u]==0) continue; int cnt=0,ci=-1,back=0;
       for(int i=0;i<3;i++){ if(out[C[i]]>>u&1){cnt++;ci=i;} if(out[u]>>C[i]&1) back=1; }
       if(cnt==1&&!back){ pend[np++]=u; isP|=1ULL<<u; pc[u]=ci; beta[u]=B[u][C[(ci+1)%3]]!=0; sel[u]=rank[u^C[ci]]>=3;
         st[3]++; st[4]+=beta[u]; st[5]+=sel[u]; st[6]+=sel[u]&&beta[u]; if(spC>>u&1) st[10]++; } }
     for(int i=0;i<np;i++) for(int j=i+1;j<np;j++){ int e=pend[i]^pend[j]; if(spC>>e&1){ st[7]++; if(sel[pend[i]]&&sel[pend[j]]) st[8]++;
        if(e==C[pc[pend[i]]]||e==C[pc[pend[j]]]) st[9]++; } }
     /* levels */
     int E[64], ne=3; E[0]=x;E[1]=y;E[2]=z; u64 sp=spC, inE=(1ULL<<x)|(1ULL<<y)|(1ULL<<z); int dep=0;
     int T[64], nt=0; for(int i=0;i<np;i++) if(sel[pend[i]]) T[nt++]=pend[i];
     for(int i=0;i<nt;i++){ int u=T[i]; lev[u]=1; par[u]=C[pc[u]]; if(sp>>u&1) dep=1; u64 s2=sp; for(int e=0;e<n;e++) if(sp>>e&1) s2|=1ULL<<(e^u); sp=s2; }
     if(dep) st[11]++;
     int k=1, depth=nt?1:0, closed=0;
     for(;;){ /* add T (level k) to E; row sum; compare with Z(k+1) */
       for(int i=0;i<nt;i++){ E[ne++]=T[i]; inE|=1ULL<<T[i]; }
       u64 rowsum=0; for(int b=0;b<m;b++){ int v=R[b]; int c=0; for(int i=0;i<ne;i++) c^=(B[E[i]][v]==E[i]); if(c) rowsum|=1ULL<<v; }
       k++; if(k>=2&&nt==0&&k>2) {}
       /* Z(k), L(k), T(k) */
       u64 Z=0, Tn=0; int T2[64], n2=0, bad2=0;
       for(int b=0;b<m;b++){ int v=R[b]; if(!v||(inE>>v&1)||(isP>>v&1)) continue;
         int ann=1, arcs=0, p=-1, toE=0, fromlow=0;
         for(int i=0;i<ne;i++){ int q=E[i]; if(lev[q]<=k-2){ if(B[v][q]) ann=0; if(out[q]>>v&1) fromlow=1; } else if(out[q]>>v&1){ arcs++; p=q; }
           if(out[v]>>q&1) toE=1; }
         if(ann&&(arcs&1)){ Z|=1ULL<<v; if(sp>>v&1) st[21]++; if(arcs>1) st[32]++; }
         if(!toE&&!fromlow&&arcs==1){ int s=rank[v^p]>=3; if(sp>>v&1){ st[19]++; st[20]+=s; }
           if(s){ Tn|=1ULL<<v; T2[n2++]=v; par[v]=p; if(!ann) st[18]++; } else { st[16]++; if(!ann) st[17]++; } } }
       if(k==2) { if(rowsum!=Z) st[12]++; } else { if(rowsum!=Z) st[23]++; }
       if(k==2){ /* extra candidate of R821 (d) and the step-1 claim */
         for(int i=0;i<nt;i++){ int p=T[i]; int g=pc[p]; if(beta[p]) st[31]++;
           for(int b=0;b<m;b++){ int v=R[b]; if(!v||!(out[p]>>v&1)) continue; if(B[v][x]||B[v][y]||B[v][z]) continue;
             int q=v^p^C[(g+1)%3]; if((isP>>q&1)&&pc[q]==(g+1)%3){ st[26]++; if(sel[q]) st[27]++; } } } }
       if(!Z&&!Tn){ closed=(rowsum==0); break; }
       st[13]++; if(Z) st[14]++; if(Z!=Tn) st[15]++;
       /* continue with the Z-levels */
       nt=0; dep=0; for(int b=0;b<m;b++){ int v=R[b]; if(Z>>v&1){ T[nt++]=v; lev[v]=k; if(!(Tn>>v&1)) bad2=1; } }
       if(bad2||!nt){ break; }
       for(int i=0;i<nt;i++){ int u=T[i]; if(sp>>u&1) dep=1; u64 s2=sp; for(int e=0;e<n;e++) if(sp>>e&1) s2|=1ULL<<(e^u); sp=s2; st[24]++; }
       if(dep) st[22]++;
       depth=k; if(ne+nt>60) break; }
     if(depth==1) st[28]++; else if(depth==2) st[29]++; else if(depth>=3) st[30]++;
     if(closed) st[33]++; else st[34]++;
    } } }
  st[1]+=any; }
static unsigned rnd(u64 *r){ *r^=*r<<13; *r^=*r>>7; *r^=*r<<17; return (unsigned)(*r>>20); }
int main(int argc,char**argv){ if(argc<3) return 1; d=atoi(argv[2]); n=1<<d; long tot[NS]={0};
  if(argv[1][0]=='e'){ int nb=d*d*(d-1)/2; long N=1L<<nb;
    #pragma omp parallel
    { long st[NS]={0};
      #pragma omp for schedule(static)
      for(long f=0;f<N;f++){ unsigned char bee[6][6]; int q=0; for(int i=0;i<d;i++){ bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ bee[i][j]=bee[j][i]=(f>>(q*d))&(n-1); q++; } } analyze(bee,st); }
      #pragma omp critical
      for(int i=0;i<NS;i++) tot[i]+=st[i]; }
    printf("d=%d exhaustive\n",d); }
  else { long N=atol(argv[4]); unsigned pm=atoi(argv[5]); u64 seed=strtoull(argv[3],0,10);
    #pragma omp parallel
    { long st[NS]={0};
      #pragma omp for schedule(static)
      for(long f=0;f<N;f++){ u64 r=seed*0x9E3779B97F4A7C15ULL+f*0xD1B54A32D192ED03ULL+1; for(int i=0;i<8;i++) rnd(&r);
        unsigned char bee[6][6]; for(int i=0;i<d;i++){ bee[i][i]=1<<i; for(int j=i+1;j<d;j++){ unsigned v=0; for(int t=0;t<d;t++) if(rnd(&r)%1000<pm) v|=1<<t; bee[i][j]=bee[j][i]=v; } } analyze(bee,st); }
      #pragma omp critical
      for(int i=0;i<NS;i++) tot[i]+=st[i]; }
    printf("d=%d random, seed %s, n=%ld, density %u/1000\n",d,argv[3],N,pm); }
  for(int i=0;name[i];i++) printf(" %-62s %ld\n",name[i],tot[i]); return 0; }
