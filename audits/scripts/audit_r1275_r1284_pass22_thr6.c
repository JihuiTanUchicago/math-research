/* Audit run 194 (pass 22 on STATUS_ROUTE_B_CLAUDE.md, rounds 1275 to 1284).
   Exact enumeration on n = 6 vertices (N = 15 pairs) for the edge-count threshold g = [|W| >= THETA] (F187, R339 (a)).
   For every graph W with g(W) = 0 and every vertex set K: the minimal repairs inside K (U inside K with
   g(W + E(U)) = 1 and no proper subset with that property) and the number of vertices of their union.
   Output: lines "w k u count" (w = |W|, k = |K|, u = |union|), then for deficit 1 the independent count of
   (W, K) by the number of vertices covered by absent pairs inside K ("C w k u count").
   Build: gcc -O2 -o /tmp/thr6 audit_r1275_r1284_pass22_thr6.c ; run: /tmp/thr6 8 */
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    int theta = argc > 1 ? atoi(argv[1]) : 8, n = 6, pid[6][6], N = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) pid[i][j] = pid[j][i] = N++;
    int EU[64];
    for (int U = 0; U < 64; U++) { EU[U] = 0;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if ((U >> i & 1) && (U >> j & 1)) EU[U] |= 1 << pid[i][j]; }
    static long cnt[16][7][7], cov[16][7][7];
    for (int W = 0; W < (1 << N); W++) {
        int w = __builtin_popcount(W); if (w >= theta) continue;
        int r = theta - w, A = ~W & ((1 << N) - 1);
        for (int K = 0; K < 64; K++) {
            int uni = 0;
            for (int U = K; U; U = (U - 1) & K) {
                if (__builtin_popcount(A & EU[U]) < r) continue;
                int minimal = 1;
                for (int x = 0; x < n && minimal; x++) if (U >> x & 1)
                    if (__builtin_popcount(A & EU[U & ~(1 << x)]) >= r) minimal = 0;
                if (minimal) uni |= U;
            }
            cnt[w][__builtin_popcount(K)][__builtin_popcount(uni)]++;
            if (r == 1) { int c = 0;
                for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++)
                    if ((K >> i & 1) && (K >> j & 1) && (A >> pid[i][j] & 1)) c |= (1 << i) | (1 << j);
                cov[w][__builtin_popcount(K)][__builtin_popcount(c)]++; }
        }
    }
    for (int w = 0; w < 16; w++) for (int k = 0; k < 7; k++) for (int u = 0; u < 7; u++) {
        if (cnt[w][k][u]) printf("%d %d %d %ld\n", w, k, u, cnt[w][k][u]);
        if (cov[w][k][u]) printf("C %d %d %d %ld\n", w, k, u, cov[w][k][u]); }
    return 0;
}
