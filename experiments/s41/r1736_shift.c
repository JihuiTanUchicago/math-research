/* Round 1736 (R776): which shift repairs (target 0, x + p, p for a predecessor p on a shortest cycle); built from r1735_rule.c. Round 1735 (R775): structure of cyclic forms and candidate single-modification repair rules for C1521.
   Arc x -> y (x != y in R_2) iff B(x,y) = M_x y = x. For each cyclic form (N singular): shortest directed cycle length, ranks on it, and which single
   modifications (fibre i, shift c in im M_x \ {0}, target x + c) make N invertible. Rules tested:
   A: some fibre on some directed cycle, some shift; B: some rank-2 fibre on a shortest cycle, some shift;
   C: a rank-2 fibre x on a shortest cycle with successor y, shift c with x + c in im M_y and c not in {0, x} (rule proposed in the task);
   D: any rank-1 fibre (shift c = x, target 0). Usage: ./r1735 d E | ./r1735 d H restarts steps maxcollect seed */
#include <stdio.h>
#include <stdlib.h>
static int d, nb; static int bk[256], bi[256], bj[256]; static unsigned char a[256];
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
static int n, R[64], rk[64], nimg[64]; static unsigned rowsR[64][8], img[64][4], target[64];
static unsigned char adj[64][64];
static int invertible(void) {
    unsigned long long piv[64] = {0};
    for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == target[i]) v |= 1ULL << j; if (!insert(piv, v)) return 0; }
    return 1;
}
static int inImg(int i, unsigned w) { for (int q = 0; q < nimg[i]; q++) if (img[i][q] == w) return 1; return 0; }
static long predNotInImg = 0, cyc = 0, anyRep = 0, rA = 0, rB = 0, rC = 0, rD = 0, lenHist[16];
static void build(void) {
    n = 0;
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows);
        unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
        if (r > 2) continue;
        for (int i = 0; i < d; i++) rowsR[n][i] = rows[i];
        nimg[n] = 0; for (unsigned z = 0; z < (1u << d) && nimg[n] < 4; z++) { unsigned w = apply(rows, z); if (!inImg(n, w)) img[n][nimg[n]++] = w; }
        R[n] = x; rk[n] = r; target[n] = x; n++;
    }
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) adj[i][j] = (i != j) && apply(rowsR[i], R[j]) == (unsigned)R[i];
}
static void analyse(void) {
    cyc++;
    /* shortest cycle through each vertex by BFS */
    int best = 99, onCycle[64] = {0}, onShort[64] = {0}, succ[64];
    int distv[64];
    for (int s = 0; s < n; s++) {
        int dist[64], par[64]; for (int i = 0; i < n; i++) dist[i] = -1; dist[s] = 0; int q[64], h = 0, t = 0; q[t++] = s; int found = -1;
        while (h < t && found < 0) { int u = q[h++]; for (int v = 0; v < n; v++) if (adj[u][v]) { if (v == s) { found = dist[u] + 1; par[s] = u; break; } if (dist[v] < 0) { dist[v] = dist[u] + 1; par[v] = u; q[t++] = v; } } }
        distv[s] = found; if (found > 0) { onCycle[s] = 1; if (found < best) best = found; }
    }
    for (int s = 0; s < n; s++) if (distv[s] == best) { onShort[s] = 1; for (int v = 0; v < n; v++) if (adj[s][v]) { succ[s] = v; } }
    if (best < 16) lenHist[best]++;
    int any = 0, A = 0, B = 0, C = 0, D = 0;
    for (int i = 0; i < n; i++) for (int q = 0; q < nimg[i]; q++) {
        unsigned c = img[i][q]; if (!c) continue;
        unsigned old = target[i]; target[i] = R[i] ^ c; int ok = invertible(); target[i] = old;
        if (!ok) continue;
        any = 1;
        if (rk[i] == 1) D = 1;
        if (onShort[i] && rk[i] == 2) {
            if (c == (unsigned)R[i]) A = 1;                       /* target 0 */
            for (int p = 0; p < n; p++) if (adj[p][i] && onShort[p]) {  /* predecessor p -> x on a shortest cycle */
                if (c == (unsigned)R[p]) B = 1;                  /* target x + p */
                if (c == ((unsigned)R[p] ^ (unsigned)R[i])) C = 1;  /* target p */
            }
        }
    }
    for (int i = 0; i < n; i++) for (int p = 0; p < n; p++) if (adj[p][i] && !inImg(i, R[p])) predNotInImg++;
    anyRep += any; rA += A; rB += B; rC += C; rD += D;
}
int main(int argc, char **argv) {
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    if (argv[2][0] == 'E') {
        for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; build(); if (!invertible()) analyse(); }
    } else {
        int restarts = atoi(argv[3]); long steps = atol(argv[4]); int maxc = atoi(argv[5]); st ^= (unsigned long long)atol(argv[6]) * 2654435761ULL;
        for (int run = 0; run < restarts && cyc < maxc; run++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (rnd() % 100) < (unsigned long long)dens;
            int cur = -1;
            for (long s = 0; s <= steps && cyc < maxc; s++) {
                int flip = -1; if (s) { flip = rnd() % nb; a[flip] ^= 1; }
                build(); unsigned long long piv[64] = {0}; int r2 = 0;
                for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == target[i]) v |= 1ULL << j; r2 += insert(piv, v); }
                int cork = n - r2; if (cork >= cur) cur = cork; else if (flip >= 0) { a[flip] ^= 1; continue; }
                if (cork > 0) analyse();
            }
        }
    }
    printf("d=%d cyclic forms %ld: single repair exists %ld; rule T0 (target 0) %ld; rule Txp (target x + p) %ld; rule Tp (target p) %ld; rank-1 repair %ld; predecessor not in image (must be 0) %ld\n  shortest cycle lengths:", d, cyc, anyRep, rA, rB, rC, rD, predNotInImg);
    for (int i = 0; i < 16; i++) if (lenHist[i]) printf(" %d:%ld", i, lenHist[i]); printf("\n");
    return 0;
}
