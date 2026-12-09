/* Round 1721 (R761): hill climbing for max L_(1,2) over F2-polynomials of degree <= D on N <= 6 variables (truth tables as 64-bit masks).
   Starts: random, sparse, and symmetric (sums of elementary symmetric polynomials). Also exhaustive when the number of monomials is <= 26.
   Usage: ./r1721 N D restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int N, D, P, nm; static uint64_t mono[64], full, chi2[15]; static int monodeg[64], n2;
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static long l12(uint64_t f) { long s = 0; for (int i = 0; i < n2; i++) s += labs((long)P - 2 * __builtin_popcountll((f ^ chi2[i]) & full)); return s; }
int main(int argc, char **argv) {
    N = atoi(argv[1]); D = atoi(argv[2]); int restarts = atoi(argv[3]); long steps = atol(argv[4]); rs ^= (unsigned long long)atol(argv[5]) * 2654435761ULL;
    P = 1 << N; full = (P == 64) ? ~0ULL : ((1ULL << P) - 1); nm = 0;
    for (int s = 1; s < P; s++) { int w = __builtin_popcount(s); if (w > D) continue;
        uint64_t t = 0; for (int x = 0; x < P; x++) if ((x & s) == s) t |= 1ULL << x; monodeg[nm] = w; mono[nm++] = t; }
    uint64_t chi1[6]; n2 = 0;
    for (int i = 0; i < N; i++) { uint64_t t = 0; for (int x = 0; x < P; x++) if ((x >> i) & 1) t |= 1ULL << x; chi1[i] = t; }
    for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) chi2[n2++] = chi1[i] ^ chi1[j];
    long best = 0; uint64_t bestf = 0;
    if (nm <= 26) {
        uint64_t f = 0;
        for (uint64_t c = 0; c < (1ULL << nm); c++) { if (c) f ^= mono[__builtin_ctzll(c)]; long v = l12(f); if (v > best) { best = v; bestf = f; } }
        printf("N=%d D=%d exhaustive (2^%d): max L_(1,2) = %.4f (table %llx)\n", N, D, nm, (double)best / P, (unsigned long long)bestf);
        return 0;
    }
    for (int run = 0; run < restarts; run++) {
        uint64_t f = 0; int mode = run % 3;
        if (mode == 0) { for (int i = 0; i < nm; i++) if (rnd() & 1) f ^= mono[i]; }
        else if (mode == 1) { for (int i = 0; i < 4; i++) f ^= mono[rnd() % nm]; }
        else { for (int e = 1; e <= D; e++) if (rnd() & 1) for (int i = 0; i < nm; i++) if (monodeg[i] == e) f ^= mono[i]; }
        long v = l12(f);
        for (long s = 0; s < steps; s++) { int i = rnd() % nm; uint64_t g = f ^ mono[i]; long w = l12(g); if (w >= v) { f = g; v = w; } }
        if (v > best) { best = v; bestf = f; }
    }
    printf("N=%d D=%d hill climbing (%d restarts x %ld steps): max L_(1,2) = %.4f (table %llx)\n", N, D, restarts, steps, (double)best / P, (unsigned long long)bestf);
    return 0;
}
