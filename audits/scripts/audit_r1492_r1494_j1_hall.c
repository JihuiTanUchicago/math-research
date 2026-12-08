/* Auditor script, run 114 (2026-12-08): independent checks for MILESTONE_B_FILTERS_CLAUDE Sections 353 to 355
   (R535 N8-SPLIT, R536 EXT-HALL + J1-FORM, R537 J1-CENSUS). Written without reusing the author's code.

   Modes
     exh N            all labelled graphs on N <= 7 vertices: J1-FORM (a), (b), (c) against direct ranks, star images,
                      census of 355.2 (cases N_bad > 0, N_bad > P1, N_bad > S, classes, first failure).
     samp N S seed    S graphs with the sampler of experiments/s41/r1492_hall8.c (srand(seed); bit t set iff rand()&1,
                      t in the order 01, 02, ..., (N-2)(N-1)): for all (j, m): N_bad, P1, P2, closed form (i) of R531,
                      local Hall (C1395), and the extended Hall of 354.1 on the cases where local Hall fails
                      (add a 4th argument 1 to run the extended matching on every case).
     code N c         one graph given by its edge code c: prints every (j, m) with local / extended deficiency.
     hallexh N        all labelled graphs on N <= 7 vertices: same checks as samp (independent version of the local Hall
                      check of R532 / 352.3; extended matching only where local Hall fails).
     exhfile N F      the checks of exh on the graphs whose edge codes are listed in the file F (one per line).
     file N F         the checks of hallexh on the graphs listed in F (Section 357.1: 8-vertex class representatives).
     tight N          all labelled graphs on N <= 7 vertices: uniform load of 351.3 / 353.1 (every U with b(U) >= 1 puts
                      b(U)/I(U) on each of its local images); histogram of the tight images (load 1) by signature
                      (|Z|, list of (|U|, b, I, 'P' if G[U] is a path on 4 vertices) of the contributing sets).
     star k           the graph of 353.2 (centre 0, leaves 3..k+2, edges 01, 12; N = k+3 <= 8): maximal uniform load.

   Definitions (Section 349): r = GF(2) rank of the adjacency matrix of the induced subgraph.
     N_bad(j,m) = #{(U, uv): |U| = m+2, uv edge in U, r(U) = 2j+2, r(U-u-v) = 2j-2}
     P1(j,m)    = #{(Z, z, w): |Z| = m, z in Z, w not in Z, zw edge, r(Z) = r(Z+w) = 2j}
     P2(j,m)    = #{(U, uv): |U| = m+2, uv edge in U, r(U-u-v) = r(U) = 2j}
   Local images of (U, uv): P1 triples with Z = U - x - y, w in {x, y}. Extended: also Z = U - x - y - s + t, t outside U,
   w in {x, y, s}.
   Build: gcc -O2 -o j1hall audit_r1492_r1494_j1_hall.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 8
static int N, adj[MAXN], rk[1 << MAXN], pc[1 << MAXN];

static int rank_of(int U) { /* elimination on the masked rows, no index compression */
    int rows[MAXN], n = 0, r = 0;
    for (int i = 0; i < N; i++) if (U >> i & 1) rows[n++] = adj[i] & U;
    for (int c = 0; c < N; c++) {
        int p = -1;
        for (int i = r; i < n; i++) if (rows[i] >> c & 1) { p = i; break; }
        if (p < 0) continue;
        int t = rows[p]; rows[p] = rows[r]; rows[r] = t;
        for (int i = r + 1; i < n; i++) if (rows[i] >> c & 1) rows[i] ^= rows[r];
        r++;
    }
    return r;
}
static void set_graph(long code) {
    int t = 0; memset(adj, 0, sizeof adj);
    for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++, t++)
        if (code >> t & 1) { adj[u] |= 1 << v; adj[v] |= 1 << u; }
    for (int U = 0; U < (1 << N); U++) rk[U] = rank_of(U);
}
/* J1-FORM (a), combinatorial side: is G[Z] complete multipartite with 2 or 3 nonempty parts plus isolated vertices?
   Returns the number of parts (2 or 3) and the part masks, or 0. */
