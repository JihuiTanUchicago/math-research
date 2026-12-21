/* Second AI audit, run 342 (2026-12-21).  Exact decision of  Q(T) >= r  (subrank at least r) for small
 * 3-tensors over F_p, p = 2 or 3, written from the definition:
 *     Q(T) >= r  iff  there are linear maps A: F^n1 -> F^r, B: F^n2 -> F^r, C: F^n3 -> F^r with (A x B x C) T = <r>.
 * For fixed A, B the r x r matrices M_k = sum_{i,j} T[i][j][k] (A e_i)(B e_j)^T, k < n3, are computed, and C exists
 * iff every diagonal unit matrix E_ll lies in the span of the M_k (all p^n3 combinations are enumerated).
 * Symmetry reductions on A only (both preserve the existence of a solution):
 *   - simultaneous permutation of the rows of A, B, C permutes the diagonal of <r>: rows of A in strictly increasing order
 *     (equal rows of A give two equal slices of the image, impossible for <r>);
 *   - scaling row l of A by d and row l of C by 1/d: first nonzero entry of every row of A equal to 1 (zero rows impossible).
 * B runs over all r x n2 matrices.
 *
 * Input (stdin), one tensor per record:  p n1 n2 n3 r  followed by n1*n2*n3 entries (index order i, j, k).
 * Output: one line per tensor, 1 if Q(T) >= r, else 0.
 * Limits: n1, n2, n3 <= 5, r <= 3.
 * Compile: gcc -O2 -o audit_subrank_decide audit_subrank_decide.c
 */
#include <stdio.h>
#include <string.h>

static int p, n1, n2, n3, r;
static int T[5][5][5];
static int vecs2[243][5];   /* all vectors of F_p^n2 */
static int nv1, nv2;
static int vecs1[243][5];
static int V[3][243][5];    /* V[l][b][k] = sum_{i,j} A[l][i] T[i][j][k] b_j */
static int M[5][9];         /* slices as vectors of length r*r */

static int ipow(int a, int b) { int x = 1; while (b--) x *= a; return x; }

static int span_has_diagonal_units(void) {
    int rr = r * r, nc = ipow(p, n3), c, k, e, l, found = 0;
    int comb[9], coef[5];
    for (c = 1; c < nc; c++) {
        int x = c;
        for (k = 0; k < n3; k++) { coef[k] = x % p; x /= p; }
        for (e = 0; e < rr; e++) {
            int s = 0;
            for (k = 0; k < n3; k++) s += coef[k] * M[k][e];
            comb[e] = s % p;
        }
        for (l = 0; l < r; l++) {
            int ok = 1;
            for (e = 0; e < rr && ok; e++) if (comb[e] != (e == l * r + l ? 1 : 0)) ok = 0;
            if (ok) found |= 1 << l;
        }
    }
    return found == (1 << r) - 1;
}

static int normalized(const int *v, int n) {
    int i;
    for (i = 0; i < n; i++) if (v[i]) return v[i] == 1;
    return 0;
}

static int decide(void) {
    int a[3], b[3], l, m, i, j, k, x, bi;
    nv1 = ipow(p, n1); nv2 = ipow(p, n2);
    for (x = 0; x < nv1; x++) { int y = x; for (i = 0; i < n1; i++) { vecs1[x][i] = y % p; y /= p; } }
    for (x = 0; x < nv2; x++) { int y = x; for (j = 0; j < n2; j++) { vecs2[x][j] = y % p; y /= p; } }
    a[0] = a[1] = a[2] = 0;
    for (a[0] = 1; a[0] < nv1; a[0]++) {
        if (!normalized(vecs1[a[0]], n1)) continue;
        for (a[1] = (r >= 2 ? a[0] + 1 : 0); a[1] < (r >= 2 ? nv1 : 1); a[1]++) {
            if (r >= 2 && !normalized(vecs1[a[1]], n1)) continue;
            for (a[2] = (r >= 3 ? a[1] + 1 : 0); a[2] < (r >= 3 ? nv1 : 1); a[2]++) {
                if (r >= 3 && !normalized(vecs1[a[2]], n1)) continue;
                for (l = 0; l < r; l++)
                    for (bi = 0; bi < nv2; bi++)
                        for (k = 0; k < n3; k++) {
                            int s = 0;
                            for (i = 0; i < n1; i++) if (vecs1[a[l]][i])
                                for (j = 0; j < n2; j++) s += vecs1[a[l]][i] * T[i][j][k] * vecs2[bi][j];
                            V[l][bi][k] = s % p;
                        }
                b[0] = b[1] = b[2] = 0;
                for (b[0] = 1; b[0] < nv2; b[0]++)
                    for (b[1] = (r >= 2 ? 1 : 0); b[1] < (r >= 2 ? nv2 : 1); b[1]++)
                        for (b[2] = (r >= 3 ? 1 : 0); b[2] < (r >= 3 ? nv2 : 1); b[2]++) {
                            for (k = 0; k < n3; k++)
                                for (l = 0; l < r; l++)
                                    for (m = 0; m < r; m++) M[k][l * r + m] = V[l][b[m]][k];
                            if (span_has_diagonal_units()) return 1;
                        }
            }
        }
    }
    return 0;
}

int main(void) {
    int i, j, k, v;
    while (scanf("%d %d %d %d %d", &p, &n1, &n2, &n3, &r) == 5) {
        if ((p != 2 && p != 3) || n1 > 5 || n2 > 5 || n3 > 5 || r > 3 || r < 1) { printf("bad header\n"); return 1; }
        for (i = 0; i < n1; i++) for (j = 0; j < n2; j++) for (k = 0; k < n3; k++) {
            if (scanf("%d", &v) != 1) return 1;
            T[i][j][k] = ((v % p) + p) % p;
        }
        printf("%d\n", decide());
        fflush(stdout);
    }
    return 0;
}
