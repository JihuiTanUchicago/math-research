/* Second AI audit, run 324, pass 2 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1076 to 1130
 * (rounds 645 to 650).  Exact decision of Q(T) >= 4 for a 5 x 5 x 5 tensor T over F_p, p = 2 or 3.
 *
 * Q(T) >= 4 iff there are linear maps F^5 -> F^4 in the three coordinates sending T to <4>.
 * <4> is concise, so each map is onto and has a kernel line; up to GL_4 on the targets the image is
 * the quotient of T by the three lines.  So Q(T) >= 4 iff for some triple of lines the quotient
 * 4 x 4 x 4 tensor is equivalent to <4>.  A 4 x 4 x 4 tensor is equivalent to <4> iff its four
 * slices are independent and their span is spanned by four rank-one matrices a_i b_i^T with
 * (a_i) and (b_i) bases; in such a span the rank-one elements are exactly the multiples of the
 * a_i b_i^T.  Test used: slices independent, exactly four projective rank-one points in the span,
 * and their sum has rank 4.
 *
 *   gcc -O2 -o /tmp/q4 audits/scripts/audit_r648_q_fp_pass2.c && /tmp/q4
 *
 * Tensors: A = <5> - S of R138 (integer tensor reduced mod p), and controls.
 */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

static int P;

static int rank4(int m[4][4]) {
    int a[4][4], r = 0;
    memcpy(a, m, sizeof(a));
    for (int c = 0; c < 4 && r < 4; c++) {
        int p = -1;
        for (int i = r; i < 4; i++) if (a[i][c]) { p = i; break; }
        if (p < 0) continue;
        if (p != r) for (int j = 0; j < 4; j++) { int t = a[r][j]; a[r][j] = a[p][j]; a[p][j] = t; }
        int inv = 1;
        for (int x = 1; x < P; x++) if ((a[r][c] * x) % P == 1) inv = x;
        for (int i = r + 1; i < 4; i++) if (a[i][c]) {
            int f = (a[i][c] * inv) % P;
            for (int j = 0; j < 4; j++) a[i][j] = ((a[i][j] - f * a[r][j]) % P + P) % P;
        }
        r++;
    }
    return r;
}

/* rank of 4 vectors of length 16 over F_P */
static int rank_slices(int s[4][16]) {
    int a[4][16], r = 0;
    memcpy(a, s, sizeof(a));
    for (int c = 0; c < 16 && r < 4; c++) {
        int p = -1;
        for (int i = r; i < 4; i++) if (a[i][c]) { p = i; break; }
        if (p < 0) continue;
        if (p != r) for (int j = 0; j < 16; j++) { int t = a[r][j]; a[r][j] = a[p][j]; a[p][j] = t; }
        int inv = 1;
        for (int x = 1; x < P; x++) if ((a[r][c] * x) % P == 1) inv = x;
        for (int i = r + 1; i < 4; i++) if (a[i][c]) {
            int f = (a[i][c] * inv) % P;
            for (int j = 0; j < 16; j++) a[i][j] = ((a[i][j] - f * a[r][j]) % P + P) % P;
        }
        r++;
    }
    return r;
}

static int is_unit4(int q[4][4][4]) {
    int s[4][16];
    for (int k = 0; k < 4; k++) for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) s[k][4 * i + j] = q[i][j][k];
    if (rank_slices(s) < 4) return 0;
    int cnt = 0, sum[4][4];
    memset(sum, 0, sizeof(sum));
    int c[4];
    int tot = P * P * P * P;
    for (int m = 1; m < tot; m++) {
        int t = m, lead = 0;
        for (int i = 0; i < 4; i++) { c[i] = t % P; t /= P; }
        for (int i = 0; i < 4; i++) if (c[i]) { lead = c[i]; break; }
        if (lead != 1) continue; /* projective points */
        int M[4][4];
        for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) {
            int v = 0;
            for (int k = 0; k < 4; k++) v += c[k] * s[k][4 * i + j];
            M[i][j] = v % P;
        }
        if (rank4(M) == 1) {
            if (++cnt > 4) return 0;
            for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) sum[i][j] = (sum[i][j] + M[i][j]) % P;
        }
    }
    if (cnt != 4) return 0;
    /* the four rank-one points are a_i b_i^T up to scalars; a's and b's are bases iff the sum
       (any nonzero scalars) has rank 4, because rank(sum l_i a_i b_i^T) = 4 iff both families are bases */
    return rank4(sum) == 4;
}

/* all lines of F_P^5 with a 4 x 5 matrix whose kernel is the line */
static int nlines;
static int proj[400][4][5];
static int gen[400][5];
static int print_hits = 0;

static void make_lines(void) {
    nlines = 0;
    int tot = 1;
    for (int i = 0; i < 5; i++) tot *= P;
    for (int m = 1; m < tot; m++) {
        int v[5], t = m, i0 = -1;
        for (int i = 0; i < 5; i++) { v[i] = t % P; t /= P; }
        for (int i = 0; i < 5; i++) if (v[i]) { i0 = i; break; }
        if (v[i0] != 1) continue;
        for (int j = 0; j < 5; j++) gen[nlines][j] = v[j];
        int r = 0;
        for (int j = 0; j < 5; j++) {
            if (j == i0) continue;
            for (int l = 0; l < 5; l++) proj[nlines][r][l] = 0;
            proj[nlines][r][j] = 1;
            proj[nlines][r][i0] = ((-v[j]) % P + P) % P; /* e_j^* - v_j e_i0^* kills v */
            r++;
        }
        nlines++;
    }
}

