/* Round 1734 (R774): d >= 5 version (hill climbing on the corank of N, then repair search); built from r1733_modwit.c. Usage: ./r1734 d restarts steps maxcollect seed. Round 1733 (R773): modified witnesses for the cyclic case of R772. For x in R_2 and c in im M_x, f_x^c(z) = [M_x z = x + c] (degree <= rank M_x).
   For each form whose arc graph is cyclic (N singular), search the minimal number s of fibres whose witness is modified (c != 0) such that the
   evaluation matrix (f_x^(c_x)(y))_(x,y in R_2) is invertible over F2 (s = 1, 2, 3 tried exhaustively; otherwise reported as > 3).
   Usage: ./r1733 d */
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
static int insert(unsigned long long *piv, unsigned long long v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int n; static int R[64]; static unsigned rowsR[64][8]; static unsigned img[64][4]; static int nimg[64]; static unsigned target[64];
static int invertible(void) {
    unsigned long long piv[64] = {0};
    for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == target[i]) v |= 1ULL << j; if (!insert(piv, v)) return 0; }
    return 1;
}
static int try_s(int s, int start) {
    if (s == 0) return invertible();
    for (int i = start; i < n; i++) for (int q = 1; q < nimg[i]; q++) {
        unsigned old = target[i]; target[i] = R[i] ^ img[i][q];
        if (try_s(s - 1, i + 1)) { target[i] = old; return 1; }
        target[i] = old;
    }
    return 0;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    long cyclic = 0, need[5] = {0}; int restarts = atoi(argv[2]); long steps = atol(argv[3]); int maxcollect = atoi(argv[4]);
    unsigned long long st = 88172645463325252ULL ^ (unsigned long long)atol(argv[5]) * 2654435761ULL;
    #define RND() (st ^= st << 13, st ^= st >> 7, st ^= st << 17, st)
    for (int run = 0; run < restarts && cyclic < maxcollect; run++) {
      int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
      for (int b = 0; b < nb; b++) a[b] = (RND() % 100) < (unsigned long long)dens;
      int cur = -1;
      for (long step = 0; step <= steps && cyclic < maxcollect; step++) {
        int flip = -1; if (step) { flip = RND() % nb; a[flip] ^= 1; }
        n = 0;
        for (int x = 0; x < (1 << d); x++) {
            unsigned rows[8]; matrix(x, rows);
            unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
            if (r > 2) continue;
            for (int i = 0; i < d; i++) rowsR[n][i] = rows[i];
            /* image: collect distinct values of M_x z (at most 4) */
            nimg[n] = 0; for (unsigned z = 0; z < (1u << d) && nimg[n] < 4; z++) { unsigned w = apply(rows, z); int seen = 0; for (int q = 0; q < nimg[n]; q++) if (img[n][q] == w) seen = 1; if (!seen) img[n][nimg[n]++] = w; }
            /* put 0 first */
            for (int q = 0; q < nimg[n]; q++) if (img[n][q] == 0) { unsigned t = img[n][0]; img[n][0] = 0; img[n][q] = t; }
            R[n] = x; target[n] = x; n++;
        }
        /* corank of N as hill-climbing objective */
        unsigned long long piv2[64] = {0}; int rk = 0;
        for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == target[i]) v |= 1ULL << j; rk += insert(piv2, v); }
        int cork = n - rk;
        if (cork >= cur) cur = cork; else if (flip >= 0) { a[flip] ^= 1; continue; }
        if (cork == 0) continue;
        cyclic++;
        int s; for (s = 1; s <= 3; s++) if (try_s(s, 0)) break;
        need[s <= 3 ? s : 4]++;
        if (s > 3) { printf("  unrepaired form (s > 3): "); for (int b = 0; b < nb; b++) printf("%d", a[b]); printf(" n = %d corank %d\n", n, cork); }
      }
    }
    printf("d=%d (hill climbing on the corank): cyclic forms collected %ld; minimal number of modified witnesses: 1: %ld, 2: %ld, 3: %ld, more than 3: %ld\n", d, cyclic, need[1], need[2], need[3], need[4]);
    return 0;
}
