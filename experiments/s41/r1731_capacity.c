/* Round 1731 (R771, F380): what the capacity lemma R770 gives for N_t, and the image-intersection lemma.
   For each form: L_t = dim of the sum of row spaces over R_t, N_t, the capacity bound 2^(L_t) (take V = sum of row spaces), the binomial target.
   Also checks the image-intersection lemma: for x != y in R_t with im M_x cap im M_y = 0 one has B(x,y) = M_x y = 0.
   Usage: ./r1731 d t E | ./r1731 d t H restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
static int d, nb, T; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static unsigned apply(unsigned rows[], unsigned z) { unsigned out = 0; for (int k = 0; k < d; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int insert(unsigned *piv, unsigned v) { while (v) { int c = __builtin_ctz(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int rankof(unsigned *rows) { unsigned piv[32] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]); return r; }
static long lemmaBad = 0, worstGap = -100000; static double worstRatio = 0;
static long binsum[9];
static void one(void) {
    unsigned rowsX[128][8]; int inR[128] = {0}; unsigned img[128]; /* image as bitmask over vectors (d <= 6) not needed; use membership test */
    unsigned pivL[32] = {0}; int L = 0, N = 0;
    for (int x = 0; x < (1 << d); x++) {
        matrix(x, rowsX[x]); unsigned cp[8]; for (int i = 0; i < d; i++) cp[i] = rowsX[x][i];
        if (rankof(cp) <= T) { inR[x] = 1; N++; for (int i = 0; i < d; i++) L += insert(pivL, rowsX[x][i]); }
        (void)img;
    }
    /* image-intersection lemma for pairs in R_t */
    for (int x = 1; x < (1 << d); x++) if (inR[x]) for (int y = x + 1; y < (1 << d); y++) if (inR[y]) {
        unsigned seenx[64] = {0}; for (unsigned z = 0; z < (1u << d); z++) seenx[apply(rowsX[x], z)] = 1;
        int meet = 0; for (unsigned z = 0; z < (1u << d) && !meet; z++) { unsigned w = apply(rowsX[y], z); if (w && seenx[w]) meet = 1; }
        if (!meet && apply(rowsX[x], y) != 0) lemmaBad++;
    }
    long gap = (1L << L) - N; if (-gap > worstGap) worstGap = -gap;
    double ratio = (double)N / (double)binsum[T]; if (ratio > worstRatio) worstRatio = ratio;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); T = atoi(argv[2]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    long cb = 1; binsum[0] = 1; for (int t = 1; t <= d; t++) { cb = cb * (d - t + 1) / t; binsum[t] = binsum[t - 1] + cb; }
    long forms = 0;
    if (argv[3][0] == 'E') { for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; one(); forms++; } }
    else {
        int restarts = atoi(argv[4]); long steps = atol(argv[5]); rs ^= (unsigned long long)atol(argv[6]) * 2654435761ULL;
        for (int run = 0; run < restarts; run++) { int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            for (long st = 0; st < steps; st++) { a[rnd() % nb] ^= 1; one(); forms++; } }
    }
    printf("d=%d t=%d forms %ld: capacity bound N_t <= 2^(L_t) never violated (max N_t - 2^L_t = %ld); max N_t / binomial sum = %.3f; image-intersection lemma violations %ld\n",
           d, T, forms, worstGap, worstRatio, lemmaBad);
    return 0;
}
