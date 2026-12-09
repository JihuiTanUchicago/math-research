/* Round 1711 (R751): adversarial search for C1500 (rank dominance) and C1496 (|Z| <= 3^d) at d = 5, 6, 7.
   Normal form B(x,z)_k = x_k z_k + sum_{i<j} a_k[i][j] (x_i z_j + x_j z_i) over F2; M_x has row k = x_k e_k + sum_i a_k[i][.] x_i.
   r(x) = rank M_x; N_t = #{x : r(x) <= t}; dominance: N_t <= sum_{j<=t} C(d,j); |Z| = sum_x 2^(d - r(x)).
   Two hill climbs with random restarts (single bit flips of the a_k, accept if not worse):
   (1) maximize |Z|; (2) maximize the dominance excess max_t (N_t - B_t), ties broken by sum_t N_t.
   Usage: ./r1711 d restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int d, nb; static int bit_k[256], bit_i[256], bit_j[256]; static unsigned char a[256];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int rank_rows(unsigned rows[], int n) {
    int r = 0;
    for (int c = 0; c < n && r < n; c++) {
        int p = -1; for (int i = r; i < n; i++) if ((rows[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue; unsigned t = rows[p]; rows[p] = rows[r]; rows[r] = t;
        for (int i = 0; i < n; i++) if (i != r && ((rows[i] >> c) & 1)) rows[i] ^= rows[r];
        r++;
    }
    return r;
}
static void ranks(int *rk) {
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8];
        for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
        for (int b = 0; b < nb; b++) if (a[b]) {
            int k = bit_k[b], i = bit_i[b], j = bit_j[b];
            if ((x >> i) & 1) rows[k] ^= 1u << j;
            if ((x >> j) & 1) rows[k] ^= 1u << i;
        }
        rk[x] = rank_rows(rows, d);
    }
}
static long binsum[9];
static void score(double *Z, long *exc, long *sumN) {
    int rk[256]; ranks(rk); long N[9] = {0}; *Z = 0;
    for (int x = 0; x < (1 << d); x++) { N[rk[x]]++; *Z += (double)(1 << (d - rk[x])); }
    long c = 0, e = -1000000, s = 0;
    for (int t = 0; t <= d; t++) { c += N[t]; s += c; if (c - binsum[t] > e) e = c - binsum[t]; }
    *exc = e; *sumN = s;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); int restarts = atoi(argv[2]); long steps = atol(argv[3]); rs ^= (unsigned long long)atol(argv[4]) * 2654435761ULL;
    nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bit_k[nb] = k; bit_i[nb] = i; bit_j[nb] = j; nb++; }
    long cb = 1; binsum[0] = 1; for (int t = 1; t <= d; t++) { cb = cb * (d - t + 1) / t; binsum[t] = binsum[t - 1] + cb; }
    double three = 1; for (int i = 0; i < d; i++) three *= 3;
    double bestZ = 0; long bestExc = -1000000, bestExcSum = 0;
    for (int run = 0; run < restarts; run++) {
        for (int mode = 0; mode < 2; mode++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3); /* percent: random, sparse, near-diagonal starts */
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            double Z; long e, s; score(&Z, &e, &s);
            for (long st = 0; st < steps; st++) {
                int b = rnd() % nb; a[b] ^= 1;
                double Z2; long e2, s2; score(&Z2, &e2, &s2);
                int ok = mode == 0 ? (Z2 >= Z) : (e2 > e || (e2 == e && s2 >= s));
                if (ok) { Z = Z2; e = e2; s = s2; } else a[b] ^= 1;
            }
            if (mode == 0 && Z > bestZ) bestZ = Z;
            if (mode == 1 && (e > bestExc || (e == bestExc && s > bestExcSum))) { bestExc = e; bestExcSum = s; }
            if (mode == 1 && e > 0) {
                printf("DOMINANCE VIOLATION d=%d excess %ld; form bits:", d, e);
                for (int b = 0; b < nb; b++) printf("%d", a[b]); printf("\n");
            }
        }
    }
    printf("d=%d restarts=%d steps=%ld: max |Z| found %.0f (3^d = %.0f, ratio %.4f); max dominance excess %ld (<= 0 means dominance holds), sum N_t %ld\n",
           d, restarts, steps, bestZ, three, bestZ / three, bestExc, bestExcSum);
    return 0;
}
