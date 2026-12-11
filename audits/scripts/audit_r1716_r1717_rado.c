/* Audit run 145 (2026-12-11): independent check of R756 / R757 (MILESTONE_B Sections 584, 585).
   Normal form B(x,z)_k = x_k z_k + A_k(x,z), A_k alternating; bit b of the code <-> (k, i < j) in the order k, i, j
   (same encoding as the author's r1716_rado.c so that 'every 7th form' is the same sample).
   V_x = all functions of M_x z (basis: fibre indicators). Functions on F2^d are 2^d-bit masks (d <= 6).
   Modes:
     rado d t stride        for every form with code = 0 mod stride: N_t; is the uniform choice [M_x z = x] dependent;
                            if so, Rado condition by DFS with pruning AND a constructive randomized greedy transversal.
     slack d t trials seed  random forms (densities 1/2, 1/10, 3/100 and diagonal-orbit perturbations): slack =
                            dim(sum of V_x, x in R_t) - N_t, binomial excess, Rado when N_t <= 26.
   Build: gcc -O2 -o /tmp/aud_rado audit_r1716_r1717_rado.c */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int d, nb, T, bk[256], bi[256], bj[256]; static unsigned char a[256];
static u64 rs = 88172645463325252ULL; static u64 rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void rowsof(int x, unsigned r[]) {
    for (int k = 0; k < d; k++) r[k] = ((x >> k) & 1u) << k;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) r[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) r[bk[b]] ^= 1u << bi[b]; }
}
static unsigned app(unsigned r[], int z){ unsigned o = 0; for (int k = 0; k < d; k++) o |= (unsigned)(__builtin_popcount(r[k] & z) & 1) << k; return o; }
static int ins(u64 *piv, u64 v){ while (v) { int c = 63 - __builtin_clzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int nR, nV[64], xs[64]; static u64 V[64][64], unif[64];
static void build(void) {
    nR = 0;
    for (int x = 0; x < (1 << d); x++) {
        unsigned r[8]; rowsof(x, r); u64 fib[64]; memset(fib, 0, sizeof fib);
        for (int z = 0; z < (1 << d); z++) fib[app(r, z)] |= 1ULL << z;
        int cnt = 0; for (int w = 0; w < (1 << d); w++) if (fib[w]) cnt++;
        int rk = 0; while ((1 << rk) < cnt) rk++;          /* number of fibres = 2^rank */
        if ((1 << rk) != cnt) { printf("fibre count not a power of 2\n"); exit(1); }
        if (rk > T) continue;
        if (nR >= 64) { printf("R_t too large\n"); exit(1); }
        nV[nR] = 0; for (int w = 0; w < (1 << d); w++) if (fib[w]) V[nR][nV[nR]++] = fib[w];
        unif[nR] = fib[x]; if (!fib[x]) { printf("x not in image of M_x\n"); exit(1); }
        xs[nR] = x; nR++; }
}
static int viol; static long nodes;
static void dfs(int i, int size, int dim, u64 *piv) {
    if (viol) return; nodes++;
    if (size > dim) { viol = 1; return; }
    if (dim >= size + (nR - i)) return;                    /* no superset can violate */
    for (int j = i; j < nR && !viol; j++) {
        u64 p2[64]; memcpy(p2, piv, sizeof p2); int dd = dim;
        for (int q = 0; q < nV[j]; q++) dd += ins(p2, V[j][q]);
        dfs(j + 1, size + 1, dd, p2); }
}
static int greedy(void) {                                   /* randomized constructive transversal */
    for (int att = 0; att < 400; att++) {
        int ord[64]; for (int i = 0; i < nR; i++) ord[i] = i;
        for (int i = nR - 1; i > 0; i--) { int j = rnd() % (i + 1); int t = ord[i]; ord[i] = ord[j]; ord[j] = t; }
        /* small spaces first (stable-ish): simple insertion by nV */
        for (int i = 1; i < nR; i++) { int v = ord[i], j = i; while (j > 0 && nV[ord[j-1]] > nV[v]) { ord[j] = ord[j-1]; j--; } ord[j] = v; }
        u64 piv[64] = {0}; int ok = 1;
        for (int i = 0; i < nR && ok; i++) { int x = ord[i], done = 0;
            for (int tr = 0; tr < 40 && !done; tr++) { u64 v = 0; u64 m = rnd();
                for (int q = 0; q < nV[x]; q++) if ((m >> q) & 1) v ^= V[x][q];
                if (tr == 0) v = unif[x];
                u64 p2[64]; memcpy(p2, piv, sizeof p2); if (v && ins(p2, v)) { memcpy(piv, p2, sizeof p2); done = 1; } }
            if (!done) ok = 0; }
        if (ok) return 1; }
    return 0;
}
static long binom_sum(int t){ long s = 0, c = 1; for (int j = 0; j <= t; j++) { s += c; c = c * (d - j) / (j + 1); } return s; }
int main(int argc, char **argv) {
    d = atoi(argv[2]); T = atoi(argv[3]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    if (argv[1][0] == 'r') {
        long stride = atol(argv[4]), forms = 0, dep = 0, rv = 0, gfail = 0, maxN = 0, domv = 0;
        for (u64 f = 0; f < (1ULL << nb); f += stride) {
            for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
            build(); forms++; if (nR > maxN) maxN = nR; if (nR > binom_sum(T)) domv++;
            u64 piv[64] = {0}; int ind = 1; for (int i = 0; i < nR; i++) if (!ins(piv, unif[i])) { ind = 0; break; }
            if (ind) continue; dep++;
            u64 p0[64] = {0}; viol = 0; dfs(0, 0, 0, p0); if (viol) rv++;
            if (!greedy()) gfail++; }
        printf("rado d=%d t=%d stride=%ld: forms %ld, uniform choice dependent %ld, Rado violations %ld, greedy transversal not found %ld, max N_t %ld (binomial %ld), dominance violations %ld, DFS nodes %ld\n",
               d, T, stride, forms, dep, rv, gfail, maxN, binom_sum(T), domv, nodes);
    } else {
        long trials = atol(argv[4]); rs ^= (u64)atol(argv[5]) * 0x9E3779B97F4A7C15ULL; long minslack = 1 << 30, atN = 0, rad = 0, rv = 0, exc = -(1 << 30), gfail = 0;
        for (long tr = 0; tr < trials; tr++) {
            int mode = tr % 4; 
            for (int b = 0; b < nb; b++) { u64 r = rnd() % 100; a[b] = mode == 0 ? r < 50 : mode == 1 ? r < 10 : mode == 2 ? r < 3 : 0; }
            if (mode == 3) { int flips = rnd() % 3; for (int q = 0; q < flips; q++) a[rnd() % nb] ^= 1; }
            build(); u64 piv[64] = {0}; int dim = 0; for (int i = 0; i < nR; i++) for (int q = 0; q < nV[i]; q++) dim += ins(piv, V[i][q]);
            long sl = dim - nR; if (sl < minslack || (sl == minslack && nR > atN)) { minslack = sl; atN = nR; }
            if (nR - binom_sum(T) > exc) exc = nR - binom_sum(T);
            if (dim > binom_sum(T)) { printf("span exceeds degree-t polynomials: bug\n"); return 1; }
            if (nR <= 26) { u64 p0[64] = {0}; viol = 0; dfs(0, 0, 0, p0); rad++; if (viol) rv++; if (!greedy()) gfail++; } }
        printf("slack d=%d t=%d trials=%ld: min slack %ld at N_t=%ld (binomial sum %ld), max N_t - binomial %ld, Rado run on %ld forms: violations %ld, greedy not found %ld\n",
               d, T, trials, minslack, atN, binom_sum(T), exc, rad, rv, gfail);
    }
    return 0;
}
