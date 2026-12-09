/* Round 1715 (R755): a polynomial-method criterion for rank dominance C1500.
   For x with r = rank M_x, f_x(z) = [M_x z = x] and g_x(z) = [M_x z = 0] are functions of r linear forms of z, hence of F2-degree <= r.
   If the functions {f_x : rank M_x <= t} are linearly independent in F2^(2^d), then N_t <= dim(polys of degree <= t) = sum_{j<=t} C(d,j),
   which is C1500 at t. This program computes, for every t, the F2-rank of {f_x} and of {g_x} (as 2^d-bit vectors) and compares with N_t.
   Usage: ./r1715 d E (exhaustive) | ./r1715 d S maxbits (all forms with at most maxbits nonzero alternating bits) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int d, nb; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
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
/* rank over F2 of up to 64 vectors of length 2^d <= 64 bits */
static int vrank(uint64_t *v, int n) {
    uint64_t w[128]; for (int i = 0; i < n; i++) w[i] = v[i]; int r = 0;
    for (int c = 0; c < (1 << d) && r < n; c++) {
        int p = -1; for (int i = r; i < n; i++) if ((w[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue; uint64_t t = w[p]; w[p] = w[r]; w[r] = t;
        for (int i = 0; i < n; i++) if (i != r && ((w[i] >> c) & 1)) w[i] ^= w[r]; r++;
    }
    return r;
}
static long forms = 0, failF[8], failG[8], domfail[8]; static long binsum[9];
static void one(void) {
    int rk[128]; uint64_t F[128], G[128];
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows); rk[x] = rank_small(rows); F[x] = G[x] = 0;
        for (int z = 0; z < (1 << d); z++) { unsigned m = apply(rows, z); if (m == (unsigned)x) F[x] |= 1ULL << z; if (m == 0) G[x] |= 1ULL << z; }
    }
    forms++;
    for (int t = 0; t < d; t++) {
        uint64_t vf[128], vg[128]; int n = 0;
        for (int x = 0; x < (1 << d); x++) if (rk[x] <= t) { vf[n] = F[x]; vg[n] = G[x]; n++; }
        if (vrank(vf, n) < n) failF[t]++;
        if (vrank(vg, n) < n) failG[t]++;
        if (n > binsum[t]) domfail[t]++;
    }
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    long cb = 1; binsum[0] = 1; for (int t = 1; t <= d; t++) { cb = cb * (d - t + 1) / t; binsum[t] = binsum[t - 1] + cb; }
    if (argv[2][0] == 'E') {
        for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; one(); }
    } else {
        int mx = atoi(argv[3]); int idx[16];
        for (int s = 0; s <= mx; s++) {
            for (int i = 0; i < s; i++) idx[i] = i;
            while (1) {
                for (int b = 0; b < nb; b++) a[b] = 0; for (int i = 0; i < s; i++) a[idx[i]] = 1; one();
                int i = s - 1; while (i >= 0 && idx[i] == nb - s + i) i--; if (i < 0) break; idx[i]++; for (int j = i + 1; j < s; j++) idx[j] = idx[j - 1] + 1;
            }
        }
    }
    printf("d=%d forms=%ld\n", d, forms);
    for (int t = 0; t < d; t++) printf("  t=%d: forms where {f_x = [M_x z = x]} dependent: %ld; {g_x = [M_x z = 0]} dependent: %ld; dominance failures: %ld\n", t, failF[t], failG[t], domfail[t]);
    return 0;
}
