/* Audit run 303 (pass 2 of LB43 / LB44): exhaustive test of the statement of LB44 on small configurations.
 *
 * Statement tested (exactly what the proofs of LB43 and LB44 use, see audits/AUDIT_R034_ONE_COORDINATE_COVER.md):
 * over F2, n = 3p variables, row 0 = the partition {3i, 3i+1, 3i+2}, row 1 = another partition into triples,
 * T0, T1 = the sums of the triple monomials.  If two triples of different rows share at most one variable, there are
 * no quadrics C_0..C_{p-1} with
 *        T0 = sum_i a_i C_i,     T1 = sum_i b_i C_i,
 * where a_i is one chosen coordinate of row-0 triple i and (b_i) is ANY basis of ANY direct sum of one line per
 * row-1 triple.  (LB43 is the special case where the lines are coordinate lines.)
 *
 * Method (independent of the proof): solve the first equation once (affine solution space C0 + span K_t), then for
 * every line choice (7^p) and every basis (|GL_p(F2)|) decide by Gaussian elimination whether
 * T1 + sum_i b_i C0_i lies in the span of the sum_i b_i (K_t)_i.
 * Controls: planted solutions (must be found), one-bit perturbations, and a naive solver of the full system
 * (unknowns p * C(n,2), equations 2 * C(n,3)) compared on sampled instances.
 *
 * Usage: ./a.out p  r1[0..3p-1]  cover  part nparts [naive_every [coordonly]]
 *   coordonly = 1: only coordinate second covers (the case of LB43)
 *   r1: row-1 partition as 3p integers (consecutive threes are the triples)
 *   cover: p digits in {0,1,2}: coordinate 3i + digit is a_i;  or the word "all"
 *   part/nparts: only line choices with index % nparts == part (for running on several cores)
 * gcc -O2 -o audit_lb43_lb44_pass2 audit_lb43_lb44_pass2.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
#define MAXN 12
#define MAXP 4
#define CW 4            /* words per cubic vector (C(12,3)=220) */
#define MAXU 264        /* p * C(n,2) */
#define UW 5            /* words for MAXU+1 bits */
static int p, n, npair, ncub, pairidx[MAXN][MAXN], cubidx[MAXN][MAXN][MAXN], pa[66], pb[66];
static int r1[MAXN], cover[MAXP];
typedef struct { u64 w[CW]; } cub;
typedef struct { u64 q[MAXP][2]; } quads;   /* p quadrics, each a 66-bit vector */
static u64 rngs = 88172645463325252ULL;
static u64 rnd(void){ rngs ^= rngs << 13; rngs ^= rngs >> 7; rngs ^= rngs << 17; return rngs; }
static void sort3(int *a,int *b,int *c){int t; if(*a>*b){t=*a;*a=*b;*b=t;} if(*b>*c){t=*b;*b=*c;*c=t;} if(*a>*b){t=*a;*a=*b;*b=t;}}
static int cidx(int a,int b,int c){ sort3(&a,&b,&c); return cubidx[a][b][c]; }
static void init(void){
  int i,j,k; npair=0; ncub=0;
  for(i=0;i<n;i++)for(j=i+1;j<n;j++){pairidx[i][j]=pairidx[j][i]=npair; pa[npair]=i; pb[npair]=j; npair++;}
  for(i=0;i<n;i++)for(j=i+1;j<n;j++)for(k=j+1;k<n;k++) cubidx[i][j][k]=ncub++;
}
/* linear form v (bitmask) times quadric q (66-bit) -> cubic, xor into out */
static void mul(int v, const u64 *q, cub *out){
  int u,s;
  for(s=0;s<npair;s++) if(q[s>>6]>>(s&63)&1)
    for(u=0;u<n;u++) if((v>>u&1) && u!=pa[s] && u!=pb[s]){ int c=cidx(u,pa[s],pb[s]); out->w[c>>6]^=1ULL<<(c&63); }
}
static cub rowsum(const int *part){ cub t; int i; memset(&t,0,sizeof t);
  for(i=0;i<p;i++){ int c=cidx(part[3*i],part[3*i+1],part[3*i+2]); t.w[c>>6]^=1ULL<<(c&63);} return t; }

