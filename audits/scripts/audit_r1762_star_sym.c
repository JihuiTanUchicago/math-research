/* Audit run 156 (second AI audit), auditor test of C1518d outside the families of R792, R793, R802:
   f = g(number of chosen edges among m edges of a star). All C(m,2) pairs are adjacent, so
   Q2 / M_adj = W2 = C(m,2) c2(g),  c2 = 2^-m sum_w (-1)^g(w) K2(w),  ratio = abs(W2) / D^2, D = F2-degree of f,
   independent of n >= m + 1 and of k >= 3. Exhaustive over all 2^m functions g with g(0) = 0 (Gray code).
   usage: ./a.out mmax      prints, for every m <= mmax and every D, the maximum of abs(W2) / D^2. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static long long C[64][64];
int main(int argc, char **argv) {
  int mmax = atoi(argv[1]);
  for (int i = 0; i < 64; i++) { C[i][0] = 1; for (int j = 1; j <= i; j++) C[i][j] = C[i-1][j-1] + (j <= i-1 ? C[i-1][j] : 0); }
  for (int m = 2; m <= mmax; m++) {
    long long K2[64], s = 0; int g[64] = {0}, a[64] = {0};
    for (int w = 0; w <= m; w++) {
      K2[w] = (w <= m-2 ? C[m-2][w] : 0) - 2 * (w >= 1 && w-1 <= m-2 ? C[m-2][w-1] : 0) + (w >= 2 ? C[m-2][w-2] : 0);
      s += K2[w];
    }
    double best[64]; int bestg[64][64];
    for (int D = 0; D <= m; D++) best[D] = -1;
    for (unsigned long long it = 1; it < (1ULL << m); it++) {
      int b = __builtin_ctzll(it) + 1;            /* flip g(b), b = 1..m */
      s += g[b] ? 2 * K2[b] : -2 * K2[b]; g[b] ^= 1;
      for (int j = b; j <= m; j++) if ((j & b) == b) a[j] ^= 1;   /* a_j = sum of g(i), i bitwise inside j */
      int D = m; while (D > 0 && !a[D]) D--;
      if (D == 0) continue;
      double r = fabs((double)s) / (double)(1ULL << m) * (double)C[m][2] / ((double)D * D);
      if (r > best[D] + 1e-12) { best[D] = r; for (int w = 0; w <= m; w++) bestg[D][w] = g[w]; }
    }
    double top = -1; int topD = 0;
    for (int D = 1; D <= m; D++) if (best[D] > top) { top = best[D]; topD = D; }
    printf("m=%2d max ratio %.4f at D=%d g=", m, top, topD);
    for (int w = 0; w <= m; w++) printf("%d", bestg[topD][w]);
    printf("  per D:");
    for (int D = 1; D <= m && D <= 9; D++) printf(" %.3f", best[D] < 0 ? 0.0 : best[D]);
    printf("\n");
  }
  return 0;
}
