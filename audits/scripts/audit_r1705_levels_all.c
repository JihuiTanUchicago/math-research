/* Audit run 143: independent exhaustive level-1 / level-2 Fourier weights of F = (-1)^f over all
   F2-polynomials f of degree <= D on N variables (R745; also the level-1 rows of R738).
   Build: gcc -O2 -o /tmp/lv audits/scripts/audit_r1705_levels_all.c ; run: /tmp/lv N D
   Method (different from the author's Gray-code script in one respect: plain binary counter over the
   coefficient vector, truth table rebuilt by XOR of the changed monomials). Output in units of 2^-N. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    int N = atoi(argv[1]), D = atoi(argv[2]), P = 1 << N, M = 0, i, j, x;
    uint64_t mono[64], full = (P == 64) ? ~0ULL : ((1ULL << P) - 1), lin[8], pr[64];
    int np = 0;
    for (int s = 1; s < P; s++) {            /* monomial s (nonempty; the constant term only flips signs) */
        if (__builtin_popcount(s) > D) continue;
        uint64_t t = 0;
        for (x = 0; x < P; x++) if ((x & s) == s) t |= 1ULL << x;
        mono[M++] = t;
    }
    for (i = 0; i < N; i++) { lin[i] = 0; for (x = 0; x < P; x++) if ((x >> i) & 1) lin[i] |= 1ULL << x; }
    for (i = 0; i < N; i++) for (j = i + 1; j < N; j++) pr[np++] = lin[i] ^ lin[j];
    long best_s = 0, best_l1 = 0, best_l2 = 0; uint64_t arg_s = 0, arg_l1 = 0, arg_l2 = 0, tt = 0;
    uint64_t total = 1ULL << M;
    for (uint64_t c = 0; c < total; c++) {
        if (c) { int b = __builtin_ctzll(c); tt ^= mono[b]; for (i = 0; i < b; i++) tt ^= mono[i]; }
        /* binary counter: bits 0..b-1 go 1 -> 0, bit b goes 0 -> 1 */
        long s = 0, l1 = 0, l2 = 0;
        for (i = 0; i < N; i++) { long v = P - 2 * (long)__builtin_popcountll((tt ^ lin[i]) & full); s += v; l1 += labs(v); }
        for (i = 0; i < np; i++) { long v = P - 2 * (long)__builtin_popcountll((tt ^ pr[i]) & full); l2 += labs(v); }
        if (labs(s) > best_s) { best_s = labs(s); arg_s = tt; }
        if (l1 > best_l1) { best_l1 = l1; arg_l1 = tt; }
        if (l2 > best_l2) { best_l2 = l2; arg_l2 = tt; }
    }
    printf("N=%d D=%d polynomials=2^%d  max|sum hat F(e_i)|=%.4f (tt %llx)  max L11=%.4f (tt %llx)  max L12=%.4f (tt %llx)\n",
           N, D, M, (double)best_s / P, (unsigned long long)arg_s, (double)best_l1 / P, (unsigned long long)arg_l1,
           (double)best_l2 / P, (unsigned long long)arg_l2);
    return 0;
}
