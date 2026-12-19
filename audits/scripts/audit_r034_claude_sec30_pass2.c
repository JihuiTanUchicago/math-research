/* Auditor program, pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md section 30.
 * Exhaustive decision, without a SAT solver, of
 *   "lambda = 2, p = 5, LB34 pure parts, r <= 1 corrections"  (section 30: UNSAT).
 * Model (tables.h, written by audit_r034_claude_sec30_pass2.py): every row a
 * has kernel coordinates c_a in F_2^DK; N_{aa'} = BB[a][a'] + sum_t c_{a,t} BK[a'][t]
 * + sum_u c_{a',u} BK[a][u] + sum_{t,u} c_{a,t} c_{a',u} KK[t][u], a vector
 * over the NCLS orbit classes.  Question: is there (c_0..c_{P-1}) such that
 * all N_{aa'} lie in one line {0, E}?
 * Search: rows in order; while all N so far are 0 the next row is enumerated
 * (2^DK); once E is known the next row solves a linear system
 * (N_{ja} mod E = 0 for all earlier j) and all its solutions are tried.
 *
 * build: gcc -O2 -I<dir of tables.h> -o sec30 audit_r034_claude_sec30_pass2.c
 * run:   ./sec30            exhaustive search
 *        ./sec30 selftest   solver against brute force on row 2 (2000 random (c0,c1))
 *        ./sec30 planted s  plant a rank-1 solution (seed s) and search for one
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "tables.h"
typedef unsigned __int128 u128;
#define NC (1u << DK)
static unsigned B2[P][P];
static unsigned (*Lin)[DK];      /* Lin[c][u] = sum_t c_t KK[t][u] */
static unsigned *Cst[P];         /* Cst[d][c] = sum_t c_t BK[d][t] */
static unsigned cs[P];
static unsigned long long nodes[P + 1], found, sysn;
static int stop_first = 0;

