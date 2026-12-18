/* Audit run 274 (pass 2 of proofs/Q3_STRENGTH_STATUS.md, fact 1 "one variable
   at a time is linear"), tested as a decision procedure at t = 1, n = 7:
   sigma(Q) <= 1  iff  some (A', B') on the 6 variables x1..x6 with
   A'B' = Q' = Q|_{x7 = 0} satisfies  iota_{x7} Q  in  A'.V' + B'.V'.
   Left side: decided by the annihilator method (as in audit_item23_pass2b_nmin.c).
   Right side: ALL 2^30 pairs (A', B') enumerated.
   Build: gcc -O2 -o fact1 audit_item23_pass2b_fact1.c ; run: ./fact1         */
#include <stdio.h>
#include <string.h>
typedef unsigned long long u64;
static int m2[32], n2, m4[64], n4, id4[128], m3[32], n3, id3[64], m6[8], n6, id6[128];
static u64 rs = 0x9E3779B97F4A7C15ULL;
static u64 rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static u64 mul22(unsigned a, unsigned b){ u64 r = 0;
  for (int i = 0; i < n2; i++) if (a >> i & 1) for (int j = 0; j < n2; j++) if (b >> j & 1)
    if (!(m2[i] & m2[j])) r ^= 1ULL << id4[m2[i] | m2[j]];
  return r; }
static int red(u64 *bas, int nb, u64 *v){ for (int ch = 1; ch; ){ ch = 0; for (int b = 0; b < nb; b++) if ((*v ^ bas[b]) < *v){ *v ^= bas[b]; ch = 1; } } return *v != 0; }
static int direct(u64 Q){   /* 7 variables */
  unsigned pim[32], pco[32], ker[32]; int r = 0, k = 0;
  for (int i = 0; i < n2; i++){ unsigned v = 0, c = 1u << i;
    for (int q = 0; q < n4; q++) if (Q >> q & 1) if (!(m2[i] & m4[q])) v ^= 1u << id6[m2[i] | m4[q]];
    for (int ch = 1; ch; ){ ch = 0; for (int j = 0; j < r; j++) if ((v ^ pim[j]) < v){ v ^= pim[j]; c ^= pco[j]; ch = 1; } }
    if (v){ pim[r] = v; pco[r++] = c; } else ker[k++] = c; }
  static u64 M[32][32]; u64 cur[32]; memset(cur, 0, sizeof cur);
  for (int g = 0; g < k; g++) for (int j = 0; j < k; j++) M[g][j] = mul22(ker[g], ker[j]);
  for (unsigned long t = 1; t < (1ul << k); t++){ int g = __builtin_ctzl(t);
    u64 bas[32]; int nb = 0;
    for (int j = 0; j < k; j++){ cur[j] ^= M[g][j]; u64 v = cur[j]; if (red(bas, nb, &v)) bas[nb++] = v; }
    u64 q = Q; if (!red(bas, nb, &q)) return 1; }
  return 0; }
int main(void){
  /* 7 variables: bit 6 is x7 */
  for (int m = 0; m < 128; m++){ int c = __builtin_popcount(m);
    if (c == 2) m2[n2++] = m; if (c == 4){ id4[m] = n4; m4[n4++] = m; } if (c == 6){ id6[m] = n6; m6[n6++] = m; } }
  /* 6-variable tables */
  int p2[16], np2 = 0, q4[16], nq4 = 0, qi[64];
  for (int m = 0; m < 64; m++){ int c = __builtin_popcount(m);
    if (c == 2) p2[np2++] = m; if (c == 4){ qi[m] = nq4; q4[nq4++] = m; } if (c == 3){ id3[m] = n3; m3[n3++] = m; } }
  static unsigned E[16][16]; static unsigned L[16][6];  /* pair*pair -> quartic(15 bits); pair*var -> cubic(20 bits) */
  for (int i = 0; i < 15; i++){ for (int j = 0; j < 15; j++) E[i][j] = (p2[i] & p2[j]) ? 0 : 1u << qi[p2[i] | p2[j]];
    for (int v = 0; v < 6; v++) L[i][v] = (p2[i] >> v & 1) ? 0 : 1u << id3[p2[i] | 1 << v]; }
  int agree = 0, N = 24, yes = 0;
  for (int s = 0; s < N; s++){
    u64 Q = rnd() & ((1ULL << 35) - 1);
    if (s == 0){ Q = 0; for (int q = 0; q < n4; q++) if (m4[q] == 0x0f || m4[q] == 0x33 || m4[q] == 0x4c + 0x10) Q |= 1ULL << q; } /* a sparse form */
    if (s == 1) Q = (1ULL << 35) - 1;                                                    /* e_4 in 7 variables */
    unsigned Qp = 0, T = 0;
    for (int q = 0; q < n4; q++) if (Q >> q & 1){ if (m4[q] & 64) T |= 1u << id3[m4[q] & 63]; else Qp |= 1u << qi[m4[q]]; }
    int d = direct(Q), f = 0;
    for (unsigned a = 0; a < (1u << 15) && !f; a++){
      unsigned col[15], la[6] = {0};
      for (int j = 0; j < 15; j++){ col[j] = 0; for (int i = 0; i < 15; i++) if (a >> i & 1) col[j] ^= E[i][j]; }
      for (int i = 0; i < 15; i++) if (a >> i & 1) for (int v = 0; v < 6; v++) la[v] ^= L[i][v];
      unsigned cur = 0, lb[6] = {0};
      for (unsigned t = 0; t < (1u << 15); t++){
        if (t){ int g = __builtin_ctz(t); cur ^= col[g]; for (int v = 0; v < 6; v++) lb[v] ^= L[g][v]; }
        if (cur != Qp) continue;
        u64 bas[12]; int nb = 0;
        for (int v = 0; v < 6; v++){ u64 x = la[v]; if (red(bas, nb, &x)) bas[nb++] = x; x = lb[v]; if (red(bas, nb, &x)) bas[nb++] = x; }
        u64 x = T; if (!red(bas, nb, &x)){ f = 1; break; }
      }
    }
    agree += d == f; yes += d;
  }
  printf("fact 1 as a decision procedure (t = 1, n = 7): agrees with the direct decision on %d of %d quartics (%d of them with sigma <= 1)\n", agree, N, yes);
  return 0;
}
