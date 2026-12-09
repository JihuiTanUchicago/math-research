/* Round 1716 (R756): Rado test of C1516. V_x = span of the fibre indicators {z : M_x z = w}, w in image M_x (all functions of M_x z).
   An independent transversal (one vector from each V_x, x in R_t) exists iff dim(sum over x in S of V_x) >= abs(S) for every S subset R_t
   (Rado). DFS over subsets with an incremental F2 basis of 2^d-bit vectors (d <= 6).
   Usage: ./r1716 d t stride   (forms f = 0, stride, 2 stride, ...; Rado tested only where the uniform choice [M_x z = x] is dependent) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int d, nb, T; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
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
/* basis kept as pivot table: piv[c] = vector with lowest set bit c, or 0 */
static int insert(uint64_t *piv, uint64_t v) {
    while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; }
    return 0;
}
static int nR; static uint64_t Vx[128][64]; static int nV[128]; static uint64_t unif[128];
static int violated;
static void dfs(int i, int size, int dim, uint64_t *piv) {
    if (violated) return;
    if (size > dim) { violated = 1; return; }
    for (int j = i; j < nR; j++) {
        uint64_t p2[64]; for (int c = 0; c < 64; c++) p2[c] = piv[c];
        int dd = dim; for (int q = 0; q < nV[j]; q++) dd += insert(p2, Vx[j][q]);
        dfs(j + 1, size + 1, dd, p2);
        if (violated) return;
    }
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); T = atoi(argv[2]); long stride = atol(argv[3]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    long forms = 0, unifFail = 0, radoFail = 0;
    for (unsigned long long f = 0; f < (1ULL << nb); f += stride) {
        for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
        forms++; nR = 0;
        for (int x = 0; x < (1 << d); x++) {
            unsigned rows[8]; matrix(x, rows); if (rank_small(rows) > T) continue;
            uint64_t fib[64]; int seen[64] = {0}; nV[nR] = 0; unif[nR] = 0;
            for (int w = 0; w < 64; w++) fib[w] = 0;
            for (int z = 0; z < (1 << d); z++) { unsigned m = apply(rows, z); fib[m] |= 1ULL << z; seen[m] = 1; }
            for (int w = 0; w < (1 << d); w++) if (seen[w]) Vx[nR][nV[nR]++] = fib[w];
            unif[nR] = fib[x]; nR++;
        }
        uint64_t piv[64] = {0}; int indep = 1; for (int i = 0; i < nR; i++) if (!insert(piv, unif[i])) { indep = 0; break; }
        if (indep) continue;
        unifFail++;
        uint64_t p0[64] = {0}; violated = 0; dfs(0, 0, 0, p0);
        if (violated) { radoFail++; if (radoFail <= 3) { printf("  Rado violated (no independent transversal) at form %llu\n", f); } }
    }
    printf("d=%d t=%d stride=%ld: forms %ld, uniform choice dependent %ld, Rado violated %ld\n", d, T, stride, forms, unifFail, radoFail);
    return 0;
}
