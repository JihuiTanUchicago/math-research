/* Second AI audit, item 25b-1, pass 2: independent program for the table of
   section 4 of proofs/R034_GENERALIZATION_CLAUDE_01.md (criterion R035 at
   p = 5).  Written from the text; experiments/a-strength/r351.c was not
   read (only its output lines).  Conventions inferred from the counts of
   the table: P' = (one orbit representative of the 15 translation orbits
   of cross monomials) + (a set of at most KP-1 of the 75 cross monomials,
   added modulo 2, so P' may lose its first monomial); P = a nonempty set of
   at most KQ cross monomials.
     gcc -O2 -o sec4 audit_r034_claude_sec4_pass2.c ; ./sec4 KP KQ
   Variables: y_i = i, z_i = 5+i, w_i = 10+i; g: y, z -> +1, w -> +2.
   Tr(v m) for a variable v and a monomial m is the orbit class of v m
   (0 if v divides m); S(P,P') = span of Tr(v P), Tr(v P') over the 15
   variables v, in F_2^{91} (orbit classes of cubic monomials); row a is
   covered iff the class of y_0 z_a w_a is in S.  Valid iff Tr(P P') = 0 in
   F_2^{273} (orbit classes of quartic monomials). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static int shiftv(int v, int j){ int g = v/5, i = v%5; return g*5 + (i + j*(g==2?2:1))%5; }
static int canon(int mask){ int best = 1<<30; for(int j=0;j<5;j++){ int m=0; for(int v=0;v<15;v++) if(mask>>v&1) m|=1<<shiftv(v,j); if(m<best) best=m; } return best; }
static int cid[32768], ncub=0, nquar=0;
static int cls(int mask, int *n){ int c=canon(mask); if(cid[c]<0) cid[c]=(*n)++; return cid[c]; }
static int mon[75], nm=0;
static u128 gen[75][15];              /* Tr(v m) as a unit vector (or 0) */
typedef struct { u64 w[5]; } q273;
static q273 qq[75][75];               /* Tr(m m') */
static int rows5[5];
static inline void qx(q273 *a, const q273 *b){ for(int i=0;i<5;i++) a->w[i]^=b->w[i]; }
static inline int qz(const q273 *a){ return !(a->w[0]|a->w[1]|a->w[2]|a->w[3]|a->w[4]); }
static u64 hist[6], pairs=0, valid=0;
static int KP, KQ;
static int Pp[4], np;                 /* P' as a list (after cancellation) */
static q273 qm[75];                   /* Tr(m P') for the current P' */
static u128 basep[15];                /* Tr(v P') */
static void evaluate(const int *P, int n){
  u128 piv[91]; int hb[91]; int r=0;
  for(int side=0; side<2; side++) for(int v=0;v<15;v++){
    u128 x=0;
    if(side==0) x=basep[v]; else for(int i=0;i<n;i++) x^=gen[P[i]][v];
    for(int i=0;i<r;i++) if(x>>hb[i]&1) x^=piv[i];
    if(x){ int h=0; u128 t=x; while(t>>=1) h++; piv[r]=x; hb[r]=h; r++; }
  }
  int c=0;
  for(int a=0;a<5;a++){ u128 x=(u128)1<<rows5[a]; for(int i=0;i<r;i++) if(x>>hb[i]&1) x^=piv[i]; c += (x==0); }
  hist[c]++;
}
static void loopP(void){
  int P[3];
  for(int a=0;a<75;a++){
    q273 s1=qm[a]; P[0]=a; pairs++;
    if(qz(&s1)){ valid++; evaluate(P,1); }
    if(KQ<2) continue;
    for(int b=a+1;b<75;b++){
      q273 s2=s1; qx(&s2,&qm[b]); P[1]=b; pairs++;
      if(qz(&s2)){ valid++; evaluate(P,2); }
      if(KQ<3) continue;
      for(int c=b+1;c<75;c++){
        q273 s3=s2; qx(&s3,&qm[c]); P[2]=c; pairs++;
        if(qz(&s3)){ valid++; evaluate(P,3); }
        if(KQ<4) continue;
        for(int d=c+1;d<75;d++){
          q273 s4=s3; qx(&s4,&qm[d]); int Q[6]={a,b,c,d,0,0}; pairs++;
          if(qz(&s4)){ valid++; evaluate(Q,4); }
          if(KQ<5) continue;
          for(int e=d+1;e<75;e++){
            q273 s5=s4; qx(&s5,&qm[e]); Q[4]=e; pairs++;
            if(qz(&s5)){ valid++; evaluate(Q,5); }
            if(KQ<6) continue;
            for(int f=e+1;f<75;f++){
              q273 s6=s5; qx(&s6,&qm[f]); Q[5]=f; pairs++;
              if(qz(&s6)){ valid++; evaluate(Q,6); }
            }
          }
        }
      }
    }
  }
}
static void setPp(int rep, const int *E, int ne){
  char in[75]; memset(in,0,75); in[rep]^=1; for(int i=0;i<ne;i++) in[E[i]]^=1;
  np=0; for(int m=0;m<75;m++) if(in[m]) Pp[np++]=m;
  for(int m=0;m<75;m++){ memset(&qm[m],0,sizeof(q273)); for(int i=0;i<np;i++) qx(&qm[m],&qq[m][Pp[i]]); }
  for(int v=0;v<15;v++){ basep[v]=0; for(int i=0;i<np;i++) basep[v]^=gen[Pp[i]][v]; }
  loopP();
}
int main(int argc, char **argv){
  KP=atoi(argv[1]); KQ=atoi(argv[2]);
  for(int u=0;u<15;u++) for(int v=u+1;v<15;v++) if(u/5!=v/5) mon[nm++]=(1<<u)|(1<<v);
  memset(cid,-1,sizeof cid);
  for(int m=0;m<75;m++) for(int v=0;v<15;v++) gen[m][v] = (mon[m]>>v&1) ? 0 : (u128)1<<cls(mon[m]|1<<v,&ncub);
  for(int a=0;a<5;a++) rows5[a]=cls(1|(1<<(5+a))|(1<<(10+a)),&ncub);
  int base=ncub; nquar=ncub;      /* one id counter for both degrees; quartic ids are shifted by base */
  for(int m=0;m<75;m++) for(int k=0;k<75;k++){ memset(&qq[m][k],0,sizeof(q273)); if(!(mon[m]&mon[k])){ int c=cls(mon[m]|mon[k],&nquar)-base; if(c<0){fprintf(stderr,"class clash\n");return 1;} qq[m][k].w[c>>6]|=1ULL<<(c&63);} }
  nquar-=base;
  int reps[75], nr=0;
  for(int m=0;m<75;m++) if(canon(mon[m])==mon[m]) reps[nr++]=m;
  printf("cross monomials %d, cubic classes used %d, quartic classes used %d, orbit representatives %d\n", nm, ncub, nquar, nr);
  for(int i=0;i<nr;i++){
    int E[2];
    setPp(reps[i],E,0);
    if(KP>=2) for(int a=0;a<75;a++){ E[0]=a; setPp(reps[i],E,1);
      if(KP>=3) for(int b=a+1;b<75;b++){ E[1]=b; setPp(reps[i],E,2); } }
  }
  printf("p 5, |P'| <= %d, |P| <= %d: pairs %llu, valid %llu, rows covered 0..5: %llu / %llu / %llu / %llu / %llu / %llu\n", KP, KQ, pairs, valid, hist[0],hist[1],hist[2],hist[3],hist[4],hist[5]);
  return 0;
}
