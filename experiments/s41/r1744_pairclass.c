/* Round 1744 (R784): classification of repairing pairs for the two-repair forms at d = 4 (t = 2); built from r1743_kernelsym.c.
   For a form with singular evaluation matrix N (cyclic arc graph) needing exactly s = 2 modifications, enumerate ALL repairing pairs
   (fibres i < j, targets T_i in x_i + im M_{x_i} minus x_i, same for j) with invertible modified matrix.
   Target types: Z (target 0, kernel indicator), P (target y in R_t with arc y -> x, i.e. M_y x = y: a predecessor), O (other).
   Cycle relation: g = length of a shortest directed cycle of the arc graph on R_t (arc x -> y iff y != x and M_x y = x);
   C = the two fibres lie on a common shortest cycle, N = not.
   Usage: ./r1744 d */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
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
static int arc[64][64];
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
static int idx(unsigned y) { for (int k = 0; k < n; k++) if ((unsigned)R[k] == y) return k; return -1; }
static int ttype(int i, unsigned T) { if (T == 0) return 0; int k = idx(T); if (k >= 0 && arc[k][i]) return 1; return 2; }
/* shortest cycle length and common-cycle relation (lengths up to 6 searched) */
static int g; static unsigned char oncyc[64][64];
static int path[8];
static void dfs(int start, int cur, int len) {
    if (len == g) { if (arc[cur][start]) { for (int p = 0; p < g; p++) for (int q = 0; q < g; q++) oncyc[path[p]][path[q]] = 1; } return; }
    for (int v = 0; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (path[p] == v) used = 1; if (used) continue; path[len] = v; dfs(start, v, len + 1); }
}
static int hascyc(int start, int cur, int len, int L) {
    if (len == L) return arc[cur][start];
    for (int v = 0; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (path[p] == v) used = 1; if (used) continue; path[len] = v; if (hascyc(start, v, len + 1, L)) return 1; }
    return 0;
}
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: ./r1744 d\n"); return 1; }
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    long two = 0, gcount[8] = {0}, memb[3] = {0}, cycNodes[64] = {0}, ncyc[64] = {0};
    long pairCnt[3][3][2]; memset(pairCnt, 0, sizeof pairCnt);
    long formHas[3][3][2]; memset(formHas, 0, sizeof formHas);
    long formOnlyN = 0, formHasC = 0, formNoP = 0, formAllP = 0, minPairs = 1 << 30, maxPairs = 0;
    for (unsigned long long f = 0; f < (1ULL << nb); f++) {
        for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
        n = 0;
        for (int x = 0; x < (1 << d); x++) {
            unsigned rows[8]; matrix(x, rows);
            unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
            if (r > 2) continue;
            for (int i = 0; i < d; i++) rowsR[n][i] = rows[i];
            nimg[n] = 0; for (unsigned z = 0; z < (1u << d) && nimg[n] < 4; z++) { unsigned w = apply(rows, z); int seen = 0; for (int q = 0; q < nimg[n]; q++) if (img[n][q] == w) seen = 1; if (!seen) img[n][nimg[n]++] = w; }
            for (int q = 0; q < nimg[n]; q++) if (img[n][q] == 0) { unsigned t = img[n][0]; img[n][0] = 0; img[n][q] = t; }
            R[n] = x; target[n] = x; n++;
        }
        if (invertible()) continue;
        if (try_s(1, 0)) continue;
        if (!try_s(2, 0)) continue;
        two++;
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && apply(rowsR[i], R[j]) == (unsigned)R[i];
        g = 0; for (int L = 2; L <= 6 && !g; L++) for (int s0 = 0; s0 < n && !g; s0++) { path[0] = s0; if (hascyc(s0, s0, 1, L)) g = L; }
        gcount[g]++;
        memset(oncyc, 0, sizeof oncyc);
        if (g) for (int s0 = 0; s0 < n; s0++) { path[0] = s0; dfs(s0, s0, 1); }
        { int cyc = 0; for (int i = 0; i < n; i++) cyc += oncyc[i][i]; cycNodes[cyc < 63 ? cyc : 63]++; }
        { long nc = 0; if (g == 3) for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) for (int k = 0; k < n; k++) if (i < j && i < k && arc[i][j] && arc[j][k] && arc[k][i]) nc++; ncyc[nc < 63 ? nc : 63]++; }
        int has[3][3][2]; memset(has, 0, sizeof has); long np = 0; int anyP = 0, allP = 1;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++)
            for (int qi = 1; qi < nimg[i]; qi++) for (int qj = 1; qj < nimg[j]; qj++) {
                unsigned Ti = R[i] ^ img[i][qi], Tj = R[j] ^ img[j][qj];
                target[i] = Ti; target[j] = Tj;
                int ok = invertible();
                target[i] = R[i]; target[j] = R[j];
                if (!ok) continue;
                int a1 = ttype(i, Ti), a2 = ttype(j, Tj); if (a1 > a2) { int t = a1; a1 = a2; a2 = t; }
                int c = oncyc[i][j] ? 0 : 1;
                pairCnt[a1][a2][c]++; has[a1][a2][c] = 1; np++;
                memb[oncyc[i][i] + oncyc[j][j]]++;
                if (a1 == 1 || a2 == 1) anyP = 1; else allP = 0;
            }
        for (int u = 0; u < 3; u++) for (int v = 0; v < 3; v++) for (int c = 0; c < 2; c++) formHas[u][v][c] += has[u][v][c];
        int hc = 0; for (int u = 0; u < 3; u++) for (int v = 0; v < 3; v++) hc |= has[u][v][0];
        if (hc) formHasC++; else formOnlyN++;
        if (!anyP) formNoP++;
        if (allP) formAllP++;
        if (np < minPairs) minPairs = np; if (np > maxPairs) maxPairs = np;
    }
    const char *nm = "ZPO";
    printf("d=%d two-repair forms: %ld\n", d, two);
    for (int L = 0; L < 8; L++) if (gcount[L]) printf("shortest cycle length %d: %ld forms\n", L, gcount[L]);
    printf("type  rel  pairs  forms_with\n");
    for (int u = 0; u < 3; u++) for (int v = u; v < 3; v++) for (int c = 0; c < 2; c++) if (pairCnt[u][v][c] || formHas[u][v][c])
        printf("%c%c    %c    %ld  %ld\n", nm[u], nm[v], c ? 'N' : 'C', pairCnt[u][v][c], formHas[u][v][c]);
    printf("forms with a repairing pair on a common shortest cycle: %ld; only off-cycle pairs: %ld\n", formHasC, formOnlyN);
    printf("forms with no repairing pair containing a P target: %ld; forms where every repairing pair has a P target: %ld\n", formNoP, formAllP);
    printf("repairing pairs per form: min %ld max %ld\n", minPairs, maxPairs);
    printf("repairing pairs by number of fibres on some shortest cycle: none %ld one %ld both %ld\n", memb[0], memb[1], memb[2]);
    for (int k = 0; k < 64; k++) if (cycNodes[k]) printf("forms with %d nodes on shortest cycles: %ld\n", k, cycNodes[k]);
    for (int k = 0; k < 64; k++) if (ncyc[k]) printf("forms with %d directed 3-cycles: %ld\n", k, ncyc[k]);
    printf("R_t size of last form: %d\n", n);
    return 0;
}
