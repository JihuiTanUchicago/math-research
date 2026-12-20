/* Second AI audit, run 320 (pass 2 of rounds 584 to 588, checklist row 26c-21h).
 *
 * Exact decision of  Q(T) >= r - 1  over F_2 for an r x r x r tensor T (r <= 5),
 * with no SAT solver and independent of experiments/s22/r585_bad.py, r648_wa.py
 * (not read).
 *
 * Method.  Q(T) >= m iff there are m x r matrices A, B, C with
 *   sum_{ijk} A_ai B_bj C_ck T_ijk = [a = b = c].
 * Put M_a = sum_i A_ai T_i (r x r) and w_ab = (row b of B) M_a in F_2^r.  The
 * conditions are <w_ab, C_c> = [a = b = c].  C has rank m = r - 1, so the
 * orthogonal of its row space is spanned by one vector u != 0, and
 *   (1) w_ab in {0, u} for a != b,
 *   (2) w_00, ..., w_{m-1,m-1}, u linearly independent.
 * Conversely (1), (2) give C (dual basis).  If all w_ab (a != b) vanish any u
 * outside span(w_aa) serves, so enumerating u != 0 loses nothing.  For fixed
 * (A, u) condition (1) is a condition on each row of B separately, so the
 * search is: all A (rows increasing, by the simultaneous permutation symmetry
 * of the unit tensor), all u, per-row candidate lists, then a DFS for (2).
 * The search is exhaustive: 'no' is a proof that Q(T) < r - 1 over F_2.
 *
 *   gcc -O2 -o /tmp/sub audits/scripts/audit_r585_r648_subrank_exact_pass2.c
 *   /tmp/sub
 */
#include <stdio.h>
#include <string.h>

static int r, m;
static unsigned T[5][5];           /* T[i][j] = bitmask over k */

static int par(unsigned x) { return __builtin_parity(x); }

static void set_unit(void) {
    memset(T, 0, sizeof T);
    for (int i = 0; i < r; i++) T[i][i] = 1u << i;
}
static void add_rank1(unsigned a, unsigned b, unsigned c) {
    for (int i = 0; i < r; i++) if (a >> i & 1)
        for (int j = 0; j < r; j++) if (b >> j & 1) T[i][j] ^= c;
}

/* independence test by incremental elimination */
static int add_indep(unsigned *basis, int *nb, unsigned v) {
    for (int t = 0; t < *nb; t++) { unsigned hb = basis[t] & -basis[t]; if (v & hb) v ^= basis[t]; }
    if (!v) return 0;
    /* keep reduced: eliminate lowest bit of v from earlier ones not needed for a test */
    basis[(*nb)++] = v;
    return 1;
}

static unsigned M[4][5];
static unsigned candw[4][32]; static int ncand[4];
static unsigned witA[4], witB[4], witu;
static unsigned candB[4][32];

static int dfs(int b, unsigned *basis, int nb) {
    if (b == m) return 1;
    for (int t = 0; t < ncand[b]; t++) {
        unsigned nbasis[6]; int n2 = nb;
        memcpy(nbasis, basis, sizeof(unsigned) * nb);
        if (!add_indep(nbasis, &n2, candw[b][t])) continue;
        witB[b] = candB[b][t];
        if (dfs(b + 1, nbasis, n2)) return 1;
    }
    return 0;
}

static int try_A(unsigned *A) {
    /* rows of A independent? */
    unsigned bs[6]; int nb = 0;
    for (int a = 0; a < m; a++) if (!add_indep(bs, &nb, A[a])) return 0;
    for (int a = 0; a < m; a++)
        for (int j = 0; j < r; j++) {
            unsigned v = 0;
            for (int i = 0; i < r; i++) if (A[a] >> i & 1) v ^= T[i][j];
            M[a][j] = v;
        }
    /* w[a][B] for all B */
    static unsigned W[4][32];
    for (int a = 0; a < m; a++)
        for (unsigned B = 0; B < (1u << r); B++) {
            unsigned v = 0;
            for (int j = 0; j < r; j++) if (B >> j & 1) v ^= M[a][j];
            W[a][B] = v;
        }
    for (unsigned u = 1; u < (1u << r); u++) {
        int ok = 1;
        for (int b = 0; b < m && ok; b++) {
            ncand[b] = 0;
            for (unsigned B = 1; B < (1u << r); B++) {
                int good = 1;
                for (int a = 0; a < m; a++) {
                    unsigned w = W[a][B];
                    if (a != b) { if (w != 0 && w != u) { good = 0; break; } }
                    else if (w == 0 || w == u) { good = 0; break; }
                }
                if (good) { candw[b][ncand[b]] = W[b][B]; candB[b][ncand[b]] = B; ncand[b]++; }
            }
            if (!ncand[b]) ok = 0;
        }
        if (!ok) continue;
        unsigned basis[6]; int n0 = 0;
        add_indep(basis, &n0, u);
        if (dfs(0, basis, n0)) { witu = u; memcpy(witA, A, sizeof(unsigned) * m); return 1; }
    }
    return 0;
}

