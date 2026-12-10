/* Round 1761 (R801): test of C1528 (inheritance of singularity). A normal form is a coefficient array coef[k][i][j] (i < j) with
   B(e_i, e_j) = sum_k coef[k][i][j] e_k, B(e_i, e_i) = e_i; M_x z = B(x, z); R_2 = {x : rank M_x <= 2}; N = ([M_x y = x])_(x, y in R_2).
   For a singular form and a coordinate r: zero(r) = same dimension with every coefficient touching r set to 0; del(r) = the (d-1)-dimensional form on the other coordinates.
   C1528: some r has zero(r) singular (resp. del(r) singular).
   Modes: ./r1761 d E                      exhaustive (d <= 4)
          ./r1761 d H restarts steps max seed   hill climbing on the corank (distinct singular forms)
          ./r1761 d R samples dens seed   uniform random forms with coefficient density dens percent
          ./r1761 6 W max5 seed lifts dens5 flips  lift singular d = 5 forms, then walk over all coefficients staying singular */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char Coef[8][8][8];
static int insert(unsigned long long *piv, unsigned long long v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static unsigned applyR(unsigned rows[], int D, unsigned z) { unsigned out = 0; for (int k = 0; k < D; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int corank(int D, Coef c) {
    static unsigned rowsR[64][8]; static int R[64]; int n = 0;
    for (int x = 0; x < (1 << D); x++) {
        unsigned rows[8]; for (int k = 0; k < D; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
        for (int k = 0; k < D; k++) for (int i = 0; i < D; i++) for (int j = i + 1; j < D; j++) if (c[k][i][j]) {
            if ((x >> i) & 1) rows[k] ^= 1u << j;
            if ((x >> j) & 1) rows[k] ^= 1u << i;
        }
        unsigned long long piv[64] = {0}; int r = 0; for (int k = 0; k < D; k++) r += insert(piv, rows[k]);
        if (r > 2) continue;
        memcpy(rowsR[n], rows, sizeof rows); R[n] = x; n++;
    }
    unsigned long long piv[64] = {0}; int rk = 0;
    for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (applyR(rowsR[i], D, R[j]) == (unsigned)R[i]) v |= 1ULL << j; rk += insert(piv, v); }
    return n - rk;
}
static void zeroed(int D, Coef c, int r, Coef out) { memcpy(out, c, sizeof(Coef)); for (int k = 0; k < D; k++) for (int i = 0; i < D; i++) for (int j = i + 1; j < D; j++) if (k == r || i == r || j == r) out[k][i][j] = 0; }
static void deleted(int D, Coef c, int r, Coef out) {
    memset(out, 0, sizeof(Coef)); int map[8], m = 0; for (int t = 0; t < D; t++) map[t] = (t == r) ? -1 : m++;
    for (int k = 0; k < D; k++) for (int i = 0; i < D; i++) for (int j = i + 1; j < D; j++) if (c[k][i][j] && k != r && i != r && j != r) out[map[k]][map[i]][map[j]] = 1;
}
static long T = 0, sing = 0, inhZ = 0, inhD = 0, agreeSing = 0, agreeCork = 0, pairs = 0, nativeZ = 0, nativeD = 0;
static void test(int D, Coef c) {
    T++; int ck = corank(D, c); if (!ck) return; sing++;
    int anyZ = 0, anyD = 0;
    for (int r = 0; r < D; r++) {
        Coef z, dl; zeroed(D, c, r, z); deleted(D, c, r, dl);
        int cz = corank(D, z), cd = corank(D - 1, dl);
        pairs++; if ((cz > 0) == (cd > 0)) agreeSing++; if (cz == cd) agreeCork++;
        if (cz) anyZ = 1; if (cd) anyD = 1;
    }
    inhZ += anyZ; inhD += anyD; if (!anyZ) nativeZ++; if (!anyD) nativeD++;
    if (!anyD && nativeD <= 5) { printf("  native form (deletion test):"); for (int k = 0; k < D; k++) for (int i = 0; i < D; i++) for (int j = i + 1; j < D; j++) if (c[k][i][j]) printf(" %d:%d%d", k, i, j); printf("  corank %d\n", ck); }
}
static unsigned long long st;
#define RND() (st ^= st << 13, st ^= st >> 7, st ^= st << 17, st)
static int nb, bk[256], bi[256], bj[256];
static void setD(int D) { nb = 0; for (int k = 0; k < D; k++) for (int i = 0; i < D; i++) for (int j = i + 1; j < D; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; } }
static unsigned long long keyOf(Coef c) { unsigned long long h = 1469598103934665603ULL; for (int b = 0; b < nb; b++) h = (h ^ (unsigned long long)(c[bk[b]][bi[b]][bj[b]] + 2 * b + 1)) * 1099511628211ULL; return h; }
static unsigned long long seen[400000]; static int nseen = 0;
static int isnew(Coef c) { unsigned long long k = keyOf(c); for (int q = 0; q < nseen; q++) if (seen[q] == k) return 0; if (nseen < 400000) seen[nseen++] = k; return 1; }
static Coef store[4000]; static int nstore = 0;
static void climb(int D, int restarts, long steps, int maxc, int keep) {
    Coef c;
    for (int run = 0; run < restarts && nstore < maxc && (keep || (int)sing < maxc); run++) {
        int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
        memset(c, 0, sizeof c); for (int b = 0; b < nb; b++) c[bk[b]][bi[b]][bj[b]] = (RND() % 100) < (unsigned long long)dens;
        int cur = -1;
        for (long s = 0; s <= steps; s++) {
            int fl = -1; if (s) { fl = RND() % nb; c[bk[fl]][bi[fl]][bj[fl]] ^= 1; }
            int ck = corank(D, c);
            if (ck >= cur) cur = ck; else if (fl >= 0) { c[bk[fl]][bi[fl]][bj[fl]] ^= 1; continue; }
            if (!ck || !isnew(c)) continue;
            if (keep) { memcpy(store[nstore++], c, sizeof c); if (nstore >= maxc) return; }
            else { test(D, c); if ((int)sing >= maxc) return; }
        }
    }
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    int D = atoi(argv[1]); char mode = argv[2][0]; setD(D); Coef c;
    if (mode == 'E') { for (unsigned long long f = 0; f < (1ULL << nb); f++) { memset(c, 0, sizeof c); for (int b = 0; b < nb; b++) c[bk[b]][bi[b]][bj[b]] = (f >> b) & 1; test(D, c); } }
    else if (mode == 'H') { st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL; climb(D, atoi(argv[3]), atol(argv[4]), atoi(argv[5]), 0); }
    else if (mode == 'R') { long S = atol(argv[3]); int dens = atoi(argv[4]); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[5]) * 2654435761ULL;
        for (long t = 0; t < S; t++) { memset(c, 0, sizeof c); for (int b = 0; b < nb; b++) c[bk[b]][bi[b]][bj[b]] = (RND() % 100) < (unsigned long long)dens; test(D, c); } }
    else if (mode == 'W') {
        int max5 = atoi(argv[3]); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[4]) * 2654435761ULL; int lifts = atoi(argv[5]), dens = atoi(argv[6]); long flips = atol(argv[7]);
        setD(5); climb(5, 100000, 2000, max5, 1); fprintf(stderr, "collected %d singular d = 5 forms\n", nstore);
        setD(D); nseen = 0;
        for (int t = 0; t < nstore; t++) for (int l = 0; l < lifts; l++) {
            memcpy(c, store[t], sizeof c);
            for (int b = 0; b < nb; b++) if (bk[b] >= 5 || bj[b] >= 5) c[bk[b]][bi[b]][bj[b]] = (RND() % 100) < (unsigned long long)dens;
            if (!corank(D, c)) continue;
            for (long s = 0; s < flips; s++) { int fl = RND() % nb; c[bk[fl]][bi[fl]][bj[fl]] ^= 1; if (!corank(D, c)) { c[bk[fl]][bi[fl]][bj[fl]] ^= 1; continue; } if (s % 10 == 9 && isnew(c)) test(D, c); }
        }
    }
    printf("d=%d mode %c: forms tested %ld, singular %ld; inherited via zeroing %ld, via deletion %ld; native (zeroing) %ld, native (deletion) %ld; zeroing vs deletion over %ld (form, r) pairs: same singularity %ld, same corank %ld\n",
           D, mode, T, sing, inhZ, inhD, nativeZ, nativeD, pairs, agreeSing, agreeCork);
    return 0;
}
