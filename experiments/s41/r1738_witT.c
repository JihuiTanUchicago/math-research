/* Round 1738 (R778): witness method at rank <= T. For x in R_T, f_x(z) = [M_x z = x + c_x] (degree <= rank M_x <= T), c_x in im M_x.
   Evaluation matrix on R_T; counts forms with singular matrix (c = 0) and the minimal number of modified witnesses (<= 2) restoring invertibility.
   Usage: ./r1738 d T E   |   ./r1738 d T H restarts steps maxcollect seed (hill climbing on the corank) */
#include <stdio.h>
#include <stdlib.h>
static int d, nb, T; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
static unsigned long long st = 88172645463325252ULL;
static unsigned long long rnd(void) { st ^= st << 13; st ^= st >> 7; st ^= st << 17; return st; }
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static unsigned apply(unsigned rows[], unsigned z) { unsigned out = 0; for (int k = 0; k < d; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int insert(unsigned long long *piv, unsigned long long v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int n, R[64], nimg[64]; static unsigned rowsR[64][8], img[64][8], target[64];
static unsigned long long vals[64][64]; /* vals[i][w-index] not used */
static int corank(void) {
    unsigned long long piv[64] = {0}; int r = 0;
    for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == target[i]) v |= 1ULL << j; r += insert(piv, v); }
    return n - r;
}
static int try_s(int s, int start) {
    if (s == 0) return corank() == 0;
    for (int i = start; i < n; i++) for (int q = 0; q < nimg[i]; q++) {
        if (!img[i][q]) continue;
        unsigned old = target[i]; target[i] = R[i] ^ img[i][q];
        if (try_s(s - 1, i + 1)) { target[i] = old; return 1; }
        target[i] = old;
    }
    return 0;
}
static void build(void) {
    n = 0;
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows);
        unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
        if (r > T) continue;
        for (int i = 0; i < d; i++) rowsR[n][i] = rows[i];
        nimg[n] = 0; int seen[256] = {0};
        for (unsigned z = 0; z < (1u << d); z++) { unsigned w = apply(rows, z); if (!seen[w]) { seen[w] = 1; img[n][nimg[n]++] = w; } }
        R[n] = x; target[n] = x; n++;
    }
}
static long singular = 0, need[4] = {0}, forms = 0;
static void handle(void) {
    singular++;
    int s; for (s = 1; s <= 2; s++) if (try_s(s, 0)) break;
    need[s <= 2 ? s : 3]++;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); T = atoi(argv[2]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    if (argv[3][0] == 'E') {
        for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; build(); forms++; if (corank()) handle(); }
    } else {
        int restarts = atoi(argv[4]); long steps = atol(argv[5]); int maxc = atoi(argv[6]); st ^= (unsigned long long)atol(argv[7]) * 2654435761ULL;
        for (int run = 0; run < restarts && singular < maxc; run++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            int cur = -1;
            for (long s = 0; s <= steps && singular < maxc; s++) {
                int flip = -1; if (s) { flip = rnd() % nb; a[flip] ^= 1; }
                build(); forms++; int c = corank();
                if (c >= cur) cur = c; else if (flip >= 0) { a[flip] ^= 1; continue; }
                if (c > 0) handle();
            }
        }
    }
    printf("d=%d T=%d forms %ld: singular evaluation matrix %ld; repaired with 1 modification %ld, with 2 %ld, not within 2 %ld\n", d, T, forms, singular, need[1], need[2], need[3]);
    return 0;
}
