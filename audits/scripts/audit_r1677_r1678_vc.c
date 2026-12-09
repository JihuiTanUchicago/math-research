/* Audit run 140: R718 (VC dimension of low-rank fibres, F361) and R719 (greedy low-rank basis, C1502).
 * Independent code (does not read the author's scripts).
 *
 * Normal form over F2: B(x,z)_k = x_k z_k + x^T A_k z, A_k alternating d x d (k = 0..d-1).
 * M_x = matrix with row k = x_k e_k + x^T A_k.  R_t = {x : rank M_x <= t}.
 * Encoding of a form: for each k, the P = d(d-1)/2 pair bits (i<j lexicographic) of A_k.
 *
 * usage: prog d mode [count seed]
 *   mode 0: exhaustive over all 2^(d*P) forms (d = 3, 4)
 *   mode 1: 'count' random forms
 *   mode 2: 'count' hill climbs on sum_t N_t (forms with many low-rank x), every visited form is tested
 * For every form: (a) coordinate basis: VC(R_t) <= t for all t?  (b) greedy basis (nonzero x ordered by
 * (rank M_x, integer value), kept when independent), ties ascending; (c) the same with ties descending;
 * (d) for d <= 4, when (a) fails: is there SOME basis with VC(R_t) <= t for all t simultaneously, and
 * for each t separately (C1501)?
 * Compile: gcc -O2 -o vc audit_r1677_r1678_vc.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXD 7
#define MAXX 128
static int d, NX, P;
static int pi_[32], pj_[32];
static uint8_t A[MAXD][MAXD];           /* A[k][i] = row i of A_k as bitmask */
static int rk[MAXX];

static uint64_t rng_s = 88172645463325252ULL;
static uint64_t rnd(void) { rng_s ^= rng_s << 13; rng_s ^= rng_s >> 7; rng_s ^= rng_s << 17; return rng_s; }

static int rank_rows(uint8_t *r, int n) {
    int rank = 0;
    for (int b = 0; b < d; b++) {
        int p = -1;
        for (int i = rank; i < n; i++) if ((r[i] >> b) & 1) { p = i; break; }
        if (p < 0) continue;
        uint8_t t = r[p]; r[p] = r[rank]; r[rank] = t;
        for (int i = 0; i < n; i++) if (i != rank && ((r[i] >> b) & 1)) r[i] ^= r[rank];
        rank++;
    }
    return rank;
}

static void set_form(const uint8_t bits[MAXD][32]) {
    memset(A, 0, sizeof A);
    for (int k = 0; k < d; k++)
        for (int p = 0; p < P; p++) if (bits[k][p]) {
            A[k][pi_[p]] |= 1 << pj_[p];
            A[k][pj_[p]] |= 1 << pi_[p];
        }
}

static void ranks(void) {
    for (int x = 0; x < NX; x++) {
        uint8_t rows[MAXD];
        for (int k = 0; k < d; k++) {
            uint8_t r = (uint8_t)(((x >> k) & 1) << k);
            for (int i = 0; i < d; i++) if ((x >> i) & 1) r ^= A[k][i];
            rows[k] = r;
        }
        rk[x] = rank_rows(rows, d);
    }
}

/* VC dimension of a set S of points (coordinates given by coord[x]) */
static int vcdim(const uint8_t *in, const uint8_t *coord) {
    int best = 0;
    for (int J = 1; J < NX; J++) {
        int sz = __builtin_popcount(J);
        if (sz <= best) continue;
        uint8_t seen[MAXX]; memset(seen, 0, NX);
        int cnt = 0;
        for (int x = 0; x < NX; x++) if (in[x]) { int tr = coord[x] & J; if (!seen[tr]) { seen[tr] = 1; cnt++; } }
        if (cnt == (1 << sz)) best = sz;
    }
    return best;
}

