/* Audit run 325 (pass 2 of row 26c-21r): R140, Q(W (+) W) = 2, tested from the statement over F_q, q prime.
 * <3> is a sum of two stars iff D_3 = span{E_11,E_22,E_33} lies in P_1 + P_2 for two pencils
 *   P = span{X = u' w^T + v' w'^T, Y = u' w'^T}   (see audit_r655_r660_pencils_f2_pass2.c for the derivation).
 * Exhaustive: u', w' up to scalars (replacing u' by c u' gives the pencil of (u', v', c w, w'); replacing
 * w' by c w' gives the pencil of (u', c v', w, w')), v', w arbitrary.
 * Necessary condition used to cut the pair loop: dim(P1 + P2) <= 4 and D_3 inside, so the off-diagonal
 * parts of P1 + P2 span a space of dimension <= 1; hence each pencil has off-diagonal part 0 or a line,
 * and the two lines agree when both are nonzero. Pairs are formed inside each line class and between
 * the class 'off-diagonal part 0' and everything.
 * Control (argument 'c'): the same search for D_2 inside P1 + P2 in 2 x 2 blocks is replaced by a direct
 * positive control: with a third pencil added, D_3 inside P1 + P2 + E_33 must be found.
 * gcc -O2 -o pp audit_r655_pencils_fp_pass2.c ; ./pp q
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int q, inv[64];
typedef struct { u64 line, key; signed char b[2][9]; } rec;
static rec *R; static long N, cap;
static int cmp(const void*x,const void*y){ const rec*a=x,*b=y; if(a->line!=b->line) return a->line<b->line?-1:1; if(a->key!=b->key) return a->key<b->key?-1:1; return 0; }
/* row reduce k vectors of length 9 in place (RREF), return rank */
static int rref(signed char v[][9], int k){ int rk=0; for(int c=0;c<9&&rk<k;c++){ int p=-1; for(int i=rk;i<k;i++) if(v[i][c]){p=i;break;} if(p<0) continue;
    if(p!=rk){ signed char t[9]; memcpy(t,v[p],9); memcpy(v[p],v[rk],9); memcpy(v[rk],t,9);} int iv=inv[(int)v[rk][c]]; for(int j=0;j<9;j++) v[rk][j]=v[rk][j]*iv%q;
    for(int i=0;i<k;i++) if(i!=rk&&v[i][c]){ int f=v[i][c]; for(int j=0;j<9;j++) v[i][j]=((v[i][j]-f*v[rk][j])%q+q)%q; } rk++; }
  for(int i=rk;i<k;i++) memset(v[i],0,9); return rk; }
static int contains_D(const rec*a,const rec*b,int extraE33){ signed char v[8][9]; int k=0; memcpy(v[k++],a->b[0],9);memcpy(v[k++],a->b[1],9);memcpy(v[k++],b->b[0],9);memcpy(v[k++],b->b[1],9);
  if(extraE33){ memset(v[k],0,9); v[k][8]=1; k++; }
  int r0=rref(v,k); signed char w[8][9]; memcpy(w,v,sizeof v); for(int l=0;l<3;l++){ memset(w[k+l-0],0,9); } 
  signed char z[8][9]; int kk=0; for(int i=0;i<r0;i++) memcpy(z[kk++],v[i],9); for(int l=0;l<3;l++){ memset(z[kk],0,9); z[kk][4*l]=1; kk++; }
  return rref(z,kk)==r0; }
int main(int argc,char**argv){ q=atoi(argv[1]); for(int a=1;a<q;a++) for(int b=1;b<q;b++) if(a*b%q==1) inv[a]=b;
  int nv=q*q*q; int *norm=malloc(sizeof(int)*(nv+1)); int nn=0; norm[nn++]=0;
  for(int c=1;c<nv;c++){ int d[3]={c%q,c/q%q,c/q/q}; int f=d[0]?d[0]:d[1]?d[1]:d[2]; if(f==1) norm[nn++]=c; }
  cap=1<<20; R=malloc(sizeof(rec)*cap); N=0; long raw=0;
  for(int iu=0;iu<nn;iu++) for(int iw=0;iw<nn;iw++){ int up[3]={norm[iu]%q,norm[iu]/q%q,norm[iu]/q/q}, wp[3]={norm[iw]%q,norm[iw]/q%q,norm[iw]/q/q};
    for(int cv=0;cv<nv;cv++){ int vp[3]={cv%q,cv/q%q,cv/q/q}; for(int cw=0;cw<nv;cw++){ int w[3]={cw%q,cw/q%q,cw/q/q}; raw++;
      signed char v[2][9]; for(int i=0;i<3;i++)for(int j=0;j<3;j++){ v[0][3*i+j]=(up[i]*w[j]+vp[i]*wp[j])%q; v[1][3*i+j]=up[i]*wp[j]%q; }
      /* off-diagonal parts dependent? */
      static const int od[6]={1,2,3,5,6,7}; int dep=1; for(int a=0;a<6&&dep;a++)for(int b=a+1;b<6;b++) if((v[0][od[a]]*v[1][od[b]]-v[0][od[b]]*v[1][od[a]])%q){dep=0;break;}
      if(!dep) continue;
      rec t; /* line: normalised nonzero off-diagonal vector */
      const signed char *o=NULL; for(int a=0;a<6;a++) if(v[0][od[a]]){o=v[0];break;} if(!o) for(int a=0;a<6;a++) if(v[1][od[a]]){o=v[1];break;}
      t.line=0; if(o){ int f=0; for(int a=0;a<6;a++) if(o[od[a]]){f=inv[(int)o[od[a]]];break;} for(int a=0;a<6;a++) t.line=t.line*q+o[od[a]]*f%q; t.line+=1; }
      rref(v,2); memcpy(t.b,v,18); t.key=0; for(int i=0;i<2;i++)for(int j=0;j<9;j++) t.key=t.key*q+v[i][j];
      if(N==cap){cap*=2;R=realloc(R,sizeof(rec)*cap);} R[N++]=t; } } }
  qsort(R,N,sizeof(rec),cmp); long k=0; for(long i=0;i<N;i++) if(i==0||cmp(&R[i],&R[k-1])) R[k++]=R[i]; N=k;
  long nz=0; while(nz<N&&R[nz].line==0) nz++;
  printf("q=%d: %ld parameter tuples, %ld distinct pencils with off-diagonal part of dimension <= 1 (%ld inside D_3)\n",q,raw,N,nz);
  long pairs=0, sol=0, ctl=0, maxb=0;
  for(long i=0;i<nz;i++) for(long j=i;j<N;j++){ pairs++; if(contains_D(&R[i],&R[j],0)) sol++; if(contains_D(&R[i],&R[j],1)) ctl++; }
  for(long s=nz;s<N;){ long e=s; while(e<N&&R[e].line==R[s].line) e++; if(e-s>maxb) maxb=e-s;
    for(long i=s;i<e;i++) for(long j=i;j<e;j++){ pairs++; if(contains_D(&R[i],&R[j],0)) sol++; if(contains_D(&R[i],&R[j],1)) ctl++; } s=e; }
  printf("  pairs tested: %ld (largest line class %ld); pairs with D_3 inside P1+P2: %ld; control (D_3 inside P1+P2+<E_33>): %ld\n",pairs,maxb,sol,ctl);
  printf("  => over F_%d, <3> %s a sum of two stars, i.e. Q(W (+) W) %s\n",q,sol?"IS":"is NOT",sol?">= 3":"= 2");
  return 0; }
