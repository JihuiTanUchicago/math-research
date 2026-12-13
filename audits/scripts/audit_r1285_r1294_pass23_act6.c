/* Audit run 194 (pass 23 on STATUS_ROUTE_B_CLAUDE.md, rounds 1285 to 1294): exact activity counts for degree gates on
   n = 6 vertices (Lemma ACT (c), R347, and auditor Lemma ACT' of run 86).
   Gate (x, d) = [deg(x) >= d] is ACTIVE at (W, K) iff U -> [deg_{W + E(U)}(x) >= d] is not constant on subsets U of K.
   Activity is computed here from this definition (min over U = empty set, max over U = K is NOT assumed: all U are
   enumerated), for x in {0, 1, 2} and d in {2, 3, 4}.  Output lines: "tag w k count", tag = 9-bit mask of the gates
   (bit 3 x + (d - 2)) that are all active; only the masks listed in main are printed.
   Build: gcc -O2 -o act6 audit_r1285_r1294_pass23_act6.c */
#include <stdio.h>
int main(void) {
    int n = 6, N = 0, pid[6][6];
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) pid[i][j] = pid[j][i] = N++;
    int EU[64], row[6];
    for (int U = 0; U < 64; U++) { EU[U] = 0;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if ((U >> i & 1) && (U >> j & 1)) EU[U] |= 1 << pid[i][j]; }
    for (int x = 0; x < n; x++) { row[x] = 0; for (int y = 0; y < n; y++) if (y != x) row[x] |= 1 << pid[x][y]; }
    static long cnt[512][16][7];
    for (int W = 0; W < (1 << N); W++) for (int K = 0; K < 64; K++) {
        int act = 0;
        for (int x = 0; x < 3; x++) for (int d = 2; d <= 4; d++) {
            int seen0 = 0, seen1 = 0;
            for (int U = K; ; U = (U - 1) & K) {
                if (__builtin_popcount((W | EU[U]) & row[x]) >= d) seen1 = 1; else seen0 = 1;
                if (!U) break;
            }
            if (seen0 && seen1) act |= 1 << (3 * x + d - 2);
        }
        int w = __builtin_popcount(W), k = __builtin_popcount(K);
        for (int m = 1; m < 512; m++) if ((act & m) == m) cnt[m][w][k]++;
    }
    for (int m = 1; m < 512; m++) {
        int c = __builtin_popcount(m); if (c > 3) continue;
        for (int w = 0; w <= N; w++) for (int k = 0; k <= n; k++) if (cnt[m][w][k]) printf("%d %d %d %ld\n", m, w, k, cnt[m][w][k]);
    }
    return 0;
}
