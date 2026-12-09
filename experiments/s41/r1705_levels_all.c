/* Round 1705 (R745): exhaustive level-1 and level-2 Fourier data for ALL F2-polynomials of degree <= D on N variables.
   Truth tables as 64-bit masks (N <= 6); Gray-code enumeration over the monomials of degree 1..D (the constant only flips signs).
   hat F(S) 2^N = 2^N - 2 popcount(f xor chi_S). Reports max abs(sum_i hat F(e_i)), max L_(1,1), max L_(1,2).
   Usage: ./r1705 N D */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    int N = atoi(argv[1]), D = atoi(argv[2]), P = 1 << N;
    uint64_t full = (P == 64) ? ~0ULL : ((1ULL << P) - 1);
    uint64_t mono[64]; int nm = 0;
    for (int s = 1; s < P; s++) { if (__builtin_popcount(s) > D) continue;
        uint64_t t = 0; for (int x = 0; x < P; x++) if ((x & s) == s) t |= 1ULL << x; mono[nm++] = t; }
    uint64_t chi1[6], chi2[15]; int n2 = 0;
    for (int i = 0; i < N; i++) { uint64_t t = 0; for (int x = 0; x < P; x++) if ((x >> i) & 1) t |= 1ULL << x; chi1[i] = t; }
    for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) chi2[n2++] = chi1[i] ^ chi1[j];
    long best_sum = 0, best_l11 = 0, best_l12 = 0; uint64_t f = 0, arg_sum = 0, arg_l12 = 0;
    uint64_t total = 1ULL << nm;
    for (uint64_t c = 0; c < total; c++) {
        if (c) { int b = __builtin_ctzll(c); f ^= mono[b]; }
        long s = 0, l11 = 0, l12 = 0;
        for (int i = 0; i < N; i++) { long v = P - 2 * __builtin_popcountll((f ^ chi1[i]) & full); s += v; l11 += labs(v); }
        for (int i = 0; i < n2; i++) { long v = P - 2 * __builtin_popcountll((f ^ chi2[i]) & full); l12 += labs(v); }
        if (labs(s) > best_sum) { best_sum = labs(s); arg_sum = f; }
        if (l11 > best_l11) best_l11 = l11;
        if (l12 > best_l12) { best_l12 = l12; arg_l12 = f; }
    }
    printf("N=%d D=%d polynomials=2^%d: max abs(sum hat F(e_i)) = %.4f, max L11 = %.4f, max L12 = %.4f (argmax sum table %llx, argmax L12 table %llx)\n",
           N, D, nm, (double)best_sum / P, (double)best_l11 / P, (double)best_l12 / P, (unsigned long long)arg_sum, (unsigned long long)arg_l12);
    return 0;
}