static int multipartite(int Z, int part[3]) {
    int rest = 0, np = 0;
    for (int i = 0; i < N; i++) if ((Z >> i & 1) && (adj[i] & Z)) rest |= 1 << i; /* non-isolated vertices */
    int todo = rest;
    while (todo) {
        int i = __builtin_ctz(todo);
        int cls = rest & ~adj[i];          /* i and its non-neighbours among the non-isolated vertices */
        if (np == 3) return 0;
        /* every vertex of cls must have neighbourhood exactly rest - cls inside Z */
        for (int k = 0; k < N; k++) if ((cls >> k & 1) && (adj[k] & Z) != (rest & ~cls)) return 0;
        part[np++] = cls; todo &= ~cls;
    }
    return np >= 2 ? np : 0;
}

/* ---------- mode exh ---------- */
static long ex_graphs, ex_a_mism, ex_b_mism, ex_c_mism, ex_star_bad, ex_cases, ex_fP1, ex_fS, ex_S_gt_P1;
static long cls_tot[9][9][9], cls_fail[9][9][9];
/* Section 357.2 (run 114, second unit): split of P1(1,m) by the shape of G[Z], leaf images, star-shaped bound */
static long sp_star, sp_bip, sp_trip, sp_leaf, sp_leaf_ne_S, sp_fleaf, sp_fstar;
static void exh_graph(long code) {
    set_graph(code); ex_graphs++;
    int part[3];
    for (int Z = 0; Z < (1 << N); Z++) if ((multipartite(Z, part) != 0) != (rk[Z] == 2)) ex_a_mism++;
    for (int m = 0; m + 2 <= N; m++) {
        long nb_dir = 0, nb_for = 0, p1_dir = 0, p1_for = 0, S = 0, p1_star = 0, leaf = 0; long loc[9][9][9]; memset(loc, 0, sizeof loc);
        for (int U = 0; U < (1 << N); U++) if (pc[U] == m + 2 && rk[U] == 4)
            for (int u = 0; u < N; u++) if (U >> u & 1) for (int v = u + 1; v < N; v++)
                if ((U >> v & 1) && (adj[u] >> v & 1) && rk[U & ~(1 << u) & ~(1 << v)] == 0) nb_dir++;
        for (int W = 0; W < (1 << N); W++) if (pc[W] == m) {
            int indep = 1; for (int i = 0; i < N; i++) if ((W >> i & 1) && (adj[i] & W)) indep = 0;
            if (!indep) continue;
            for (int u = 0; u < N; u++) if (!(W >> u & 1)) {
                int a = adj[u] & W;
                if (pc[a] >= 2) for (int x = 0; x < N; x++) if (a >> x & 1) { /* star image (W-x+u, u, x) */
                    int Z = (W & ~(1 << x)) | (1 << u); S++;
                    if (rk[Z] != 2 || rk[Z | (1 << x)] != 2 || !(adj[u] >> x & 1)) ex_star_bad++;
                }
                for (int v = u + 1; v < N; v++) if (!(W >> v & 1) && (adj[u] >> v & 1)) {
                    int b = adj[v] & W;
                    if (a && b && a != b) { nb_for++; int x = pc[a], y = pc[b], c = pc[a & b];
                        if (x > y) { int t = x; x = y; y = t; } loc[x][y][c]++; }
                }
            }
        }
        for (int Z = 0; Z < (1 << N); Z++) if (pc[Z] == m) {
            int np = multipartite(Z, part);
            for (int w = 0; w < N; w++) if (!(Z >> w & 1)) {
                int nz = adj[w] & Z; if (!nz) continue;
                if (rk[Z] == 2 && rk[Z | (1 << w)] == 2) { p1_dir += pc[nz];
                    /* shape of G[Z] (np is 2 or 3 here by (a)); star = two parts, one of size 1 (K2 included) */
                    if (np == 3) sp_trip += pc[nz];
                    else if (pc[part[0]] == 1 || pc[part[1]] == 1) { sp_star += pc[nz]; p1_star += pc[nz];
                        /* leaf image: z is a centre of the star and N_Z(w) = {z} */
                        if (pc[nz] == 1 && (nz == part[0] || nz == part[1])) leaf++; }
                    else sp_bip += pc[nz]; }
                if (np) { /* (c): w joins a label class: N_Z(w) = all non-isolated vertices minus one class
                             (an existing class, or the empty third class when Z has two classes) */
                    int all = part[0] | part[1] | (np == 3 ? part[2] : 0), ok = 0;
                    for (int k = 0; k < np; k++) if (nz == (all & ~part[k])) ok = 1;
                    if (np == 2 && nz == all) ok = 1;
                    if (ok) p1_for += pc[nz];
                }
            }
        }
        if (nb_dir != nb_for) ex_b_mism++;
        if (p1_dir != p1_for) ex_c_mism++;
        if (S > p1_dir) ex_S_gt_P1++;
        sp_leaf += leaf; if (leaf != S) sp_leaf_ne_S++;
        if (nb_dir > leaf) sp_fleaf++;
        if (nb_dir > p1_star) sp_fstar++;
        if (!nb_dir) continue;
        ex_cases++; if (nb_dir > p1_dir) ex_fP1++;
        int fail = nb_dir > S;
        if (fail) { ex_fS++; if (ex_fS == 1) { printf("first star-bound failure: code %ld m=%d N_bad=%ld S=%ld P1=%ld edges:", code, m, nb_dir, S, p1_dir);
            for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++) if (adj[u] >> v & 1) printf(" %d%d", u, v);
            printf("\n"); } }
        for (int x = 0; x < 9; x++) for (int y = 0; y < 9; y++) for (int c = 0; c < 9; c++) {
            cls_tot[x][y][c] += loc[x][y][c]; if (fail) cls_fail[x][y][c] += loc[x][y][c]; }
    }
}