/* generic solver: rows of UW words, nun unknowns, bit nun = rhs.  Returns 0 if inconsistent.
   On success fills particular solution and kernel basis (as unknown bit vectors). */
typedef struct { u64 w[UW]; } urow;
static urow eq[2*220]; static int pivrow[MAXU];
static int gauss(int neq,int nun, urow *part, urow *ker, int *nk){
  int r=0,c,i,j,k;
  for(c=0;c<nun;c++) pivrow[c]=-1;
  for(c=0;c<nun && r<neq;c++){
    for(i=r;i<neq;i++) if(eq[i].w[c>>6]>>(c&63)&1) break;
    if(i==neq) continue;
    urow t=eq[i]; eq[i]=eq[r]; eq[r]=t;
    for(i=0;i<neq;i++) if(i!=r && (eq[i].w[c>>6]>>(c&63)&1)) for(j=0;j<UW;j++) eq[i].w[j]^=eq[r].w[j];
    pivrow[c]=r; r++;
  }
  for(i=r;i<neq;i++) if(eq[i].w[nun>>6]>>(nun&63)&1) return 0;
  if(part){
    memset(part,0,sizeof *part);
    for(c=0;c<nun;c++) if(pivrow[c]>=0 && (eq[pivrow[c]].w[nun>>6]>>(nun&63)&1)) part->w[c>>6]|=1ULL<<(c&63);
    k=0;
    for(c=0;c<nun;c++) if(pivrow[c]<0){
      memset(&ker[k],0,sizeof(urow)); ker[k].w[c>>6]|=1ULL<<(c&63);
      for(j=0;j<nun;j++) if(pivrow[j]>=0 && (eq[pivrow[j]].w[c>>6]>>(c&63)&1)) ker[k].w[j>>6]|=1ULL<<(j&63);
      k++;
    }
    *nk=k;
  }
  return 1;
}
/* put the equations  target = sum_i lin[i] * C_i  into eq[off..off+ncub) */
static void addeqs(int off,const int *lin,const cub *target){
  int i,s,u,m;
  for(m=0;m<ncub;m++){ memset(&eq[off+m],0,sizeof(urow)); if(target->w[m>>6]>>(m&63)&1){int b=p*npair; eq[off+m].w[b>>6]|=1ULL<<(b&63);} }
  for(i=0;i<p;i++) for(s=0;s<npair;s++) for(u=0;u<n;u++) if((lin[i]>>u&1)&&u!=pa[s]&&u!=pb[s]){
    int c=cidx(u,pa[s],pb[s]), col=i*npair+s; eq[off+c].w[col>>6]^=1ULL<<(col&63); }
}
static int naive(const int *a,const int *b,const cub *t0,const cub *t1){
  addeqs(0,a,t0); addeqs(ncub,b,t1); return gauss(2*ncub,p*npair,NULL,NULL,NULL);
}
/* stage machinery */
static int K; static urow part0, ker0[MAXU];
static cub Wu[MAXP][MAXN][MAXU+1];      /* u * (X_t)_i */
static cub Wl[MAXP][16][MAXU+1];
static cub T1; static int coordonly=0;
static void getq(const urow *x,int i,u64 *q){ int s; q[0]=q[1]=0; for(s=0;s<npair;s++){int c=i*npair+s; if(x->w[c>>6]>>(c&63)&1) q[s>>6]|=1ULL<<(s&63);} }
static int setup(const int *a,const cub *t0){
  int i,u,t; u64 q[2];
  addeqs(0,a,t0); if(!gauss(ncub,p*npair,&part0,ker0,&K)) return 0;
  memset(Wu,0,sizeof Wu);
  for(t=0;t<=K;t++){ const urow *x = t<K? &ker0[t] : &part0;
    for(i=0;i<p;i++){ getq(x,i,q); for(u=0;u<n;u++) mul(1<<u,q,&Wu[i][u][t]); } }
  return 1;
}
static void buildWl(const int *lines){   /* lines[j]: bitmask of the j-th line generator */
  int i,c,j,u,t,k;
  for(c=1;c<(1<<p);c++){ int v=0; for(j=0;j<p;j++) if(c>>j&1) v^=lines[j];
    for(i=0;i<p;i++){ for(t=0;t<=K;t++){ cub s; memset(&s,0,sizeof s);
        for(u=0;u<n;u++) if(v>>u&1) for(k=0;k<CW;k++) s.w[k]^=Wu[i][u][t].w[k];
        Wl[i][c][t]=s; } } }
}
static int solve_g(const int *c){
  static cub basis[220]; static char has[220]; int t,k,i;
  memset(has,0,sizeof has);
  for(t=0;t<=K;t++){ cub v; 
    for(k=0;k<CW;k++){ u64 x=0; for(i=0;i<p;i++) x^=Wl[i][c[i]][t].w[k]; v.w[k]=x; }
    if(t==K) for(k=0;k<CW;k++) v.w[k]^=T1.w[k];
    for(;;){ int bit=-1; for(k=0;k<CW;k++) if(v.w[k]){ bit=64*k+__builtin_ctzll(v.w[k]); break; }
      if(bit<0) break;
      if(has[bit]){ for(k=0;k<CW;k++) v.w[k]^=basis[bit].w[k]; }
      else { if(t==K) return 0; has[bit]=1; basis[bit]=v; break; } }
  }
  return 1;
}
static int gl[20160][MAXP], ngl;
static int rk(const int *c){ int b[MAXP],i,j,r=0,x; for(i=0;i<p;i++){ x=c[i]; for(j=0;j<r;j++) if((x^b[j])<x) x^=b[j]; if(x) b[r++]=x; } return r; }
static void gengl(void){ int c[MAXP],i,tot=1; ngl=0; for(i=0;i<p;i++) tot*=(1<<p);
  for(int x=0;x<tot;x++){ int y=x; for(i=0;i<p;i++){c[i]=y&((1<<p)-1); y>>=p;} if(rk(c)==p){ memcpy(gl[ngl],c,sizeof c); ngl++; } } }
