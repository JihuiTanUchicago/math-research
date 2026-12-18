/* Audit run 274 (pass 2 of proofs/R009_DEFINITION.md).
   Exact decision "sigma(Q) <= 1" for quartics Q in Lambda^4 F_2^n, n <= 8.
   Exterior algebra over F_2 = squarefree commutative algebra.
   Method: if Q = AB with A, B in Lambda^2 then AQ = A^2 B = 0 and BQ = 0
   (A^2 = 0 in characteristic 2), so both factors lie in the linear space
   Ann(Q) = {A : AQ = 0}; enumerate A in Ann(Q) and solve linearly for B in Ann(Q).
   Parts: (1) n = 4, 5, 6: the set of all products AB computed directly (no
   annihilator shortcut), compared with all of Lambda^4;
   (2) n = 7: random quartics; (3) elementary symmetric e_4 for n = 4..8 and
   the block form x1x2x3x4 + x5x6x7x8 (n = 8).
   Build: gcc -O2 -o nmin audit_item23_pass2b_nmin.c ; run: ./nmin            */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static int n, n2, n4, n6, m2[64], m4[128], m6[64], id4[256], id6[256];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void setup(int nn){
  n = nn; n2 = n4 = n6 = 0;
  for (int m = 0; m < (1 << n); m++){
    int c = __builtin_popcount(m);
    if (c == 2) m2[n2++] = m;
    if (c == 4){ id4[m] = n4; m4[n4++] = m; }
    if (c == 6){ id6[m] = n6; m6[n6++] = m; }
  }
}
/* product of 2-form (bits over m2) with 2-form -> quartic */
static u128 mul22(unsigned a, unsigned b){
  u128 r = 0;
  for (int i = 0; i < n2; i++) if (a >> i & 1)
    for (int j = 0; j < n2; j++) if (b >> j & 1)
      if (!(m2[i] & m2[j])) r ^= (u128)1 << id4[m2[i] | m2[j]];
  return r;
}
/* product of pair monomial i with quartic -> sextic (bits over m6) */
static unsigned mul24(int i, u128 q){
  unsigned r = 0;
  for (int k = 0; k < n4; k++) if (q >> k & 1)
    if (!(m2[i] & m4[k])) r ^= 1u << id6[m2[i] | m4[k]];
  return r;
}
/* returns 1 if Q = AB for some A, B; fills *kdim with dim Ann(Q) */
static int sigma_le1(u128 Q, int *kdim){
  /* kernel of e_i -> e_i Q */
  unsigned img[32], comb[32], ker[32]; int k = 0, r = 0;
  unsigned piv_img[32], piv_comb[32];
  for (int i = 0; i < n2; i++){
    unsigned v = n >= 6 ? mul24(i, Q) : 0, c = 1u << i;
    for (int ch = 1; ch; ){ ch = 0; for (int j = 0; j < r; j++) if ((v ^ piv_img[j]) < v){ v ^= piv_img[j]; c ^= piv_comb[j]; ch = 1; } }
    if (v){ piv_img[r] = v; piv_comb[r] = c; r++; }
    else ker[k++] = c;
  }
  (void)img; (void)comb;
  *kdim = k;
  if (Q == 0) return 1;
  if (k > 26){ fprintf(stderr, "Ann too large\n"); exit(1); }
  static u128 M[32][32];
  for (int g = 0; g < k; g++) for (int j = 0; j < k; j++) M[g][j] = mul22(ker[g], ker[j]);
  u128 cur[32]; memset(cur, 0, sizeof cur);
  for (unsigned long t = 1; t < (1ul << k); t++){
    int g = __builtin_ctzl(t);
    for (int j = 0; j < k; j++) cur[j] ^= M[g][j];
    /* is Q in span(cur[0..k-1]) ? */
    u128 bas[32]; int nb = 0; u128 q = Q;
    for (int j = 0; j < k; j++){
      u128 v = cur[j];
      for (int ch = 1; ch; ){ ch = 0; for (int b = 0; b < nb; b++) if ((v ^ bas[b]) < v){ v ^= bas[b]; ch = 1; } }
      if (v) bas[nb++] = v;   /* leading bits of bas[] are pairwise distinct */
    }
    int ch = 1; while (ch){ ch = 0; for (int b = 0; b < nb; b++) if ((q ^ bas[b]) < q){ q ^= bas[b]; ch = 1; } }
    if (q == 0) return 1;
  }
  return 0;
}
static u128 e4(void){ return n4 >= 128 ? ~(u128)0 : (((u128)1 << n4) - 1); }
int main(void){
  int kd;
  /* part 1 */
  for (int nn = 4; nn <= 6; nn++){
    setup(nn);
    static unsigned char seen[1 << 15]; memset(seen, 0, sizeof seen);
    for (unsigned a = 0; a < (1u << n2); a++){
      unsigned col[16];
      for (int j = 0; j < n2; j++) col[j] = (unsigned)mul22(a, 1u << j);
      unsigned cur = 0; seen[0] = 1;
      for (unsigned t = 1; t < (1u << n2); t++){ cur ^= col[__builtin_ctz(t)]; seen[cur] = 1; }
    }
    long cnt = 0; for (long q = 0; q < (1L << n4); q++) cnt += seen[q];
    printf("n = %d: %ld of %ld quartics are a single product AB (direct enumeration of all pairs)\n", nn, cnt, 1L << n4);
    /* cross-check of the annihilator method against the direct table */
    long bad = 0, tested = 0;
    for (int s = 0; s < (nn == 6 ? 40 : (1 << n4)); s++){
      u128 q = nn == 6 ? (u128)(rnd() & ((1u << n4) - 1)) : (u128)s;
      tested++; if (sigma_le1(q, &kd) != seen[(unsigned)q]) bad++;
    }
    printf("   annihilator method agrees with the table on %ld of %ld quartics\n", tested - bad, tested);
  }
  /* part 2 */
  setup(7);
  int hi = 0, N = 300, kmin = 99, kmax = 0; u128 wit = 0;
  for (int s = 0; s < N; s++){
    u128 q = (u128)(rnd() & ((1ULL << 35) - 1));
    int r = sigma_le1(q, &kd);
    if (kd < kmin) kmin = kd; if (kd > kmax) kmax = kd;
    if (!r){ if (!hi) wit = q; hi++; }
  }
  printf("n = 7: %d of %d random quartics are NOT a single product (dim Ann between %d and %d)\n", hi, N, kmin, kmax);
  if (hi){ printf("   first witness, monomials:"); for (int k2 = 0; k2 < n4; k2++) if (wit >> k2 & 1){ printf(" "); for (int i = 0; i < 7; i++) if (m4[k2] >> i & 1) printf("%d", i + 1); } printf("\n"); }
  /* part 2b: the first witness re-decided WITHOUT the annihilator shortcut:
     all 2^21 forms A, linear solve for B in all of Lambda^2 */
  if (hi){
    u128 col[32], cur[32]; memset(cur, 0, sizeof cur); int found = 0;
    static u128 E[32][32];
    for (int g = 0; g < n2; g++) for (int j = 0; j < n2; j++) E[g][j] = mul22(1u << g, 1u << j);
    for (unsigned long t = 1; t < (1ul << n2) && !found; t++){
      int g = __builtin_ctzl(t);
      for (int j = 0; j < n2; j++) cur[j] ^= E[g][j];
      int nb = 0; u128 q = wit;
      for (int j = 0; j < n2; j++){
        u128 v = cur[j]; int ch = 1;
        while (ch){ ch = 0; for (int b = 0; b < nb; b++) if ((v ^ col[b]) < v){ v ^= col[b]; ch = 1; } }
        if (v) col[nb++] = v;
      }
      int ch = 1; while (ch){ ch = 0; for (int b = 0; b < nb; b++) if ((q ^ col[b]) < q){ q ^= col[b]; ch = 1; } }
      if (q == 0) found = 1;
    }
    printf("   witness re-decided over all 2^21 forms A without the shortcut: product %s\n", found ? "FOUND (contradiction)" : "does not exist");
  }
  /* part 3 */
  for (int nn = 4; nn <= 8; nn++){
    setup(nn);
    int r = sigma_le1(e4(), &kd);
    printf("e_4 in %d variables: sigma <= 1 is %s (dim Ann = %d)\n", nn, r ? "TRUE" : "FALSE", kd);
  }
  setup(8);
  u128 blk = ((u128)1 << id4[0x0f]) | ((u128)1 << id4[0xf0]);
  int r = sigma_le1(blk, &kd);
  printf("x1x2x3x4 + x5x6x7x8: sigma <= 1 is %s (dim Ann = %d)\n", r ? "TRUE" : "FALSE", kd);
  return 0;
}
