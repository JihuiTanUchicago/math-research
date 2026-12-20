/* Audit run 325 (pass 2 of rows 26c-21r, 26c-21s): R140 / R142 over F_2 from the statement.
 * Reformulation (derived by the auditor, not taken from the proof of R142):
 *   <r> = S_1 + ... + S_m with stars S_i = u_i(x)u'_i(x)w_i + u_i(x)v'_i(x)w'_i + v_i(x)u'_i(x)w'_i
 *   iff there are "pencils" P_i = span{X_i = u'_i w_i^T + v'_i w'_i^T, Y_i = u'_i w'_i^T} in r x r matrices
 *   with D_r = span{E_11..E_rr} contained in P_1 + ... + P_m
 *   (S_i = u_i (x) X_i + v_i (x) Y_i; the e_l-slices of <r> are the E_ll; conversely write
 *   E_ll = sum_i a_li X_i + b_li Y_i and put u_i = sum_l a_li e_l, v_i = sum_l b_li e_l).
 * Usage: prog r m   (r <= 4, m = 2 or 3). Exhaustive over all pencils (deduplicated as subspaces).
 * For m = 3 the first pencil runs over representatives of the S_r orbits (simultaneous row/column
 * permutations, which preserve D_r and the set of pencils).
 * gcc -O2 -o p2 audit_r655_r660_pencils_f2_pass2.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
static int r, nb;
typedef struct { u32 a, b; } pen;           /* reduced basis, a > b, b may be 0, a may be 0 */
static pen *P; static long N;
static int cmp(const void *x, const void *y){ const pen *p=x,*q=y; if(p->a!=q->a) return p->a<q->a?-1:1; if(p->b!=q->b) return p->b<q->b?-1:1; return 0; }
static u32 outer(u32 x, u32 y){ u32 m=0; for(int i=0;i<r;i++) if(x>>i&1) m|= y<<(i*r); return m; }
static int hb(u32 x){ return 31-__builtin_clz(x); }
static pen canon(u32 X, u32 Y){ pen p; if(X<Y){u32 t=X;X=Y;Y=t;} if(X&&Y&&hb(X)==hb(Y)){ Y^=X; }
  if(X<Y){u32 t=X;X=Y;Y=t;} if(Y && (X>>hb(Y)&1)) X^=Y; p.a=X; p.b=Y; return p; }
/* echelon basis indexed by leading bit */
static int ins(u32 *B, u32 v){ while(v){ int h=hb(v); if(!B[h]){B[h]=v;return 1;} v^=B[h]; } return 0; }
static u32 red(const u32 *B, u32 v){ while(v){ int h=hb(v); if(!B[h]) return v; v^=B[h]; } return 0; }
static u32 perm_mat(u32 M, const int *s){ u32 o=0; for(int i=0;i<r;i++) for(int j=0;j<r;j++) if(M>>(i*r+j)&1) o|=1u<<(s[i]*r+s[j]); return o; }
int main(int argc,char**argv){
  r=atoi(argv[1]); int m=atoi(argv[2]); nb=r*r; long tot=1L<<(4*r);
  P=malloc(sizeof(pen)*tot); N=0;
  for(long c=0;c<tot;c++){ u32 up=c&((1<<r)-1), vp=(c>>r)&((1<<r)-1), w=(c>>2*r)&((1<<r)-1), wp=(c>>3*r)&((1<<r)-1);
    P[N++]=canon(outer(up,w)^outer(vp,wp), outer(up,wp)); }
  qsort(P,N,sizeof(pen),cmp); long k=0; for(long i=0;i<N;i++) if(i==0||cmp(&P[i],&P[k-1])) P[k++]=P[i]; N=k;
  printf("r=%d m=%d over F_2: %ld distinct pencils (as subspaces, dim <= 2)\n",r,m,N);
  u32 E[4]; for(int l=0;l<r;l++) E[l]=1u<<(l*r+l);
  long sol=0, surv=0, outerreps=0;
  if(m==2){
    for(long i=0;i<N;i++) for(long j=i;j<N;j++){ u32 B[16]={0}; ins(B,P[i].a);ins(B,P[i].b);ins(B,P[j].a);ins(B,P[j].b);
      int ok=1; for(int l=0;l<r&&ok;l++) if(red(B,E[l])) ok=0; if(ok){ if(!sol) printf("  solution: pencils (%x,%x) (%x,%x)\n",P[i].a,P[i].b,P[j].a,P[j].b); sol++; } }
    printf("pairs with D_%d inside P1+P2: %ld  => <%d> %s a sum of 2 stars over F_2\n",r,sol,r,sol?"IS":"is NOT");
  } else {
    int perms[24][4], np=0; int s[4]={0,1,2,3};
    /* all permutations of r letters */
    int idx[4]; for(idx[0]=0;idx[0]<r;idx[0]++)for(idx[1]=0;idx[1]<r;idx[1]++)for(idx[2]=0;idx[2]<(r>2?r:1);idx[2]++)for(idx[3]=0;idx[3]<(r>3?r:1);idx[3]++){
      int used=0,ok=1; for(int i=0;i<r;i++){ if(used>>idx[i]&1) ok=0; used|=1<<idx[i]; } if(ok){ for(int i=0;i<r;i++) perms[np][i]=idx[i]; np++; } }
    (void)s;
    for(long i=0;i<N;i++){
      int rep=1; for(int q=0;q<np&&rep;q++){ pen t=canon(perm_mat(P[i].a,perms[q]),perm_mat(P[i].b,perms[q])); if(cmp(&t,&P[i])<0) rep=0; }
      if(!rep) continue; outerreps++;
      for(long j=0;j<N;j++){ u32 B[16]={0}; ins(B,P[i].a);ins(B,P[i].b);ins(B,P[j].a);ins(B,P[j].b);
        u32 C[16]={0}; int c=0; u32 res[4]; for(int l=0;l<r;l++){ res[l]=red(B,E[l]); c+=ins(C,res[l]); }
        if(c>2) continue; surv++;
        for(long k2=0;k2<N;k2++){ u32 B2[16]; memcpy(B2,B,sizeof B); ins(B2,P[k2].a); ins(B2,P[k2].b);
          int ok=1; for(int l=0;l<r&&ok;l++) if(red(B2,res[l])) ok=0;
          if(ok){ if(!sol) printf("  solution: pencils (%x,%x) (%x,%x) (%x,%x)\n",P[i].a,P[i].b,P[j].a,P[j].b,P[k2].a,P[k2].b); sol++; } } } }
    printf("first pencil: %ld orbit representatives under S_%d; pairs (P1,P2) with codim of D in P1+P2 at most 2: %ld\n",outerreps,r,surv);
    printf("triples with D_%d inside P1+P2+P3: %ld  => <%d> %s a sum of 3 stars over F_2\n",r,sol,r,sol?"IS":"is NOT");
  }
  return 0; }
