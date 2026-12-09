/* Round 1732 (R772): the directed graph G on R_2 with arcs x -> y (x != y) when B(x,y) = x, and the evaluation matrix N = ([B(x,y) = x])_{x,y in R_2}.
   N has unit diagonal (B(x,x) = x); x -> y and y -> x cannot both hold (B(x,y) = B(y,x) would equal x and y). If G is acyclic, N is unitriangular
   in a topological order and hence invertible, giving C1500 at t = 2 by R755. Counts: forms with a directed cycle, forms with N singular, and
   whether every singular N comes with a cycle. Usage: ./r1732 d E | ./r1732 d H restarts steps seed */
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
static unsigned apply(unsigned rows[], unsigned z) { unsigned out = 0; for (int k = 0; k < d; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int insert(unsigned long long *piv, unsigned long long v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int rankrows(unsigned *r0) { unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, r0[i]); return r; }
static long forms = 0, cyc = 0, sing = 0, singNoCyc = 0, mutual = 0;
static void one(void) {
    unsigned rows[128][8]; int R[128], n = 0;
    for (int x = 0; x < (1 << d); x++) { matrix(x, rows[x]); unsigned cp[8]; for (int i = 0; i < d; i++) cp[i] = rows[x][i]; if (rankrows(cp) <= 2) R[n++] = x; }
    static unsigned char adj[128][128];
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) adj[i][j] = (apply(rows[R[i]], R[j]) == (unsigned)R[i]);
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (adj[i][j] && adj[j][i]) mutual++;
    /* cycle detection by repeated removal of sinks (Kahn on out-degree) */
    int alive[128], outdeg[128], left = n; for (int i = 0; i < n; i++) { alive[i] = 1; outdeg[i] = 0; for (int j = 0; j < n; j++) if (j != i && adj[i][j]) outdeg[i]++; }
    int changed = 1; while (changed) { changed = 0; for (int i = 0; i < n; i++) if (alive[i] && outdeg[i] == 0) { alive[i] = 0; left--; changed = 1; for (int j = 0; j < n; j++) if (alive[j] && j != i && adj[j][i]) outdeg[j]--; } }
    int hasCycle = left > 0;
    /* rank of N over F2 (rows as bit vectors, n <= 64 here since N_2 <= 1 + d + C(d,2) <= 29 for d <= 7) */
    unsigned long long piv[64] = {0}; int rk = 0;
    for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (adj[i][j] || i == j) v |= 1ULL << j; rk += insert(piv, v); }
    int singular = rk < n;
    forms++; if (hasCycle) cyc++; if (singular) sing++; if (singular && !hasCycle) singNoCyc++;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    if (argv[2][0] == 'E') { for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; one(); } }
    else { int restarts = atoi(argv[3]); long steps = atol(argv[4]); rs ^= (unsigned long long)atol(argv[5]) * 2654435761ULL;
        for (int run = 0; run < restarts; run++) { int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            for (long st = 0; st < steps; st++) { a[rnd() % nb] ^= 1; one(); } } }
    printf("d=%d forms %ld: G has a directed cycle in %ld; N singular in %ld; singular without cycle (must be 0) %ld; mutual arcs (must be 0) %ld\n", d, forms, cyc, sing, singNoCyc, mutual);
    return 0;
}