/* ---------- matching ---------- */
#define MAXL 4096
#define MAXK (1 << 15)
static int nL, *cand[MAXL], ncand[MAXL], capc[MAXL], owner[MAXK], seen[MAXK], stamp;
static void addc(int b, int key) {
    for (int i = 0; i < ncand[b]; i++) if (cand[b][i] == key) return;
    if (ncand[b] == capc[b]) { capc[b] = capc[b] ? 2 * capc[b] : 64; cand[b] = realloc(cand[b], capc[b] * sizeof(int)); }
    cand[b][ncand[b]++] = key;
}
static int try_aug(int b) {
    for (int i = 0; i < ncand[b]; i++) { int k = cand[b][i]; if (seen[k] == stamp) continue; seen[k] = stamp;
        if (owner[k] < 0 || try_aug(owner[k])) { owner[k] = b; return 1; } }
    return 0;
}
static int max_matching(void) {
    int M = 0; memset(owner, -1, sizeof owner);
    for (int b = 0; b < nL; b++) { stamp++; M += try_aug(b); }
    return M;
}
static int key_of(int Z, int z, int w) { return (Z * N + z) * N + w; }
/* builds the bipartite graph of case (j, m); ext = 0 local, 1 local + one outside vertex. Returns number of 4-drop
   configurations; *nocand = configurations without any candidate. */