static int rec_A(int a, unsigned lo, unsigned *A) {
    if (a == m) return try_A(A);
    for (unsigned v = lo; v < (1u << r); v++) { A[a] = v; if (rec_A(a + 1, v + 1, A)) return 1; }
    return 0;
}

/* Q(T) >= r - 1 ?  (exhaustive) */
static int subrank_ge(void) { unsigned A[4]; m = r - 1; return rec_A(0, 1, A); }

/* verify the witness from the definition: recompute C by brute force and test all entries */
static int verify_witness(void) {
    unsigned C[4];
    for (int c = 0; c < m; c++) {
        int found = 0;
        for (unsigned v = 0; v < (1u << r) && !found; v++) {
            int good = 1;
            for (int a = 0; a < m && good; a++) for (int b = 0; b < m && good; b++) {
                int val = 0;
                for (int i = 0; i < r; i++) if (witA[a] >> i & 1)
                    for (int j = 0; j < r; j++) if (witB[b] >> j & 1) val ^= par(T[i][j] & v);
                if (val != (a == b && b == c)) good = 0;
            }
            if (good) { C[c] = v; found = 1; }
        }
        if (!found) return 0;
    }
    return 1;
}

static void star(unsigned p0, unsigned p1, unsigned q0, unsigned q1, unsigned s0, unsigned s1) {
    set_unit();
    add_rank1(p1, q0, s0); add_rank1(p0, q1, s0); add_rank1(p0, q0, s1);
}