/* returns number of triples of lines whose quotient is equivalent to <4> (stops at 1 if !count_all) */
static long decide(int T[5][5][5], int count_all) {
    long found = 0;
    static int T1[4][5][5], T2[4][4][5];
    int q[4][4][4];
    for (int a = 0; a < nlines; a++) {
        for (int i = 0; i < 4; i++) for (int y = 0; y < 5; y++) for (int z = 0; z < 5; z++) {
            int v = 0;
            for (int x = 0; x < 5; x++) v += proj[a][i][x] * T[x][y][z];
            T1[i][y][z] = v % P;
        }
        for (int b = 0; b < nlines; b++) {
            for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) for (int z = 0; z < 5; z++) {
                int v = 0;
                for (int y = 0; y < 5; y++) v += proj[b][j][y] * T1[i][y][z];
                T2[i][j][z] = v % P;
            }
            for (int c = 0; c < nlines; c++) {
                for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) for (int k = 0; k < 4; k++) {
                    int v = 0;
                    for (int z = 0; z < 5; z++) v += proj[c][k][z] * T2[i][j][z];
                    q[i][j][k] = v % P;
                }
                if (is_unit4(q)) {
                    found++;
                    if (print_hits)
                        printf("    hit: kernel lines (%d%d%d%d%d), (%d%d%d%d%d), (%d%d%d%d%d)\n",
                               gen[a][0], gen[a][1], gen[a][2], gen[a][3], gen[a][4],
                               gen[b][0], gen[b][1], gen[b][2], gen[b][3], gen[b][4],
                               gen[c][0], gen[c][1], gen[c][2], gen[c][3], gen[c][4]);
                    if (!count_all) return found;
                }
            }
        }
    }
    return found;
}

static void r138(int T[5][5][5]) {
    int u[5] = {1,0,0,0,0}, v[5] = {1,0,1,1,1}, up[5] = {0,0,1,0,1}, vp[5] = {0,1,1,0,1},
        w[5] = {0,0,1,1,1}, wp[5] = {0,1,0,1,0};
    int minv = 0, maxv = 0;
    for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) for (int k = 0; k < 5; k++) {
        int s = u[i] * up[j] * w[k] + u[i] * vp[j] * wp[k] + v[i] * up[j] * wp[k];
        int a = ((i == j && j == k) ? 1 : 0) - s;
        if (a < minv) minv = a;
        if (a > maxv) maxv = a;
        T[i][j][k] = ((a % P) + P) % P;
    }
    int nz = 0;
    for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) for (int k = 0; k < 5; k++) nz += T[i][j][k] != 0;
    printf("  R138 tensor A = <5> - S: integer entries in [%d, %d]; nonzero cells mod %d: %d\n", minv, maxv, P, nz);
}

int main(void) {
    int T[5][5][5];
    for (P = 2; P <= 3; P++) {
        make_lines();
        printf("p = %d: %d lines in F_p^5, %ld triples\n", P, nlines, (long)nlines * nlines * nlines);
        /* control 1: <5> has Q = 5 >= 4 */
        memset(T, 0, sizeof(T));
        for (int i = 0; i < 5; i++) T[i][i][i] = 1;
        printf("  control <5>: triples with quotient = <4>: %ld (expected > 0)\n", decide(T, 1));
        /* control 2: <4> (+) 0 after a change of basis in every coordinate (random-looking, invertible) */
        {
            int g[3][5][5] = {
                {{1,1,0,0,1},{0,1,1,0,0},{0,0,1,1,0},{0,0,0,1,1},{0,0,0,0,1}},
                {{1,0,0,0,0},{1,1,0,0,0},{0,1,1,0,0},{1,0,1,1,0},{0,1,0,1,1}},
                {{0,1,0,0,0},{1,0,0,0,0},{0,0,0,1,0},{0,0,1,0,1},{1,0,0,0,1}}};
            memset(T, 0, sizeof(T));
            for (int d = 0; d < 4; d++)
                for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) for (int k = 0; k < 5; k++)
                    T[i][j][k] = (T[i][j][k] + g[0][i][d] * g[1][j][d] * g[2][k][d]) % P;
            printf("  control g.<4>: first hit found: %ld (expected 1)\n", decide(T, 0));
        }
        /* control 3: <3> (+) e_3 (x) (e_3 e_4 + e_4 e_3): the last summand restricts to e_3 e_3 e_3
           (send e_4 to e_3 in the third coordinate, kill e_4 in the second), so Q = 4 */
        memset(T, 0, sizeof(T));
        for (int i = 0; i < 3; i++) T[i][i][i] = 1;
        T[3][3][4] = 1; T[3][4][3] = 1;
        printf("  control <3> (+) e3(x)(e3 e4 + e4 e3): first hit: %ld (expected 1)\n", decide(T, 0));
        /* control 4 (negative): <3> (+) 0 has Q = 3 */
        memset(T, 0, sizeof(T));
        for (int i = 0; i < 3; i++) T[i][i][i] = 1;
        printf("  control <3> (+) 0: triples: %ld (expected 0)\n", decide(T, 1));
        /* control 5 (negative): <2> (+) W in format 5 x 5 x 5 has slice rank 4 but Q = 3 */
        memset(T, 0, sizeof(T));
        T[0][0][0] = 1; T[1][1][1] = 1; T[2][2][3] = 1; T[2][3][2] = 1; T[3][2][2] = 1;
        printf("  control <2> (+) W: triples: %ld (expected 0: the tensor lives in format 4 x 4 x 4 and is not equivalent to <4>, its slice span contains a rank-2 pencil of W)\n", decide(T, 1));
        r138(T);
        print_hits = 1;
        long n = decide(T, 1);
        print_hits = 0;
        printf("  R138 tensor over F_%d: triples of kernel lines with quotient equivalent to <4>: %ld  => Q_F%d(A) >= 4 is %s\n",
               P, n, P, n ? "TRUE" : "FALSE");
        fflush(stdout);
    }
    return 0;
}
