/* Audit pass 2 of proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md, Sections 5 to 8 (R239, R240, C1090 data).
 * Independent of experiments/s29, s30 and of audits/scripts/audit_r1090_r1092_etale.c (which is F_2 only):
 * here the ground field is F_p for any small prime p.
 *
 * A = F_{p^k1} x ... x F_{p^km} as an F_p-algebra of dimension n = k1 + ... + km.
 * Witness of size R (Section 5 criterion): pairs (x_i, y_i), i < R, such that the products x_i y_i are
 * linearly independent modulo U = span{ x_i y_j : i != j }.  Q_{F_p}(Mult_A) >= R iff a witness of size R exists.
 *
 * Normalisations used (each maps witnesses to witnesses):
 *   (a) global unit scaling (x_i, y_i) -> (u x_i, v y_i) for units u, v of A (W -> uvW): the first pair becomes a
 *       pair of idempotents (e_S, e_T), S = support of x_1, T = support of y_1;
 *   (b) scaling a single x_i or y_i (i >= 2) by a nonzero scalar of F_p: every other x_i, y_i is "monic"
 *       (lowest nonzero base-p digit equal to 1);
 *   (c) the pairs 2..R are listed in increasing order.
 * Sub-families of witnesses are witnesses, so backtracking with the test at every level is exhaustive.
 * Mode "all": every pair with nonzero product is a candidate (also counts witnesses containing a unit: test of the
 * unit lemma).  Mode "nonunit": only pairs of non-units (legitimate when R > (n+1)/2 BY the unit lemma).
 *
 * usage: prog p R all|nonunit k1,k2,... [timelimit seconds]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 8
static int p, m, ks[8], q[8], offs[8], n, N;
static int *ftab[8];
static int *M;          /* N x N multiplication table */
static unsigned char *unitf, *monic;
static signed char (*vec)[MAXN];
static int inv[64];

static int ipow(int a, int b) { int r = 1; while (b--) r *= a; return r; }

/* multiplication table of F_p[x]/(x^k - sum c_j x^j); returns 1 if it is a field */
static int build_field(int k, int code, int *tab) {
    int qq = ipow(p, k), c[8], a, b, i, j;
    for (i = 0; i < k; i++) { c[i] = code % p; code /= p; }
    for (a = 0; a < qq; a++) for (b = 0; b < qq; b++) {
        int da[8], db[8], pr[16] = {0}, t;
        t = a; for (i = 0; i < k; i++) { da[i] = t % p; t /= p; }
        t = b; for (i = 0; i < k; i++) { db[i] = t % p; t /= p; }
        for (i = 0; i < k; i++) for (j = 0; j < k; j++) pr[i + j] = (pr[i + j] + da[i] * db[j]) % p;
        for (i = 2 * k - 2; i >= k; i--) if (pr[i]) {      /* x^i = x^(i-k) * sum c_j x^j */
            for (j = 0; j < k; j++) pr[i - k + j] = (pr[i - k + j] + pr[i] * c[j]) % p;
            pr[i] = 0;
        }
        t = 0; for (i = k - 1; i >= 0; i--) t = t * p + pr[i];
        tab[a * qq + b] = t;
    }
    for (a = 1; a < qq; a++) for (b = 1; b < qq; b++) if (tab[a * qq + b] == 0) return 0;
    return 1;
}

/* rank test: basis kept in echelon form */
typedef struct { signed char row[MAXN][MAXN]; int piv[MAXN]; int r; } Basis;
static int add(Basis *B, const signed char *v0) {
    signed char v[MAXN]; int i, j;
    memcpy(v, v0, n);
    for (i = 0; i < B->r; i++) { int c = v[B->piv[i]]; if (c) for (j = 0; j < n; j++) v[j] = (v[j] + (p - c) * B->row[i][j]) % p; }
    for (j = 0; j < n; j++) if (v[j]) break;
    if (j == n) return 0;
    { int c = inv[(int)v[j]], t; for (t = 0; t < n; t++) B->row[B->r][t] = (v[t] * c) % p; }
    B->piv[B->r++] = j;
    return 1;
}
static int X[8], Y[8];
static int ok(int r) {
    Basis B; int i, j; B.r = 0;
    for (i = 0; i < r; i++) for (j = 0; j < r; j++) if (i != j) add(&B, vec[M[X[i] * N + Y[j]]]);
    for (i = 0; i < r; i++) if (!add(&B, vec[M[X[i] * N + Y[i]]])) return 0;
    return 1;
}

static int R, nonunit_mode;
static long long nodes, found, found_unit;
static int firstw[16], have_first;
static double tlimit; static clock_t t0; static int timed_out;
static int *px, *py; static int npairs;

static void rec(int r, int *cand, int nc) {
    int i;
    if (timed_out) return;
    if (r == R) {
        int hasu = 0;
        for (i = 0; i < R; i++) if (unitf[X[i]] || unitf[Y[i]]) hasu = 1;
        found++; if (hasu) found_unit++;
        if (!have_first) { have_first = 1; for (i = 0; i < R; i++) { firstw[2 * i] = X[i]; firstw[2 * i + 1] = Y[i]; } }
        return;
    }
    if ((++nodes & 0xfff) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > tlimit) { timed_out = 1; return; }
    {
        int *nx = malloc(sizeof(int) * (nc > 0 ? nc : 1)), k = 0;
        for (i = 0; i < nc; i++) { X[r] = px[cand[i]]; Y[r] = py[cand[i]]; if (ok(r + 1)) nx[k++] = cand[i]; }
        for (i = 0; i < k; i++) { X[r] = px[nx[i]]; Y[r] = py[nx[i]]; rec(r + 1, nx + i + 1, k - i - 1); }
        free(nx);
    }
}

