/* Audit run 139: independent reimplementation for R710 to R717 (diagonal lemma, normal form over F2).
   Normal form: B_k(x,z) = x_k z_k + x^T A_k z, A_k alternating d x d, k < d.
   M_x z = B(x,z); row k of M_x = x_k e_k + (A_k x).  |Z| = sum_x 2^(d - rank M_x).
   usage: prog d mode [count seed]   mode 0 = exhaustive (d <= 4), 1 = random sample of 'count' forms,
          2 = hill climbing on |Z| from 'count' random starts (single-bit flips, steepest ascent),
          10 + t = hill climbing on N_t (then |Z|), N_t = #{x : rank M_x <= t}
   Reports: spectrum of |Z|; violations of |Z| <= 3^d; violations of rank dominance N_t <= sum_{j<=t} C(d,j);
   max |R1| and dependence of R1 = {x != 0 : rank M_x = 1}; in mode 0 with d = 4 writes the maximizers to stdout
   lines 'MAX <code>'.  Build: gcc -O2 -o audit_diag audit_r1669_r1676_diag.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int d, NP; static int pi_[32], pj_[32];
static unsigned adj[8][8];           /* adj[k][i] = mask of j with A_k[i][j] = 1 */
static uint64_t rs = 88172645463325252ULL;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void decode(const unsigned char *bits){ /* bits[k*NP + p] */
  memset(adj, 0, sizeof adj);
  for (int k = 0; k < d; k++) for (int p = 0; p < NP; p++) if (bits[k*NP+p]) {
    adj[k][pi_[p]] |= 1u << pj_[p]; adj[k][pj_[p]] |= 1u << pi_[p]; }
}
static int rankrows(unsigned *r, int n){ int rk = 0;
  for (int c = 0; c < d; c++){ int p = -1; for (int i = rk; i < n; i++) if (r[i] >> c & 1){ p = i; break; }
    if (p < 0) continue; unsigned t = r[p]; r[p] = r[rk]; r[rk] = t;
    for (int i = 0; i < n; i++) if (i != rk && (r[i] >> c & 1)) r[i] ^= r[rk]; rk++; }
  return rk; }
static int NT[8], R1[64], nR1;
static long zcount(void){ long Z = 0; memset(NT, 0, sizeof NT); nR1 = 0;
  for (unsigned x = 0; x < (1u << d); x++){ unsigned row[8];
    for (int k = 0; k < d; k++){ unsigned v = (x >> k & 1) << k;
      for (int i = 0; i < d; i++) if (x >> i & 1) v ^= adj[k][i]; row[k] = v; }
    int rk = rankrows(row, d); Z += 1L << (d - rk); NT[rk]++; if (rk == 1 && nR1 < 64) R1[nR1++] = x; }
  return Z; }
int main(int argc, char **argv){ d = atoi(argv[1]); int mode = atoi(argv[2]);
  long count = argc > 3 ? atol(argv[3]) : 0; if (argc > 4) rs = strtoull(argv[4], 0, 10) * 2654435761ULL + 12345;
  NP = 0; for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++){ pi_[NP] = i; pj_[NP] = j; NP++; }
  int nb = d * NP; long pow3 = 1; for (int i = 0; i < d; i++) pow3 *= 3;
  long binom[8], bs[8]; binom[0] = 1; for (int j = 1; j <= d; j++) binom[j] = binom[j-1] * (d - j + 1) / j;
  bs[0] = 1; for (int j = 1; j <= d; j++) bs[j] = bs[j-1] + binom[j];
  static long spec[1 << 13]; long viol = 0, domf = 0, r1dep = 0, forms = 0, pwf = 0; int maxR1 = 0; long maxZ = 0, second = 0;
  unsigned char bits[512]; long bestcum = 0;
  long total = mode == 0 ? (1L << nb) : count;
  for (long c = 0; c < total; c++){
    if (mode == 0) for (int b = 0; b < nb; b++) bits[b] = c >> b & 1; else for (int b = 0; b < nb; b++) bits[b] = rnd() >> 33 & 1;
    decode(bits); long Z = zcount();
    if (mode == 2){ for (;;){ long best = Z; int bb = -1;
        for (int b = 0; b < nb; b++){ bits[b] ^= 1; decode(bits); long z2 = zcount(); if (z2 > best){ best = z2; bb = b; } bits[b] ^= 1; }
        if (bb < 0) break; bits[bb] ^= 1; Z = best; }
      decode(bits); Z = zcount(); }
    if (mode >= 10){ int tt = mode - 10; /* hill climbing on cum_tt * 4096 + |Z| : hostile test of rank dominance at level tt */
      #define OBJ(zz) ({ long cc = 0; for (int t = 0; t <= tt; t++) cc += NT[t]; cc * 4096 + (zz); })
      long cur = OBJ(Z);
      for (;;){ long best = cur; int bb = -1;
        for (int b = 0; b < nb; b++){ bits[b] ^= 1; decode(bits); long z2 = zcount(); long o = OBJ(z2); if (o > best){ best = o; bb = b; } bits[b] ^= 1; }
        if (bb < 0) break; bits[bb] ^= 1; cur = best; }
      decode(bits); Z = zcount(); { long cc = 0; for (int t = 0; t <= tt; t++) cc += NT[t]; if (cc > bestcum) bestcum = cc; } }
    forms++; if (Z < (1 << 13)) spec[Z]++; if (Z > pow3) viol++;
    if (Z > maxZ) maxZ = Z;
    long cum = 0; int bad = 0; for (int t = 0; t <= d; t++){ cum += NT[t]; if (cum > bs[t]) bad = 1; } domf += bad;
    if (nR1 > maxR1) maxR1 = nR1;
    { unsigned r[64]; for (int i = 0; i < nR1; i++) r[i] = R1[i]; if (rankrows(r, nR1) < nR1) r1dep++; }
    if (mode == 0 && d == 4 && Z == pow3) printf("MAX %ld\n", c);
  }
  printf("d=%d mode=%d forms=%ld  violations(|Z|>3^d)=%ld  dominance failures=%ld  R1 dependent=%ld  max|R1|=%d  max|Z|=%ld (3^d=%ld)\n",
         d, mode, forms, viol, domf, r1dep, maxR1, maxZ, pow3);
  if (mode >= 10) printf("mode 10+t: max N_t reached = %ld, bound %ld\n", bestcum, bs[mode - 10]);
  printf("spectrum:"); for (int z = 0; z < (1 << 13); z++) if (spec[z]) printf(" %d:%ld", z, spec[z]); printf("\n");
  return 0; }
