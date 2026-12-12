/* Audit run 180 (second AI audit): C version of pattern_search() of audit_subrank_paper_appC.py (same method:
   local solutions of one two-cell group under (Z)(D)(O) with i_p = p, equality of supports at shared values,
   arc consistency + backtracking; no SAT solver). Used for the full d = 6 census.
   Build: gcc -O2 -o appC_search audit_subrank_paper_appC_search.c
   Usage: appC_search D strong|literal < file   (one support per line: b0 c0 b1 c1 ... for the 2D cells; cells
   2p, 2p+1 form group p). Prints 'SAT <line>' with the supports found, and a final count line. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#define MAXD 6
#define MAXL 4096
#ifndef BRMIN
#define BRMIN 0
#endif
static int D, strong;
static unsigned char loc[MAXD][MAXL][4]; static int nloc[MAXD];
static int O_ok(int bx, int cx, int by, int cy) {
    for (int k = 0; k < D; k++) for (int l = 0; l < D; l++) if (k != l)
        if (((bx >> k) & (cx >> l) & 1) != ((by >> k) & (cy >> l) & 1)) return 0;
    return 1;
}
static void add(int p, int a, int b, int c, int d) {
    for (int i = 0; i < nloc[p]; i++)
        if (loc[p][i][0] == a && loc[p][i][1] == b && loc[p][i][2] == c && loc[p][i][3] == d) return;
    if (nloc[p] >= MAXL) { fprintf(stderr, "MAXL\n"); exit(1); }
    loc[p][nloc[p]][0] = a; loc[p][nloc[p]][1] = b; loc[p][nloc[p]][2] = c; loc[p][nloc[p]][3] = d; nloc[p]++;
}
static void build(void) {
    int full = (1 << D) - 1;
    for (int p = 0; p < D; p++) {
        int P = 1 << p; nloc[p] = 0;
        for (int j = 0; j < D; j++) if (j != p) {
            int S = P | (1 << j), subs[4] = {0, P, 1 << j, S};
            for (int t = 0; t < 256; t++) {
                int bx = subs[t & 3], cx = subs[(t >> 2) & 3], by = subs[(t >> 4) & 3], cy = subs[(t >> 6) & 3];
                if (((bx & cx) | (by & cy)) != S) continue;
                if (strong && (!bx || !cx || !by || !cy || (bx | by) != S || (cx | cy) != S)) continue;
                if (O_ok(bx, cx, by, cy)) add(p, bx, cx, by, cy);
            }
        }
        for (int t = 0; t < 4; t++) {
            int bx = (t & 1) ? P : 0, by = (t & 2) ? P : 0;
            for (int cx = 0; cx <= full; cx++) for (int cy = 0; cy <= full; cy++) {
                if (!(((bx & cx) | (by & cy)) & P)) continue;
                if (O_ok(bx, cx, by, cy)) { add(p, bx, cx, by, cy); add(p, cx, bx, cy, by); }
            }
        }
    }
}
typedef struct { short n[MAXD]; short e[MAXD][MAXL]; } Dom;
static int ne, ea[64], eb[64], es[64];
static long nodes;
static int propagate(Dom *d) {
    int ch = 1;
    while (ch) {
        ch = 0;
        for (int i = 0; i < ne; i++) {
            int ga = ea[i] / 2, gb = eb[i] / 2, pa = 2 * (ea[i] % 2) + es[i], pb = 2 * (eb[i] % 2) + es[i];
            u64 A = 0, B = 0;
            for (int k = 0; k < d->n[ga]; k++) A |= 1ULL << loc[ga][d->e[ga][k]][pa];
            for (int k = 0; k < d->n[gb]; k++) B |= 1ULL << loc[gb][d->e[gb][k]][pb];
            u64 I = A & B; if (!I) return 0;
            if (I != A) { int m = 0; for (int k = 0; k < d->n[ga]; k++) if (I >> loc[ga][d->e[ga][k]][pa] & 1) d->e[ga][m++] = d->e[ga][k]; d->n[ga] = m; ch = 1; }
            if (I != B) { int m = 0; for (int k = 0; k < d->n[gb]; k++) if (I >> loc[gb][d->e[gb][k]][pb] & 1) d->e[gb][m++] = d->e[gb][k]; d->n[gb] = m; ch = 1; }
        }
    }
    return 1;
}
static int rec(Dom *d, int *sol) {
    nodes++;
    if (!propagate(d)) return 0;
    int g = -1;
    for (int p = 0; p < D; p++) if (d->n[p] > 1 && (g < 0 || d->n[p] < d->n[g])) g = p;
    if (g < 0) { for (int p = 0; p < D; p++) sol[p] = d->e[p][0]; return 1; }
    /* branch on the support at one slot of group g (the slot with the most distinct values), not on a whole
       quadruple: far fewer children */
    int bs = 0, bc = -1; u64 bv = 0;
    for (int s = 0; s < 4; s++) { u64 V = 0; for (int k = 0; k < d->n[g]; k++) V |= 1ULL << loc[g][d->e[g][k]][s];
        int c = __builtin_popcountll(V); if (BRMIN ? (c > 1 && (bc < 0 || c < bc)) : c > bc) { bc = c; bs = s; bv = V; } }
    Dom *nd = malloc(sizeof(Dom));
    for (int v = 0; v < 64; v++) if (bv >> v & 1) {
        memcpy(nd, d, sizeof(Dom)); int m = 0;
        for (int k = 0; k < d->n[g]; k++) if (loc[g][d->e[g][k]][bs] == v) nd->e[g][m++] = d->e[g][k];
        nd->n[g] = m;
        if (rec(nd, sol)) { free(nd); return 1; }
    }
    free(nd); return 0;
}
int main(int argc, char **argv) {
    D = atoi(argv[1]); strong = strcmp(argv[2], "strong") == 0; build();
    fprintf(stderr, "local solutions per group:"); for (int p = 0; p < D; p++) fprintf(stderr, " %d", nloc[p]); fprintf(stderr, "\n");
    char line[1024]; long tot = 0, sat = 0, maxnodes = 0; Dom *d0 = malloc(sizeof(Dom));
    while (fgets(line, sizeof line, stdin)) {
        int v[2 * 2 * MAXD], n = 0; char *s = line, *t;
        for (;;) { long x = strtol(s, &t, 10); if (t == s) break; v[n++] = (int)x; s = t; }
        if (n != 4 * D) { fprintf(stderr, "bad line\n"); return 1; }
        ne = 0;
        for (int f = 0; f < 2; f++) for (int a = 0; a < 2 * D; a++) for (int b = a + 1; b < 2 * D; b++)
            if (v[2 * a + f] == v[2 * b + f]) { ea[ne] = a; eb[ne] = b; es[ne] = f; ne++; }
        for (int p = 0; p < D; p++) { d0->n[p] = nloc[p]; for (int k = 0; k < nloc[p]; k++) d0->e[p][k] = k; }
        int sol[MAXD]; nodes = 0; tot++;
        if (rec(d0, sol)) {
            sat++; line[strcspn(line, "\n")] = 0; printf("SAT %s |", line);
            for (int p = 0; p < D; p++) printf(" %d %d %d %d", loc[p][sol[p]][0], loc[p][sol[p]][1], loc[p][sol[p]][2], loc[p][sol[p]][3]);
            printf("\n");
        }
        if (nodes > maxnodes) maxnodes = nodes;
    }
    printf("COUNT D %d %s instances %ld pattern %ld max search nodes %ld\n", D, strong ? "strong" : "literal", tot, sat, maxnodes);
    return 0;
}
