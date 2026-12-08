/* Second AI audit, run 127: exhaustive test of C1459 (Section 448.2) for ALL 2^20 cubics on N = 6 coordinates.
   arank = -log2 E_h 2^(-rank M_h); arank^(q) = -log2 sum_S q^|S| (1-q)^(6-|S|) E_(h in F2^S) 2^(-rank M_h[S,S]).
   Checks arank^(q) >= kappa(q) arank, kappa(q) = log2(1/(1 - 21 q^3/32)) / log2(32/11), on a grid of q.
   gcc -O2 -o c1459 audit_c1459_exhaustive_n6.c -lm && ./c1459 */
#include <stdio.h>
#include <math.h>
#include <string.h>
#define N 6
static unsigned char rk[1 << 15][64];
static int pid[N][N];
static int rank6(unsigned *r, int n) { int k = 0; for (int i = 0; i < n; i++) { if (!r[i]) continue; k++; unsigned lb = r[i] & -r[i]; for (int j = i + 1; j < n; j++) if (r[j] & lb) r[j] ^= r[i]; } return k; }
int main(void) {
    int p = 0; for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) pid[i][j] = pid[j][i] = p++;
    for (int code = 0; code < 1 << 15; code++) for (int S = 0; S < 64; S++) {
        unsigned r[N]; int n = 0;
        for (int i = 0; i < N; i++) if (S >> i & 1) { unsigned v = 0; for (int j = 0; j < N; j++) if (j != i && (S >> j & 1) && (code >> pid[i][j] & 1)) v |= 1u << j; r[n++] = v; }
        rk[code][S] = rank6(r, n);
    }
    /* monomial t = {a<b<c}: contributes pair (b,c) to Q_a, (a,c) to Q_b, (a,b) to Q_c */
    int mq[20][N]; int t = 0;
    for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++) {
        memset(mq[t], 0, sizeof mq[t]); mq[t][a] = 1 << pid[b][c]; mq[t][b] = 1 << pid[a][c]; mq[t][c] = 1 << pid[a][b]; t++; }
    double qs[] = {0.05, 0.1, 0.2, 2 * exp(-2.0), 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99}; int nq = sizeof qs / sizeof *qs;
    double kap[32], mn[32]; long viol[32], tight[32]; int arg[32];
    for (int i = 0; i < nq; i++) { kap[i] = log2(1 / (1 - 21 * pow(qs[i], 3) / 32)) / log2(32.0 / 11); mn[i] = 1e9; viol[i] = tight[i] = 0; arg[i] = 0; }
    int pc[64]; for (int i = 0; i < 64; i++) pc[i] = __builtin_popcount(i);
    double p2[8]; for (int i = 0; i < 8; i++) p2[i] = ldexp(1.0, -i);
    double minar = 1e9;
    for (int cub = 1; cub < 1 << 20; cub++) {
        int Q[N] = {0}, M[64];
        for (int m = 0; m < 20; m++) if (cub >> m & 1) for (int g = 0; g < N; g++) Q[g] ^= mq[m][g];
        M[0] = 0; for (int h = 1; h < 64; h++) { int lb = __builtin_ctz(h); M[h] = M[h & (h - 1)] ^ Q[lb]; }
        double W[N + 1] = {0}, full = 0;
        for (int S = 0; S < 64; S++) {
            double s = 0;
            for (int h = S;; h = (h - 1) & S) { s += p2[rk[M[h]][S]]; if (!h) break; }
            s *= p2[pc[S]]; W[pc[S]] += s; if (S == 63) full = s;
        }
        double ar = -log2(full); if (ar < minar) minar = ar;
        for (int i = 0; i < nq; i++) {
            double q = qs[i], e = 0; for (int s = 0; s <= N; s++) e += pow(q, s) * pow(1 - q, N - s) * W[s];
            double ratio = -log2(e) / ar;
            if (ratio < kap[i] - 1e-9) viol[i]++;
            if (ratio < kap[i] + 1e-9) tight[i]++;
            if (ratio < mn[i]) { mn[i] = ratio; arg[i] = cub; }
        }
    }
    printf("all %d nonzero cubics on 6 coordinates; minimum arank %.4f (a1 = %.4f)\n", (1 << 20) - 1, minar, log2(32.0 / 11));
    printf("   q      kappa(q)   min ratio  violations  cubics with equality  monomials of one minimizer\n");
    for (int i = 0; i < nq; i++) printf("%.4f  %.6f  %.6f  %8ld  %8ld  %d\n", qs[i], kap[i], mn[i], viol[i], tight[i], __builtin_popcount(arg[i]));
    return 0;
}
