/* Round 1714 (R754): residues of abs(Z) = sum_x 2^(d - rank M_x) modulo 4 and 8 over all normal forms at d = 3, 4,
   compared with 3^d; also checks the identity abs(Z) = I + 2 J (mod 4), I = #{rank d}, J = #{rank d - 1}.
   Usage: ./r1714 d */
#include <stdio.h>
#include <stdlib.h>
static int d, nb; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static int rank_of(int x) {
    unsigned rows[8];
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
    int r = 0;
    for (int c = 0; c < d && r < d; c++) {
        int p = -1; for (int i = r; i < d; i++) if ((rows[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue; unsigned t = rows[p]; rows[p] = rows[r]; rows[r] = t;
        for (int i = 0; i < d; i++) if (i != r && ((rows[i] >> c) & 1)) rows[i] ^= rows[r];
        r++;
    }
    return r;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    long m4[4] = {0}, m8[8] = {0}, bad = 0; int three = 1; for (int i = 0; i < d; i++) three *= 3;
    for (unsigned long long f = 0; f < (1ULL << nb); f++) {
        for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
        long Z = 0, I = 0, J = 0;
        for (int x = 0; x < (1 << d); x++) { int r = rank_of(x); Z += 1L << (d - r); if (r == d) I++; if (r == d - 1) J++; }
        m4[Z % 4]++; m8[Z % 8]++; if ((Z - I - 2 * J) % 4 != 0) bad++;
    }
    printf("d=%d (%llu forms), 3^d = %d = %d mod 4 = %d mod 8\n  abs(Z) mod 4:", d, 1ULL << nb, three, three % 4, three % 8);
    for (int r = 0; r < 4; r++) printf(" %d:%ld", r, m4[r]);
    printf("\n  abs(Z) mod 8:"); for (int r = 0; r < 8; r++) printf(" %d:%ld", r, m8[r]);
    printf("\n  identity abs(Z) = I + 2 J mod 4 violated in %ld forms\n", bad);
    return 0;
}
