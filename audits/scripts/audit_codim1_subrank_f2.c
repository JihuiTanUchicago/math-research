/* Audit run 345 (pass 2 of row 26c-5u): exact decision over F_2 of  Q(T) >= na - 1  for T in F^na (x) F^nb (x) F^nc,
   written from the definition of the subrank; shares no code with experiments/s22/r807_ffd.py, r811_ffd.py and does
   not use the determinant of R186.

   Q(T) >= r (r = na - 1) iff (A, B, C) T = <r> for some A (r x na), B (r x nb), C (r x nc). A has rank r, so
   A = g A_u with g in GL_r and A_u a fixed surjection with kernel F u (u != 0), and the condition becomes: the r
   slices M_1..M_r of (A_u, 1, 1) T satisfy  B M_k C^T diagonal for all k, and these diagonals span F^r.
   Entry (i, j) of B M_k C^T is (row i of B M_k) . c_j, so the rows of C decouple: c_j must lie in
       W_j = { c : (B M_k)_i . c = 0 for all k and all i != j },
   and v_j(c_j) = ((B M_k)_j . c_j)_k in F^r; the condition is that v_1, .., v_r can be chosen independent,
   v_j in V_j = v_j(W_j) (a subspace). Simultaneous permutation of the rows of B and C preserves the condition and B
   needs rank r, so B runs over the sets of r distinct nonzero rows r_1 < .. < r_r (as bit masks) of rank r.
   Input lines: na nb nc  ncells  a b c  a b c ...   (na <= 6, nb <= 6, nc <= 8). Output per line: 1 / 0, the number of
   pairs (u, B) examined and the number of pairs with all V_j != 0. */
#include <stdio.h>
#include <string.h>
static int na, nb, nc, r;
static unsigned RM[6][64];           /* RM[k][rowmask] = (rowmask as a row vector of F^nb) * M_k, a mask over c */
static int rk(unsigned *v, int n) { unsigned b[8]; int m = 0;
  for (int i = 0; i < n; i++) { unsigned x = v[i]; for (int j = 0; j < m; j++) if ((x ^ b[j]) < x) x ^= b[j]; if (x) b[m++] = x; } return m; }
static int par(unsigned x) { return __builtin_parity(x); }
static unsigned char Vl[6][64]; static int Vn[6];
static int trans(int j, unsigned *ch) { if (j == r) return rk(ch, r) == r;
  for (int t = 0; t < Vn[j]; t++) { ch[j] = Vl[j][t]; if (rk(ch, j + 1) == j + 1 && trans(j + 1, ch)) return 1; } return 0; }
int main(void) { int ncell;
  while (scanf("%d %d %d %d", &na, &nb, &nc, &ncell) == 4) { int ca[64], cb[64], cc[64]; r = na - 1;
    for (int i = 0; i < ncell; i++) scanf("%d %d %d", ca + i, cb + i, cc + i);
    long pairs = 0, cand = 0; int found = 0;
    for (unsigned u = 1; u < (1u << na) && !found; u++) { int h = __builtin_ctz(u); unsigned M[6][6]; memset(M, 0, sizeof M);
      /* A_u: e_g -> e_idx(g) for g != h; e_h -> sum of e_idx(g) over g != h with u_g = 1 (so u -> 0 over F_2) */
      for (int i = 0; i < ncell; i++) { int g = ca[i];
        if (g != h) M[g < h ? g : g - 1][cb[i]] ^= 1u << cc[i];
        else for (int g2 = 0; g2 < na; g2++) if (g2 != h && (u >> g2 & 1)) M[g2 < h ? g2 : g2 - 1][cb[i]] ^= 1u << cc[i]; }
      for (int k = 0; k < r; k++) for (unsigned m = 0; m < (1u << nb); m++) { unsigned x = 0;
        for (int b = 0; b < nb; b++) if (m >> b & 1) x ^= M[k][b]; RM[k][m] = x; }
      unsigned row[6]; int lim = 1 << nb;
      /* enumerate r_1 < .. < r_r */
      int idx[6]; for (int i = 0; i < r; i++) idx[i] = i + 1;
      for (;;) { for (int i = 0; i < r; i++) row[i] = idx[i];
        if (rk(row, r) == r) { pairs++; int ok = 1;
          for (int j = 0; j < r && ok; j++) { unsigned seen = 0; Vn[j] = 0;
            for (unsigned c = 1; c < (1u << nc); c++) { int in = 1;
              for (int i = 0; i < r && in; i++) if (i != j) for (int k = 0; k < r; k++) if (par(RM[k][idx[i]] & c)) { in = 0; break; }
              if (!in) continue; unsigned v = 0; for (int k = 0; k < r; k++) v |= (unsigned)par(RM[k][idx[j]] & c) << k;
              if (v && !(seen >> v & 1)) { seen |= 1u << v; Vl[j][Vn[j]++] = v; } }
            if (!Vn[j]) ok = 0; }
          if (ok) { cand++; unsigned ch[6]; if (trans(0, ch)) { found = 1; break; } } }
        int i = r - 1; while (i >= 0 && idx[i] == lim - r + i) i--; if (i < 0) break; idx[i]++; for (int t = i + 1; t < r; t++) idx[t] = idx[t - 1] + 1; } }
    printf("%d %ld %ld\n", found, pairs, cand); fflush(stdout); }
  return 0; }
