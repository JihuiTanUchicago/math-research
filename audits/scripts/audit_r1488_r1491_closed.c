/* Second AI audit, run 113 (2026-12-08): Sections 349 to 352 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
   (R531 CLOSED-FORM, R533 PER-U-FRAC, R534 DROP-OMEGA).  Own code; exhaustive over all labelled graphs on N <= 7 vertices.

   A. R531: P1, P2, N_bad from their definitions; c(j,m) from the formula of R529; check c = P1 + P2 - N_bad, the
      form (i), N_bad <= P1 (C1394) and N_bad <= P2; cases are (graph, j, m), j = 1..rank/2, m = 0..N.
   B. R533 / 352.3: per-U statistics b(U), I(U) and the uniform fractional load per image.
   C. R534: for every U and every pair u != v in U (edge or not): r(U-u-v) = r(U) - 4 iff u, v outside supp ker A_U and
      omega_U(u,v) = 0, with y_v a solution of A_U y_v = e_v found by elimination; also (i) and y_u(u) = 0.
   gcc -O2 -o closed audit_r1488_r1491_closed.c ; ./closed N */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 8
static int N, adj[MAXN];
static unsigned char rk[1 << MAXN];
static int rank_sub(int U) {
  int rows[MAXN], k = 0, r = 0;
  for (int i = 0; i < N; i++) if (U >> i & 1) rows[k++] = adj[i] & U;
  for (int bit = 0; bit < N; bit++) {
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
/* kernel support of A_U and, for each v in U, a solution y_v of A_U y = e_v (or -1): Gauss-Jordan on [A | I] */
static int ksupp, ysol[MAXN];
static void kernel_and_solutions(int U) {
  int idx[MAXN], k = 0;
  for (int i = 0; i < N; i++) if (U >> i & 1) idx[k++] = i;
  int L[MAXN], Rr[MAXN]; /* row i: L = A row (mask over N), Rr = combination of original rows (mask over N) */
  for (int a = 0; a < k; a++) { L[a] = adj[idx[a]] & U; Rr[a] = 1 << idx[a]; }
  int piv[MAXN], r = 0;
  for (int bit = 0; bit < N; bit++) {
    if (!(U >> bit & 1)) continue;
    int p = -1;
    for (int i = r; i < k; i++) if (L[i] >> bit & 1) { p = i; break; }
    if (p < 0) continue;
    int t = L[r]; L[r] = L[p]; L[p] = t; t = Rr[r]; Rr[r] = Rr[p]; Rr[p] = t;
    for (int i = 0; i < k; i++) if (i != r && (L[i] >> bit & 1)) { L[i] ^= L[r]; Rr[i] ^= Rr[r]; }
    piv[r++] = bit;
  }
  /* rows r..k-1 have L = 0: their Rr are a basis of the left kernel = kernel (A symmetric) */
  ksupp = 0;
  for (int i = r; i < k; i++) ksupp |= Rr[i];
  /* solve A y = e_v: A symmetric, so y^T A = e_v^T: need a combination of rows equal to e_v.
     Rows 0..r-1 are in reduced echelon form with pivots piv[]; e_v is in the row space iff some combination works. */
  for (int v = 0; v < N; v++) {
    ysol[v] = -1;
    if (!(U >> v & 1)) continue;
    int target = 1 << v, comb = 0;
    for (int i = 0; i < r; i++) if (target >> piv[i] & 1) { target ^= L[i]; comb ^= Rr[i]; }
    if (target == 0) ysol[v] = comb;
  }
}
int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage: closed N\n"); return 2; }
  N = atoi(argv[1]);
  int P = N * (N - 1) / 2, pu[32], pv[32], c = 0;
  for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++) { pu[c] = u; pv[c] = v; c++; }
  long graphs = 0, cases = 0, idfail = 0, form1fail = 0, nbadpos = 0, c1394fail = 0, p2fail = 0, cneg = 0;
  long setsU = 0, setsB = 0, bgtI = 0, maxb = 0, minI = 1000; double minratio = 1e9, maxload = 0;
  long joint[10][64]; memset(joint, 0, sizeof joint);
  long pairs = 0, omis = 0, imis = 0, ydiag = 0, drops4 = 0, drops4_edges = 0;
  static int bU[1 << MAXN], IU[1 << MAXN];
  for (long code = 1; code < (1L << P); code++) {
    memset(adj, 0, sizeof adj);
    int ne = 0;
    for (int t = 0; t < P; t++) if (code >> t & 1) { adj[pu[t]] |= 1 << pv[t]; adj[pv[t]] |= 1 << pu[t]; ne++; }
    for (int U = 0; U < (1 << N); U++) rk[U] = (unsigned char)rank_sub(U);
    int R = rk[(1 << N) - 1] / 2;
    /* C. R534 on every U of every graph (including rank 0 graphs: nothing to check there) */
    for (int U = 1; U < (1 << N); U++) {
      kernel_and_solutions(U);
      for (int u = 0; u < N; u++) {
        if (!(U >> u & 1)) continue;
        int out = !(ksupp >> u & 1);
        if ((rk[U & ~(1 << u)] == rk[U] - 2) != out) imis++;
        if (out != (ysol[u] >= 0)) imis++;
        if (out && (ysol[u] >> u & 1)) ydiag++;
        for (int v = u + 1; v < N; v++) {
          if (!(U >> v & 1)) continue;
          pairs++;
          int d4 = rk[U & ~(1 << u) & ~(1 << v)] + 4 == rk[U];
          int pred = out && !(ksupp >> v & 1) && !(ysol[v] >> u & 1);
          if (pred && ((ysol[v] >> u & 1) != (ysol[u] >> v & 1))) omis++;
          if (d4 != pred) omis++;
          drops4 += d4; if (d4 && (adj[u] >> v & 1)) drops4_edges++;
        }
      }
    }
    if (R == 0) continue;
    graphs++;
    /* B. per-U statistics */
    for (int U = 0; U < (1 << N); U++) {
      bU[U] = IU[U] = 0;
      if (rk[U] < 4) continue;
      setsU++;
      int b = 0, I = 0;
      for (int t = 0; t < P; t++) if ((code >> t & 1) && (U >> pu[t] & 1) && (U >> pv[t] & 1) && rk[U & ~(1 << pu[t]) & ~(1 << pv[t])] + 4 == rk[U]) b++;
      for (int w = 0; w < N; w++) {
        if (!(U >> w & 1)) continue;
        for (int y = 0; y < N; y++) {
          if (y == w || !(U >> y & 1)) continue;
          int Z = U & ~(1 << w) & ~(1 << y);
          if (rk[Z] + 2 == rk[U] && rk[Z | 1 << w] == rk[Z]) I += __builtin_popcount(adj[w] & Z);
        }
      }
      bU[U] = b; IU[U] = I;
      if (b >= 1) {
        setsB++; if (b > I) bgtI++; if (b > maxb) maxb = b; if (I < minI) minI = I;
        if ((double)I / b < minratio) minratio = (double)I / b;
        if (b < 10 && I < 64) joint[b][I]++;
      }
    }
    for (int Z = 0; Z < (1 << N); Z++) {
      if (rk[Z] < 2) continue;
      for (int w = 0; w < N; w++) {
        if ((Z >> w & 1) || !(adj[w] & Z) || rk[Z | 1 << w] != rk[Z]) continue;
        double load = 0;
        for (int y = 0; y < N; y++) {
          if (y == w || (Z >> y & 1)) continue;
          int U = Z | 1 << w | 1 << y;
          if (rk[U] == rk[Z] + 2 && bU[U] > 0) load += (double)bU[U] / IU[U];
        }
        if (load > maxload) maxload = load;
      }
    }
    /* A. closed form */
    for (int j = 1; j <= R; j++) {
      long cm[MAXN + 2], P1[MAXN + 2], P2[MAXN + 2], NB[MAXN + 2], F1[MAXN + 2];
      memset(cm, 0, sizeof cm); memset(P1, 0, sizeof P1); memset(P2, 0, sizeof P2); memset(NB, 0, sizeof NB); memset(F1, 0, sizeof F1);
      for (int U = 0; U < (1 << N); U++) {
        int s = __builtin_popcount(U), eU = 0;
        long A = 0, B = 0; int base = rk[U] >= 2 * j + 2;
        for (int t = 0; t < P; t++) {
          if (!(code >> t & 1)) continue;
          int u = pu[t], v = pv[t], in = (U >> u & 1) + (U >> v & 1);
          if (in == 2) {
            eU++;
            A += (rk[U & ~(1 << v)] >= 2 * j) + (rk[U & ~(1 << u)] >= 2 * j) - 2 * base;
            int rm = rk[U & ~(1 << u) & ~(1 << v)];
            B += (rm >= 2 * j) - base;
            if (rm == 2 * j && rk[U] == 2 * j) P2[s - 2]++;
            if (rk[U] == 2 * j + 2 && rm == 2 * j - 2) NB[s - 2]++;
          } else if (in == 1) {
            int w = (U >> u & 1) ? v : u;
            if (rk[U] == 2 * j && rk[U | 1 << w] == 2 * j) P1[s]++;
          }
        }
        if (s >= 1) cm[s - 1] += A;
        if (s >= 2) cm[s - 2] += B;
        /* form (i) */
        if (rk[U] >= 2 * j) F1[s] += ne - eU;
        if (base && s >= 1) F1[s - 1] -= 2 * eU;
        if (base && s >= 2) F1[s - 2] -= eU;
      }
      for (int m = 0; m <= N; m++) {
        cases++;
        if (cm[m] != P1[m] + P2[m] - NB[m]) idfail++;
        if (cm[m] != F1[m]) form1fail++;
        if (cm[m] < 0) cneg++;
        if (NB[m] > 0) nbadpos++;
        if (NB[m] > P1[m]) c1394fail++;
        if (NB[m] > P2[m]) p2fail++;
      }
    }
  }
  printf("N=%d graphs %ld\n", N, graphs);
  printf("A. cases (graph,j,m) %ld; c != P1+P2-N_bad: %ld; c != form (i): %ld; c < 0: %ld; N_bad > 0: %ld; N_bad > P1: %ld; N_bad > P2: %ld\n",
         cases, idfail, form1fail, cneg, nbadpos, c1394fail, p2fail);
  printf("B. sets U with r(U) >= 4: %ld; with b(U) >= 1: %ld; b > I: %ld; max b: %ld; min I given b >= 1: %ld; min I/b: %.4f; max uniform load: %.4f\n",
         setsU, setsB, bgtI, maxb, minI, minratio, maxload);
  printf("   joint counts (b, I, number):");
  for (int b = 1; b < 10; b++) for (int I = 0; I < 64; I++) if (joint[b][I]) printf(" (%d,%d,%ld)", b, I, joint[b][I]);
  printf("\nC. R534: pairs (U, u, v) %ld; mismatches of the 4-drop criterion or of the symmetry of omega: %ld; mismatches of (i) / solvability: %ld; "
         "y_u with nonzero u-coordinate: %ld; 4-drop pairs %ld, of which edges %ld\n", pairs, omis, imis, ydiag, drops4, drops4_edges);
  return 0;
}
