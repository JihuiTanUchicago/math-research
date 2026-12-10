/* Round 1769 (R809): in- and out-neighbour lemmas, all nodes of R_2, singular forms. Built from r1768_sandwich.c. */
/* Round 1768 (R808): sandwich bounds nu <= corank <= tau (tau = minimum feedback vertex set of the arc graph on R_2, nu = maximum number of disjoint cycles of length <= 8). Built from r1767_cyclelens.c. Old header: Round 1767 (R807): all directed cycles of length 2 to 8 in every form: independence of cycle points, closure of span(C) under B, and the set of cycle lengths per form (uniformity). Built from r1750_predicate.c. */
/* Round 1750 (R790): direct test of C1525e as a predicate. For every singular form (t = 2, evaluation matrix N on R_2, arcs x -> y iff y != x and M_x y = x):
   for every directed cycle C of length 3, 4 and of the shortest length g (if g >= 5, up to 6), v_C = 1_C + 1_S(C), where S(C) = pendants u of C
   (exactly one arc c -> u from C, no arc from u to C) with u + c not in R_2. Checks: v_C in the left kernel of N; the v_C of shortest cycles span the left kernel.
   Modes: ./r1750 d E (exhaustive, d <= 4); ./r1750 d H restarts steps maxcollect seed (hill climbing on the corank, distinct singular forms);
          ./r1750 6 L restarts steps maxcollect seed lifts density (collect singular d = 5 forms by hill climbing, lift each to d = 6 with random new coefficients). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d, nb; static int bk[512], bi[512], bj[512]; static unsigned char a[512];
static void setd(int dd) { d = dd; nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; } }
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static unsigned apply(unsigned rows[], unsigned z) { unsigned out = 0; for (int k = 0; k < d; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int insert(unsigned long long *piv, unsigned long long v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int rankRows(unsigned long long rows[], int m) { unsigned long long piv[64] = {0}; int rk = 0; for (int i = 0; i < m; i++) rk += insert(piv, rows[i]); return rk; }
static int n; static int R[64]; static unsigned rowsR[64][8]; static int pos[64]; static unsigned long long Nr[64]; static unsigned char arc[64][64];
static void build(void) {
    n = 0; for (int x = 0; x < (1 << d); x++) pos[x] = -1;
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows);
        unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
        if (r > 2) continue;
        for (int i = 0; i < d; i++) rowsR[n][i] = rows[i];
        R[n] = x; pos[x] = n; n++;
    }
    for (int i = 0; i < n; i++) { Nr[i] = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == (unsigned)R[i]) Nr[i] |= 1ULL << j; }
}
/* cycles of exact length L as node sets */
static unsigned long long cyc[8192]; static int ncyc; static int path[8];
static void addc(unsigned long long m) { for (int k = 0; k < ncyc; k++) if (cyc[k] == m) return; if (ncyc < 8192) cyc[ncyc++] = m; }
static void dfs(int start, int cur, int len, int L) {
    if (len == L) { if (arc[cur][start]) { unsigned long long m = 0; for (int p = 0; p < L; p++) m |= 1ULL << path[p]; addc(m); } return; }
    for (int v = start + 1; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (path[p] == v) used = 1; if (used) continue; path[len] = v; dfs(start, v, len + 1, L); }
}
static void cycles(int L) { ncyc = 0; for (int s = 0; s < n; s++) { path[0] = s; dfs(s, s, 1, L); } }
static unsigned long long vC(unsigned long long C) {
    unsigned long long v = C;
    for (int u = 0; u < n; u++) if (!((C >> u) & 1)) {
        int in = 0, out = 0, c = -1;
        for (int i = 0; i < n; i++) if ((C >> i) & 1) { if (arc[i][u]) { in++; c = i; } out += arc[u][i]; }
        if (in == 1 && out == 0 && pos[R[u] ^ R[c]] < 0) v |= 1ULL << u;
    }
    return v;
}
static int inLeft(unsigned long long v) { unsigned long long s = 0; for (int i = 0; i < n; i++) if ((v >> i) & 1) s ^= Nr[i]; return s == 0; }
static void diagnose(unsigned long long C, unsigned long long v, int cork) {
    /* candidate set Q: nodes off C with at least one arc from C and none to C; search subsets T with 1_C + 1_T in the left kernel */
    int q[24], nq = 0;
    for (int u = 0; u < n && nq < 24; u++) if (!((C >> u) & 1)) { int in = 0, out = 0; for (int i = 0; i < n; i++) if ((C >> i) & 1) { in += arc[i][u]; out += arc[u][i]; } if (in >= 1 && out == 0) q[nq++] = u; }
    int nsol = 0, best = -1;
    if (nq <= 20) for (int m = 0; m < (1 << nq); m++) { unsigned long long w = C; for (int t = 0; t < nq; t++) if ((m >> t) & 1) w |= 1ULL << q[t]; if (inLeft(w)) { nsol++; if (best < 0) best = m; } }
    printf("  FAIL cycle: corank %d, n %d, |v \\ C| %d, candidates (in >= 1, out 0) %d, subsets that work %d", cork, n, __builtin_popcountll(v & ~C), nq, nsol);
    if (best >= 0) { printf(", first solution:"); for (int t = 0; t < nq; t++) if ((best >> t) & 1) { int u = q[t], in = 0, c = -1; for (int i = 0; i < n; i++) if (((C >> i) & 1) && arc[i][u]) { in++; c = i; } printf(" u%d(in %d, rank-check u+c in R %d, in v %d)", u, in, pos[R[u] ^ R[c]] >= 0, (int)((v >> u) & 1)); } }
    if (cork == 1) {
        /* the left-kernel vector by brute elimination: solve Nr^T y = 0 */
        unsigned long long T[64]; for (int j = 0; j < n; j++) { T[j] = 0; for (int i = 0; i < n; i++) if ((Nr[i] >> j) & 1) T[j] |= 1ULL << i; }
        unsigned long long r[64]; int pc[64], rk = 0; for (int j = 0; j < n; j++) r[j] = T[j];
        for (int c = 0; c < n && rk < n; c++) { int p = -1; for (int i = rk; i < n; i++) if ((r[i] >> c) & 1) { p = i; break; } if (p < 0) continue; unsigned long long tt = r[p]; r[p] = r[rk]; r[rk] = tt; for (int i = 0; i < n; i++) if (i != rk && ((r[i] >> c) & 1)) r[i] ^= r[rk]; pc[rk++] = c; }
        int isp[64] = {0}; for (int i = 0; i < rk; i++) isp[pc[i]] = 1; unsigned long long y = 0;
        for (int f = 0; f < n; f++) if (!isp[f]) { y = 1ULL << f; for (int i = 0; i < rk; i++) if ((r[i] >> f) & 1) y |= 1ULL << pc[i]; break; }
        printf(" ; kernel vector contains C %d; off-C support:", (y & C) == C);
        for (int u = 0; u < n; u++) if (((y & ~C) >> u) & 1) { int in = 0, out = 0, inP = 0; for (int i = 0; i < n; i++) { if ((C >> i) & 1) { in += arc[i][u]; out += arc[u][i]; } else if (((y >> i) & 1) && arc[i][u]) inP++; }
            printf(" u%d(in %d out %d, arcs from other support nodes %d, rank of x: R=%u)", u, in, out, inP, R[u]); }
    }
    printf(" ; v-only nodes:"); for (int u = 0; u < n; u++) if (((v & ~C) >> u) & 1) { int inb = 0; for (int t = 0; t < nq; t++) if (q[t] == u && best >= 0 && ((best >> t) & 1)) inb = 1; if (!inb) printf(" u%d", u); }
    printf("\n");
}
static long F = 0, sing = 0, gH[8], tot[8], ok[8], spanOK[8], spanTot[8], corkH[8];
static long longForms = 0, longCork[8];


