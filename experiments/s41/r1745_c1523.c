/* Round 1745 (R785): test of C1523 (one modification per node-disjoint shortest cycle, at most one kernel indicator) at d = 5, t = 2;
   built from r1734_modwit5.c (hill climbing) and r1744_pairclass.c (pair classification).
   Arc graph on R_2: x -> y iff y != x and M_x y = x. Shortest cycles are recorded as node sets; nu = maximum number of pairwise
   node-disjoint shortest cycles. Target types: Z (target 0), P (target y in R_2 with arc y -> x), O (other).
   For every distinct form needing exactly two modifications: record g, number of shortest-cycle node sets, nu, overlap; classify all repairing pairs
   (D = the two fibres lie on two node-disjoint shortest cycles, one on each; S = both on one shortest cycle; X = otherwise), and test
   C1523 weak (some conforming choice repairs) and strong (every conforming choice repairs). A conforming choice: two node-disjoint shortest
   cycles C1, C2, a fibre u on C1 and v on C2 not on C1, targets in {Z, P}, not both Z.
   Usage: ./r1745 d E            (exhaustive over all forms; d <= 4)
          ./r1745 d H restarts steps maxcollect seed   (hill climbing on the corank) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define RND2() (st ^= st << 13, st ^= st >> 7, st ^= st << 17, st)
static int d, nb; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static unsigned apply(unsigned rows[], unsigned z) { unsigned out = 0; for (int k = 0; k < d; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int insert(unsigned long long *piv, unsigned long long v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int n; static int R[64]; static unsigned rowsR[64][8]; static unsigned img[64][4]; static int nimg[64]; static unsigned target[64];
static int arc[64][64];
static void build(void) {
    n = 0;
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows);
        unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
        if (r > 2) continue;
        for (int i = 0; i < d; i++) rowsR[n][i] = rows[i];
        nimg[n] = 0; for (unsigned z = 0; z < (1u << d) && nimg[n] < 4; z++) { unsigned w = apply(rows, z); int seen = 0; for (int q = 0; q < nimg[n]; q++) if (img[n][q] == w) seen = 1; if (!seen) img[n][nimg[n]++] = w; }
        for (int q = 0; q < nimg[n]; q++) if (img[n][q] == 0) { unsigned t = img[n][0]; img[n][0] = 0; img[n][q] = t; }
        R[n] = x; target[n] = x; n++;
    }
}
static int rankN(void) {
    unsigned long long piv[64] = {0}; int rk = 0;
    for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == target[i]) v |= 1ULL << j; rk += insert(piv, v); }
    return rk;
}
static int invertible(void) { return rankN() == n; }
static int try_s(int s, int start) {
    if (s == 0) return invertible();
    for (int i = start; i < n; i++) for (int q = 1; q < nimg[i]; q++) {
        unsigned old = target[i]; target[i] = R[i] ^ img[i][q];
        if (try_s(s - 1, i + 1)) { target[i] = old; return 1; }
        target[i] = old;
    }
    return 0;
}
static int idx(unsigned y) { for (int k = 0; k < n; k++) if ((unsigned)R[k] == y) return k; return -1; }
static int ttype(int i, unsigned T) { if (T == 0) return 0; int k = idx(T); if (k >= 0 && arc[k][i]) return 1; return 2; }
static int g, ncyc; static unsigned long long cyc[4096]; static int path[8];
static void addcyc(unsigned long long m) { for (int k = 0; k < ncyc; k++) if (cyc[k] == m) return; if (ncyc < 4096) cyc[ncyc++] = m; }
static void dfs(int start, int cur, int len) {
    if (len == g) { if (arc[cur][start]) { unsigned long long m = 0; for (int p = 0; p < g; p++) m |= 1ULL << path[p]; addcyc(m); } return; }
    for (int v = start + 1; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (path[p] == v) used = 1; if (used) continue; path[len] = v; dfs(start, v, len + 1); }
}
static int hascyc(int start, int cur, int len, int L) {
    if (len == L) return arc[cur][start];
    for (int v = 0; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (path[p] == v) used = 1; if (used) continue; path[len] = v; if (hascyc(start, v, len + 1, L)) return 1; }
    return 0;
}
static int pack(int from, unsigned long long used) {
    int best = 0;
    for (int k = from; k < ncyc; k++) if (!(cyc[k] & used)) { int v = 1 + pack(k + 1, used | cyc[k]); if (v > best) best = v; }
    return best;
}
/* statistics */
static long forms[5], two = 0, gcnt[8], nucnt[8], overlapForms = 0, ncycHist[16];
static long confPat[3][3], confPatRep[3][3];
/* 0 = Z, 1 = Pc (target y with arc y -> x and x, y on a common shortest cycle), 2 = Pn (other P) */
static int pctype(int i, unsigned T) { if (T == 0) return 0; int k = idx(T); for (int c = 0; c < ncyc; c++) if (((cyc[c] >> i) & 1) && ((cyc[c] >> k) & 1)) return 1; return 2; }
static long pairType[3][3], pairRel[3], weakOK = 0, weakNA = 0, strongOK = 0, confTot = 0, confRep = 0, nu1two = 0;
static unsigned long long seen[200000]; static int nseen = 0;
static void process(void) {
    build();
    if (invertible()) { forms[0]++; return; }
    int s; for (s = 1; s <= 3; s++) if (try_s(s, 0)) break;
    forms[s <= 3 ? s : 4]++;
    if (s != 2) return;
    two++;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && apply(rowsR[i], R[j]) == (unsigned)R[i];
    g = 0; for (int L = 2; L <= 6 && !g; L++) for (int s0 = 0; s0 < n && !g; s0++) { path[0] = s0; if (hascyc(s0, s0, 1, L)) g = L; }
    gcnt[g]++;
    ncyc = 0; if (g) for (int s0 = 0; s0 < n; s0++) { path[0] = s0; dfs(s0, s0, 1); }
    ncycHist[ncyc < 15 ? ncyc : 15]++;
    int nu = pack(0, 0); nucnt[nu < 7 ? nu : 7]++;
    if (nu == 1) nu1two++;
    int ov = 0; for (int k = 0; k < ncyc; k++) for (int l = k + 1; l < ncyc; l++) if (cyc[k] & cyc[l]) ov = 1;
    overlapForms += ov;
    /* all repairing pairs */
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++)
        for (int qi = 1; qi < nimg[i]; qi++) for (int qj = 1; qj < nimg[j]; qj++) {
            unsigned Ti = R[i] ^ img[i][qi], Tj = R[j] ^ img[j][qj];
            target[i] = Ti; target[j] = Tj; int ok = invertible(); target[i] = R[i]; target[j] = R[j];
            if (!ok) continue;
            int a1 = ttype(i, Ti), a2 = ttype(j, Tj); if (a1 > a2) { int t = a1; a1 = a2; a2 = t; }
            pairType[a1][a2]++;
            int rel = 2;
            for (int k = 0; k < ncyc; k++) if (((cyc[k] >> i) & 1) && ((cyc[k] >> j) & 1)) rel = 1;
            if (rel == 2) for (int k = 0; k < ncyc; k++) for (int l = 0; l < ncyc; l++) if (!(cyc[k] & cyc[l]) && ((cyc[k] >> i) & 1) && ((cyc[l] >> j) & 1)) rel = 0;
            pairRel[rel]++;
        }
    /* conforming choices */
    long tot = 0, rep = 0;
    for (int k = 0; k < ncyc; k++) for (int l = 0; l < ncyc; l++) if (k != l && !(cyc[k] & cyc[l]))
        for (int i = 0; i < n; i++) if ((cyc[k] >> i) & 1) for (int j = 0; j < n; j++) if ((cyc[l] >> j) & 1)
            for (int qi = 1; qi < nimg[i]; qi++) for (int qj = 1; qj < nimg[j]; qj++) {
                unsigned Ti = R[i] ^ img[i][qi], Tj = R[j] ^ img[j][qj];
                int t1 = ttype(i, Ti), t2 = ttype(j, Tj);
                if (t1 == 2 || t2 == 2 || (t1 == 0 && t2 == 0)) continue;
                tot++;
                target[i] = Ti; target[j] = Tj; int okc = invertible(); rep += okc; target[i] = R[i]; target[j] = R[j];
                int c1 = pctype(i, Ti), c2 = pctype(j, Tj); if (c1 > c2) { int t = c1; c1 = c2; c2 = t; }
                confPat[c1][c2]++; confPatRep[c1][c2] += okc;
            }
    confTot += tot; confRep += rep;
    if (tot == 0) weakNA++; else if (rep > 0) weakOK++;
    if (tot > 0 && rep == tot) strongOK++;
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: ./r1745 d E  or  ./r1745 d H restarts steps maxcollect seed\n"); return 1; }
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    if (argv[2][0] == 'L') {
        /* lift: collect d = 4 forms needing >= 2 modifications, embed into d = 5 with random new coefficients (those involving coordinate 4) */
        if (argc < 6) { fprintf(stderr, "L mode: ./r1745 5 L samples density seed\n"); return 1; }
        int samples = atoi(argv[3]); int dens = atoi(argv[4]);
        unsigned long long st = 88172645463325252ULL ^ (unsigned long long)atol(argv[5]) * 2654435761ULL;
        int D5 = d; static unsigned long long keys4[4000]; int nk = 0;
        d = 4; nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
        for (unsigned long long f = 0; f < (1ULL << nb); f++) {
            for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
            build(); if (invertible() || try_s(1, 0)) continue;
            if (nk < 4000) keys4[nk++] = f;
        }
        fprintf(stderr, "d=4 forms needing >= 2: %d\n", nk);
        static int K4[64], I4[64], J4[64]; int nb4 = nb; for (int b = 0; b < nb4; b++) { K4[b] = bk[b]; I4[b] = bi[b]; J4[b] = bj[b]; }
        d = D5; nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
        for (int t = 0; t < nk; t++) for (int smp = 0; smp < samples; smp++) {
            for (int b = 0; b < nb; b++) a[b] = (RND2() % 100) < (unsigned long long)dens;
            for (int b = 0; b < nb; b++) if (bk[b] < 4 && bj[b] < 4) a[b] = 0;
            for (int b4 = 0; b4 < nb4; b4++) if ((keys4[t] >> b4) & 1) for (int b = 0; b < nb; b++) if (bk[b] == K4[b4] && bi[b] == I4[b4] && bj[b] == J4[b4]) a[b] = 1;
            process();
        }
    } else if (argv[2][0] == 'E') {
        for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; process(); }
    } else {
        if (argc < 7) { fprintf(stderr, "H mode needs restarts steps maxcollect seed\n"); return 1; }
        int restarts = atoi(argv[3]); long steps = atol(argv[4]); int maxcollect = atoi(argv[5]);
        unsigned long long st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        #define RND() (st ^= st << 13, st ^= st >> 7, st ^= st << 17, st)
        for (int run = 0; run < restarts && nseen < maxcollect; run++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (RND() % 100) < (unsigned long long)dens;
            int cur = -1;
            for (long step = 0; step <= steps && nseen < maxcollect; step++) {
                int flip = -1; if (step) { flip = RND() % nb; a[flip] ^= 1; }
                build();
                int cork = n - rankN();
                if (cork >= cur) cur = cork; else if (flip >= 0) { a[flip] ^= 1; continue; }
                if (cork == 0) continue;
                unsigned long long key = 0; for (int b = 0; b < nb; b++) if (a[b]) key |= 1ULL << b;
                int dup = 0; for (int k = 0; k < nseen; k++) if (seen[k] == key) { dup = 1; break; }
                if (dup) continue;
                seen[nseen++] = key;
                process();
                if (nseen % 50 == 0) { fprintf(stderr, "collected %d two-repair %ld\n", nseen, two); }
            }
        }
    }
    const char *nm = "ZPO";
    printf("d=%d mode %s: forms by minimal modifications: 0: %ld 1: %ld 2: %ld 3: %ld more: %ld\n", d, argv[2], forms[0], forms[1], forms[2], forms[3], forms[4]);
    printf("two-repair forms %ld\n", two);
    for (int L = 0; L < 8; L++) if (gcnt[L]) printf("  shortest cycle length %d: %ld\n", L, gcnt[L]);
    for (int k = 0; k < 16; k++) if (ncycHist[k]) printf("  shortest-cycle node sets %d%s: %ld\n", k, k == 15 ? "+" : "", ncycHist[k]);
    for (int k = 0; k < 8; k++) if (nucnt[k]) printf("  nu (disjoint packing) %d: %ld\n", k, nucnt[k]);
    printf("  forms with overlapping shortest cycles: %ld; two-repair forms with nu = 1 (C1523 violation): %ld\n", overlapForms, nu1two);
    printf("repairing pairs by type:"); for (int u = 0; u < 3; u++) for (int v = u; v < 3; v++) printf(" %c%c %ld", nm[u], nm[v], pairType[u][v]); printf("\n");
    printf("repairing pairs by relation: D (disjoint cycles) %ld, S (same cycle) %ld, X (other) %ld\n", pairRel[0], pairRel[1], pairRel[2]);
    printf("C1523 weak: holds %ld, fails %ld, no conforming choice %ld; strong (every conforming choice repairs): %ld; conforming choices %ld, repairing %ld\n",
           weakOK, two - weakOK - weakNA, weakNA, strongOK, confTot, confRep);
    const char *pn[3] = {"Z", "Pc", "Pn"};
    for (int u = 0; u < 3; u++) for (int v = u; v < 3; v++) if (confPat[u][v]) printf("  conforming %s/%s: %ld choices, %ld repair\n", pn[u], pn[v], confPat[u][v], confPatRep[u][v]);
    return 0;
}
