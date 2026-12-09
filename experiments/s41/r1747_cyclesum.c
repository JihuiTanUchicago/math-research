/* Round 1747 (R787): test of C1524 on all forms: rows of every directed 3-cycle (and 4-cycle) of the arc graph on R_2 summing to zero in N; corank of N versus the span of 3-cycle indicators and the disjoint packing number. Built from r1746_kernelW.c (modes E, H, L). Hill-climbing keys are hashed (d = 6 has 90 coefficients).
/* Round 1746 (R786): the pairing lemma behind the mod-3 rule of R785. For each two-repair form: right kernel K of N (dimension expected 2), pairing vectors v(x, T) = ((row change) . k_1, (row change) . k_2) in F2^2, test of the lemma (N with rows i, j replaced is invertible iff the other rows are independent and v_i, v_j are distinct nonzero elements of F2^2 = F4^*), and the type -> vector maps per 3-cycle. Built from r1745_c1523.c (same modes E, H, L).
/* Round 1745 (R785): test of C1523 (one modification per node-disjoint shortest cycle, at most one kernel indicator) at d = 5, t = 2;
   built from r1734_modwit5.c (hill climbing) and r1744_pairclass.c (pair classification).
   Arc graph on R_2: x -> y iff y != x and M_x y = x. Shortest cycles are recorded as node sets; nu = maximum number of pairwise
   node-disjoint shortest cycles. Target types: Z (target 0), P (target y in R_2 with arc y -> x), O (other).
   For every distinct form needing exactly two modifications: record g, number of shortest-cycle node sets, nu, overlap; classify all repairing pairs
   (D = the two fibres lie on two node-disjoint shortest cycles, one on each; S = both on one shortest cycle; X = otherwise), and test
   C1523 weak (some conforming choice repairs) and strong (every conforming choice repairs). A conforming choice: two node-disjoint shortest
   cycles C1, C2, a fibre u on C1 and v on C2 not on C1, targets in {Z, P}, not both Z.
   Usage: ./r1745 d E            (exhaustive over all forms; d <= 4)
          ./r1745 d H restarts steps maxcollect seed   (hill climbing on the corank) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define RND2() (st ^= st << 13, st ^= st >> 7, st ^= st << 17, st)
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
static void build(void) {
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
}
static int rankN(void) {
    unsigned long long piv[64] = {0}; int rk = 0;
    for (int i = 0; i < n; i++) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == target[i]) v |= 1ULL << j; rk += insert(piv, v); }
    return rk;
}
static int invertible(void) { return rankN() == n; }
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
static int g, ncyc; static unsigned long long cyc[4096]; static int path[8];
static void addcyc(unsigned long long m) { for (int k = 0; k < ncyc; k++) if (cyc[k] == m) return; if (ncyc < 4096) cyc[ncyc++] = m; }
static void dfs(int start, int cur, int len) {
    if (len == g) { if (arc[cur][start]) { unsigned long long m = 0; for (int p = 0; p < g; p++) m |= 1ULL << path[p]; addcyc(m); } return; }
    for (int v = start + 1; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (path[p] == v) used = 1; if (used) continue; path[len] = v; dfs(start, v, len + 1); }
}
static int hascyc(int start, int cur, int len, int L) {
    if (len == L) return arc[cur][start];
    for (int v = 0; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (path[p] == v) used = 1; if (used) continue; path[len] = v; if (hascyc(start, v, len + 1, L)) return 1; }
    return 0;
}
static int pack(int from, unsigned long long used) {
    int best = 0;
    for (int k = from; k < ncyc; k++) if (!(cyc[k] & used)) { int v = 1 + pack(k + 1, used | cyc[k]); if (v > best) best = v; }
    return best;
}
/* statistics */
static long forms[5], two = 0, gcnt[8], nucnt[8], overlapForms = 0, ncycHist[16];
static long confPat[3][3], confPatRep[3][3];
/* 0 = Z, 1 = Pc (target y with arc y -> x and x, y on a common shortest cycle), 2 = Pn (other P) */
static int pctype(int i, unsigned T) { if (T == 0) return 0; int k = idx(T); for (int c = 0; c < ncyc; c++) if (((cyc[c] >> i) & 1) && ((cyc[c] >> k) & 1)) return 1; return 2; }
static long pairType[3][3], pairRel[3], weakOK = 0, weakNA = 0, strongOK = 0, confTot = 0, confRep = 0, nu1two = 0;
static unsigned long long seen[200000]; static int nseen = 0;
static void process(void) {
    build();
    if (invertible()) { forms[0]++; return; }
    int s; for (s = 1; s <= 3; s++) if (try_s(s, 0)) break;
    forms[s <= 3 ? s : 4]++;
    if (s != 2) return;
    two++;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && apply(rowsR[i], R[j]) == (unsigned)R[i];
    g = 0; for (int L = 2; L <= 6 && !g; L++) for (int s0 = 0; s0 < n && !g; s0++) { path[0] = s0; if (hascyc(s0, s0, 1, L)) g = L; }
    gcnt[g]++;
    ncyc = 0; if (g) for (int s0 = 0; s0 < n; s0++) { path[0] = s0; dfs(s0, s0, 1); }
    ncycHist[ncyc < 15 ? ncyc : 15]++;
    int nu = pack(0, 0); nucnt[nu < 7 ? nu : 7]++;
    if (nu == 1) nu1two++;
    int ov = 0; for (int k = 0; k < ncyc; k++) for (int l = k + 1; l < ncyc; l++) if (cyc[k] & cyc[l]) ov = 1;
    overlapForms += ov;
    /* all repairing pairs */
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++)
        for (int qi = 1; qi < nimg[i]; qi++) for (int qj = 1; qj < nimg[j]; qj++) {
            unsigned Ti = R[i] ^ img[i][qi], Tj = R[j] ^ img[j][qj];
            target[i] = Ti; target[j] = Tj; int ok = invertible(); target[i] = R[i]; target[j] = R[j];
            if (!ok) continue;
            int a1 = ttype(i, Ti), a2 = ttype(j, Tj); if (a1 > a2) { int t = a1; a1 = a2; a2 = t; }
            pairType[a1][a2]++;
            int rel = 2;
            for (int k = 0; k < ncyc; k++) if (((cyc[k] >> i) & 1) && ((cyc[k] >> j) & 1)) rel = 1;
            if (rel == 2) for (int k = 0; k < ncyc; k++) for (int l = 0; l < ncyc; l++) if (!(cyc[k] & cyc[l]) && ((cyc[k] >> i) & 1) && ((cyc[l] >> j) & 1)) rel = 0;
            pairRel[rel]++;
        }
    /* conforming choices */
    long tot = 0, rep = 0;
    for (int k = 0; k < ncyc; k++) for (int l = 0; l < ncyc; l++) if (k != l && !(cyc[k] & cyc[l]))
        for (int i = 0; i < n; i++) if ((cyc[k] >> i) & 1) for (int j = 0; j < n; j++) if ((cyc[l] >> j) & 1)
            for (int qi = 1; qi < nimg[i]; qi++) for (int qj = 1; qj < nimg[j]; qj++) {
                unsigned Ti = R[i] ^ img[i][qi], Tj = R[j] ^ img[j][qj];
                int t1 = ttype(i, Ti), t2 = ttype(j, Tj);
                if (t1 == 2 || t2 == 2 || (t1 == 0 && t2 == 0)) continue;
                tot++;
                target[i] = Ti; target[j] = Tj; int okc = invertible(); rep += okc; target[i] = R[i]; target[j] = R[j];
                int c1 = pctype(i, Ti), c2 = pctype(j, Tj); if (c1 > c2) { int t = c1; c1 = c2; c2 = t; }
                confPat[c1][c2]++; confPatRep[c1][c2] += okc;
            }
    confTot += tot; confRep += rep;
    if (tot == 0) weakNA++; else if (rep > 0) weakOK++;
    if (tot > 0 && rep == tot) strongOK++;
}
/* ---- Round 1746 (R786): kernel pairing analysis ---- */
static int nullspace(unsigned long long rows[], int m, int ncols, unsigned long long out[]) {
    /* rows: m vectors over F2^ncols; returns a basis of {k : rows[i].k = 0 for all i} */
    unsigned long long r[64]; int piv[64]; int rk = 0; for (int i = 0; i < m; i++) r[i] = rows[i];
    int pc[64];
    for (int c = 0; c < ncols && rk < m; c++) {
        int p = -1; for (int i = rk; i < m; i++) if ((r[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue;
        unsigned long long t = r[p]; r[p] = r[rk]; r[rk] = t;
        for (int i = 0; i < m; i++) if (i != rk && ((r[i] >> c) & 1)) r[i] ^= r[rk];
        pc[rk] = c; rk++;
    }
    int isp[64] = {0}; for (int i = 0; i < rk; i++) isp[pc[i]] = 1;
    int dim = 0;
    for (int f = 0; f < ncols; f++) if (!isp[f]) {
        unsigned long long k = 1ULL << f;
        for (int i = 0; i < rk; i++) if ((r[i] >> f) & 1) k |= 1ULL << pc[i];
        out[dim++] = k;
    }
    (void)piv;
    return dim;
}
static int rankRows(unsigned long long rows[], int m) { unsigned long long piv[64] = {0}; int rk = 0; for (int i = 0; i < m; i++) rk += insert(piv, rows[i]); return rk; }
static unsigned long long rowFor(int i, unsigned T) { unsigned long long v = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == T) v |= 1ULL << j; return v; }
static long st_two = 0, st_cork[8], st_cycLeft = 0, st_cycLeftTot = 0, st_pairs = 0, st_mismatch = 0, st_actual = 0, st_pred = 0;
static long st_single = 0, st_perm = 0, st_bij = 0, st_zero = 0;
static void process2(void) {
    build();
    if (invertible()) { forms[0]++; return; }
    int s; for (s = 1; s <= 2; s++) if (try_s(s, 0)) break;
    forms[s <= 2 ? s : 3]++;
    if (s != 2) return;
    st_two++;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && apply(rowsR[i], R[j]) == (unsigned)R[i];
    g = 0; for (int L = 2; L <= 6 && !g; L++) for (int s0 = 0; s0 < n && !g; s0++) { path[0] = s0; if (hascyc(s0, s0, 1, L)) g = L; }
    ncyc = 0; if (g) for (int s0 = 0; s0 < n; s0++) { path[0] = s0; dfs(s0, s0, 1); }
    unsigned long long Nr[64], Nt[64], K[64], Lk[64];
    for (int i = 0; i < n; i++) Nr[i] = rowFor(i, R[i]);
    for (int j = 0; j < n; j++) { Nt[j] = 0; for (int i = 0; i < n; i++) if ((Nr[i] >> j) & 1) Nt[j] |= 1ULL << i; }
    int kd = nullspace(Nr, n, n, K); int ld = nullspace(Nt, n, n, Lk);
    st_cork[kd < 7 ? kd : 7]++;
    (void)ld;
    /* each shortest-cycle node set: is the sum of its rows zero (a left-kernel vector)? */
    for (int c = 0; c < ncyc; c++) { unsigned long long sum = 0; for (int i = 0; i < n; i++) if ((cyc[c] >> i) & 1) sum ^= Nr[i]; st_cycLeftTot++; if (!sum) st_cycLeft++; }
    if (kd != 2) return;
    /* pairing vectors v(i, T) in F2^2 */
    #define VEC(dl) ((unsigned)(__builtin_popcountll((dl) & K[0]) & 1) | ((unsigned)(__builtin_popcountll((dl) & K[1]) & 1) << 1))
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
        unsigned long long rest[64]; int m = 0; for (int k = 0; k < n; k++) if (k != i && k != j) rest[m++] = Nr[k];
        int indep = rankRows(rest, m) == m;
        for (int qi = 1; qi < nimg[i]; qi++) for (int qj = 1; qj < nimg[j]; qj++) {
            unsigned Ti = R[i] ^ img[i][qi], Tj = R[j] ^ img[j][qj];
            unsigned vi = VEC(rowFor(i, Ti) ^ Nr[i]), vj = VEC(rowFor(j, Tj) ^ Nr[j]);
            int pred = indep && vi && vj && vi != vj;
            target[i] = Ti; target[j] = Tj; int act = invertible(); target[i] = R[i]; target[j] = R[j];
            st_pairs++; st_actual += act; st_pred += pred; if (act != pred) st_mismatch++;
        }
    }
    /* per-cycle type -> vector map (two cycles expected) */
    if (ncyc != 2) return;
    int map[2][3], ok = 1; for (int c = 0; c < 2; c++) for (int t = 0; t < 3; t++) map[c][t] = -1;
    for (int c = 0; c < 2; c++) for (int i = 0; i < n; i++) if ((cyc[c] >> i) & 1)
        for (int q = 1; q < nimg[i]; q++) {
            unsigned T = R[i] ^ img[i][q]; int t = pctype(i, T);
            int v = (int)VEC(rowFor(i, T) ^ Nr[i]);
            if (v == 0) st_zero++;
            if (map[c][t] < 0) map[c][t] = v; else if (map[c][t] != v) ok = 0;
        }
    if (!ok) return;
    st_single++;
    int bij = 1; for (int c = 0; c < 2; c++) { if (map[c][0] < 1 || map[c][1] < 1 || map[c][2] < 1) bij = 0; if (map[c][0] == map[c][1] || map[c][0] == map[c][2] || map[c][1] == map[c][2]) bij = 0; }
    st_bij += bij;
    if (bij && map[0][0] == map[1][0] && map[0][1] == map[1][2] && map[0][2] == map[1][1]) st_perm++;
}
static void report2(void) {
    printf("two-repair forms %ld; corank histogram:", st_two); for (int k = 0; k < 8; k++) if (st_cork[k]) printf(" %d: %ld", k, st_cork[k]); printf("\n");
    printf("shortest-cycle node sets whose rows sum to zero: %ld of %ld\n", st_cycLeft, st_cycLeftTot);
    printf("modified pairs tested %ld: actually invertible %ld, predicted by the pairing lemma %ld, mismatches %ld\n", st_pairs, st_actual, st_pred, st_mismatch);
    printf("forms where v depends only on (cycle, type): %ld; with Z, Pc, Pn mapped bijectively onto F2^2 minus 0 on each cycle: %ld; with cycle-2 map = cycle-1 map composed with Pc <-> Pn: %ld; zero vectors seen: %ld\n",
           st_single, st_bij, st_perm, st_zero);
}

/* ---- Round 1747 (R787): cycle row sums on all forms ---- */
static long q_forms = 0, q_sing = 0, q_cyc3forms = 0, q_c3 = 0, q_c3zero = 0, q_c4 = 0, q_c4zero = 0, q_c4zeroNo3 = 0, q_c4tot_no3 = 0;
static long q_invWith3 = 0, q_cork_eq_span = 0, q_cork_eq_nu = 0, q_span_in_left = 0, q_singNo3 = 0, q_singChecked = 0;
static long q_corkHist[8], q_badForms = 0, q_badSupp[64], q_badCont = 0, q_badExtra[64], q_badNc3[16], q_badZero = 0, q_badAllOnes = 0;
static unsigned long long q_badKey[8]; static int q_nbad = 0;
static void process3(void) {
    build(); q_forms++;
    unsigned long long Nr[64], Nt[64], K[64], Lk[64];
    for (int i = 0; i < n; i++) Nr[i] = rowFor(i, R[i]);
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && apply(rowsR[i], R[j]) == (unsigned)R[i];
    /* 3-cycles (canonical: smallest node first) */
    unsigned long long cs[4096]; int nc3 = 0, bad = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int k = i + 1; k < n; k++) if (k != j && arc[i][j] && arc[j][k] && arc[k][i]) {
        q_c3++; unsigned long long sum = Nr[i] ^ Nr[j] ^ Nr[k]; if (!sum) q_c3zero++; else bad = 1;
        unsigned long long m = (1ULL << i) | (1ULL << j) | (1ULL << k); int dup = 0; for (int t = 0; t < nc3; t++) if (cs[t] == m) dup = 1; if (!dup && nc3 < 4096) cs[nc3++] = m;
    }
    long c4 = 0, c4z = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (arc[i][j]) for (int k = i + 1; k < n; k++) if (k != j && arc[j][k]) for (int l = i + 1; l < n; l++) if (l != j && l != k && arc[k][l] && arc[l][i]) {
        c4++; if (!(Nr[i] ^ Nr[j] ^ Nr[k] ^ Nr[l])) c4z++;
    }
    q_c4 += c4; q_c4zero += c4z; if (!nc3) { q_c4tot_no3 += c4; q_c4zeroNo3 += c4z; }
    if (bad) { q_badForms++; if (q_nbad < 8) { unsigned long long key = 0; for (int b = 0; b < nb && b < 64; b++) if (a[b]) key |= 1ULL << b; q_badKey[q_nbad++] = key; } }
    int rk = rankRows(Nr, n); int cork = n - rk;
    if (nc3) { q_cyc3forms++; if (cork == 0) q_invWith3++; }
    if (!cork) return;
    q_sing++; q_corkHist[cork < 7 ? cork : 7]++;
    if (!nc3) { q_singNo3++; return; }
    q_singChecked++;
    /* span of 3-cycle indicators */
    int sp = rankRows(cs, nc3);
    if (sp == cork) q_cork_eq_span++;
    /* nu: maximum disjoint packing of 3-cycle node sets */
    ncyc = nc3; for (int t = 0; t < nc3; t++) cyc[t] = cs[t];
    int nu = pack(0, 0); if (nu == cork) q_cork_eq_nu++;
    /* are all cycle indicators in the left kernel? (true iff their rows sum to zero) */
    int inl = 1; for (int t = 0; t < nc3; t++) { unsigned long long s = 0; for (int i = 0; i < n; i++) if ((cs[t] >> i) & 1) s ^= Nr[i]; if (s) inl = 0; }
    q_span_in_left += inl;
    if (!inl && cork == 1) {
        for (int j = 0; j < n; j++) { Nt[j] = 0; for (int i = 0; i < n; i++) if ((Nr[i] >> j) & 1) Nt[j] |= 1ULL << i; }
        int ld = nullspace(Nt, n, n, Lk);
        if (ld == 1) {
            int sz = __builtin_popcountll(Lk[0]); q_badSupp[sz < 63 ? sz : 63]++;
            int cont = 1; for (int t = 0; t < nc3; t++) if ((cs[t] & Lk[0]) != cs[t]) cont = 0; q_badCont += cont;
            /* do the extra support nodes form, with part of the cycle, another short cycle? count support nodes on no 3-cycle */
            unsigned long long all3 = 0; for (int t = 0; t < nc3; t++) all3 |= cs[t];
            q_badExtra[__builtin_popcountll(Lk[0] & ~all3) < 63 ? __builtin_popcountll(Lk[0] & ~all3) : 63]++;
            q_badNc3[nc3 < 15 ? nc3 : 15]++;
            q_badZero += (R[0] == 0) && (Lk[0] & 1);
            { unsigned long long s3 = 0; for (int i = 0; i < n; i++) if ((cs[0] >> i) & 1) s3 ^= Nr[i]; q_badAllOnes += (s3 == ((n == 64) ? ~0ULL : ((1ULL << n) - 1))); }
        }
    }
    (void)Nt; (void)K; (void)Lk;
}
static void report3(void) {
    printf("forms %ld; singular %ld (corank:", q_forms, q_sing); for (int k = 0; k < 8; k++) if (q_corkHist[k]) printf(" %d: %ld", k, q_corkHist[k]); printf(")\n");
    printf("directed 3-cycles %ld, rows summing to zero %ld; forms with a 3-cycle %ld, of which invertible %ld; forms with a bad 3-cycle %ld\n", q_c3, q_c3zero, q_cyc3forms, q_invWith3, q_badForms);
    printf("directed 4-cycles %ld, rows summing to zero %ld; in forms without 3-cycles: %ld, zero %ld\n", q_c4, q_c4zero, q_c4tot_no3, q_c4zeroNo3);
    printf("singular forms without a 3-cycle %ld; singular forms with 3-cycles %ld: cycle indicators in left kernel %ld, corank = dim span of 3-cycle indicators %ld, corank = nu %ld\n",
           q_singNo3, q_singChecked, q_span_in_left, q_cork_eq_span, q_cork_eq_nu);
    printf("corank-1 forms whose 3-cycle indicators are not all in the left kernel: left-kernel support sizes:");
    for (int k = 0; k < 64; k++) if (q_badSupp[k]) printf(" %d: %ld", k, q_badSupp[k]); printf("; support contains all 3-cycles: %ld; extra support nodes on no 3-cycle:", q_badCont);
    for (int k = 0; k < 64; k++) if (q_badExtra[k]) printf(" %d: %ld", k, q_badExtra[k]); printf("; number of 3-cycle node sets:");
    for (int k = 0; k < 16; k++) if (q_badNc3[k]) printf(" %d: %ld", k, q_badNc3[k]); printf("\n");
    printf("  of these: left-kernel vector contains the zero fibre x = 0: %ld; 3-cycle row sum equals the all-ones row (the row of x = 0): %ld\n", q_badZero, q_badAllOnes);
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: ./r1745 d E  or  ./r1745 d H restarts steps maxcollect seed\n"); return 1; }
    d = atoi(argv[1]); nb = 0;
    for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
    if (argv[2][0] == 'L') {
        /* lift: collect d = 4 forms needing >= 2 modifications, embed into d = 5 with random new coefficients (those involving coordinate 4) */
        if (argc < 6) { fprintf(stderr, "L mode: ./r1745 5 L samples density seed\n"); return 1; }
        int samples = atoi(argv[3]); int dens = atoi(argv[4]);
        unsigned long long st = 88172645463325252ULL ^ (unsigned long long)atol(argv[5]) * 2654435761ULL;
        int D5 = d; static unsigned long long keys4[4000]; int nk = 0;
        d = 4; nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
        for (unsigned long long f = 0; f < (1ULL << nb); f++) {
            for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1;
            build(); if (invertible() || try_s(1, 0)) continue;
            if (nk < 4000) keys4[nk++] = f;
        }
        fprintf(stderr, "d=4 forms needing >= 2: %d\n", nk);
        static int K4[64], I4[64], J4[64]; int nb4 = nb; for (int b = 0; b < nb4; b++) { K4[b] = bk[b]; I4[b] = bi[b]; J4[b] = bj[b]; }
        d = D5; nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; }
        for (int t = 0; t < nk; t++) for (int smp = 0; smp < samples; smp++) {
            for (int b = 0; b < nb; b++) a[b] = (RND2() % 100) < (unsigned long long)dens;
            for (int b = 0; b < nb; b++) if (bk[b] < 4 && bj[b] < 4) a[b] = 0;
            for (int b4 = 0; b4 < nb4; b4++) if ((keys4[t] >> b4) & 1) for (int b = 0; b < nb; b++) if (bk[b] == K4[b4] && bi[b] == I4[b4] && bj[b] == J4[b4]) a[b] = 1;
            process3();
        }
    } else if (argv[2][0] == 'E') {
        for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; process3(); }
    } else {
        if (argc < 7) { fprintf(stderr, "H mode needs restarts steps maxcollect seed\n"); return 1; }
        int restarts = atoi(argv[3]); long steps = atol(argv[4]); int maxcollect = atoi(argv[5]);
        unsigned long long st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        #define RND() (st ^= st << 13, st ^= st >> 7, st ^= st << 17, st)
        for (int run = 0; run < restarts && nseen < maxcollect; run++) {
            int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
            for (int b = 0; b < nb; b++) a[b] = (RND() % 100) < (unsigned long long)dens;
            int cur = -1;
            for (long step = 0; step <= steps && nseen < maxcollect; step++) {
                int flip = -1; if (step) { flip = RND() % nb; a[flip] ^= 1; }
                build();
                int cork = n - rankN();
                if (cork >= cur) cur = cork; else if (flip >= 0) { a[flip] ^= 1; continue; }
                if (cork == 0) continue;
                unsigned long long key = 1469598103934665603ULL; for (int b = 0; b < nb; b++) key = (key ^ (unsigned long long)(a[b] + 2 * b + 1)) * 1099511628211ULL;
                int dup = 0; for (int k = 0; k < nseen; k++) if (seen[k] == key) { dup = 1; break; }
                if (dup) continue;
                seen[nseen++] = key;
                process3();
                if (nseen % 50 == 0) { fprintf(stderr, "collected %d two-repair %ld\n", nseen, two); }
            }
        }
    }
    const char *nm = "ZPO";
    printf("d=%d mode %s: forms by minimal modifications: 0: %ld 1: %ld 2: %ld 3: %ld more: %ld\n", d, argv[2], forms[0], forms[1], forms[2], forms[3], forms[4]);
    printf("two-repair forms %ld\n", two);
    for (int L = 0; L < 8; L++) if (gcnt[L]) printf("  shortest cycle length %d: %ld\n", L, gcnt[L]);
    for (int k = 0; k < 16; k++) if (ncycHist[k]) printf("  shortest-cycle node sets %d%s: %ld\n", k, k == 15 ? "+" : "", ncycHist[k]);
    for (int k = 0; k < 8; k++) if (nucnt[k]) printf("  nu (disjoint packing) %d: %ld\n", k, nucnt[k]);
    printf("  forms with overlapping shortest cycles: %ld; two-repair forms with nu = 1 (C1523 violation): %ld\n", overlapForms, nu1two);
    printf("repairing pairs by type:"); for (int u = 0; u < 3; u++) for (int v = u; v < 3; v++) printf(" %c%c %ld", nm[u], nm[v], pairType[u][v]); printf("\n");
    printf("repairing pairs by relation: D (disjoint cycles) %ld, S (same cycle) %ld, X (other) %ld\n", pairRel[0], pairRel[1], pairRel[2]);
    printf("C1523 weak: holds %ld, fails %ld, no conforming choice %ld; strong (every conforming choice repairs): %ld; conforming choices %ld, repairing %ld\n",
           weakOK, two - weakOK - weakNA, weakNA, strongOK, confTot, confRep);
    const char *pn[3] = {"Z", "Pc", "Pn"};
    for (int u = 0; u < 3; u++) for (int v = u; v < 3; v++) if (confPat[u][v]) printf("  conforming %s/%s: %ld choices, %ld repair\n", pn[u], pn[v], confPat[u][v], confPatRep[u][v]);
    report3();
    return 0;
}