/* coordinates of every x in the basis g[0..d-1]: x = xor_{i in c} g[i]  -> coord[x] = c */
static void coords(const int *g, uint8_t *coord) {
    for (int c = 0; c < NX; c++) { int x = 0; for (int i = 0; i < d; i++) if ((c >> i) & 1) x ^= g[i]; coord[x] = (uint8_t)c; }
}

static int greedy(int descending, int *g) {
    int n = 0; uint8_t span[MAXX]; memset(span, 0, NX); span[0] = 1;
    for (int r = 0; r <= d && n < d; r++)
        for (int q = 1; q < NX && n < d; q++) {
            int x = descending ? NX - q : q;
            if (rk[x] != r || span[x]) continue;
            g[n++] = x;
            for (int y = 0; y < NX; y++) if (span[y] && !span[y ^ x]) { /* mark after loop */ }
            uint8_t ns[MAXX]; memcpy(ns, span, NX);
            for (int y = 0; y < NX; y++) if (span[y]) ns[y ^ x] = 1;
            memcpy(span, ns, NX);
        }
    return n;
}

/* returns bitmask of t (0..d-1) with VC(R_t) > t in the given coordinates */
static int vc_fail(const uint8_t *coord) {
    int fail = 0;
    for (int t = 0; t < d; t++) {
        uint8_t in[MAXX];
        for (int x = 0; x < NX; x++) in[x] = rk[x] <= t;
        if (vcdim(in, coord) > t) fail |= 1 << t;
    }
    return fail;
}

/* all bases of F2^d for d <= 4 (ordered bases; order is irrelevant for VC) */
static int nbases = 0; static int (*bases)[MAXD];
static void gen_bases(void) {
    bases = malloc(sizeof(int[MAXD]) * 21000);
    int g[MAXD];
    if (d > 4) return;
    int lim = NX;
    for (g[0] = 1; g[0] < lim; g[0]++) for (g[1] = g[0] + 1; g[1] < lim; g[1]++)
    for (g[2] = g[1] + 1; g[2] < lim; g[2]++) {
        if (d == 3) { uint8_t r[3] = {g[0], g[1], g[2]}; if (rank_rows(r, 3) == 3) { memcpy(bases[nbases++], g, sizeof g); } continue; }
        for (g[3] = g[2] + 1; g[3] < lim; g[3]++) { uint8_t r[4] = {g[0], g[1], g[2], g[3]}; if (rank_rows(r, 4) == 4) memcpy(bases[nbases++], g, sizeof g); }
    }
}

static long both_fail;
static long n_forms, coord_fail_any, coord_fail_t[MAXD], gr_fail, grd_fail, gr_short;
static long resc_all, resc_each, not_resc_all, not_resc_each, dom_fail;
static int printed = 0;

static void test_form(const uint8_t bits[MAXD][32]) {
    set_form(bits); ranks(); n_forms++;
    /* dominance */
    { long N = 0, Bn = 0, c = 1; int bad = 0;
      for (int t = 0; t <= d; t++) { for (int x = 0; x < NX; x++) if (rk[x] == t) N++; Bn += c; c = c * (d - t) / (t + 1); if (N > Bn) bad = 1; }
      dom_fail += bad; }
    uint8_t coord[MAXX];
    for (int x = 0; x < NX; x++) coord[x] = (uint8_t)x;
    int f = vc_fail(coord);
    if (f) {
        coord_fail_any++;
        for (int t = 0; t < d; t++) if ((f >> t) & 1) coord_fail_t[t]++;
        if (d <= 4) {
            int all_ok = 0, each = 0;
            for (int b = 0; b < nbases && !(all_ok && each == (1 << d) - 1); b++) {
                coords(bases[b], coord);
                int ff = vc_fail(coord);
                if (!ff) all_ok = 1;
                each |= (~ff) & ((1 << d) - 1);
            }
            if (all_ok) resc_all++; else not_resc_all++;
            if (each == (1 << d) - 1) resc_each++; else not_resc_each++;
        }
    }
    int g[MAXD]; int nf = 0;
    for (int desc = 0; desc < 2; desc++) {
        int n = greedy(desc, g);
        if (n != d) { gr_short++; continue; }
        coords(g, coord);
        int ff = vc_fail(coord);
        if (ff) {
            nf++; if (nf == 2) { both_fail++; printf("  BOTH TIE ORDERS FAIL for the form printed next or above\n"); printed = printed < 5 ? printed : 4; }
            if (desc) grd_fail++; else gr_fail++;
            if (printed < 5) {
                printed++;
                printf("  GREEDY FAILURE (ties %s), fail mask over t = %d; pair bits per k:", desc ? "descending" : "ascending", ff);
                for (int k = 0; k < d; k++) { printf(" ["); for (int p = 0; p < P; p++) printf("%d", bits[k][p]); printf("]"); }
                printf("; ranks:"); for (int x = 0; x < NX; x++) printf(" %d", rk[x]);
                printf("; basis:"); for (int i = 0; i < d; i++) printf(" %d", g[i]);
                printf("\n");
            }
        }
    }
}