int main(int argc, char **argv) {
    if (argc > 1) {   /* extra: R113 (c) at r = 5, all disjoint support triples; counts failures of Q >= 4 */
        r = 5; long cnt5 = 0, no5 = 0; int tr5 = 0; long nopat[4][4][4]; memset(nopat, 0, sizeof nopat);
        for (unsigned p0 = 1; p0 < 32; p0++) for (unsigned q0 = 1; q0 < 32; q0++) for (unsigned s0 = 1; s0 < 32; s0++) {
            if ((p0 & q0) || (p0 & s0) || (q0 & s0)) continue;
            /* two triples only (the full census did not finish in 420 s): singletons, and the supports of R138 */
            if (!((p0 == 1 && q0 == 2 && s0 == 4) || (p0 == 1 && q0 == 20 && s0 == 10))) continue;
            tr5++;
            for (unsigned p1 = 0; p1 < 32; p1++) for (unsigned q1 = 0; q1 < 32; q1++) for (unsigned s1 = 0; s1 < 32; s1++) {
                star(p0, p1, q0, q1, s0, s1); cnt5++;
                if (!subrank_ge()) { no5++; nopat[__builtin_popcount(p0)][__builtin_popcount(q0)][__builtin_popcount(s0)]++; }
            }
        }
        printf("R113 (c), r = 5, %d support triples ({0},{1},{2}) and ({0},{2,4},{1,3}): %ld cases, Q >= 4 FAILS in %ld\n", tr5, cnt5, no5);
        for (int a = 1; a < 4; a++) for (int b = 1; b < 4; b++) for (int c = 1; c < 4; c++) if (nopat[a][b][c])
            printf("  support sizes (%d, %d, %d): %ld failures\n", a, b, c, nopat[a][b][c]);
        return 0;
    }
    /* controls */
    r = 4; memset(T, 0, sizeof T); T[0][0] = 1; T[1][1] = 2;
    printf("control: <2> in 4x4x4, Q >= 3 ? %d (expected 0)\n", subrank_ge());
    r = 4; set_unit(); printf("control: <4>, Q >= 3 ? %d (expected 1)\n", subrank_ge());
    r = 5; memset(T, 0, sizeof T); T[0][0] = 1; T[1][1] = 2; T[2][2] = 4;
    printf("control: <3> in 5x5x5, Q >= 4 ? %d (expected 0)\n", subrank_ge());
    r = 5; set_unit(); T[4][4] = 0; printf("control: <4> in 5x5x5, Q >= 4 ? %d (expected 1)\n", subrank_ge());
    /* W (+) W' style control with Q = 2 < 3: W padded with a unit: Q(W (+) <1>) = 2 in 3x3x3 -> r - 1 = 2 yes */
    r = 3; memset(T, 0, sizeof T); T[1][0] = 1; T[0][1] = 1; T[0][0] = 2;
    printf("control: W in 3x3x3 (Q = 1), Q >= 2 ? %d (expected 0)\n", subrank_ge());

    /* R113 (c), r = 3: p0 = e0, q0 = e1, s0 = e2 */
    r = 3; int cnt = 0, yes = 0, wbad = 0;
    for (unsigned p1 = 0; p1 < 8; p1++) for (unsigned q1 = 0; q1 < 8; q1++) for (unsigned s1 = 0; s1 < 8; s1++) {
        star(1, p1, 2, q1, 4, s1); cnt++;
        if (subrank_ge()) { yes++; if (!verify_witness()) wbad++; }
    }
    printf("R113 (c), r = 3, singleton supports: %d cases, Q >= 2 in %d, witness check failures %d\n", cnt, yes, wbad);

    /* R113 (c), r = 4: all (p0, q0, s0) nonzero with pairwise disjoint supports */
    r = 4; cnt = 0; yes = 0; wbad = 0; int trip = 0;
    for (unsigned p0 = 1; p0 < 16; p0++) for (unsigned q0 = 1; q0 < 16; q0++) for (unsigned s0 = 1; s0 < 16; s0++) {
        if ((p0 & q0) || (p0 & s0) || (q0 & s0)) continue;
        trip++;
        for (unsigned p1 = 0; p1 < 16; p1++) for (unsigned q1 = 0; q1 < 16; q1++) for (unsigned s1 = 0; s1 < 16; s1++) {
            star(p0, p1, q0, q1, s0, s1); cnt++;
            if (subrank_ge()) { yes++; if (!verify_witness()) wbad++; }
        }
    }
    printf("R113 (c), r = 4, all %d disjoint support triples: %d cases, Q >= 3 in %d, witness check failures %d\n",
           trip, cnt, yes, wbad);

    /* R138 instance (round 648): S = u(x)u'(x)w + u(x)v'(x)w' + v(x)u'(x)w', bit i = coordinate i */
    r = 5;
    unsigned u = 1, v = 1 | 4 | 8 | 16, up = 4 | 16, vp = 2 | 4 | 16, w = 4 | 8 | 16, wp = 2 | 8;
    set_unit(); add_rank1(u, up, w); add_rank1(u, vp, wp); add_rank1(v, up, wp);
    int cells = 0; for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) cells += __builtin_popcount(T[i][j]);
    printf("R138 tensor A = <5> + S mod 2: %d cells; Q >= 4 ? %d (R138 claims 0)\n", cells, subrank_ge());
    /* Q(A) >= 3: restrict to a 4x4x4 sub-question is not the same; use a direct witness search with m = 3
       through the embedding trick: Q(A) >= 3 iff Q(A (+) <1>) >= 4 is NOT valid in general, so instead
       test Q >= 3 on the coordinate restrictions of A to 4 of the 5 indices in each factor (sufficient). */
    int found3 = 0;
    unsigned full[5][5]; memcpy(full, T, sizeof T);
    for (int di = 0; di < 5 && !found3; di++) for (int dj = 0; dj < 5 && !found3; dj++) for (int dk = 0; dk < 5 && !found3; dk++) {
        r = 4; memset(T, 0, sizeof T);
        for (int i = 0, ii = 0; i < 5; i++) { if (i == di) continue;
            for (int j = 0, jj = 0; j < 5; j++) { if (j == dj) continue;
                unsigned row = full[i][j], nr = 0;
                for (int k = 0, kk = 0; k < 5; k++) { if (k == dk) continue; if (row >> k & 1) nr |= 1u << kk; kk++; }
                T[ii][jj] = nr; jj++; }
            ii++; }
        if (subrank_ge()) { found3 = 1; printf("R138 tensor: Q >= 3 by deleting indices (%d, %d, %d): yes\n", di, dj, dk); }
    }
    if (!found3) printf("R138 tensor: no coordinate deletion gives Q >= 3 (no information)\n");
    return 0;
}
