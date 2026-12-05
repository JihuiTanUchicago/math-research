/* Auditor script (run 50). Exact decision of Q(T) >= q over F_p for 3-tensors of format n1 x n2 x q
 * (third side equal to q), without SAT.
 * <q> = (A1 x A2 x A3) T forces A3 in GL_q, hence: there are A1 (q x n1), A2 (q x n2) such that the q matrices
 * M_c = A1 T_c A2^t (T_c = third-direction slices) are diagonal and the q x q matrix D[c][i] = M_c[i][i] is
 * invertible; conversely such A1, A2 give A3 = (D^t)^-1 up to transposition conventions.
 * Enumeration: rows u_1 < ... < u_q of A1 over projective points of F_p^n1 (row scaling is absorbed by the
 * torus of <q>, row order by S_q; A1 must have rank q so the points are distinct).  For fixed A1 and each j,
 * row a_j of A2 ranges over the kernel K_j of the (q-1)q linear forms a -> (u_i T_c) . a (i != j), and its
 * contribution to D is the column d_j(a) = ((u_j T_c) . a)_c, which ranges over a subspace W_j of F_p^q.
 * Independent d_j in W_j exist iff dim(sum_{i in I} W_i) >= |I| for all I (Rado).
 * Input (stdin): p n1 n2 q N, then N tensors, each n1*n2*q entries in the order [a][b][c].
 * Output: one line per tensor: 1 if Q >= q else 0.
 * Compile in a scratch directory: gcc -O2 -o qfull audit_subrank_full_third.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 8
#define MAXQ 4
static int p, n1, n2, q, inv[64];
static int T[MAXN][MAXN][MAXQ];
static int npts; static int (*pts)[MAXN];
static int (*UT)[MAXQ][MAXN];              /* UT[u][c][b] = sum_a u_a T[a][b][c] */

static int rank_rows(int M[][MAXN], int rows, int cols){   /* destructive */
    int r = 0;
    for (int c = 0; c < cols && r < rows; c++){
        int piv = -1; for (int i = r; i < rows; i++) if (M[i][c]) { piv = i; break; }
        if (piv < 0) continue;
        if (piv != r) for (int k = 0; k < cols; k++){ int t = M[piv][k]; M[piv][k] = M[r][k]; M[r][k] = t; }
        int iv = inv[M[r][c]]; for (int k = 0; k < cols; k++) M[r][k] = M[r][k] * iv % p;
        for (int i = 0; i < rows; i++) if (i != r && M[i][c]){ int f = M[i][c];
            for (int k = 0; k < cols; k++) M[i][k] = ((M[i][k] - f * M[r][k]) % p + p) % p; }
        r++;
    }
    return r;
}
/* kernel basis of the row space M (rows x cols); returns dimension, basis in K */
static int kernel(int M[][MAXN], int rows, int cols, int K[][MAXN]){
    int pivcol[MAXN], ispiv[MAXN]; memset(ispiv, 0, sizeof ispiv);
    int r = 0;
    for (int c = 0; c < cols && r < rows; c++){
        int piv = -1; for (int i = r; i < rows; i++) if (M[i][c]) { piv = i; break; }
        if (piv < 0) continue;
        if (piv != r) for (int k = 0; k < cols; k++){ int t = M[piv][k]; M[piv][k] = M[r][k]; M[r][k] = t; }
        int iv = inv[M[r][c]]; for (int k = 0; k < cols; k++) M[r][k] = M[r][k] * iv % p;
        for (int i = 0; i < rows; i++) if (i != r && M[i][c]){ int f = M[i][c];
            for (int k = 0; k < cols; k++) M[i][k] = ((M[i][k] - f * M[r][k]) % p + p) % p; }
        pivcol[r] = c; ispiv[c] = 1; r++;
    }
    int d = 0;
    for (int c = 0; c < cols; c++) if (!ispiv[c]){
        for (int k = 0; k < cols; k++) K[d][k] = 0;
        K[d][c] = 1;
        for (int i = 0; i < r; i++) K[d][pivcol[i]] = (p - M[i][c]) % p;
        d++;
    }
    return d;
}
static int sel[MAXQ];
static int test_tuple(void){
    int W[MAXQ][MAXN][MAXN], wd[MAXQ];      /* generators of W_j in F^q (stored in MAXN-wide rows) */
    for (int j = 0; j < q; j++){
        int M[MAXQ*MAXQ][MAXN], rows = 0, K[MAXN][MAXN];
        for (int i = 0; i < q; i++) if (i != j) for (int c = 0; c < q; c++){
            for (int b = 0; b < n2; b++) M[rows][b] = UT[sel[i]][c][b]; rows++; }
        int kd = kernel(M, rows, n2, K);
        if (kd == 0) return 0;
        wd[j] = kd;
        for (int k = 0; k < kd; k++) for (int c = 0; c < q; c++){
            int s = 0; for (int b = 0; b < n2; b++) s += UT[sel[j]][c][b] * K[k][b];
            W[j][k][c] = s % p; }
    }
    for (int I = 1; I < (1 << q); I++){
        int G[MAXQ*MAXN][MAXN], rows = 0, sz = 0;
        for (int j = 0; j < q; j++) if (I >> j & 1){ sz++;
            for (int k = 0; k < wd[j]; k++){ for (int c = 0; c < q; c++) G[rows][c] = W[j][k][c]; rows++; } }
        if (rank_rows(G, rows, q) < sz) return 0;
    }
    return 1;
}
static int rec(int pos, int start){
    if (pos == q) return test_tuple();
    for (int u = start; u < npts; u++){ sel[pos] = u; if (rec(pos + 1, u + 1)) return 1; }
    return 0;
}
int main(void){
    int N;
    if (scanf("%d %d %d %d %d", &p, &n1, &n2, &q, &N) != 5) return 1;
    for (int a = 1; a < p; a++) for (int b = 1; b < p; b++) if (a * b % p == 1) inv[a] = b;
    int tot = 1; for (int i = 0; i < n1; i++) tot *= p;
    pts = malloc(sizeof(int[MAXN]) * tot); npts = 0;
    for (int x = 1; x < tot; x++){
        int v[MAXN], y = x, first = -1;
        for (int i = 0; i < n1; i++){ v[i] = y % p; y /= p; }
        for (int i = 0; i < n1; i++) if (v[i]) { first = v[i]; break; }
        if (first != 1) continue;
        memcpy(pts[npts++], v, sizeof v);
    }
    UT = malloc(sizeof(int[MAXQ][MAXN]) * npts);
    while (N--){
        for (int a = 0; a < n1; a++) for (int b = 0; b < n2; b++) for (int c = 0; c < q; c++)
            if (scanf("%d", &T[a][b][c]) != 1) return 1;
        for (int u = 0; u < npts; u++) for (int c = 0; c < q; c++) for (int b = 0; b < n2; b++){
            int s = 0; for (int a = 0; a < n1; a++) s += pts[u][a] * T[a][b][c];
            UT[u][c][b] = s % p; }
        printf("%d\n", rec(0, 0)); fflush(stdout);
    }
    return 0;
}
