/* Audit pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md section 14 (R044, tiles).
   Exhaustive decision, for given lambda and N = 2 + 3m, whether a tile exists:
   gamma != 0 and m triples t{lam-1,lam,lam+1} (type S), v{lam,1-lam,-lam} (type Z), t, v nonzero mod N,
   such that {0, gamma} and the triples partition Z_N.  Exact cover by depth-first search, always branching
   on the uncovered residue with the fewest admissible triples.  No solver.  Written without reading
   r374.py / r375.py.  gamma runs over ALL nonzero residues (no symmetry reduction).
   usage: ./a.out lambda Nmin Nmax     (N <= 127) */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
static int N, ntr; static u128 tr[400]; static char name[400][8];
static int el[400][3]; static long long nodes;
static int sol[64], nsol;
static int dfs(u128 cov, int depth){
    nodes++;
    if (cov == (((u128)1 << N) - 1)) { nsol = depth; return 1; }
    int best = -1, bc = 1000;
    for (int e = 0; e < N; e++) if (!((cov >> e) & 1)) {
        int c = 0;
        for (int i = 0; i < ntr; i++) if (((tr[i] >> e) & 1) && !(tr[i] & cov)) c++;
        if (c < bc) { bc = c; best = e; if (c == 0) return 0; }
    }
    for (int i = 0; i < ntr; i++) if (((tr[i] >> best) & 1) && !(tr[i] & cov)) {
        sol[depth] = i;
        if (dfs(cov | tr[i], depth + 1)) return 1;
    }
    return 0;
}
int main(int argc, char **argv){
    int lam = atoi(argv[1]), n0 = atoi(argv[2]), n1 = atoi(argv[3]);
    for (N = n0; N <= n1; N++) { if (N % 3 != 2) continue;
        ntr = 0;
        for (int ty = 0; ty < 2; ty++) for (int t = 1; t < N; t++) {
            int a[3];
            if (ty == 0) { a[0] = (lam - 1) * t; a[1] = lam * t; a[2] = (lam + 1) * t; }
            else { a[0] = lam * t; a[1] = (1 - lam) * t; a[2] = -lam * t; }
            for (int k = 0; k < 3; k++) a[k] = ((a[k] % N) + N) % N;
            if (!a[0] || !a[1] || !a[2] || a[0] == a[1] || a[0] == a[2] || a[1] == a[2]) continue;
            u128 m = ((u128)1 << a[0]) | ((u128)1 << a[1]) | ((u128)1 << a[2]);
            int dup = 0; for (int i = 0; i < ntr; i++) if (tr[i] == m) dup = 1;
            if (dup) continue;   /* same set of rows: irrelevant for existence */
            tr[ntr] = m; sprintf(name[ntr], "%c%d", ty ? 'Z' : 'S', t); ntr++;
        }
        int found = 0; nodes = 0; int g;
        for (g = 1; g < N && !found; g++) found = dfs((u128)1 | ((u128)1 << g), 0);
        printf("lambda %d N %d m %d distinct triples %d: %s, nodes %lld", lam, N, (N - 2) / 3, ntr,
               found ? "TILE" : "no tile (all gamma)", nodes);
        if (found) { printf(" gamma %d spokes", g - 1); for (int i = 0; i < nsol; i++) printf(" %s", name[sol[i]]); }
        printf("\n"); fflush(stdout);
    }
    return 0;
}
