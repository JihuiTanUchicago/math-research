/* Round 1730 (R770): C1519c: for every 2-dimensional subspace P, #{x != 0 : rank M_x <= 2, row space of M_x inside P} <= 3.
   Also the 1-dimensional statement: distinct rank-1 fibres have distinct row lines (follows from R752).
   Planes are keyed by their nonzero elements {u, v, u ^ v} (key = the two smallest). Exhaustive (E) or hill climbing maximizing the load (H).
   Usage: ./r1730 d E | ./r1730 d H restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d, nb; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static int basis_of(unsigned *rows, unsigned *basis) {
    unsigned w[8]; for (int i = 0; i < d; i++) w[i] = rows[i]; int r = 0;
    for (int c = 0; c < d && r < d; c++) {
        int p = -1; for (int i = r; i < d; i++) if ((w[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue; unsigned t = w[p]; w[p] = w[r]; w[r] = t;
        for (int i = 0; i < d; i++) if (i != r && ((w[i] >> c) & 1)) w[i] ^= w[r]; r++;
    }
    for (int i = 0; i < r; i++) basis[i] = w[i]; return r;
}
static int key(unsigned u, unsigned v) { unsigned w = u ^ v, t; if (u > v) { t = u; u = v; v = t; } if (w < u) { t = w; w = u; u = t; } if (w < v) { t = w; w = v; v = t; } return u * 128 + v; }
static int load[128 * 128]; static int lineUse[128];
static long lineViol = 0; static int maxLoad;
static int evaluate(void) {
    memset(load, 0, sizeof(int) * 128 * 128); memset(lineUse, 0, sizeof(lineUse)); maxLoad = 0;
    for (int x = 1; x < (1 << d); x++) {
        unsigned rows[8], b[8]; matrix(x, rows); int r = basis_of(rows, b);
        if (r == 2) { int kk = key(b[0], b[1]); if (++load[kk] > maxLoad) maxLoad = load[kk]; }
        else if (r == 1) {
            if (lineUse[b[0]]++) lineViol++;
            for (unsigned w = 1; w < (1u << d); w++) { if (w == b[0] || w > (w ^ b[0])) continue; int kk = key(b[0], w); if (++load[kk] > maxLoad) maxLoad = load[kk]; }
        }
    }
    return maxLoad;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    long hist[4096] = {0}, forms = 0; int best = 0;
    if (argv[2][0] == 'E') {
        for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; int m = evaluate(); hist[m]++; forms++; if (m > best) best = m; }
    } else {
        int restarts = atoi(argv[3]); long steps = atol(argv[4]); rs ^= (unsigned long long)atol(argv[5]) * 2654435761ULL;
        for (int run = 0; run < restarts; run++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            int s = evaluate(); forms++;
            for (long st = 0; st < steps; st++) { int b = rnd() % nb; a[b] ^= 1; int s2 = evaluate(); forms++; hist[s2]++; if (s2 >= s) s = s2; else a[b] ^= 1; }
            if (s > best) best = s;
        }
    }
    printf("d=%d forms %ld: max plane load %d (C1519c bound 3); rank-1 line collisions %ld; load histogram:", d, forms, best, lineViol);
    for (int i = 0; i < 4096; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]); printf("\n");
    return 0;
}