static void lines_of(long idx,int *lines){ int j; for(j=0;j<p;j++){ int e=idx%7+1; idx/=7; lines[j]=((e&1)<<r1[3*j])|((e>>1&1)<<r1[3*j+1])|((e>>2&1)<<r1[3*j+2]); } }

static long run_cover(int part,int nparts,int naive_every,long *nsys,long *ncheck,long *ncoord,long *solcoord){
  int a[MAXP],i,j,lines[MAXP],b[MAXP]; cub T0=rowsum((int[]){0,1,2,3,4,5,6,7,8,9,10,11}); long nl=1,idx,sol=0; int g;
  for(i=0;i<p;i++){ a[i]=1<<(3*i+cover[i]); nl*=7; }
  T1=rowsum(r1);
  if(!setup(a,&T0)){ printf("first equation inconsistent?!\n"); exit(1); }
  for(idx=part;idx<nl;idx+=nparts){
    lines_of(idx,lines);
    int coord=1; for(j=0;j<p;j++) if(__builtin_popcount(lines[j])!=1) coord=0;
    if(coordonly && !coord) continue;
    buildWl(lines);
    for(g=0;g<ngl;g++){ int s=solve_g(gl[g]); sol+=s; (*nsys)++; if(coord){(*ncoord)++; *solcoord+=s;}
      if(naive_every && (rnd()%naive_every)==0){
        for(i=0;i<p;i++){ b[i]=0; for(j=0;j<p;j++) if(gl[g][i]>>j&1) b[i]^=lines[j]; }
        int s2=naive(a,b,&T0,&T1); (*ncheck)++; if(s2!=s){ printf("MISMATCH fast/naive\n"); exit(1);} }
    }
  }
  return sol;
}
static void controls(int ntr){
  /* planted: random C, fixed cover, random line choice and basis; targets defined from C */
  int a[MAXP],lines[MAXP],b[MAXP],i,j,tr,found=0,pert=0,agree=0; long nl=1; for(i=0;i<p;i++) nl*=7;
  for(tr=0;tr<ntr;tr++){
    for(i=0;i<p;i++) a[i]=1<<(3*i+(int)(rnd()%3));
    lines_of(rnd()%nl,lines); int g=rnd()%ngl;
    for(i=0;i<p;i++){ b[i]=0; for(j=0;j<p;j++) if(gl[g][i]>>j&1) b[i]^=lines[j]; }
    cub t0,t1; memset(&t0,0,sizeof t0); memset(&t1,0,sizeof t1);
    for(i=0;i<p;i++){ u64 q[2]; q[0]=rnd(); q[1]=rnd()&((1ULL<<(npair>64?npair-64:0))-1); if(npair<64) q[0]&=(1ULL<<npair)-1;
      mul(a[i],q,&t0); mul(b[i],q,&t1); }
    if(!setup(a,&t0)){ printf("CONTROL FAIL setup\n"); exit(1); }
    buildWl(lines); T1=t1; int s=solve_g(gl[g]); found+=s;
    int s2=naive(a,b,&t0,&t1); agree+=(s==s2);
    int bit=rnd()%ncub; T1.w[bit>>6]^=1ULL<<(bit&63); int s3=solve_g(gl[g]); cub t1p=T1; int s4=naive(a,b,&t0,&t1p); pert+=s3; agree+=(s3==s4);
  }
  printf("controls: planted solutions found %d/%d; one-bit perturbations still solvable %d/%d; fast = naive in %d/%d\n",found,ntr,pert,ntr,agree,2*ntr);
}
int main(int argc,char **argv){
  int i; if(argc<2) return 1; p=atoi(argv[1]); n=3*p; if(p<2||p>MAXP||argc<n+5) return 1;
  for(i=0;i<n;i++) r1[i]=atoi(argv[2+i]);
  const char *cv=argv[n+2]; int part=atoi(argv[n+3]), nparts=atoi(argv[n+4]); int ne= argc>n+5? atoi(argv[n+5]):0; coordonly= argc>n+6? atoi(argv[n+6]):0;
  init(); gengl();
  int maxshare=0,j,k,l; for(i=0;i<p;i++)for(j=0;j<p;j++){int s=0; for(k=0;k<3;k++)for(l=0;l<3;l++) if(r1[3*j+k]==3*i+l) s++; if(s>maxshare) maxshare=s;}
  printf("p=%d |GL|=%d row1:",p,ngl); for(i=0;i<n;i++) printf("%s%d",i%3?",":" ",r1[i]); printf("  max cross intersection %d\n",maxshare);
  if(part==0) controls(200);
  long tot=1; for(i=0;i<p;i++) tot*=3;
  long first= strcmp(cv,"all")? -1:0;
  for(long ci= first<0?0:0; ci<(first<0?1:tot); ci++){
    if(first<0) for(i=0;i<p;i++) cover[i]=cv[i]-'0'; else { long y=ci; for(i=0;i<p;i++){cover[i]=y%3; y/=3;} }
    long nsys=0,nchk=0,ncoord=0,solcoord=0; long sol=run_cover(part,nparts,ne,&nsys,&nchk,&ncoord,&solcoord);
    printf("cover "); for(i=0;i<p;i++) printf("%d",cover[i]);
    printf(" part %d/%d: K=%d systems %ld solvable %ld | coordinate second cover (LB43): systems %ld solvable %ld | naive cross-checks %ld (all agree)\n",part,nparts,K,nsys,sol,ncoord,solcoord,nchk);
    fflush(stdout);
  }
  return 0;
}
