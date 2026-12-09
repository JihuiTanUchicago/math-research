/* Round 1717 (R757): adversarial test of C1516b and C1516 at d = 5, 6.
   slack_t = dim span{h(M_x z) : x in R_t, h arbitrary} - N_t (C1516b says slack >= 0). Hill climbing minimizing slack (ties: larger N_t),
   from random, sparse and near-diagonal starts; then the full Rado DFS (C1516) on the final form of each restart when N_t <= 22.
   Usage: ./r1717 d t restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int d, nb, T; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static int rank_small(unsigned r0[]) {
    unsigned rows[8]; for (int i = 0; i < d; i++) rows[i] = r0[i]; int r = 0;
    for (int c = 0; c < d && r < d; c++) {
        int p = -1; for (int i = r; i < d; i++) if ((rows[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue; unsigned t = rows[p]; rows[p] = rows[r]; rows[r] = t;
        for (int i = 0; i < d; i++) if (i != r && ((rows[i] >> c) & 1)) rows[i] ^= rows[r]; r++;
    }
    return r;
}
static unsigned apply(unsigned rows[], int z) { unsigned out = 0; for (int k = 0; k < d; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int insert(uint64_t *piv, uint64_t v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int nR; static uint64_t Vx[128][64]; static int nV[128];
static void build(void) {
    nR = 0;
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows); if (rank_small(rows) > T) continue;
        uint64_t fib[64] = {0}; int seen[64] = {0}; nV[nR] = 0;
        for (int z = 0; z < (1 << d); z++) { unsigned m = apply(rows, z); fib[m] |= 1ULL << z; seen[m] = 1; }
        for (int w = 0; w < (1 << d); w++) if (seen[w]) Vx[nR][nV[nR]++] = fib[w];
        nR++;
    }
}
static int slack(int *N) {
    build(); uint64_t piv[64] = {0}; int dim = 0;
    for (int i = 0; i < nR; i++) for (int q = 0; q < nV[i]; q++) dim += insert(piv, Vx[i][q]);
    *N = nR; return dim - nR;
}
static int violated;
static void dfs(int i, int size, int dim, uint64_t *piv) {
    if (violated) return; if (size > dim) { violated = 1; return; }
    for (int j = i; j < nR; j++) {
        uint64_t p2[64]; for (int c = 0; c < 64; c++) p2[c] = piv[c];
        int dd = dim; for (int q = 0; q < nV[j]; q++) dd += insert(p2, Vx[j][q]);
        dfs(j + 1, size + 1, dd, p2); if (violated) return;
    }
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); T = atoi(argv[2]); int restarts = atoi(argv[3]); long steps = atol(argv[4]); rs ^= (unsigned long long)atol(argv[5]) * 2654435761ULL;
    nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    int bestSlack = 1 << 20, bestN = 0, radoTested = 0, radoViol = 0, maxN = 0;
    for (int run = 0; run < restarts; run++) {
        int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
        for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
        int N, s = slack(&N);
        for (long st = 0; st < steps; st++) {
            int b = rnd() % nb; a[b] ^= 1; int N2, s2 = slack(&N2);
            if (s2 < s || (s2 == s && N2 >= N)) { s = s2; N = N2; } else a[b] ^= 1;
        }
        if (s < bestSlack || (s == bestSlack && N > bestN)) { bestSlack = s; bestN = N; }
        if (N > maxN) maxN = N;
        slack(&N);
        if (N <= 22) { uint64_t p0[64] = {0}; violated = 0; dfs(0, 0, 0, p0); radoTested++; if (violated) radoViol++; }
    }
    printf("d=%d t=%d restarts=%d steps=%ld: min slack %d (at N_t = %d), max N_t at the end of a run %d; Rado DFS on %d final forms: %d violations\n",
           d, T, restarts, steps, bestSlack, bestN, maxN, radoTested, radoViol);
    return 0;
}