static inline unsigned red(unsigned y, unsigned E, unsigned piv) { return (y & piv) ? y ^ E : y; }
static inline unsigned val(int j, int d, unsigned c) {   /* N_{jd} for cs[j], row d coordinates c */
    unsigned v = B2[j][d] ^ Cst[d][cs[j]] ^ Cst[j][c];
    const unsigned *L = Lin[cs[j]];
    while (c) { int u = __builtin_ctz(c); c &= c - 1; v ^= L[u]; }
    return v;
}
/* all c with red(N_{jd}) = 0 for all j < d; returns count, particular in *part, nullspace basis in nul[] */
static int solve(int d, unsigned E, unsigned *part, unsigned *nul) {
    unsigned piv = E & -E; u128 col[DK], tgt = 0; unsigned comb[DK];
    sysn++;
    for (int u = 0; u < DK; u++) col[u] = 0;
    for (int j = 0; j < d; j++) {
        tgt = (tgt << NCLS) | red(B2[j][d] ^ Cst[d][cs[j]], E, piv);
        for (int u = 0; u < DK; u++) col[u] = (col[u] << NCLS) | red(BK[j][u] ^ Lin[cs[j]][u], E, piv);
    }
    /* reduce: basis of span(col) with combinations */
    u128 bas[DK]; unsigned bcomb[DK]; int nb = 0, nn = 0;
    for (int u = 0; u < DK; u++) {
        u128 v = col[u]; unsigned cm = 1u << u;
        for (int b = 0; b < nb; b++) { u128 lb = bas[b] & -bas[b]; if (v & lb) { v ^= bas[b]; cm ^= bcomb[b]; } }
        if (v) { bas[nb] = v; bcomb[nb] = cm; nb++; } else nul[nn++] = cm;
    }
    unsigned cm = 0;
    for (int b = 0; b < nb; b++) { u128 lb = bas[b] & -bas[b]; if (tgt & lb) { tgt ^= bas[b]; cm ^= bcomb[b]; } }
    if (tgt) return -1;
    *part = cm; return nn;
}
static void rec(int d, unsigned E) {
    nodes[d]++;
    if (d == P) {
        found++;
        if (found <= 5) { printf("SOLUTION E=%u c =", E); for (int a = 0; a < P; a++) printf(" %u", cs[a]); printf("\n"); }
        return;
    }
    if (stop_first && found) return;
    if (E == 0) {
        for (unsigned c = 0; c < NC; c++) {
            unsigned e = 0; int ok = 1;
            for (int j = 0; j < d && ok; j++) { unsigned v = val(j, d, c); if (v) { if (!e) e = v; else if (e != v) ok = 0; } }
            if (!ok) continue;
            cs[d] = c; rec(d + 1, e);
        }
    } else {
        unsigned part, nul[DK]; int nn = solve(d, E, &part, nul);
        if (nn < 0) return;
        for (unsigned s = 0; s < (1u << nn); s++) {
            unsigned c = part;
            for (int t = 0; t < nn; t++) if (s >> t & 1) c ^= nul[t];
            cs[d] = c; rec(d + 1, E);
        }
    }
}
int main(int argc, char **argv) {
    memcpy(B2, BB, sizeof B2);
    Lin = malloc(sizeof(unsigned[DK]) * NC);
    for (unsigned c = 0; c < NC; c++) for (int u = 0; u < DK; u++) { unsigned v = 0; for (int t = 0; t < DK; t++) if (c >> t & 1) v ^= KK[t][u]; Lin[c][u] = v; }
    for (int d = 0; d < P; d++) { Cst[d] = malloc(sizeof(unsigned) * NC); for (unsigned c = 0; c < NC; c++) { unsigned v = 0; for (int t = 0; t < DK; t++) if (c >> t & 1) v ^= BK[d][t]; Cst[d][c] = v; } }
    /* symmetry of the tables */
    for (int t = 0; t < DK; t++) for (int u = 0; u < DK; u++) if (KK[t][u] != KK[u][t]) { printf("KK not symmetric\n"); return 1; }
    for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) if (BB[a][b] != BB[b][a]) { printf("BB not symmetric\n"); return 1; }
    if (argc > 1 && !strcmp(argv[1], "selftest")) {
        srand(12345); long tested = 0, bad = 0, nonempty = 0, tot = 0;
        for (int it = 0; it < 2000; it++) {
            cs[0] = rand() % NC; cs[1] = rand() % NC; unsigned E = val(0, 1, cs[1]);
            if (it % 4 == 0) E = 1u << (rand() % NCLS);          /* also arbitrary E */
            if (!E) continue;
            unsigned piv = E & -E, part, nul[DK]; int nn = solve(2, E, &part, nul);
            long cnt = 0, inside = 0;
            for (unsigned c = 0; c < NC; c++) if (!red(val(0, 2, c), E, piv) && !red(val(1, 2, c), E, piv)) cnt++;
            if (nn >= 0) for (unsigned s = 0; s < (1u << nn); s++) { unsigned c = part; for (int t = 0; t < nn; t++) if (s >> t & 1) c ^= nul[t];
                if (!red(val(0, 2, c), E, piv) && !red(val(1, 2, c), E, piv)) inside++; }
            long pred = nn < 0 ? 0 : (1L << nn);
            tested++; if (pred != cnt || inside != pred) bad++; if (cnt) nonempty++; tot += cnt;
        }
        /* depth-1 systems with a guaranteed solution: E = N_{01}(c1), solve for row 1 */
        long t1 = 0, bad1 = 0, tot1 = 0;
        for (int it = 0; it < 2000; it++) {
            cs[0] = rand() % NC; unsigned c1 = rand() % NC, E = val(0, 1, c1); if (!E) continue;
            unsigned piv = E & -E, part, nul[DK]; int nn = solve(1, E, &part, nul);
            long cnt = 0, inside = 0;
            for (unsigned c = 0; c < NC; c++) if (!red(val(0, 1, c), E, piv)) cnt++;
            if (nn >= 0) for (unsigned s = 0; s < (1u << nn); s++) { unsigned c = part; for (int t = 0; t < nn; t++) if (s >> t & 1) c ^= nul[t];
                if (!red(val(0, 1, c), E, piv)) inside++; }
            long pred = nn < 0 ? 0 : (1L << nn);
            t1++; if (pred != cnt || inside != pred || cnt == 0) bad1++; tot1 += cnt;
        }
        printf("selftest depth 1 (solvable by construction): %ld systems, mismatches %ld, total solutions %ld\n", t1, bad1, tot1);
        printf("selftest: %ld systems, mismatches %ld, nonempty %ld, total solutions %ld\n", tested, bad, nonempty, tot);
        return 0;
    }
    if (argc > 2 && !strcmp(argv[1], "planted")) {
        srand(atoi(argv[2])); unsigned pc[P], E = (rand() % ((1u << NCLS) - 1)) + 1;
        for (int a = 0; a < P; a++) pc[a] = rand() % NC;
        for (int a = 0; a < P; a++) for (int b = a + 1; b < P; b++) {
            cs[a] = pc[a]; unsigned v = val(a, b, pc[b]) ^ ((rand() & 1) ? E : 0);
            B2[a][b] ^= v; B2[b][a] ^= v;
        }
        printf("planted E=%u c =", E); for (int a = 0; a < P; a++) printf(" %u", pc[a]); printf("\n");
        stop_first = 1;
    }
    rec(0, 0);
    printf("nodes by depth:"); for (int d = 0; d <= P; d++) printf(" %llu", nodes[d]);
    printf("\nlinear systems solved: %llu\nsolutions with all N_{aa'} in one line (rank <= 1): %llu\n", sysn, found);
    return 0;
}
