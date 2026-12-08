/* Audit run 116: independent tests for Sections 364 to 368 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
   (C1402 revised, C1403, CUBIC-REDUCE (a), C1404 / C1405 examples).
   X_T(Q,C) = rank((Q + sum_{l in T} C_l) restricted to T)/2 over F2.
   Build: gcc -O2 -o /tmp/cub audit_r1502_r1505_cubic.c -lm
   Modes: exh N        all (C,Q) on N <= 5 variables (N = 6: all C with Q = 0)
          rnd N M seed M random pairs (C,Q) on N <= 16 variables (monomial density random)
          tri N        triangle parity on K_N (N = 5, 6), Q = 0
          mono "abc def ..." [pivot j s]  cubic given by monomials (digits), Q = 0: C1402 ratios, C1404 / C1405 at each pivot */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 16
static int n; static int nm; static int mon[600][3]; static unsigned monmask[600];
static unsigned Q[MAXN];
static int rank_on(unsigned *a, unsigned T){ unsigned r[MAXN]; int k=0,rk=0; for(int i=0;i<n;i++) if(T>>i&1) r[k++]=a[i]&T;
  for(int c=0;c<n;c++){ if(!(T>>c&1)) continue; int p=-1; for(int i=rk;i<k;i++) if(r[i]>>c&1){p=i;break;} if(p<0) continue;
    unsigned t=r[p]; r[p]=r[rk]; r[rk]=t; for(int i=0;i<k;i++) if(i!=rk && (r[i]>>c&1)) r[i]^=r[rk]; rk++; } return rk; }
static void MT(unsigned T, unsigned *a){ for(int i=0;i<n;i++) a[i]=Q[i];
  for(int m=0;m<nm;m++){ int *v=mon[m]; for(int z=0;z<3;z++){ int l=v[z],x=v[(z+1)%3],y=v[(z+2)%3]; if(T>>l&1){ a[x]^=1u<<y; a[y]^=1u<<x; } } } }
static int XT(unsigned T){ unsigned a[MAXN]; MT(T,a); return rank_on(a,T)/2; }
static int nu_rec(int start, unsigned used){ int best=0; for(int m=start;m<nm;m++) if(!(monmask[m]&used)){ int v=1+nu_rec(m+1,used|monmask[m]); if(v>best) best=v; } return best; }
static double binom_tail(int t,double p,int j){ double s=0; for(int i=j;i<=t;i++){ double c=1; for(int u=0;u<i;u++) c=c*(t-u)/(u+1); s+=c*pow(p,i)*pow(1-p,t-i);} return s; }
/* cnt[m][x] = number of T with |T| = m, X_T = x */
static long cnt[MAXN+1][MAXN];
static void fill(void){ memset(cnt,0,sizeof cnt); for(unsigned T=0;T<(1u<<n);T++) cnt[__builtin_popcount(T)][XT(T)]++; }
static double tail(double s,int j){ double r=0; for(int m=0;m<=n;m++){ long c=0; for(int x=j;x<MAXN;x++) c+=cnt[m][x]; if(c) r+=c*pow(s,m)*pow(1-s,n-m);} return r; }
/* min over grid s=k/40 (k=1..kmax), j=1..t of tail(s,j)/P(Bin(t,s^3)>=j) */
static double minratio(int t,int kmax){ double best=1e300; for(int k=1;k<=kmax;k++){ double s=k/40.0; for(int j=1;j<=t;j++){ double b=binom_tail(t,s*s*s,j); double r=tail(s,j)/b; if(r<best) best=r; } } return best; }
static void setmon(int m,int a,int b,int c){ mon[m][0]=a;mon[m][1]=b;mon[m][2]=c; monmask[m]=1u<<a|1u<<b|1u<<c; }
static int allm[600][3]; static int nall;
static void gen_all(void){ nall=0; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){allm[nall][0]=a;allm[nall][1]=b;allm[nall][2]=c;nall++;} }
static void setC(unsigned long code){ nm=0; for(int m=0;m<nall;m++) if(code>>m&1){ setmon(nm,allm[m][0],allm[m][1],allm[m][2]); nm++; } }
static void setQ(unsigned long code){ int e=0; memset(Q,0,sizeof Q); for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){ if(code>>e&1){Q[a]|=1u<<b;Q[b]|=1u<<a;} e++; } }
/* CUBIC-REDUCE (a): M_T | T' == (Q + sum_{l in P} C_l + sum_{l in T'} C'_l) | T' for pivot monomial pm */
static long check_reduce(int pm){ long bad=0; unsigned piv=monmask[pm];
  for(unsigned T=0;T<(1u<<n);T++){ unsigned Tp=T&~piv,P=T&piv; unsigned a[MAXN],b[MAXN]; MT(T,a);
    for(int i=0;i<n;i++) b[i]=Q[i];
    for(int m=0;m<nm;m++){ int *v=mon[m]; int disj=!(monmask[m]&piv); for(int z=0;z<3;z++){ int l=v[z],x=v[(z+1)%3],y=v[(z+2)%3];
        if((P>>l&1) || (disj && (Tp>>l&1))){ b[x]^=1u<<y; b[y]^=1u<<x; } } }
    for(int i=0;i<n;i++) if((Tp>>i&1) && ((a[i]^b[i])&Tp)) bad++; } return bad; }