int main(int argc, char **argv) {
    int i, j, e, f; char *s;
    if (argc < 5) { fprintf(stderr, "usage: p R all|nonunit k1,k2,.. [tlimit]\n"); return 1; }
    p = atoi(argv[1]); R = atoi(argv[2]); nonunit_mode = !strcmp(argv[3], "nonunit");
    for (s = strtok(argv[4], ","); s; s = strtok(NULL, ",")) ks[m++] = atoi(s);
    tlimit = argc > 5 ? atof(argv[5]) : 1e9;
    for (i = 1; i < p; i++) for (j = 1; j < p; j++) if (i * j % p == 1) inv[i] = j;
    N = 1; n = 0;
    for (i = 0; i < m; i++) {
        int code;
        q[i] = ipow(p, ks[i]); offs[i] = N; N *= q[i]; n += ks[i];
        ftab[i] = malloc(sizeof(int) * q[i] * q[i]);
        for (code = 0; code < q[i]; code++) if (build_field(ks[i], code, ftab[i])) break;
        if (code == q[i]) { fprintf(stderr, "no irreducible polynomial\n"); return 1; }
    }
    if (n > MAXN) return 1;
    M = malloc(sizeof(int) * (size_t)N * N); unitf = malloc(N); monic = malloc(N); vec = malloc((size_t)N * MAXN);
    for (e = 0; e < N; e++) {
        int t = e, u = 1, lo = 0;
        for (i = 0; i < n; i++) { vec[e][i] = t % p; t /= p; }
        for (i = 0; i < n; i++) if (vec[e][i]) { lo = vec[e][i]; break; }
        monic[e] = (lo == 1);
        for (i = 0; i < m; i++) if ((e / offs[i]) % q[i] == 0) u = 0;
        unitf[e] = u;
    }
    for (e = 0; e < N; e++) for (f = 0; f < N; f++) {
        int t = 0;
        for (i = 0; i < m; i++) t += ftab[i][((e / offs[i]) % q[i]) * q[i] + (f / offs[i]) % q[i]] * offs[i];
        M[e * N + f] = t;
    }
    /* sanity: associativity and distributivity on a sample, 1 is the identity */
    {
        int one = 0; unsigned long long st = 12345; int bad = 0;
        for (i = 0; i < m; i++) one += offs[i];
        for (e = 0; e < N; e++) if (M[one * N + e] != e || M[e * N + one] != e) bad++;
        for (i = 0; i < 200000; i++) {
            int a, b, c;
            st = st * 6364136223846793005ULL + 1442695040888963407ULL; a = (st >> 33) % N;
            st = st * 6364136223846793005ULL + 1442695040888963407ULL; b = (st >> 33) % N;
            st = st * 6364136223846793005ULL + 1442695040888963407ULL; c = (st >> 33) % N;
            if (M[M[a * N + b] * N + c] != M[a * N + M[b * N + c]]) bad++;
            if (M[a * N + b] != M[b * N + a]) bad++;
        }
        if (bad) { fprintf(stderr, "algebra sanity check failed\n"); return 1; }
    }
    /* candidate pairs */
    px = malloc(sizeof(int) * (size_t)N * N); py = malloc(sizeof(int) * (size_t)N * N);
    for (e = 1; e < N; e++) if (monic[e]) for (f = 1; f < N; f++) if (monic[f] && M[e * N + f]) {
        if (nonunit_mode && (unitf[e] || unitf[f])) continue;
        px[npairs] = e; py[npairs] = f; npairs++;
    }
    t0 = clock();
    {
        int S, T, nfirst = 0, *cand = malloc(sizeof(int) * (npairs + 1));
        for (S = 1; S < (1 << m); S++) for (T = 1; T < (1 << m); T++) {
            int eS = 0, eT = 0, nc = 0;
            if (!(S & T)) continue;
            if (nonunit_mode && (S == (1 << m) - 1 || T == (1 << m) - 1)) continue;
            for (i = 0; i < m; i++) { if (S >> i & 1) eS += offs[i]; if (T >> i & 1) eT += offs[i]; }
            X[0] = eS; Y[0] = eT; nfirst++;
            if (!ok(1)) continue;
            for (i = 0; i < npairs; i++) if (px[i] != eS || py[i] != eT) cand[nc++] = i;
            rec(1, cand, nc);
        }
        printf("p=%d A=", p); for (i = 0; i < m; i++) printf("%sF_%d^%d", i ? " x " : "", p, ks[i]);
        printf(" n=%d size %d mode %s: candidate pairs %d, idempotent first pairs %d, nodes %lld, ", n, R, argv[3], npairs, nfirst, nodes);
        if (timed_out) printf("TIMEOUT after %.0f s (witnesses so far %lld)\n", tlimit, found);
        else {
            printf("normalised witnesses %lld (containing a unit: %lld) -> %s, %.1f s", found, found_unit, found ? "YES" : "NO (exhaustive)",
                   (double)(clock() - t0) / CLOCKS_PER_SEC);
            if (have_first) { printf("; first:"); for (i = 0; i < R; i++) printf(" (%d,%d)", firstw[2 * i], firstw[2 * i + 1]); }
            printf("\n");
        }
    }
    return 0;
}
