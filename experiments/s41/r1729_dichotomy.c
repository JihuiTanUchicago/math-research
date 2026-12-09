/* Round 1729 (R769): test of the dichotomy C1519b (def = 0 or L = d); built from r1728_slack.c. Round 1728 (R768): structure of C1519 (1 + L + Q >= N_2, equivalently L - #rank1 >= #rank2 - Q).
   Exhaustive over all forms at d = 3, 4: joint distribution of the wedge deficiency def = #rank2 - Q and the row-space excess exc = L - #rank1,
   the slack exc - def, the number of forms with slack 0, and a check of the row-space lemma: for rank M_x = 2 the row space R_x satisfies
   dim(R_x cap x^perp) = 1 and R_x is spanned by the rows e_k + A_k x (k in supp x), which all have inner product 1 with x, together with the rows A_k x
   (k not in supp x), which are orthogonal to x. Usage: ./r1728 d */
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
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    static long viol[64][9][64]; long slack0 = 0, lemmaBad = 0, minSlack = 1000, forms = 0, nviol = 0, gapmin = 1000;
    for (unsigned long long f = 0; f < (1ULL << nb); f++) {
        for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
        unsigned long long pivL[64] = {0}, pivQ[64] = {0}; int L = 0, Q = 0, n1 = 0, n2 = 0;
        for (int x = 1; x < (1 << d); x++) {
            unsigned rows[8], basis[8]; matrix(x, rows);
            int r = basis_of(rows, d, basis);
            if (r > 2) continue;
            if (r == 1) n1++; else n2++;
            for (int i = 0; i < r; i++) L += insert(pivL, basis[i]);
            if (r == 2) {
                Q += insert(pivQ, wedge(basis[0], basis[1]));
                /* lemma: rows with k in supp(x) have odd inner product with x; others even; R_x cap x^perp has dim 1 */
                int perp = 0; unsigned cand[3] = {basis[0], basis[1], basis[0] ^ basis[1]};
                for (int c = 0; c < 3; c++) if (!(__builtin_popcount(cand[c] & x) & 1)) perp++;
                for (int k = 0; k < d; k++) { int ip = __builtin_popcount(rows[k] & x) & 1; if (ip != ((x >> k) & 1)) lemmaBad++; }
                if (perp != 1) lemmaBad++;
            }
        }
        int def = n2 - Q, exc = L - n1; forms++;
        int s = exc - def; if (s < minSlack) minSlack = s; if (s == 0) slack0++;
        if (def > 0 && L < d) { viol[def][L][n1]++; nviol++; if (nviol <= 2) { printf("  C1519b violation: form bits "); for (int b = 0; b < nb; b++) printf("%d", a[b]); printf(" (def %d, L %d, n1 %d, n2 %d, Q %d)\n", def, L, n1, n2, Q); } }
        if (def > 0 && def > d - L + (L - n1 - def) ) {}
        if (def > 0) { long g = (long)L - n1 - def; if (g < gapmin) gapmin = g; }
    }
    printf("d=%d forms %ld: min slack %ld; C1519b ('def = 0 or L = d') violations: %ld; min over def > 0 of (L - n1 - def) = %ld\n", d, forms, minSlack, nviol, gapmin);
    for (int i = 0; i < 64; i++) for (int j = 0; j < 9; j++) for (int q = 0; q < 64; q++) if (viol[i][j][q]) printf("  violations with def %d, L %d, n1 %d: %ld\n", i, j, q, viol[i][j][q]);
    return 0;
}