static int build(int j, int m, int ext, long *nocand) {
    nL = 0;
    for (int U = 0; U < (1 << N); U++) if (pc[U] == m + 2 && rk[U] == 2 * j + 2)
        for (int u = 0; u < N; u++) if (U >> u & 1) for (int v = u + 1; v < N; v++) {
            if (!(U >> v & 1) || !(adj[u] >> v & 1) || rk[U & ~(1 << u) & ~(1 << v)] != 2 * j - 2) continue;
            int b = nL++; ncand[b] = 0;
            for (int Z = U; ; Z = (Z - 1) & U) { /* subsets Z of U */
                if (pc[Z] == m && rk[Z] == 2 * j) {
                    int out = U & ~Z;
                    for (int w = 0; w < N; w++) if ((out >> w & 1) && rk[Z | (1 << w)] == 2 * j)
                        for (int z = 0; z < N; z++) if ((Z >> z & 1) && (adj[z] >> w & 1)) addc(b, key_of(Z, z, w));
                }
                if (ext && pc[Z] == m - 1) { /* Z0 = U minus three vertices, then add t outside U */
                    int out = U & ~Z;
                    for (int t = 0; t < N; t++) if (!(U >> t & 1)) { int Z1 = Z | (1 << t); if (rk[Z1] != 2 * j) continue;
                        for (int w = 0; w < N; w++) if ((out >> w & 1) && rk[Z1 | (1 << w)] == 2 * j)
                            for (int z = 0; z < N; z++) if ((Z1 >> z & 1) && (adj[z] >> w & 1)) addc(b, key_of(Z1, z, w)); }
                }
                if (Z == 0) break;
            }
            if (ncand[b] == 0 && nocand) (*nocand)++;
        }
    return nL;
}

/* ---------- uniform load ---------- */
static double load[MAXK]; static char sig[MAXK][96]; static int touched[MAXK], ntouched;
static int is_p4(int U) { /* G[U] is a path on 4 vertices: degrees 1,1,2,2 and 3 edges, connected (rank 4 excludes K3 + K1 anyway) */
    if (pc[U] != 4) return 0;
    int d1 = 0, d2 = 0;
    for (int i = 0; i < N; i++) if (U >> i & 1) { int d = pc[adj[i] & U]; if (d == 1) d1++; else if (d == 2) d2++; else return 0; }
    return d1 == 2 && d2 == 2 && rk[U] == 4;
}
static double graph_load(int want_sig) {
    ntouched = 0; double mx = 0;
    for (int U = 0; U < (1 << N); U++) { if (rk[U] < 4) continue; int j2 = rk[U] - 2, b = 0, I = 0, keys[4096];
        for (int u = 0; u < N; u++) if (U >> u & 1) for (int v = u + 1; v < N; v++)
            if ((U >> v & 1) && (adj[u] >> v & 1) && rk[U & ~(1 << u) & ~(1 << v)] == j2 - 2) b++;
        if (!b) continue;
        for (int w = 0; w < N; w++) if (U >> w & 1) for (int y = 0; y < N; y++) if ((U >> y & 1) && y != w) {
            int Z = U & ~(1 << w) & ~(1 << y); if (rk[Z] != j2 || rk[Z | (1 << w)] != j2) continue;
            for (int z = 0; z < N; z++) if ((Z >> z & 1) && (adj[z] >> w & 1)) keys[I++] = key_of(Z, z, w); }
        for (int i = 0; i < I; i++) { int k = keys[i]; if (seen[k] != stamp) { seen[k] = stamp; load[k] = 0; sig[k][0] = 0; touched[ntouched++] = k; }
            load[k] += (double)b / I;
            if (want_sig && strlen(sig[k]) < 80) sprintf(sig[k] + strlen(sig[k]), " (%d,%d,%d%s)", pc[U], b, I, is_p4(U) ? ",P" : ""); }
    }
    for (int i = 0; i < ntouched; i++) if (load[touched[i]] > mx) mx = load[touched[i]];
    return mx;
}
#define MAXSIG 4096
static char sigs[MAXSIG][112]; static long sigcnt[MAXSIG]; static int nsig;

