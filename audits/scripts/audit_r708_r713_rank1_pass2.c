/* Audit run 330 (pass 2 of rounds 708 to 713). Copy of audit_r674_r684_full_pass2.c (run 327) with one
   more mode:  mode 2: print only the full restrictions in which every a-group matrix has rank one
   (D is a permutation matrix over F_2), then "E <all full> <all-rank-1 full>".
   Build: gcc -O2 -o full_r1 audit_r708_r713_rank1_pass2.c
   Original header follows. */
/* Audit run 327 (pass 2 of rounds 674 to 684 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md).
   Full restrictions over F_2 of a support Z with d a-values, by exhaustion.
   A full restriction (round 675, format reduction) is a pair B (d x nb), C (d x nc) such that
   every a-slice M_p = sum_{(p,b,c) in Z} B e_b (C e_c)^T is diagonal and the d x d matrix
   D = (diag M_p)_p is invertible.
   Method: enumerate all B.  For fixed B the conditions on row l of C are linear:
   row l = v in F_2^nc is admissible iff for every p the vector m_p(v) = sum_{(p,b,c), v_c = 1} B e_b
   is a multiple of e_l; then column l of D is (m_p(v)_l)_p.  All v are enumerated.
   Input (stdin), records:  mode d nb nc m   then m triples a b c   (a < d <= 4, nb <= 6, nc <= 10)
   mode 0: print "1" if a full restriction exists, else "0".
   mode 1: print every full restriction as a line
             R  B e_0 ... B e_{nb-1}  |  row_0(C) ... row_{d-1}(C)      (bit masks)
           then "E <count>".
   Build: gcc -O2 -o full_f2 audit_r674_r684_full_pass2.c */
#include <stdio.h>
#include <string.h>
static int d, nb, nc, m, ca[64], cb[64], cc[64];
static int rankd(const int *col){ /* rank of d vectors of d bits */
  int bas[4]={0,0,0,0}, rk=0;
  for(int i=0;i<d;i++){ int x=col[i]; for(int b=d-1;b>=0&&x;b--) if(x>>b&1){ if(bas[b]) x^=bas[b]; else {bas[b]=x; rk++; x=0;} } }
  return rk;
}
int main(void){
  int mode;
  static unsigned mm[1<<10];
  static int lst[4][1<<10], cnt[4], dcol[4][1<<10];
  while(scanf("%d %d %d %d %d",&mode,&d,&nb,&nc,&m)==5){
    for(int i=0;i<m;i++) scanf("%d %d %d",&ca[i],&cb[i],&cc[i]);
    if(d>4||d*nb>24||nc>10){ printf("-1\n"); continue; }
    unsigned lmask[4]; for(int l=0;l<d;l++){ lmask[l]=0; for(int p=0;p<d;p++) lmask[l]|=1u<<(p*d+l); }
    unsigned long long NB=1ULL<<(d*nb), total=0, nr1=0; int found=0; unsigned cm=(1u<<d)-1;
    for(unsigned long long Bm=0;Bm<NB;Bm++){
      int bv[8]; for(int i=0;i<nb;i++) bv[i]=(Bm>>(d*i))&cm;
      unsigned G[10]; memset(G,0,sizeof G);
      for(int i=0;i<m;i++) G[cc[i]]^=(unsigned)bv[cb[i]]<<(ca[i]*d);
      mm[0]=0; for(int l=0;l<d;l++) cnt[l]=0;
      for(unsigned v=1;v<(1u<<nc);v++){
        mm[v]=mm[v&(v-1)]^G[__builtin_ctz(v)];
        for(int l=0;l<d;l++) if(!(mm[v]&~lmask[l])){
          int col=0; for(int p=0;p<d;p++) if(mm[v]>>(p*d+l)&1) col|=1<<p;
          if(col){ lst[l][cnt[l]]=v; dcol[l][cnt[l]]=col; cnt[l]++; }
        }
      }
      int ok=1; for(int l=0;l<d;l++) if(!cnt[l]) ok=0;
      if(!ok) continue;
      int idx[4]={0,0,0,0};
      for(;;){
        int col[4]; for(int l=0;l<d;l++) col[l]=dcol[l][idx[l]];
        if(rankd(col)==d){
          found=1; total++;
          if(mode==0) break;
          if(mode==2){ int r1=1; for(int l=0;l<d;l++) if(__builtin_popcount(col[l])!=1) r1=0; if(!r1) goto next; nr1++; }
          printf("R"); for(int i=0;i<nb;i++) printf(" %d",bv[i]); printf(" |");
          for(int l=0;l<d;l++) printf(" %d",lst[l][idx[l]]); printf("\n");
        }
        next:;
        int l=0; while(l<d){ if(++idx[l]<cnt[l]) break; idx[l]=0; l++; }
        if(l==d) break;
      }
      if(mode==0&&found) break;
    }
    if(mode==0) printf("%d\n",found); else if(mode==2) printf("E %llu %llu\n",total,nr1); else printf("E %llu\n",total);
    fflush(stdout);
  }
  return 0;
}
