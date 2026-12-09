/* Round 1742 (R782): check of the degree lemma of R755: for every normal form, every x and every w, the Boolean function
   z -> [M_x z = w] on F2^d has ANF (F2) degree <= rank M_x. Exhaustive at d = 3, 4. Usage: ./r1742 d [stride] */
#include <stdio.h>
#include <stdlib.h>
static int d, nb; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static unsigned apply(unsigned rows[], unsigned z) { unsigned out = 0; for (int k = 0; k < d; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int insert(unsigned *piv, unsigned v) { while (v) { int c = __builtin_ctz(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    long checks = 0, bad = 0;
    for (unsigned long long f = 0; f < (1ULL << nb); f += (argc > 2 ? atoll(argv[2]) : 1)) {
        for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
        for (int x = 0; x < (1 << d); x++) {
            unsigned rows[8]; matrix(x, rows); unsigned piv[32] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
            for (unsigned w = 0; w < (1u << d); w++) {
                unsigned char t[64]; for (unsigned z = 0; z < (1u << d); z++) t[z] = apply(rows, z) == w;
                for (int i = 0; i < d; i++) for (unsigned z = 0; z < (1u << d); z++) if ((z >> i) & 1) t[z] ^= t[z ^ (1u << i)];
                int deg = 0; for (unsigned z = 0; z < (1u << d); z++) if (t[z] && __builtin_popcount(z) > deg) deg = __builtin_popcount(z);
                checks++; if (deg > r) bad++;
            }
        }
    }
    printf("d=%d: %ld (form, x, w) checks, ANF degree of [M_x z = w] exceeding rank M_x: %ld\n", d, checks, bad);
    return 0;
}
