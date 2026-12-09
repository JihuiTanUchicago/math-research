/* Round 1712 (R752): check of N_1 = #{x : rank M_x <= 1} <= d + 1 for normal forms B(x,z)_k = x_k z_k + A_k(x,z) over F2.
   Mode E: exhaustive over all forms (d = 3: 2^9, d = 4: 2^24). Mode H: hill climbing maximizing N_1 (d = 5, 6, 7).
   Also checks the biorthogonality behind the proof: for distinct x, y with rank 1, M_x = x v_x^T, M_y = y v_y^T and v_x . y = 0.
   Usage: ./r1712 d E   or   ./r1712 d H restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
static int d, nb; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static int rank_rows(unsigned r0[]) {
    unsigned rows[8]; for (int i = 0; i < d; i++) rows[i] = r0[i];
    int r = 0;
    for (int c = 0; c < d && r < d; c++) {
        int p = -1; for (int i = r; i < d; i++) if ((rows[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue; unsigned t = rows[p]; rows[p] = rows[r]; rows[r] = t;
        for (int i = 0; i < d; i++) if (i != r && ((rows[i] >> c) & 1)) rows[i] ^= rows[r];
        r++;
    }
    return r;
}
static long bad_bio = 0;
static int n1(void) {
    int cnt = 0, xs[256]; unsigned vs[256];
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows);
        if (rank_rows(rows) <= 1) {
            if (x) { unsigned v = 0; for (int k = 0; k < d; k++) if (rows[k]) { v = rows[k]; break; } xs[cnt] = x; vs[cnt] = v; }
            else { xs[cnt] = 0; vs[cnt] = 0; }
            cnt++;
        }
    }
    for (int i = 0; i < cnt; i++) for (int j = 0; j < cnt; j++)
        if (i != j && xs[i] && xs[j] && (__builtin_popcount(vs[i] & xs[j]) & 1)) bad_bio++;
    return cnt;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    int best = 0; long hist[300] = {0};
    if (argv[2][0] == 'E') {
        for (unsigned long long f = 0; f < (1ULL << nb); f++) {
            for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
            int c = n1(); hist[c]++; if (c > best) best = c;
        }
        printf("d=%d exhaustive (%llu forms): max N_1 = %d (bound d + 1 = %d); biorthogonality violations %ld; histogram:", d, 1ULL << nb, best, d + 1, bad_bio);
        for (int c = 0; c <= d + 2; c++) if (hist[c]) printf(" N1=%d:%ld", c, hist[c]); printf("\n");
    } else {
        int restarts = atoi(argv[3]); long steps = atol(argv[4]); rs ^= (unsigned long long)atol(argv[5]) * 2654435761ULL;
        for (int run = 0; run < restarts; run++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            int c = n1();
            for (long s = 0; s < steps; s++) { int b = rnd() % nb; a[b] ^= 1; int c2 = n1(); if (c2 >= c) c = c2; else a[b] ^= 1; }
            if (c > best) best = c;
        }
        printf("d=%d hill climbing (%d restarts x %ld steps): max N_1 = %d (bound d + 1 = %d); biorthogonality violations %ld\n", d, restarts, steps, best, d + 1, bad_bio);
    }
    return 0;
}
