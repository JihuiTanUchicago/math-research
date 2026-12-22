/* Audit run 358 (second AI audit), pass 2 of rounds 1310 to 1319 (Lemma CUM, R363).
   Exact joint histogram (number of edges, number of triangles) over all graphs on m vertices, by a Gray code.
   Usage: ./trihist m   (m <= 8; m = 8 visits 2^28 graphs).  Output lines: edges triangles count */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    int m = argc > 1 ? atoi(argv[1]) : 6;
    int ne = m * (m - 1) / 2, eu[32], ev[32], k = 0;
    for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) { eu[k] = u; ev[k] = v; k++; }
    int nt = m * (m - 1) * (m - 2) / 6;
    unsigned long long *h = calloc((size_t)(ne + 1) * (nt + 1), sizeof *h);
    unsigned adj[8]; memset(adj, 0, sizeof adj);
    int E = 0, T = 0;
    h[0]++;
    unsigned long long total = 1ULL << ne;
    for (unsigned long long i = 1; i < total; i++) {
        int b = __builtin_ctzll(i);
        int u = eu[b], v = ev[b];
        int c = __builtin_popcount(adj[u] & adj[v]);
        if (adj[u] >> v & 1) { adj[u] ^= 1u << v; adj[v] ^= 1u << u; E--; T -= c; }
        else { adj[u] ^= 1u << v; adj[v] ^= 1u << u; E++; T += c; }
        h[(size_t)E * (nt + 1) + T]++;
    }
    for (int e = 0; e <= ne; e++) for (int t = 0; t <= nt; t++)
        if (h[(size_t)e * (nt + 1) + t]) printf("%d %d %llu\n", e, t, h[(size_t)e * (nt + 1) + t]);
    return 0;
}
