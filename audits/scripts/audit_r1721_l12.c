/* Audit run 145: R761 (iii) (MILESTONE_B Section 589). L_(1,2)(F) = sum over pairs i<j of abs(hat F({i,j})), F = (-1)^f.
   ./a.out N D ex          exhaustive over all polynomials of degree <= D without constant term (Gray code)
   ./a.out N D hc R S seed hill climbing, R restarts x S single-monomial flips (accept if not worse)
   Build: gcc -O2 -o /tmp/aud_l12 audit_r1721_l12.c */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int N, np; static u64 full, pm[64], mono[64]; static int nm;
static int l12(u64 tt){ int s = 0; for (int p = 0; p < np; p++) { int c = (1 << N) - 2 * __builtin_popcountll((tt ^ pm[p]) & full); s += c < 0 ? -c : c; } return s; }
static u64 rs = 0x2545F4914F6CDD1DULL; static u64 rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
int main(int argc, char **argv) {
    N = atoi(argv[1]); int D = atoi(argv[2]); full = N == 6 ? ~0ULL : (1ULL << (1 << N)) - 1; np = 0; nm = 0;
    for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) { u64 t = 0; for (int x = 0; x < (1 << N); x++) if (((x >> i) ^ (x >> j)) & 1) t |= 1ULL << x; pm[np++] = t; }
    for (int m = 1; m < (1 << N); m++) if (__builtin_popcount(m) <= D) { u64 t = 0; for (int x = 0; x < (1 << N); x++) if ((x & m) == m) t |= 1ULL << x; mono[nm++] = t; }
    if (argv[3][0] == 'e') {
        u64 tt = 0; int best = l12(0); u64 arg = 0, cnt = 1, nbest = 0;
        for (u64 g = 1; g < (1ULL << nm); g++) { tt ^= mono[__builtin_ctzll(g)]; int v = l12(tt); cnt++; if (v > best) { best = v; arg = tt; nbest = 0; } if (v == best) nbest++; }
        printf("exhaustive N=%d D=%d: %llu polynomials (%d monomials), max L_(1,2) = %d/%d = %.4f, attained %llu times, example truth table %016llx\n",
               N, D, (unsigned long long)cnt, nm, best, 1 << N, (double)best / (1 << N), (unsigned long long)nbest, (unsigned long long)arg);
    } else {
        int R = atoi(argv[4]), S = atoi(argv[5]); rs ^= (u64)atol(argv[6]) * 0x9E3779B97F4A7C15ULL; int best = 0; u64 arg = 0;
        for (int r = 0; r < R; r++) { u64 tt = 0; int dens = 1 + rnd() % 3; for (int m = 0; m < nm; m++) if (rnd() % 4 < (u64)dens) tt ^= mono[m];
            int v = l12(tt);
            for (int s = 0; s < S; s++) { u64 t2 = tt ^ mono[rnd() % nm]; if (rnd() % 3 == 0) t2 ^= mono[rnd() % nm]; int v2 = l12(t2); if (v2 >= v) { v = v2; tt = t2; } }
            if (v > best) { best = v; arg = tt; } }
        /* degree of the best function */
        u64 a = arg; int deg = 0; unsigned char c[64]; for (int x = 0; x < (1 << N); x++) c[x] = (a >> x) & 1;
        for (int i = 0; i < N; i++) for (int x = 0; x < (1 << N); x++) if ((x >> i) & 1) c[x] ^= c[x ^ (1 << i)];
        for (int x = 0; x < (1 << N); x++) if (c[x] && __builtin_popcount(x) > deg) deg = __builtin_popcount(x);
        printf("hill climbing N=%d D=%d (%d x %d): max L_(1,2) = %.4f, degree of the maximizer %d, truth table %016llx\n", N, D, R, S, (double)best / (1 << N), deg, (unsigned long long)arg);
    }
    return 0;
}
