/* Audit run 213 (second AI audit), write-up Sections 25, 26.
   Exhaustive Fourier levels 1 and 2 of ALL F2-quadratics on N variables.
   Mode A (./quad A N, N <= 7): brute force. For every alternating part A (2^C(N,2) forms) the full
   Walsh-Hadamard transform of (-1)^q is computed; a linear part l shifts the spectrum (hat_{q+l}(S) =
   hat_q(S+l)), so all 2^N linear parts are read from the same transform. No normal form is used.
   Reports max abs(W_1) (signed level-1 sum), max L_(1,1), max abs(W_2), max L_(1,2), in units 2^-N.
   Mode B (./quad B N, N <= 8): Dickson form. Spectrum of (-1)^q is flat of modulus 2^-r on a coset of
   Im(A), rank A = 2r; so L_(1,l) = 2^-r max over cosets of the number of weight-l vectors. Reports the
   maximum over all alternating A of 2^-r times that count, for l = 1, 2, as exact fractions.
   Mode A and mode B must agree for N <= 7. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N, NP, pi[28], pj[28];
int main(int argc, char **argv) {
  char mode = argv[1][0]; N = atoi(argv[2]); NP = 0;
  for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) { pi[NP] = i; pj[NP] = j; NP++; }
  unsigned long nforms = 1UL << NP; int S = 1 << N;
  if (mode == 'A') {
    static int f[128]; static unsigned char q[128];
    int bW1 = 0, bL1 = 0, bW2 = 0, bL2 = 0; unsigned long aL2 = 0; int lL2 = 0;
    for (unsigned long a = 0; a < nforms; a++) {
      for (int x = 0; x < S; x++) { int v = 0;
        for (int e = 0; e < NP; e++) if ((a >> e) & 1) v ^= ((x >> pi[e]) & (x >> pj[e]) & 1);
        f[x] = v ? -1 : 1; }
      for (int h = 1; h < S; h <<= 1) for (int x = 0; x < S; x += 2 * h) for (int y = x; y < x + h; y++) {
        int u = f[y], w = f[y + h]; f[y] = u + w; f[y + h] = u - w; }
      for (int l = 0; l < S; l++) {
        int w1 = 0, l1 = 0, w2 = 0, l2 = 0;
        for (int i = 0; i < N; i++) { int c = f[(1 << i) ^ l]; w1 += c; l1 += abs(c); }
        for (int e = 0; e < NP; e++) { int c = f[(1 << pi[e]) ^ (1 << pj[e]) ^ l]; w2 += c; l2 += abs(c); }
        if (abs(w1) > bW1) bW1 = abs(w1); if (l1 > bL1) bL1 = l1;
        if (abs(w2) > bW2) bW2 = abs(w2); if (l2 > bL2) { bL2 = l2; aL2 = a; lL2 = l; }
      }
    }
    printf("A N=%d: %lu alternating parts x %d linear parts; max|W_1| = %d/%d, max L_(1,1) = %d/%d, max|W_2| = %d/%d, max L_(1,2) = %d/%d = %.4f (first maximizer: edge mask %lx, linear mask %x)\n",
      N, nforms, S, bW1, S, bL1, S, bW2, S, bL2, S, (double)bL2 / S, aL2, lL2);
  } else {
    /* best[l] as fraction num / 2^r, compare cross-multiplied */
    int bn1 = 0, br1 = 0, bn2 = 0, br2 = 0; unsigned long hist[5][40]; memset(hist, 0, sizeof hist);
    for (unsigned long a = 0; a < nforms; a++) {
      unsigned char row[8]; memset(row, 0, 8);
      for (int e = 0; e < NP; e++) if ((a >> e) & 1) { row[pi[e]] |= 1 << pj[e]; row[pj[e]] |= 1 << pi[e]; }
      /* echelon basis of the row space = Im(A), indexed by leading bit */
      unsigned char bas[8]; memset(bas, 0, 8); int rk = 0;
      for (int i = 0; i < N; i++) { unsigned char v = row[i];
        for (int b = N - 1; b >= 0 && v; b--) if ((v >> b) & 1) { if (bas[b]) v ^= bas[b]; else { bas[b] = v; rk++; v = 0; } } }
      int r = rk / 2;
      /* weight-1 and weight-2 vectors reduced modulo Im(A): count the largest class */
      unsigned char cnt[256]; int m1 = 0, m2 = 0;
      memset(cnt, 0, S);
      for (int i = 0; i < N; i++) { unsigned char v = 1 << i;
        for (int b = N - 1; b >= 0; b--) if (((v >> b) & 1) && bas[b]) v ^= bas[b];
        if (++cnt[v] > m1) m1 = cnt[v]; }
      memset(cnt, 0, S);
      for (int e = 0; e < NP; e++) { unsigned char v = (1 << pi[e]) | (1 << pj[e]);
        for (int b = N - 1; b >= 0; b--) if (((v >> b) & 1) && bas[b]) v ^= bas[b];
        if (++cnt[v] > m2) m2 = cnt[v]; }
      if ((long)m1 << br1 > (long)bn1 << r) { bn1 = m1; br1 = r; }
      if ((long)m2 << br2 > (long)bn2 << r) { bn2 = m2; br2 = r; }
      if (m2 > (int)hist[r][39]) hist[r][39] = m2;
    }
    printf("B N=%d: %lu alternating matrices; max L_(1,1) = %d/2^%d = %.4f; max L_(1,2) = %d/2^%d = %.4f; max number of weight-2 vectors in a coset by r:",
      N, nforms, bn1, br1, (double)bn1 / (1 << br1), bn2, br2, (double)bn2 / (1 << br2));
    for (int r = 0; r <= N / 2; r++) printf(" r=%d:%lu", r, hist[r][39]);
    printf("\n");
  }
  return 0;
}
