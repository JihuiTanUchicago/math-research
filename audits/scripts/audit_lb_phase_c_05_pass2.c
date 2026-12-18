/* Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md, LB20 (claim).
 * Exhaustive test of "the divided square determines a nondegenerate bivector
 * on an 8-dimensional space over F_2": over ALL 2^28 bivectors K in
 * Lambda^2 F_2^8 count those with gamma_2(K) = gamma_2(K0), K0 the standard
 * symplectic form, and those with gamma_2(K) = 0.
 * Expected: 1 (only K0; all nondegenerate forms are GL_8-equivalent, so this
 * is injectivity of gamma_2 on nondegenerate forms against every bivector)
 * and 10796 = 1 + 255*254/6 (rank <= 2).
 * Second argument "6": the analogue in dimension 6 (2^15 bivectors),
 * expected 1 and 1 + 63*62/6 = 652; "4": dimension 4, where the statement
 * FAILS (gamma_2 is the Pfaffian): expected 28 and 36.
 * gcc -O2 -o /tmp/a/c5p2 audit_lb_phase_c_05_pass2.c && /tmp/a/c5p2 8
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
int main(int argc,char**argv){
  int n = argc>1 ? atoi(argv[1]) : 8;
  int pi[28], pj[28], np=0, idx4[256], n4=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){pi[np]=i;pj[np]=j;np++;}
  for(int m=0;m<(1<<n);m++) idx4[m] = (__builtin_popcount(m)==4) ? n4++ : -1;
  static u128 T[28][4][128];
  memset(T,0,sizeof T);
  for(int p=0;p<np;p++){int mp=(1<<pi[p])|(1<<pj[p]);
    for(int c=0;c<4;c++)for(int v=0;v<128;v++){u128 x=0;
      for(int b=0;b<7;b++) if(v>>b&1){int q=7*c+b; if(q>=np) continue;
        int mq=(1<<pi[q])|(1<<pj[q]); if(mp&mq) continue; x ^= (u128)1<<idx4[mp|mq];}
      T[p][c][v]=x;}}
  /* standard form */
  uint32_t K0=0; for(int p=0;p<np;p++) if(pi[p]%2==0 && pj[p]==pi[p]+1) K0|=1u<<p;
  u128 g=0; for(int p=0;p<np;p++)for(int q=p+1;q<np;q++) if((K0>>p&1)&&(K0>>q&1)){
    int mp=(1<<pi[p])|(1<<pj[p]), mq=(1<<pi[q])|(1<<pj[q]); if(!(mp&mq)) g^=(u128)1<<idx4[mp|mq];}
  uint64_t total=1ull<<np, cg=0, c0=0; uint32_t K=0, hit=0; u128 gam=0;
  for(uint64_t t=0;;t++){
    if(gam==0) c0++;
    if(gam==g){cg++; hit=K;}
    if(t+1==total) break;
    int p=__builtin_ctzll(t+1);
    gam ^= T[p][0][K&127]^T[p][1][(K>>7)&127]^T[p][2][(K>>14)&127]^T[p][3][(K>>21)&127];
    K ^= 1u<<p;
  }
  printf("n=%d: bivectors %llu ; gamma_2(K)=0 for %llu ; gamma_2(K)=gamma_2(K0) for %llu ; last such K == K0: %s\n",
    n,(unsigned long long)total,(unsigned long long)c0,(unsigned long long)cg, hit==K0?"yes":"no");
  return 0;
}
