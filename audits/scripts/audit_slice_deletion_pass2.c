/* Second AI audit, pass 2 of proofs/ORDER3_CONDITIONAL_CLAUDE.md.
   Slice-deletion inequality Q(T) <= Q(T - S) + 1 (S inside one slice),
   tested with EXACT subrank over F_2 of 3x3x3 tensors (complete search
   over all restrictions; pass 1 only tested the algebraic step of the proof).
   Q(T) >= q iff there are q x 3 matrices A, B, C of rank q with
   (A, B, C) T = <q>.  For each (A, B), M[i][j] = T(A_i, B_j, .) in F_2^3 and
   row k of C must satisfy <c, M[i][j]> = [i = j = k].
   Build: gcc -O2 -o audit_slice_deletion_pass2 audit_slice_deletion_pass2.c
   Run:   ./audit_slice_deletion_pass2            (standard C only) */
#include <stdio.h>
#include <stdlib.h>
static int par[8];
static int T[3][3]; /* T[a][b] = 3-bit vector over c */
static int rows_ok(int q, int M[3][3]) {
    for (int k = 0; k < q; k++) {
        int found = 0;
        for (int c = 1; c < 8 && !found; c++) {
            int ok = 1;
            for (int i = 0; i < q && ok; i++) for (int j = 0; j < q; j++)
                if (par[c & M[i][j]] != (i == k && j == k)) { ok = 0; break; }
            found = ok;
        }
        if (!found) return 0;
    }
    return 1;
}
static int has(int q) { /* rows of A, B: nonzero vectors of F_2^3 */
    int a[3], b[3], n = 1; for (int i = 0; i < q; i++) n *= 7;
    for (int x = 0; x < n; x++) {
        int y = x; for (int i = 0; i < q; i++) { a[i] = 1 + y % 7; y /= 7; }
        int R[3][3]; /* R[i][bidx] = T(A_i, e_b, .) */
        for (int i = 0; i < q; i++) for (int bb = 0; bb < 3; bb++) {
            R[i][bb] = 0; for (int aa = 0; aa < 3; aa++) if (a[i] >> aa & 1) R[i][bb] ^= T[aa][bb];
        }
        for (int z = 0; z < n; z++) {
            int w = z; for (int j = 0; j < q; j++) { b[j] = 1 + w % 7; w /= 7; }
            int M[3][3];
            for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) {
                M[i][j] = 0; for (int bb = 0; bb < 3; bb++) if (b[j] >> bb & 1) M[i][j] ^= R[i][bb];
            }
            if (rows_ok(q, M)) return 1;
        }
    }
    return 0;
}
static int Q(unsigned t) {
    int any = 0;
    for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) { T[a][b] = (t >> (3 * (3 * a + b))) & 7; any |= T[a][b]; }
    if (!any) return 0;
    if (has(3)) return 3;
    if (has(2)) return 2;
    return 1;
}
static unsigned slice_mask(int leg, int v) {
    unsigned m = 0;
    for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) for (int c = 0; c < 3; c++) {
        int idx[3] = {a, b, c};
        if (idx[leg] == v) m |= 1u << (3 * (3 * a + b) + c);
    }
    return m;
}
int main(void) {
    for (int c = 0; c < 8; c++) par[c] = __builtin_popcount(c) & 1;
    /* controls */
    unsigned u3 = 1u | 1u << (3 * 4 + 1) | 1u << (3 * 8 + 2);
    unsigned w = 1u << 1 | 1u << (3 * 3 + 0) | 1u << (3 * 1 + 0); /* (0,0,1),(1,0,0),(0,1,0) */
    printf("controls: Q(<3>) = %d, Q(W) = %d, Q(e000) = %d\n", Q(u3), Q(w), Q(1u));
    if (Q(u3) != 3 || Q(w) != 1 || Q(1u) != 1) return 1;
    srand(1219);
    long tests = 0, tightc = 0, hist[4] = {0, 0, 0, 0}, drop2 = 0;
    for (int it = 0; it < 200; it++) {
        unsigned t = 0; int dens = 2 + it % 7;
        for (int b = 0; b < 27; b++) if (rand() % 10 < dens) t |= 1u << b;
        if (it < 60) { /* near-diagonal tensors: Q = 3 is frequent */
            t = u3; for (int b = 0; b < 27; b++) if (rand() % 10 < 1 + it % 3) t ^= 1u << b;
        }
        int qt = Q(t); hist[qt]++;
        for (int leg = 0; leg < 3; leg++) for (int v = 0; v < 3; v++) {
            unsigned m = slice_mask(leg, v);
            for (int mode = 0; mode < 2; mode++) {
                unsigned s = m; /* S = any tensor supported in the slice: T - S may change cells freely there */
                if (mode) { s = 0; for (int b = 0; b < 27; b++) if ((m >> b & 1) && rand() % 2) s |= 1u << b; }
                unsigned t2 = mode ? (t ^ s) : (t & ~m);
                int q2 = Q(t2);
                tests++;
                if (qt > q2 + 1 || q2 > qt + 1) { printf("VIOLATION t=%u t2=%u Q=%d Q2=%d\n", t, t2, qt, q2); return 1; }
                if (qt == q2 + 1) tightc++;
            }
        }
    }
    printf("tensors: 200 (Q = 0, 1, 2, 3: %ld, %ld, %ld, %ld)\n", hist[0], hist[1], hist[2], hist[3]);
    printf("slice modifications tested: %ld, abs(Q(T) - Q(T - S)) <= 1 in all; Q(T) = Q(T - S) + 1 in %ld\n", tests, tightc);
    printf("all tests passed\n");
    return 0;
}
