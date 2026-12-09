/* Round 1729 (R769): hill climbing at d = 5, 6 for a violation of C1519b (def = #rank2 - Q > 0 while L < d).
   Objective (minimized): L if def > 0, else d + 1 + (d - n2) (pushes towards forms with many rank-2 fibres). Reports violations of C1519b and C1519.
   Usage: ./r1729hc d restarts steps seed */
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
static int basis_of(unsigned *rows, int n, unsigned *basis) {
    unsigned w[16]; for (int i = 0; i < n; i++) w[i] = rows[i]; int r = 0;
    for (int c = 0; c < d && r < n; c++) {
        int p = -1; for (int i = r; i < n; i++) if ((w[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue; unsigned t = w[p]; w[p] = w[r]; w[r] = t;
        for (int i = 0; i < n; i++) if (i != r && ((w[i] >> c) & 1)) w[i] ^= w[r]; r++;
    }
    for (int i = 0; i < r; i++) basis[i] = w[i]; return r;
}
static int insert(unsigned long long *piv, unsigned long long v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static unsigned long long wedge(unsigned u, unsigned v) {
    unsigned long long w = 0; int idx = 0;
    for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { if ((((u >> i) & (v >> j)) ^ ((u >> j) & (v >> i))) & 1) w |= 1ULL << idx; idx++; }
    return w;
}
static long violB = 0, viol19 = 0, evals = 0, withDef = 0;
static int score(void) {
    unsigned long long pivL[64] = {0}, pivQ[64] = {0}; int L = 0, Q = 0, n1 = 0, n2 = 0;
    for (int x = 1; x < (1 << d); x++) {
        unsigned rows[8], basis[8]; matrix(x, rows); int r = basis_of(rows, d, basis);
        if (r > 2) continue; if (r == 1) n1++; else n2++;
        for (int i = 0; i < r; i++) L += insert(pivL, basis[i]);
        if (r == 2) Q += insert(pivQ, wedge(basis[0], basis[1]));
    }
    int def = n2 - Q; evals++;
    if (def > 0) { withDef++; if (L < d) violB++; if (L - n1 < def) viol19++; return L; }
    return d + 1 + (d - n2 > 0 ? d - n2 : 0);
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); int restarts = atoi(argv[2]); long steps = atol(argv[3]); rs ^= (unsigned long long)atol(argv[4]) * 2654435761ULL; nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    int best = 1000;
    for (int run = 0; run < restarts; run++) {
        int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
        for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
        int s = score();
        for (long st = 0; st < steps; st++) { int b = rnd() % nb; a[b] ^= 1; int s2 = score(); if (s2 <= s) s = s2; else a[b] ^= 1; }
        if (s < best) best = s;
    }
    printf("d=%d: %ld forms evaluated, %ld with def > 0; C1519b violations (def > 0, L < d): %ld; C1519 violations: %ld; best objective %d\n", d, evals, withDef, violB, viol19, best);
    return 0;
}
