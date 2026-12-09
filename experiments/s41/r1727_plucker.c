/* Round 1727 (R767): structure of the span in C1516b at t = 2.
   For rank-2 x the functions h(M_x z) are spanned by 1, u.z, v.z, (u.z)(v.z) with {u, v} a basis of the row space of M_x
   (l . M_x z = (M_x^T l) . z). Modulo degree <= 1 the quadratic (u.z)(v.z) is determined by the wedge u ^ v (Pluecker vector in C(d,2) bits).
   So dim span = 1 + L + Q with L = dim(sum of row spaces over x in R_2) and Q = dim span{u_x ^ v_x : rank M_x = 2}.
   Reports, over all forms (d = 4) or hill-climbed forms (d = 5, 6): (i) whether M_x is a symmetric matrix (claim in the task), (ii) failures of
   1 + L + Q >= N_2 (C1516b at t = 2), (iii) failures of Pluecker independence Q = #rank-2, (iv) failures of L >= #rank-1 + #rank-2 slack.
   Usage: ./r1727 d E | ./r1727 d H restarts steps seed */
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
static int reduce_basis(unsigned *rows, int n, unsigned *basis) { /* row-echelon basis of the row space; returns rank */
    unsigned w[8]; for (int i = 0; i < n; i++) w[i] = rows[i]; int r = 0;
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
    for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { int c = (((u >> i) & 1) & ((v >> j) & 1)) ^ (((u >> j) & 1) & ((v >> i) & 1)); if (c) w |= 1ULL << idx; idx++; }
    return w;
}
static long forms = 0, asym = 0, failTotal = 0, failPl = 0, failLin = 0;
static int lastSlack;
static void one(void) {
    unsigned long long pivL[64] = {0}, pivQ[64] = {0}; int L = 0, Q = 0, n1 = 0, n2 = 0, N2 = 1, sym = 1;
    for (int x = 1; x < (1 << d); x++) {
        unsigned rows[8], basis[8]; matrix(x, rows);
        for (int i = 0; i < d; i++) for (int j = 0; j < d; j++) if (((rows[i] >> j) & 1) != ((rows[j] >> i) & 1)) sym = 0;
        int r = reduce_basis(rows, d, basis);
        if (r > 2) continue;
        N2++; if (r == 1) n1++; else n2++;
        for (int i = 0; i < r; i++) L += insert(pivL, basis[i]);
        if (r == 2) Q += insert(pivQ, wedge(basis[0], basis[1]));
    }
    forms++; if (!sym) asym++;
    if (1 + L + Q < N2) failTotal++;
    if (Q < n2) failPl++;
    if (L < n1) failLin++;
    lastSlack = 1 + L + Q - N2;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    if (argv[2][0] == 'E') {
        for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; one(); }
    } else {
        int restarts = atoi(argv[3]); long steps = atol(argv[4]); rs ^= (unsigned long long)atol(argv[5]) * 2654435761ULL;
        for (int run = 0; run < restarts; run++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            one(); int s = lastSlack;
            for (long st = 0; st < steps; st++) { int b = rnd() % nb; a[b] ^= 1; one(); if (lastSlack <= s) s = lastSlack; else a[b] ^= 1; }
        }
    }
    printf("d=%d forms evaluated %ld: M_x non-symmetric in %ld forms; failures of 1 + L + Q >= N_2: %ld; Pluecker dependent (Q < #rank2): %ld; L < #rank1: %ld\n",
           d, forms, asym, failTotal, failPl, failLin);
    return 0;
}