/* on-D statistics for pivot pm: distributions of X and X' given D, by |T'| */
static long cX[MAXN+1][MAXN], cXp[MAXN+1][MAXN]; static long pointfail, inc[8];
static void onD(int pm){ unsigned piv=monmask[pm]; memset(cX,0,sizeof cX); memset(cXp,0,sizeof cXp); pointfail=0; memset(inc,0,sizeof inc);
  for(unsigned T=0;T<(1u<<n);T++){ if((T&piv)!=piv) continue; unsigned Tp=T&~piv; unsigned a[MAXN]; MT(T,a); int x=rank_on(a,T)/2, xp=rank_on(a,Tp)/2;
    int m=__builtin_popcount(Tp); cX[m][x]++; cXp[m][xp]++; if(x<xp+1) pointfail++; inc[x-xp]++; } }
static double tailD(long c[][MAXN],double s,int j){ int N=n-3; double r=0; for(int m=0;m<=N;m++){ long k=0; for(int x=(j<0?0:j);x<MAXN;x++) k+=c[m][x]; if(k) r+=k*pow(s,m)*pow(1-s,N-m);} return r; }
static unsigned long long rs; static unsigned long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
int main(int argc,char**argv){ if(argc<3) return 1;
  if(!strcmp(argv[1],"exh")){ n=atoi(argv[2]); gen_all(); int ne=n*(n-1)/2; unsigned long nQ=(n<=5)?(1ul<<ne):1; long pairs=0,fail=0,failhi=0; double gmin=1e300; unsigned long aC=0,aQ=0; long redbad=0;
    for(unsigned long c=1;c<(1ul<<nall);c++){ setC(c); int nu=nu_rec(0,0);
      for(unsigned long q=0;q<nQ;q++){ setQ(q); fill(); pairs++; double r=minratio(nu,20); if(r<gmin){gmin=r;aC=c;aQ=q;} if(r<1-1e-12) fail++; if(minratio(nu,40)<1-1e-9) failhi++;
        if(n<=5 && (q%37==0)) for(int m=0;m<nm;m++) redbad+=check_reduce(m); } }
    if(n==6){ long nu2=0,j1=0,j2=0,nox2=0; double mpos=1e300; for(unsigned long c=1;c<(1ul<<nall);c++){ setC(c); if(nu_rec(0,0)!=2) continue; nu2++; setQ(0); fill(); long big=0; for(int m=0;m<=n;m++)for(int x=2;x<MAXN;x++) big+=cnt[m][x]; double r1=1e300,r2=1e300; for(int k=1;k<=20;k++){ double s=k/40.0,p=s*s*s; double a=tail(s,1)/binom_tail(2,p,1),b=tail(s,2)/binom_tail(2,p,2); if(a<r1)r1=a; if(b<r2)r2=b; } { static long lapfail=0; static double lapworst=0; for(int k=1;k<=20;k++){ double s=k/40.0,e=0; for(int m=0;m<=n;m++)for(int x=0;x<4;x++) if(cnt[m][x]) e+=cnt[m][x]*pow(s,m)*pow(1-s,n-m)*pow(0.5,x); double bd=pow(1-s*s*s/2,2); if(e/bd>lapworst) lapworst=e/bd; if(e>bd*(1+1e-12)){ lapfail++; break; } } if(c==(1ul<<nall)-1 || c>=(1ul<<nall)-64) { static int done=0; if(!done && c>=(1ul<<nall)-2){ done=1; printf("  weak form E_T[2^(-X_T)] <= (1 - s^3/2)^2 on nu = 2 cubics: failures %ld, largest ratio %.6f (partial: printed near the end of the loop)\n",lapfail,lapworst); } } }
      if(r1<1-1e-12) j1++; if(r2<1-1e-12){ j2++; if(!big) nox2++; else if(r2<mpos) mpos=r2; } }
      printf("exh N=6 detail (Q = 0): cubics with nu = 2: %ld; failing at j = 1: %ld; failing at j = 2: %ld, of which with no T of X_T >= 2: %ld; smallest ratio among the others %.4g\n",nu2,j1,j2,nox2,mpos); }
    printf("exh N=%d: %ld pairs (C,Q); C1403 failures on s=k/40<=1/2: %ld; min ratio %.6f at C=%lu Q=%lu; pairs failing somewhere on s<=1: %ld; CUBIC-REDUCE (a) mismatches: %ld\n",n,pairs,fail,gmin,aC,aQ,failhi,redbad); }
  else if(!strcmp(argv[1],"rnd")){ n=atoi(argv[2]); long M=atol(argv[3]); rs=atol(argv[4])*2654435761ull+88172645463325252ull; gen_all(); long fail=0,failhi=0,redbad=0,c4fail=0,c4piv=0,c5fail=0,c5none=0,pf=0,pt=0; double gmin=1e300; long nuh[8]={0};
    for(long it=0;it<M;it++){ int dens=1+rnd()%6; nm=0; for(int m=0;m<nall;m++) if(rnd()%16<(unsigned)dens && nm<40){ setmon(nm,allm[m][0],allm[m][1],allm[m][2]); nm++; } if(!nm){it--;continue;}
      int qd=rnd()%9; memset(Q,0,sizeof Q); for(int a=0;a<n;a++)for(int b=a+1;b<n;b++) if(rnd()%16<(unsigned)qd){Q[a]|=1u<<b;Q[b]|=1u<<a;}
      int nu=nu_rec(0,0); nuh[nu]++; fill(); double r=minratio(nu,20); if(r<gmin) gmin=r; if(r<1-1e-12){ fail++; if(fail<=3){ printf("C1403 FAIL ratio %.6f nu=%d monomials:",r,nu); for(int m=0;m<nm;m++) printf(" %d%d%d",mon[m][0],mon[m][1],mon[m][2]); printf(" Q:"); for(int a=0;a<n;a++)for(int b=a+1;b<n;b++) if(Q[a]>>b&1) printf(" %d%d",a,b); printf("\n"); } }
      if(minratio(nu,40)<1-1e-9) failhi++;
      int some5=0,npv=0;
      for(int m=0;m<nm;m++){ /* pivot in a maximum disjoint family: nu of monomials disjoint from m equals nu-1 */
        int keep=nm; int sm[600][3]; unsigned smm[600]; memcpy(sm,mon,sizeof(int)*3*nm); memcpy(smm,monmask,sizeof(unsigned)*nm); unsigned piv=monmask[m]; int k=0; for(int i=0;i<keep;i++) if(!(smm[i]&piv)){ setmon(k,sm[i][0],sm[i][1],sm[i][2]); k++; } nm=k; int nu2=nu_rec(0,0); nm=keep; memcpy(mon,sm,sizeof(int)*3*nm); memcpy(monmask,smm,sizeof(unsigned)*nm);
        if(nu2!=nu-1) continue; npv++; c4piv++; if(it%50==0) redbad+=check_reduce(m); onD(m); pf+=pointfail; for(int i=0;i<8;i++) pt+=inc[i];
        int f4=0,f5=0; for(int kk=1;kk<=20;kk++){ double s=kk/40.0; for(int j=1;j<=nu+3;j++){ double lhs=tailD(cX,s,j); if(j<=nu && lhs<binom_tail(nu-1,s*s*s,j-1)*(1-1e-12)-1e-15) f4=1; if(lhs<tailD(cXp,s,j-1)*(1-1e-12)-1e-15) f5=1; } }
        c4fail+=f4; c5fail+=f5; if(!f5) some5=1; }
      if(npv && !some5) c5none++; }
    printf("rnd N=%d M=%ld: nu histogram %ld %ld %ld %ld %ld %ld; C1403 failures (s<=1/2): %ld, min ratio %.6f; failing somewhere on s<=1: %ld\n",n,M,nuh[0],nuh[1],nuh[2],nuh[3],nuh[4],nuh[5],fail,gmin,failhi);
    printf("  pivots %ld: C1404 fails %ld, C1405 fails %ld, pairs with no C1405 pivot %ld; pointwise (A) fails %ld of %ld (T,pivot); CUBIC-REDUCE (a) mismatches %ld\n",c4piv,c4fail,c5fail,c5none,pf,pt,redbad); }
  else if(!strcmp(argv[1],"tri")){ int N=atoi(argv[2]); int id[8][8],e=0; for(int a=0;a<N;a++)for(int b=a+1;b<N;b++) id[a][b]=id[b][a]=e++; n=e; nm=0; memset(Q,0,sizeof Q);
    for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)for(int c=b+1;c<N;c++){ setmon(nm,id[a][b],id[a][c],id[b][c]); nm++; }
    int nu=nu_rec(0,0); fill(); int mx=0; for(int m=0;m<=n;m++)for(int x=0;x<MAXN;x++) if(cnt[m][x]&&x>mx) mx=x; int xv=XT((1u<<n)-1);
    printf("K_%d: %d variables, %d monomials, nu=%d, X_V=%d, max X_T=%d\n",N,n,nm,nu,xv,mx);
    for(int t=1;t<=nu;t++) printf("  t=%d: min ratio s<=1/2: %.2f ; s<=1: %.2f\n",t,minratio(t,20),minratio(t,40)); }
  else if(!strcmp(argv[1],"mono")){ char *p=argv[2]; nm=0; n=0; memset(Q,0,sizeof Q); while(*p){ while(*p==' ')p++; if(!*p)break; int a=p[0]-'0',b=p[1]-'0',c=p[2]-'0'; setmon(nm,a,b,c); nm++; if(a>=n)n=a+1; if(b>=n)n=b+1; if(c>=n)n=c+1; p+=3; }
    int nu=nu_rec(0,0); fill(); printf("n=%d monomials=%d nu=%d; C1402 min ratio s<=1/2: %.4f, s<=1: %.4f\n",n,nm,nu,minratio(nu,20),minratio(nu,40));
    for(int m=0;m<nm;m++){ onD(m); int f4=0,f5=0; double w4=1e300; double ws=0; int wj=0; for(int kk=1;kk<=20;kk++){ double s=kk/40.0; for(int j=1;j<=nu+3;j++){ double lhs=tailD(cX,s,j); if(j<=nu){ double b=binom_tail(nu-1,s*s*s,j-1); if(lhs<b*(1-1e-12)) f4=1; if(lhs/b<w4) w4=lhs/b; } double rhs=tailD(cXp,s,j-1); if(lhs<rhs*(1-1e-12)-1e-15){ if(!f5){ws=s;wj=j;} f5=1; } } }
      printf("  pivot %d%d%d: C1404 %s (min ratio %.4f), C1405 %s",mon[m][0],mon[m][1],mon[m][2],f4?"FAILS":"holds",w4,f5?"FAILS":"holds"); if(f5) printf(" (first at s=%.3f j=%d: %.3e < %.3e)",ws,wj,tailD(cX,ws,wj),tailD(cXp,ws,wj-1)); printf("; increments 0..3: %ld %ld %ld %ld; pointwise fails %ld\n",inc[0],inc[1],inc[2],inc[3],pointfail); } }
  return 0; }