static long A_pairs = 0, A_ok = 0, A_three = 0, O_pairs = 0, O_ok = 0;
static long S_forms = 0, S_eq = 0, S_tauGtNu = 0, S_corkGtTau = 0, S_corkLtNu = 0, S_disj = 0, S_hist[8][8][8];
static int acyclic(unsigned long long rem) {
    /* Kahn on nodes not in rem */
    int indeg[64] = {0}; for (int i = 0; i < n; i++) if (!((rem >> i) & 1)) for (int j = 0; j < n; j++) if (!((rem >> j) & 1) && arc[i][j]) indeg[j]++;
    int q[64], h = 0, t = 0, seen = 0; for (int i = 0; i < n; i++) if (!((rem >> i) & 1) && !indeg[i]) q[t++] = i;
    while (h < t) { int i = q[h++]; seen++; for (int j = 0; j < n; j++) if (!((rem >> j) & 1) && arc[i][j] && --indeg[j] == 0) q[t++] = j; }
    int tot = 0; for (int i = 0; i < n; i++) if (!((rem >> i) & 1)) tot++;
    return seen == tot;
}
static int packnu(int from, unsigned long long used, unsigned long long *cs, int nc) { int best = 0; for (int k = from; k < nc; k++) if (!(cs[k] & used)) { int v = 1 + packnu(k + 1, used | cs[k], cs, nc); if (v > best) best = v; } return best; }
static void process(void) {
    build(); F++;
    int rk = rankRows(Nr, n), cork = n - rk; if (!cork) return;
    sing++;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && ((Nr[i] >> j) & 1);
    static unsigned long long cs[8192]; int nc = 0; unsigned long long onc = 0;
    for (int L = 2; L <= 8; L++) { cycles(L); for (int t = 0; t < ncyc && nc < 8192; t++) { cs[nc++] = cyc[t]; onc |= cyc[t]; } }
    int nu = packnu(0, 0, cs, nc);
    int disj = 1; for (int k = 0; k < nc; k++) for (int l = k + 1; l < nc; l++) if (cs[k] & cs[l]) disj = 0;
    /* tau: smallest subset of cycle nodes whose removal leaves an acyclic graph */
    int cn[64], m = 0; for (int i = 0; i < n; i++) if ((onc >> i) & 1) cn[m++] = i;
    int tau = 99;
    for (int sz = 0; sz <= m && tau == 99; sz++) {
        /* enumerate subsets of size sz by bit tricks over m <= 20 */
        if (m > 22) break;
        for (unsigned long long sub = 0; sub < (1ULL << m); sub++) { if (__builtin_popcountll(sub) != sz) continue; unsigned long long rem = 0; for (int q = 0; q < m; q++) if ((sub >> q) & 1) rem |= 1ULL << cn[q]; if (acyclic(rem)) { tau = sz; break; } }
    }
    /* lemma (a): two in-neighbours u, u2 of v force u2 = u + v; lemma (union): span of two cycles sharing a node is closed (here: count sharing pairs) */
    for (int v = 0; v < n; v++) { int ins[64], ni = 0; for (int u = 0; u < n; u++) if (arc[u][v] && R[u] != 0) ins[ni++] = u;
        if (ni >= 3) A_three++;
        for (int p = 0; p < ni; p++) for (int q = p + 1; q < ni; q++) { A_pairs++; if ((unsigned)(R[ins[p]] ^ R[ins[q]]) == (unsigned)R[v]) A_ok++; } }
    for (int v = 0; v < n; v++) { int outs[64], no = 0; for (int w = 0; w < n; w++) if (arc[v][w]) outs[no++] = w;
        for (int p = 0; p < no; p++) for (int q = p + 1; q < no; q++) { O_pairs++; if (apply(rowsR[v], (unsigned)(R[outs[p]] ^ R[outs[q]])) == 0) O_ok++; } }
    S_forms++; S_disj += disj;
    if (tau == nu && nu == cork) S_eq++;
    if (tau > nu) S_tauGtNu++; if (cork > tau) S_corkGtTau++; if (cork < nu) S_corkLtNu++;
    S_hist[nu < 7 ? nu : 7][tau < 7 ? tau : 7][cork < 7 ? cork : 7]++;
}
static void report(void) {
    printf("in-neighbour pairs %ld, with u2 = u + v %ld; nodes with >= 3 in-neighbours %ld; out-neighbour pairs %ld, with B(v, w + w2) = 0 %ld\n", A_pairs, A_ok, A_three, O_pairs, O_ok);
    printf("singular forms %ld: tau = nu = corank %ld; tau > nu %ld; corank > tau %ld (must be 0); corank < nu %ld; all cycles pairwise disjoint %ld\n", S_forms, S_eq, S_tauGtNu, S_corkGtTau, S_corkLtNu, S_disj);
    for (int a1 = 0; a1 < 8; a1++) for (int b1 = 0; b1 < 8; b1++) for (int c1 = 0; c1 < 8; c1++) if (S_hist[a1][b1][c1]) printf("  nu %d tau %d corank %d: %ld\n", a1, b1, c1, S_hist[a1][b1][c1]);
}
static unsigned long long st;
#define RND() (st ^= st << 13, st ^= st >> 7, st ^= st << 17, st)
static unsigned long long seenK[200000]; static int nseen = 0;
static unsigned long long keyOf(void) { unsigned long long key = 1469598103934665603ULL; for (int b = 0; b < nb; b++) key = (key ^ (unsigned long long)(a[b] + 2 * b + 1)) * 1099511628211ULL; return key; }
static int climb(int restarts, long steps, int maxcollect, void (*cb)(void)) {
    for (int run = 0; run < restarts && nseen < maxcollect; run++) {
        int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
        for (int b = 0; b < nb; b++) a[b] = (RND() % 100) < (unsigned long long)dens;
        int cur = -1;
        for (long step = 0; step <= steps && nseen < maxcollect; step++) {
            int flip = -1; if (step) { flip = RND() % nb; a[flip] ^= 1; }
            build(); int cork = n - rankRows(Nr, n);
            if (cork >= cur) cur = cork; else if (flip >= 0) { a[flip] ^= 1; continue; }
            if (!cork) continue;
            unsigned long long key = keyOf(); int dup = 0; for (int k = 0; k < nseen; k++) if (seenK[k] == key) { dup = 1; break; }
            if (dup) continue; seenK[nseen++] = key; cb();
        }
    }
    return nseen;
}
static unsigned char store5[4000][64]; static int nstore = 0;
static void keep5(void) { if (nstore < 4000) { memcpy(store5[nstore], a, 64); nstore++; } }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    int dd = atoi(argv[1]); char mode = argv[2][0];
    if (mode == 'E') { setd(dd); for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; process(); } }
    else if (mode == 'H') {
        if (argc < 7) { fprintf(stderr, "H needs restarts steps maxcollect seed\n"); return 1; }
        setd(dd); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), process);
    } else if (mode == 'L') {
        if (argc < 9) { fprintf(stderr, "L needs restarts steps maxcollect seed lifts density\n"); return 1; }
        setd(5); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), keep5);
        int K5[64], I5[64], J5[64], nb5 = nb; for (int b = 0; b < nb5; b++) { K5[b] = bk[b]; I5[b] = bi[b]; J5[b] = bj[b]; }
        setd(dd); int lifts = atoi(argv[7]), dens = atoi(argv[8]);
        fprintf(stderr, "collected %d singular d = 5 forms\n", nstore);
        for (int t = 0; t < nstore; t++) for (int l = 0; l < lifts; l++) {
            for (int b = 0; b < nb; b++) a[b] = (bk[b] < 5 && bj[b] < 5) ? 0 : ((RND() % 100) < (unsigned long long)dens);
            for (int b5 = 0; b5 < nb5; b5++) if (store5[t][b5]) for (int b = 0; b < nb; b++) if (bk[b] == K5[b5] && bi[b] == I5[b5] && bj[b] == J5[b5]) a[b] = 1;
            process();
        }
    }
    printf("d=%d mode %c: forms %ld\n", dd, mode, F);
    report();
    return 0;
}
