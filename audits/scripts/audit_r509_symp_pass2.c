/* Second AI audit, run 313 (pass 2 of rounds 500 to 519): symplectic rank 4 of round 509.
   Decide exactly whether W in Lambda^4(F_2^8) is a product A*B of two quadrics.
   If W = A B then A W = 0 and B W = 0 (squares vanish), so A, B lie in N = Ann_2(W).
   For every nonzero A in N (Gray code) test W in span{A n_i}. Exhaustive, no solver.
   Input (stdin), one datum per line: d  Wlo Whi  n_1 ... n_d   (hex; n_i 28-bit masks over the
   pairs (i<j) in lexicographic order; W a 70-bit mask over the 4-subsets in the order below).
   Output: one line per datum: 1 (product), 0 (not a product). */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
static int qmask[28], fidx[256];
static u128 qq[28][28];
int main(void) {
    int nq = 0, nf = 0;
    for (int i = 0; i < 8; i++) for (int j = i + 1; j < 8; j++) qmask[nq++] = (1 << i) | (1 << j);
    for (int m = 0; m < 256; m++) fidx[m] = (__builtin_popcount(m) == 4) ? nf++ : -1;
    for (int i = 0; i < 28; i++) for (int j = 0; j < 28; j++)
        qq[i][j] = (qmask[i] & qmask[j]) ? 0 : ((u128)1 << fidx[qmask[i] | qmask[j]]);
    int d;
    while (scanf("%d", &d) == 1) {
        unsigned long long lo, hi; unsigned n[28];
        if (scanf("%llx %llx", &lo, &hi) != 2) return 1;
        u128 W = ((u128)hi << 64) | lo;
        for (int i = 0; i < d; i++) if (scanf("%x", &n[i]) != 1) return 1;
        static u128 P[28][28];
        for (int i = 0; i < d; i++) for (int j = 0; j < d; j++) {
            u128 s = 0;
            for (int a = 0; a < 28; a++) if (n[i] >> a & 1)
                for (int b = 0; b < 28; b++) if (n[j] >> b & 1) s ^= qq[a][b];
            P[i][j] = s;
        }
        u128 cur[28]; for (int j = 0; j < d; j++) cur[j] = 0;
        int found = 0;
        for (uint64_t g = 1; g < ((uint64_t)1 << d) && !found; g++) {
            int k = __builtin_ctzll(g);            /* Gray code: flip basis vector k */
            for (int j = 0; j < d; j++) cur[j] ^= P[k][j];
            u128 bas[70]; int piv[70], nb = 0; u128 w = W;
            for (int j = 0; j < d; j++) {
                u128 v = cur[j];
                for (int t = 0; t < nb; t++) if (v >> piv[t] & 1) v ^= bas[t];
                if (v) {
                    uint64_t l = (uint64_t)v; int p = l ? __builtin_ctzll(l) : 64 + __builtin_ctzll((uint64_t)(v >> 64));
                    bas[nb] = v; piv[nb++] = p;
                }
            }
            for (int t = 0; t < nb; t++) if (w >> piv[t] & 1) w ^= bas[t];
            if (!w) found = 1;
        }
        printf("%d\n", found);
    }
    return 0;
}
