/* Round 1713 (R753): number I of x with M_x invertible for normal forms B(x,z)_k = x_k z_k + A_k(x,z) over F2.
   C1500 at t = d - 1 is I >= 1. The top ANF coefficient of x -> det M_x is sum_x det M_x = I mod 2, and it equals the
   coefficient of x_1 ... x_d in the polynomial det(sum_i x_i C_i); the script reports the parity of I.
   Usage: ./r1713 d E   (exhaustive)   or   ./r1713 d H restarts steps seed   (hill climbing minimizing I) */
#include <stdio.h>
#include <stdlib.h>
static int d, nb; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int full_rank(int x) {
    unsigned rows[8];
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
    int r = 0;
    for (int c = 0; c < d && r < d; c++) {
        int p = -1; for (int i = r; i < d; i++) if ((rows[i] >> c) & 1) { p = i; break; }
        if (p < 0) return 0; unsigned t = rows[p]; rows[p] = rows[r]; rows[r] = t;
        for (int i = 0; i < d; i++) if (i != r && ((rows[i] >> c) & 1)) rows[i] ^= rows[r];
        r++;
    }
    return r == d;
}
static int count_inv(void) { int c = 0; for (int x = 0; x < (1 << d); x++) c += full_rank(x); return c; }
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    if (argv[2][0] == 'E') {
        int mn = 1 << 20; long even = 0; long hist[300] = {0};
        for (unsigned long long f = 0; f < (1ULL << nb); f++) {
            for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
            int c = count_inv(); if (c < mn) mn = c; if (!(c & 1)) even++; hist[c]++;
        }
        printf("d=%d exhaustive (%llu forms): min I = %d; forms with I even: %ld; histogram:", d, 1ULL << nb, mn, even);
        for (int c = 0; c <= (1 << d); c++) if (hist[c]) printf(" %d:%ld", c, hist[c]); printf("\n");
    } else {
        int restarts = atoi(argv[3]); long steps = atol(argv[4]); rs ^= (unsigned long long)atol(argv[5]) * 2654435761ULL;
        int mn = 1 << 20; long even = 0, seen = 0;
        for (int run = 0; run < restarts; run++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            int c = count_inv();
            for (long s = 0; s < steps; s++) {
                int b = rnd() % nb; a[b] ^= 1; int c2 = count_inv(); seen++; if (!(c2 & 1)) even++;
                if (c2 <= c) c = c2; else a[b] ^= 1;
            }
            if (c < mn) mn = c;
        }
        printf("d=%d hill climbing (%d restarts x %ld steps): min I = %d; evaluated forms with I even: %ld of %ld\n", d, restarts, steps, mn, even, seen);
    }
    return 0;
}