int main(int argc, char **argv) {
    if (argc >= 3 && !strcmp(argv[1], "star")) { int k = atoi(argv[2]); N = k + 3;
        for (int U = 0; U < (1 << MAXN); U++) pc[U] = __builtin_popcount(U);
        long code = 0; int t = 0;
        for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++, t++)
            if ((u == 0 && v == 1) || (u == 1 && v == 2) || (u == 0 && v >= 3)) code |= 1L << t;
        set_graph(code); stamp++; double mx = graph_load(0);
        printf("star k=%d (N=%d, code %ld): max uniform load %.4f; load of ({1,2},1,0) = %.4f, of ({0,1},1,2) = %.4f\n", k, N, code, mx,
               load[key_of(6, 1, 0)], load[key_of(3, 1, 2)]); return 0; }
    if (argc >= 3 && !strcmp(argv[1], "tight")) { N = atoi(argv[2]); int P = N * (N - 1) / 2; long ntight = 0; double gmx = 0;
        for (int U = 0; U < (1 << MAXN); U++) pc[U] = __builtin_popcount(U);
        for (long code = 1; code < (1L << P); code++) { set_graph(code); stamp++; double mx = graph_load(1); if (mx > gmx) gmx = mx;
            if (mx < 1 - 1e-9) continue;
            for (int i = 0; i < ntouched; i++) { int k = touched[i]; if (load[k] < 1 - 1e-9) continue; ntight++;
                char full[112]; sprintf(full, "|Z|=%d:%s", pc[k / (N * N)], sig[k]); int q;
                for (q = 0; q < nsig; q++) if (!strcmp(sigs[q], full)) break;
                if (q == nsig) { if (nsig == MAXSIG) continue; strcpy(sigs[nsig++], full); sigcnt[q] = 0;
                    printf("first example of signature %s: code %ld, image Z=%#x z=%d w=%d\n", full, code, k / (N * N), k / N % N, k % N); }
                sigcnt[q]++; } }
        printf("N=%d: max uniform load %.4f; tight images %ld; signatures (|Z|: contributing sets as (|U|, b, I[, P = induced P4])):\n", N, gmx, ntight);
        for (int q = 0; q < nsig; q++) printf("  %ld x %s\n", sigcnt[q], sigs[q]);
        return 0; }
    if (argc < 3) { fprintf(stderr, "usage: exh N | samp N S seed [1] | hallexh N | code N c | tight N | star k\n"); return 1; }
    N = atoi(argv[2]); int P = N * (N - 1) / 2;
    for (int U = 0; U < (1 << MAXN); U++) pc[U] = __builtin_popcount(U);
    if (!strcmp(argv[1], "exh") || !strcmp(argv[1], "exhfile")) {
        if (argv[1][3]) { FILE *f = fopen(argv[3], "r"); long code; if (!f) return 1; while (fscanf(f, "%ld", &code) == 1) exh_graph(code); fclose(f); }
        else for (long code = 0; code < (1L << P); code++) exh_graph(code);
        printf("N=%d graphs %ld (including the empty graph)\n", N, ex_graphs);
        printf("J1-FORM (a) mismatches (rank 2 vs complete 2/3-partite + isolated), over all vertex subsets: %ld\n", ex_a_mism);
        printf("J1-FORM (b) mismatches N_bad(1,m) direct vs formula, over (graph, m): %ld\n", ex_b_mism);
        printf("J1-FORM (c) mismatches P1(1,m) direct vs label-class formula, over (graph, m): %ld\n", ex_c_mism);
        printf("star images that are not P1 triples: %ld; (graph, m) with S > P1: %ld\n", ex_star_bad, ex_S_gt_P1);
        printf("census: (graph, m) cases with N_bad > 0: %ld; N_bad > P1: %ld; N_bad > S: %ld\n", ex_cases, ex_fP1, ex_fS);
        printf("split of P1(1,m) summed over graphs and m: star-shaped Z %ld, bipartite Z %ld, tripartite Z %ld; leaf images %ld; (graph, m) with leaf != S: %ld; N_bad > leaf: %ld; N_bad > P1_star: %ld\n",
               sp_star, sp_bip, sp_trip, sp_leaf, sp_leaf_ne_S, sp_fleaf, sp_fstar);
        printf("classes (|a|,|b|,|a cap b|): total / inside star-bound failures\n");
        for (int x = 1; x < 9; x++) for (int y = x; y < 9; y++) for (int c = 0; c <= x; c++)
            if (cls_tot[x][y][c]) printf("  (%d,%d,%d): %ld / %ld\n", x, y, c, cls_tot[x][y][c], cls_fail[x][y][c]);
        return 0;
    }
    int samp = !strcmp(argv[1], "samp"), hexh = !strcmp(argv[1], "hallexh"), filem = !strcmp(argv[1], "file");
    FILE *cf = filem ? fopen(argv[3], "r") : NULL; if (filem && !cf) return 1;
    if (filem) hexh = 1; /* same loop and output as hallexh, codes read from the file */
    long S = samp ? atol(argv[3]) : filem ? (1L << 60) : hexh ? (1L << P) - 1 : 1; int allext = samp && argc > 5;
    if (samp) srand(atoi(argv[4]));
    long graphs = 0, jm = 0, mism = 0, nbpos = 0, f1 = 0, f2 = 0, f12 = 0, nocand = 0, lfail = 0, efail = 0, etested = 0;
    for (long it = 0; it < S; it++) {
        long code = 0;
        if (samp) { for (int t = 0; t < P; t++) if (rand() & 1) code |= 1L << t; } else if (filem) { if (fscanf(cf, "%ld", &code) != 1) break; } else if (hexh) code = it + 1; else code = atol(argv[3]);
        set_graph(code);
        int full = (1 << N) - 1, R = rk[full] / 2, E = 0; if (!R) continue; graphs++;
        int eU[1 << MAXN];
        for (int U = 0; U <= full; U++) { int e = 0; for (int i = 0; i < N; i++) if (U >> i & 1) e += pc[adj[i] & U]; eU[U] = e / 2; }
        E = eU[full];
        for (int j = 1; j <= R; j++) for (int m = 0; m <= N; m++) {
            long cform = 0, P1 = 0, P2 = 0, Nb = 0; jm++;
            for (int U = 0; U <= full; U++) {
                if (pc[U] == m) { if (rk[U] >= 2 * j) cform += E - eU[U];
                    if (rk[U] == 2 * j) for (int w = 0; w < N; w++) if (!(U >> w & 1) && rk[U | (1 << w)] == 2 * j) P1 += pc[adj[w] & U]; }
                if (pc[U] == m + 1 && rk[U] >= 2 * j + 2) cform -= 2 * eU[U];
                if (pc[U] == m + 2) { if (rk[U] >= 2 * j + 2) cform -= eU[U];
                    for (int u = 0; u < N; u++) if (U >> u & 1) for (int v = u + 1; v < N; v++) if ((U >> v & 1) && (adj[u] >> v & 1)) {
                        int rr = rk[U & ~(1 << u) & ~(1 << v)];
                        if (rk[U] == 2 * j && rr == 2 * j) P2++;
                        if (rk[U] == 2 * j + 2 && rr == 2 * j - 2) Nb++; } }
            }
            if (cform != P1 + P2 - Nb) mism++;
            if (!Nb) continue;
            nbpos++; if (Nb > P1) f1++; if (Nb > P2) f2++; if (Nb > P1 + P2) f12++;
            int n = build(j, m, 0, &nocand); int M = max_matching(), Me = -1;
            if (n != Nb) { printf("internal count mismatch\n"); return 1; }
            if (M < n) lfail++;
            if (M < n || allext || !(samp || hexh)) { build(j, m, 1, NULL); Me = max_matching(); etested++; if (Me < n) efail++; }
            if (M < n || !(samp || hexh)) printf("code=%ld j=%d m=%d: 4-drop configurations %d, N_bad %ld, P1 %ld, local matching %d (deficiency %d), extended matching %d\n",
                                        code, j, m, n, Nb, P1, M, n - M, Me);
        }
    }
    printf("N=%d: graphs with rank > 0: %ld; (j,m) cases %ld; c(i) != P1+P2-N_bad: %ld; N_bad > 0: %ld; N_bad > P1: %ld; N_bad > P2: %ld; N_bad > P1+P2: %ld\n",
           N, graphs, jm, mism, nbpos, f1, f2, f12);
    printf("local Hall: configurations without candidate %ld; Hall failures %ld; extended Hall tested on %ld cases, failures %ld\n",
           nocand, lfail, etested, efail);
    return 0;
}
