/* Second AI audit, run 113 (2026-12-08): Sections 346 to 348 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
   (R528 DOUBLE-COUNT, R529 T-CERT, R530 C1393-EXH).  Independent of experiments/s41/r1487_c1393.c.

   For every graph two integer coefficient tables are computed and compared:
   (D) directly from the definition of the averaged recursion C1392, WITHOUT the local rank facts:
       e * (1+t)^N P(X_A >= j) - sum over edges uv of (1+t)^N [q^2 P(X_(A/uv) >= j-1) + (1-q^2) P(X_(A/uv) >= j)],
       q = t/(1+t), where A/uv is the Schur complement computed entrywise and all its principal ranks are
       computed by elimination.  With L[j][m] = #{S : |S| = m, rank A_S >= 2j} and
       G_uv[j][m] = #{S0 in V-u-v : |S0| = m, rank (A/uv)_S0 >= 2j} the coefficient of t^m is
       e L[j][m] - sum_uv (G_uv[j-1][m-2] + G_uv[j][m] + 2 G_uv[j][m-1]).
   (F) from the closed formula of R529: c(j,m) = sum_{|U|=m+1} A_j(U) + sum_{|U|=m+2} B_j(U).
   Equality (D) = (F) on every graph checks R528 (i) and R529 (i); nonnegativity checks C1393.

   usage:  exh N            all labelled graphs on N vertices (N <= 7), both tables
           rand N cnt seed  cnt random graphs (densities 0.2 .. 0.8), table (F) only (N <= 10), (D) too if N <= 8
           adv N steps seed local search maximizing max over (j,m) of (negative part)/(positive part) of (F)
   gcc -O2 -o c1393 audit_r1481_r1487_c1393.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 10
static int N, P, pu[64], pv[64];
static int adj[MAXN];
static unsigned char rk[1 << MAXN];
static int rank_sub(const int *a, int n, int U) {
  int rows[MAXN], k = 0, r = 0;
  for (int i = 0; i < n; i++) if (U >> i & 1) rows[k++] = a[i] & U;
  for (int bit = 0; bit < n; bit++) {
    if (!(U >> bit & 1)) continue;
    int p = -1;
    for (int i = r; i < k; i++) if (rows[i] >> bit & 1) { p = i; break; }
    if (p < 0) continue;
    int t = rows[r]; rows[r] = rows[p]; rows[p] = t;
    for (int i = r + 1; i < k; i++) if (rows[i] >> bit & 1) rows[i] ^= rows[r];
    r++;
  }
  return r;
}
static long cF[6][MAXN + 2], cD[6][MAXN + 2], posF[6][MAXN + 2], negF[6][MAXN + 2];
static int R, ne;
static void all_ranks(void) {
  for (int U = 0; U < (1 << N); U++) rk[U] = (unsigned char)rank_sub(adj, N, U);
  R = rk[(1 << N) - 1] / 2;
  ne = 0;
  for (int i = 0; i < N; i++) ne += __builtin_popcount(adj[i]);
  ne /= 2;
}
static void tableF(void) {
  memset(cF, 0, sizeof cF); memset(posF, 0, sizeof posF); memset(negF, 0, sizeof negF);
  for (int U = 0; U < (1 << N); U++) {
    int s = __builtin_popcount(U);
    if (s < 2) continue;
    /* histograms over edges inside U of the ranks of U-u, U-v (both ends) and of U-u-v */
    int h1[6] = {0}, h2[6] = {0}, eU = 0;
    for (int u = 0; u < N; u++) {
      if (!(U >> u & 1)) continue;
      int nb = adj[u] & U, d = __builtin_popcount(nb);
      h1[rk[U & ~(1 << u)] / 2] += d;       /* each edge uv contributes r(U-u) and r(U-v) */
      for (int v = u + 1; v < N; v++) if (nb >> v & 1) { h2[rk[U & ~(1 << u) & ~(1 << v)] / 2]++; eU++; }
    }
    for (int j = 1; j <= R; j++) {
      long a1 = 0, b1 = 0;
      for (int k = j; k <= 5; k++) { a1 += h1[k]; b1 += h2[k]; }
      long base = (rk[U] >= 2 * j + 2) ? eU : 0;
      cF[j][s - 1] += a1 - 2 * base; posF[j][s - 1] += a1; negF[j][s - 1] += 2 * base;
      cF[j][s - 2] += b1 - base;     posF[j][s - 2] += b1; negF[j][s - 2] += base;
    }
  }
}
static void tableD(void) {
  long L[6][MAXN + 2]; memset(L, 0, sizeof L); memset(cD, 0, sizeof cD);
  for (int U = 0; U < (1 << N); U++) { int s = __builtin_popcount(U); for (int j = 0; j <= rk[U] / 2; j++) L[j][s]++; }
  for (int j = 1; j <= R; j++) for (int m = 0; m <= N; m++) cD[j][m] = (long)ne * L[j][m];
  for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++) {
    if (!(adj[u] >> v & 1)) continue;
    int rest[MAXN], n2 = 0, b[MAXN];
    for (int i = 0; i < N; i++) if (i != u && i != v) rest[n2++] = i;
    for (int x = 0; x < n2; x++) {
      int i = rest[x]; b[x] = 0;
      for (int y = 0; y < n2; y++) {
        int jv = rest[y]; if (x == y) continue;
        int val = (adj[i] >> jv & 1) ^ ((adj[i] >> u & 1) & (adj[v] >> jv & 1)) ^ ((adj[i] >> v & 1) & (adj[u] >> jv & 1));
        if (val) b[x] |= 1 << y;
      }
    }
    long G[7][MAXN + 2]; memset(G, 0, sizeof G);
    for (int S = 0; S < (1 << n2); S++) { int r2 = rank_sub(b, n2, S), s = __builtin_popcount(S); for (int j = 0; j <= r2 / 2; j++) G[j][s]++; }
    for (int j = 1; j <= R; j++) for (int m = 0; m <= N; m++) {
      long g = G[j][m];
      if (m >= 1) g += 2 * G[j][m - 1];
      if (m >= 2) g += G[j - 1][m - 2];
      cD[j][m] -= g;
    }
  }
}
static unsigned long long rs = 88172645463325252ULL;
static unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static void set_graph(long code) {
  memset(adj, 0, sizeof adj);
  for (int t = 0; t < P; t++) if (code >> t & 1) { adj[pu[t]] |= 1 << pv[t]; adj[pv[t]] |= 1 << pu[t]; }
}
static double ratio(long *minc) {
  double best = 0;
  for (int j = 1; j <= R; j++) for (int m = 0; m <= N; m++) {
    if (cF[j][m] < *minc) *minc = cF[j][m];
    if (posF[j][m] > 0) { double x = (double)negF[j][m] / posF[j][m]; if (x > best) best = x; }
    else if (negF[j][m] > 0) best = 99;
  }
  return best;
}
int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: exh N | rand N cnt seed | adv N steps seed\n"); return 2; }
  N = atoi(argv[2]); P = 0;
  for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++) { pu[P] = u; pv[P] = v; P++; }
  if (!strcmp(argv[1], "exh")) {
    long graphs = 0, neg = 0, mismatch = 0, minc = 0, zeros = 0, entries = 0;
    for (long code = 1; code < (1L << P); code++) {
      set_graph(code); all_ranks(); if (R == 0) continue;
      graphs++; tableF(); tableD();
      int bad = 0;
      for (int j = 1; j <= R; j++) for (int m = 0; m <= N; m++) {
        if (cF[j][m] != cD[j][m]) mismatch++;
        if (cD[j][m] < 0) bad = 1;
        if (cD[j][m] < minc) minc = cD[j][m];
        if (m >= 1 && m <= N - 1) { entries++; zeros += cD[j][m] == 0; }
      }
      neg += bad;
    }
    printf("exh N=%d: graphs %ld; entries with direct table != formula table: %ld; graphs with a negative coefficient: %ld; "
           "minimum coefficient %ld; zero coefficients with 1 <= m <= N-1, j <= rank/2: %ld of %ld\n", N, graphs, mismatch, neg, minc, zeros, entries);
  } else if (!strcmp(argv[1], "rand")) {
    long cnt = atol(argv[3]); rs ^= (unsigned long long)atol(argv[4]) * 0x9E3779B97F4A7C15ULL;
    long graphs = 0, neg = 0, mismatch = 0, minc = 0; double worst = 0;
    for (long g = 0; g < cnt; g++) {
      unsigned thr = 20 + rnd() % 61; long code = 0;
      for (int t = 0; t < P; t++) if (rnd() % 100 < thr) code |= 1L << t;
      set_graph(code); all_ranks(); if (R == 0) continue;
      graphs++; tableF();
      if (N <= 8) { tableD(); for (int j = 1; j <= R; j++) for (int m = 0; m <= N; m++) mismatch += cF[j][m] != cD[j][m]; }
      long mc = 0; double x = ratio(&mc); if (x > worst) worst = x; if (mc < minc) minc = mc; neg += mc < 0;
    }
    printf("rand N=%d: graphs %ld; table mismatches %ld%s; graphs with a negative coefficient: %ld; minimum coefficient %ld; "
           "largest negative/positive ratio %.4f\n", N, graphs, mismatch, N <= 8 ? "" : " (direct table not computed)", neg, minc, worst);
  } else {
    long steps = atol(argv[3]); rs ^= (unsigned long long)atol(argv[4]) * 0x9E3779B97F4A7C15ULL;
    double glob = 0; long gminc = 0; int keep[MAXN];
    for (int restart = 0; restart < 6; restart++) {
      long code = 0; for (int t = 0; t < P; t++) if (rnd() & 1) code |= 1L << t;
      set_graph(code); all_ranks(); tableF(); long mc = 0; double cur = R ? ratio(&mc) : 0;
      for (long it = 0; it < steps; it++) {
        int t = rnd() % P; adj[pu[t]] ^= 1 << pv[t]; adj[pv[t]] ^= 1 << pu[t];
        all_ranks(); double x = -1; mc = 0;
        if (R) { tableF(); x = ratio(&mc); }
        if (mc < gminc) gminc = mc;
        if (x >= cur) cur = x; else { adj[pu[t]] ^= 1 << pv[t]; adj[pv[t]] ^= 1 << pu[t]; }
      }
      if (cur > glob) { glob = cur; memcpy(keep, adj, sizeof keep); }
    }
    printf("adv N=%d: %ld steps x 6 restarts; largest negative/positive ratio found %.6f (violation iff > 1); minimum coefficient seen %ld; masks [",
           N, steps, glob, gminc);
    for (int i = 0; i < N; i++) printf("%d%s", keep[i], i + 1 < N ? ", " : "]\n");
  }
  return 0;
}