static long score(const uint8_t bits[MAXD][32]) {
    set_form(bits); ranks();
    long s = 0; for (int x = 0; x < NX; x++) s += d - rk[x];
    return s;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: prog d mode [count seed]\n"); return 1; }
    d = atoi(argv[1]); int mode = atoi(argv[2]);
    long count = argc > 3 ? atol(argv[3]) : 1000;
    if (argc > 4) rng_s ^= (uint64_t)atol(argv[4]) * 0x9E3779B97F4A7C15ULL;
    if (d < 2 || d > MAXD) { fprintf(stderr, "d out of range\n"); return 1; }
    NX = 1 << d; P = 0;
    for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { pi_[P] = i; pj_[P] = j; P++; }
    gen_bases();
    uint8_t bits[MAXD][32];
    if (mode == 0) {
        if (d * P > 24) { fprintf(stderr, "too large for exhaustive\n"); return 1; }
        for (long code = 0; code < (1L << (d * P)); code++) {
            for (int k = 0; k < d; k++) for (int p = 0; p < P; p++) bits[k][p] = (code >> (k * P + p)) & 1;
            test_form(bits);
        }
    } else if (mode == 1) {
        for (long c = 0; c < count; c++) {
            for (int k = 0; k < d; k++) for (int p = 0; p < P; p++) bits[k][p] = rnd() >> 40 & 1;
            test_form(bits);
        }
    } else {
        for (long c = 0; c < count; c++) {
            for (int k = 0; k < d; k++) for (int p = 0; p < P; p++) bits[k][p] = rnd() >> 40 & 1;
            long s = score(bits); test_form(bits);
            for (int it = 0; it < 40 * d * P; it++) {
                int k = rnd() % d, p = rnd() % P;
                bits[k][p] ^= 1;
                long s2 = score(bits);
                if (s2 >= s) { if (s2 > s || (rnd() & 3) == 0) test_form(bits); s = s2; } else bits[k][p] ^= 1;
            }
        }
    }
    printf("d=%d mode=%d forms tested=%ld bases searched=%d\n", d, mode, n_forms, nbases);
    printf("  dominance failures (C1500): %ld\n", dom_fail);
    printf("  coordinate basis: forms with VC(R_t) > t for some t: %ld; per t:", coord_fail_any);
    for (int t = 0; t < d; t++) printf(" t=%d:%ld", t, coord_fail_t[t]);
    printf("\n");
    if (d <= 4) printf("  of these: one basis good for all t: %ld (none: %ld); a basis for each t separately: %ld (none: %ld)\n",
                       resc_all, not_resc_all, resc_each, not_resc_each);
    printf("  greedy basis failures: ties ascending %ld, ties descending %ld; greedy basis incomplete: %ld; both tie orders fail: %ld\n", gr_fail, grd_fail, gr_short, both_fail);
    return 0;
}
