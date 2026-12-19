/* Second AI audit, pass 2 of proofs/LEMMA_K1_CLAUDE.md (run 297): exact test of K1 at d = 4 over F_2.
   Input (stdin): lines "nu ncells g v w ..." from audit_lemma_k1_pass2_gen.py (4 groups, values in {0..3}).
   For each support: Q(T_Z) >= 3 over F_2, decided by complete search over all B, C in M_{3x4}(F_2) of rank 3:
   M_g = B T_g C^T (3x3, 9 bits), and a restriction to <3> with these B, C exists iff E_11, E_22, E_33 lie in the
   span of M_1..M_4.  K1 predicts: nu_ind <= 2 implies Q < 3.  Controls: nu_ind = 3 implies Q >= 3.
   Build: gcc -O2 -o audit_lemma_k1_pass2 audit_lemma_k1_pass2.c;  ./audit_lemma_k1_pass2 < supports.txt */
#include <stdio.h>
static int outer[8][8], full[4096], nfull = 0;
static int rank3(int B) { /* columns b_v = (B >> 3v) & 7 span F_2^3 */
  int span = 1; /* bitmask of reachable vectors */
  for (int v = 0; v < 4; v++) { int b = (B >> (3 * v)) & 7, s2 = span; for (int x = 0; x < 8; x++) if ((span >> x) & 1) s2 |= 1 << (x ^ b); span = s2; }
  return span == 255;
}
int main(void) {
  for (int b = 0; b < 8; b++) for (int c = 0; c < 8; c++) { int m = 0;
    for (int j = 0; j < 3; j++) for (int k = 0; k < 3; k++) if (((b >> j) & 1) && ((c >> k) & 1)) m |= 1 << (3 * j + k);
    outer[b][c] = m; }
  for (int B = 0; B < 4096; B++) if (rank3(B)) full[nfull++] = B;
  int nu, n; long cnt[5][2] = {{0}}, line = 0, nontriv = 0;
  while (scanf("%d %d", &nu, &n) == 2) {
    int g[8], v[8], w[8]; for (int i = 0; i < n; i++) if (scanf("%d %d %d", &g[i], &v[i], &w[i]) != 3) return 1;
    int Q3 = 0;
    for (int ib = 0; ib < nfull && !Q3; ib++) { int B = full[ib];
      for (int ic = 0; ic < nfull && !Q3; ic++) { int C = full[ic], M[4] = {0, 0, 0, 0};
        for (int i = 0; i < n; i++) M[g[i]] ^= outer[(B >> (3 * v[i])) & 7][(C >> (3 * w[i])) & 7];
        int has = 0;
        for (int l = 1; l < 16; l++) { int s = ((l & 1) ? M[0] : 0) ^ ((l & 2) ? M[1] : 0) ^ ((l & 4) ? M[2] : 0) ^ ((l & 8) ? M[3] : 0);
          if (s == 1) has |= 1; else if (s == 16) has |= 2; else if (s == 256) has |= 4; }
        if (has == 7) Q3 = 1; } }
    int uv = 0, uw = 0; for (int i = 0; i < n; i++) { uv |= 1 << v[i]; uw |= 1 << w[i]; }
    if (nu <= 2 && __builtin_popcount(uv) >= 3 && __builtin_popcount(uw) >= 3) nontriv++; /* all three flattening ranks >= 3 */
    cnt[nu][Q3]++; line++;
    if (nu <= 2 && Q3) { printf("K1 VIOLATION (nu_ind = %d, Q >= 3):", nu); for (int i = 0; i < n; i++) printf(" (%d,%d,%d)", g[i], v[i], w[i]); printf("\n"); }
    if (nu == 3 && !Q3) { printf("CONTROL FAILURE (nu_ind = 3, Q < 3):"); for (int i = 0; i < n; i++) printf(" (%d,%d,%d)", g[i], v[i], w[i]); printf("\n"); }
  }
  printf("rank-3 matrices B: %d (of 4096)  supports read: %ld\n", nfull, line);
  for (int k = 1; k <= 3; k++) printf("nu_ind = %d: %ld supports, Q >= 3 for %ld, Q < 3 for %ld\n", k, cnt[k][0] + cnt[k][1], cnt[k][1], cnt[k][0]);
  printf("supports with nu_ind <= 2 and all three flattening ranks >= 3 (Q <= 2 not forced by a flattening): %ld\n", nontriv);
  return 0;
}
