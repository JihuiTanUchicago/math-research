/* Round 1795 (R835): C1542 tests (clean odd repairs, invertible W among odd choices). Round 1794 (R834): C1541 tests. Round 1792 (R832): repair criterion for C1521, C1523 via the left-kernel theorem R831. Built from r1783_span.c. Round 1783 header: spanning test C1525e. For every singular form, the full pendant-tree vectors (uniform rule) of all directed cycles of length 3 to 6 are computed; reports whether they lie in the left kernel of N and whether they span it (rank deficit histogram). Built from r1782_rowsL.c (round 1782 header: depth-1 formula F(1) and row categories). Original header of r1779_tree.c follows.
   Round 1779 (R819): test of the hypotheses of R818 beyond one linear family. For every form, every directed 3-cycle C, build the pendant tree
   with the uniform rule (T0 = C; T1 = S = pendants u with exactly one arc c -> u from C, no arc u -> C, u + c outside R_2;
   for k >= 2: L(k) = points outside E(k) = C + T1 + ... + T(k-1) with no arc to or from C, no arc to E(k), no arc from T1..T(k-2), exactly one arc from T(k-1);
   T(k) = members of L(k) whose sum with the parent is outside R_2; Z(k) = points outside E(k) annihilated by C, T1..T(k-2), hit an odd number of times by T(k-1)).
   Records per level k >= 1: (I_k) independence of the nodes of E(k) + T(k); (N_k) (k >= 2) Z(k) disjoint from span(E(k));
   Z(k) = L(k) = T(k) (k >= 2); F(k): (1_C + 1_T1 + ... + 1_T(k)) N = 1_Z(k+1) with Z(k+1) = points outside E(k+1) annihilated by E(k), hit oddly by T(k);
   and, when (I) or (N) fails, whether F(k) still holds. Forms with more than 64 points of R_2 are skipped (counted).
   Modes: ./r1779 d E (exhaustive, d <= 4); ./r1779 d H restarts steps maxcollect seed (hill climbing on the corank);
          ./r1779 d L restarts steps maxcollect seed lifts density (d = 5 singular forms lifted to d);
          ./r1779 d S restarts steps maxcollect seed d1 pairs (direct sums of two hill-climbed forms of dimensions d1 and d - d1). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d, nb; static int bk[512], bi[512], bj[512]; static unsigned char a[512];
static void setd(int dd) { d = dd; nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; } }
static int bidx(int k, int i, int j) { for (int b = 0; b < nb; b++) if (bk[b] == k && bi[b] == i && bj[b] == j) return b; return -1; }
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) rows[k] = ((x >> k) & 1) ? (1u << k) : 0;
    for (int b = 0; b < nb; b++) if (a[b]) {
        if ((x >> bi[b]) & 1) rows[bk[b]] ^= 1u << bj[b];
        if ((x >> bj[b]) & 1) rows[bk[b]] ^= 1u << bi[b];
    }
}
static unsigned apply(unsigned rows[], unsigned z) { unsigned out = 0; for (int k = 0; k < d; k++) if (__builtin_popcount(rows[k] & z) & 1) out |= 1u << k; return out; }
static int insert(unsigned long long *piv, unsigned long long v) { while (v) { int c = __builtin_ctzll(v); if (!piv[c]) { piv[c] = v; return 1; } v ^= piv[c]; } return 0; }
static int rankRows(unsigned long long rows[], int m) { unsigned long long piv[64] = {0}; int rk = 0; for (int i = 0; i < m; i++) rk += insert(piv, rows[i]); return rk; }
static int n, overflow; static int R[64]; static unsigned rowsR[64][8]; static int pos[256]; static unsigned long long Nr[64]; static unsigned char arc[64][64];
static void build(void) {
    n = 0; overflow = 0; for (int x = 0; x < (1 << d); x++) pos[x] = -1;
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows);
        unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
        if (r > 2) continue;
        if (n == 64) { overflow = 1; return; }
        for (int i = 0; i < d; i++) rowsR[n][i] = rows[i];
        R[n] = x; pos[x] = n; n++;
    }
    for (int i = 0; i < n; i++) { Nr[i] = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == (unsigned)R[i]) Nr[i] |= 1ULL << j; }
}
static unsigned B(int i, int j) { return apply(rowsR[i], R[j]); } /* B(R[i], R[j]) */
static int inSpan(unsigned long long mask, unsigned v) { unsigned long long piv[64] = {0}; for (int i = 0; i < n; i++) if ((mask >> i) & 1) insert(piv, (unsigned long long)R[i]); return !insert(piv, v); }
static int indep(unsigned long long mask) { unsigned long long piv[64] = {0}; int rk = 0; for (int i = 0; i < n; i++) if ((mask >> i) & 1) rk += insert(piv, (unsigned long long)R[i]); return rk == __builtin_popcountll(mask); }
static long F = 0, skipped = 0, formsC3 = 0, cyc3 = 0, maxDepth = 0, depthHist[8];
static long lev[8], Ibad[8], Nbad[8], ZTbad[8], Fbad[8], FbadWithIN[8], FokDespite[8], leftOK = 0, leftBad = 0, Zempty_noT = 0;
static void tree(unsigned long long C) {
    int c[3], m = 0; for (int i = 0; i < n; i++) if ((C >> i) & 1) c[m++] = i;
    unsigned long long T[8]; int par[64]; T[0] = C;
    unsigned long long S = 0;
    for (int u = 0; u < n; u++) if (!((C >> u) & 1)) {
        int in = 0, out = 0, cc = -1; for (int t = 0; t < 3; t++) { if (arc[c[t]][u]) { in++; cc = c[t]; } out += arc[u][c[t]]; }
        if (in == 1 && out == 0 && pos[R[u] ^ R[cc]] < 0) { S |= 1ULL << u; par[u] = cc; }
    }
    T[1] = S; int depth = 1;
    /* level 1 checks: (I_1) and F(1) */
    for (int k = 1; k < 7; k++) {
        unsigned long long E = 0; for (int j = 0; j < k; j++) E |= T[j];          /* E(k) */
        if (k >= 2) {
            unsigned long long earlier = 0; for (int j = 0; j < k - 1; j++) earlier |= T[j];
            unsigned long long prev = T[k - 1], Lk = 0, Tk = 0, Zk = 0;
            for (int v = 0; v < n; v++) if (!((E >> v) & 1)) {
                int hits = 0, p = -1; for (int q = 0; q < n; q++) if (((prev >> q) & 1) && arc[q][v]) { hits++; p = q; }
                int ann = 1; for (int q = 0; q < n; q++) if (((earlier >> q) & 1) && B(v, q)) { ann = 0; break; }
                if (ann && (hits & 1)) Zk |= 1ULL << v;
                if (hits != 1) continue;
                int bad = 0;
                for (int t = 0; t < 3; t++) if (arc[c[t]][v] || arc[v][c[t]]) bad = 1;
                for (int q = 0; q < n && !bad; q++) { if (((E >> q) & 1) && arc[v][q]) bad = 1; if (((earlier >> q) & 1) && arc[q][v]) bad = 1; }
                if (bad) continue;
                Lk |= 1ULL << v; par[v] = p;
                if (pos[R[v] ^ R[p]] < 0) Tk |= 1ULL << v;
            }
            if (!Zk && !Tk) break;
            T[k] = Tk; depth = k; lev[k]++;
            int nb_ = 0; for (int v = 0; v < n; v++) if (((Zk >> v) & 1) && inSpan(E, (unsigned)R[v])) nb_ = 1;
            Nbad[k] += nb_;
            if (!(Zk == Tk && Tk == Lk)) ZTbad[k]++;
            if (!Tk) Zempty_noT++;
        } else lev[1]++;
        unsigned long long E2 = E | T[k];
        int ib = !indep(E2); Ibad[k] += ib;
        /* F(k) */
        unsigned long long acc = 0; for (int i = 0; i < n; i++) if ((E2 >> i) & 1) acc ^= Nr[i];
        unsigned long long Znext = 0;
        for (int v = 0; v < n; v++) if (!((E2 >> v) & 1)) {
            int ann = 1; for (int q = 0; q < n; q++) if (((E >> q) & 1) && B(v, q)) { ann = 0; break; }
            int hits = 0; for (int q = 0; q < n; q++) if (((T[k] >> q) & 1) && arc[q][v]) hits++;
            if (ann && (hits & 1)) Znext |= 1ULL << v;
        }
        int fb = (acc != Znext); Fbad[k] += fb;
        if (ib) { if (fb) FbadWithIN[k]++; else FokDespite[k]++; }
        if (!T[k]) break;
    }
    unsigned long long all = 0; for (int j = 0; j <= depth; j++) all |= T[j];
    unsigned long long acc = 0; for (int i = 0; i < n; i++) if ((all >> i) & 1) acc ^= Nr[i];
    if (acc == 0) leftOK++; else leftBad++;
    depthHist[depth]++; if (depth > maxDepth) maxDepth = depth;
}
/* full pendant tree (uniform rule) of a directed L-cycle given in cycle order; returns the tree vector as a bitmask over R_2 */
static unsigned long long treeVec(int *cyc, int L) {
    unsigned long long C = 0; for (int t = 0; t < L; t++) C |= 1ULL << cyc[t];
    unsigned long long S = 0;
    for (int u = 0; u < n; u++) if (!((C >> u) & 1)) {
        int in = 0, out = 0, cc = -1; for (int t = 0; t < L; t++) { if (arc[cyc[t]][u]) { in++; cc = cyc[t]; } out += arc[u][cyc[t]]; }
        if (in == 1 && out == 0 && pos[R[u] ^ R[cc]] < 0) S |= 1ULL << u;
    }
    unsigned long long T[16]; T[0] = C; T[1] = S; int depth = 1;
    for (int k = 2; k < 16 && T[k - 1]; k++) {
        unsigned long long E = 0, earlier = 0; for (int j = 0; j < k; j++) E |= T[j]; for (int j = 0; j < k - 1; j++) earlier |= T[j];
        unsigned long long prev = T[k - 1], Tk = 0;
        for (int v = 0; v < n; v++) if (!((E >> v) & 1)) {
            int hits = 0, p = -1; for (int q = 0; q < n; q++) if (((prev >> q) & 1) && arc[q][v]) { hits++; p = q; }
            if (hits != 1) continue;
            int bad = 0;
            for (int t = 0; t < L; t++) if (arc[cyc[t]][v] || arc[v][cyc[t]]) bad = 1;
            for (int q = 0; q < n && !bad; q++) { if (((E >> q) & 1) && arc[v][q]) bad = 1; if (((earlier >> q) & 1) && arc[q][v]) bad = 1; }
            if (bad) continue;
            if (pos[R[v] ^ R[p]] < 0) Tk |= 1ULL << v;
        }
        T[k] = Tk; if (Tk) depth = k;
    }
    unsigned long long all = 0; for (int j = 0; j <= depth; j++) all |= T[j];
    return all;
}
/* round 1792: repair criterion. One fibre x_C on each directed cycle C, new row r'(x) = [M_x y = x + c] with c in im M_x (c != 0);
   N' invertible iff the pairing matrix W[C][C'] = (r'(x_C) - r(x_C)) . rho_C' is invertible, rho a basis of the right kernel of N (R832). */
#define MAXCY 8
static int cycNodes[MAXCY][9], cycLen[MAXCY], ncy; static unsigned long long cycMask[MAXCY]; static int pathL[9];
static void dfsL(int start, int cur, int len, int L) {
    if (len == L) { if (arc[cur][start] && ncy < MAXCY) { unsigned long long m = 0; for (int p = 0; p < L; p++) m |= 1ULL << pathL[p];
        for (int k = 0; k < ncy; k++) if (cycMask[k] == m) return;
        cycMask[ncy] = m; cycLen[ncy] = L; for (int p = 0; p < L; p++) cycNodes[ncy][p] = pathL[p]; ncy++; } return; }
    for (int v = start + 1; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (pathL[p] == v) used = 1; if (used) continue; pathL[len] = v; dfsL(start, v, len + 1, L); }
}
static unsigned long long rowFor(int xi, unsigned target) { unsigned long long r = 0; for (int j = 0; j < n; j++) if (apply(rowsR[xi], R[j]) == target) r |= 1ULL << j; return r; }
static int rightKernel(unsigned long long *basis) {
    /* columns of N as rows of N^T; right kernel of N = vectors z with N z = 0, i.e. for every row i, popcount(Nr[i] & z) even */
    unsigned long long M[64]; for (int i = 0; i < n; i++) M[i] = Nr[i];
    int pc[64], rk = 0;
    for (int c = 0; c < n && rk < n; c++) { int p = -1; for (int i = rk; i < n; i++) if ((M[i] >> c) & 1) { p = i; break; } if (p < 0) continue;
        unsigned long long t = M[p]; M[p] = M[rk]; M[rk] = t; for (int i = 0; i < n; i++) if (i != rk && ((M[i] >> c) & 1)) M[i] ^= M[rk]; pc[rk++] = c; }
    int isp[64] = {0}; for (int i = 0; i < rk; i++) isp[pc[i]] = 1; int nb2 = 0;
    for (int f = 0; f < n; f++) if (!isp[f]) { unsigned long long z = 1ULL << f; for (int i = 0; i < rk; i++) if ((M[i] >> f) & 1) z |= 1ULL << pc[i]; basis[nb2++] = z; }
    return nb2;
}
/* round 1794: C1541 (i) spans of distinct cycles meet only in 0; (ii) odd pairings of predecessor-type repairs with the cycle-local right-kernel vector */
/* round 1795: C1542. Per cycle: odd predecessor-type choices (x, c), clean ones (x and x + c outside the spans of all other cycles);
   per form: is there a one-per-cycle choice among odd choices with invertible pairing matrix W (rows delta_C, columns the local right-kernel vectors z_C2). */
static long ruleTried = 0, ruleInv = 0, nodesInOtherSpan = 0, nodesTot = 0, singular = 0, excluded = 0, cycTot[9], cycClean[9], formsAllClean = 0, formsNotAllClean = 0, formsOddInv = 0, formsOddNoInv = 0, offDiag = 0, offDiagNZ = 0;
static void process(void) {
    build(); F++;
    if (overflow) { skipped++; return; }
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && ((Nr[i] >> j) & 1);
    int cork = n - rankRows(Nr, n);
    if (!cork) return;
    singular++;
    ncy = 0; for (int L = 3; L <= 8; L++) for (int s = 0; s < n; s++) { pathL[0] = s; dfsL(s, s, 1, L); }
    if (ncy != cork || cork > 4) { excluded++; return; }
    unsigned long long rho[64]; int nr = rightKernel(rho);
    unsigned long long spanM[MAXCY], z[MAXCY]; unsigned long long pivs[MAXCY][64];
    for (int k = 0; k < ncy; k++) {
        memset(pivs[k], 0, sizeof pivs[k]); for (int p = 0; p < cycLen[k]; p++) insert(pivs[k], (unsigned long long)R[cycNodes[k][p]]);
        spanM[k] = 0; for (int v = 0; v < n; v++) { unsigned long long p2[64]; memcpy(p2, pivs[k], sizeof p2); if (!insert(p2, (unsigned long long)R[v])) spanM[k] |= 1ULL << v; }
        int nl = 0; z[k] = 0;
        for (int code = 1; code < (1 << nr); code++) { unsigned long long zz = 0; for (int j = 0; j < nr; j++) if ((code >> j) & 1) zz ^= rho[j]; if (!(zz & ~spanM[k])) { z[k] = zz; nl++; } }
        if (nl != 1) { excluded++; return; }
    }
    /* cycle nodes lying in the span of another cycle */
    for (int k = 0; k < ncy; k++) for (int p = 0; p < cycLen[k]; p++) { nodesTot++; int in = 0;
        for (int k2 = 0; k2 < ncy; k2++) if (k2 != k) { unsigned long long p2[64]; memcpy(p2, pivs[k2], sizeof p2); if (!insert(p2, (unsigned long long)R[cycNodes[k][p]])) in = 1; }
        nodesInOtherSpan += in; }
    /* explicit rule (R835): on each cycle any node x, new row [M_x y = pred(x)]; all one-per-cycle node combinations */
    { long tot = 1; for (int k = 0; k < ncy; k++) tot *= cycLen[k];
      for (long code = 0; code < tot; code++) { long cc = code; unsigned long long Np[64]; for (int i = 0; i < n; i++) Np[i] = Nr[i];
        for (int k = 0; k < ncy; k++) { int pp = cc % cycLen[k]; cc /= cycLen[k]; int xi = cycNodes[k][pp], pi = cycNodes[k][(pp + cycLen[k] - 1) % cycLen[k]]; Np[xi] = rowFor(xi, (unsigned)R[pi]); }
        ruleTried++; if (rankRows(Np, n) == n) ruleInv++; } }
    /* odd choices per cycle */
    unsigned long long dl[MAXCY][32]; int nd[MAXCY]; int allClean = 1;
    for (int k = 0; k < ncy; k++) {
        int L = cycLen[k]; nd[k] = 0; int clean = 0; cycTot[L]++;
        for (int p = 0; p < L; p++) {
            int xi = cycNodes[k][p], pi = cycNodes[k][(p + L - 1) % L];
            for (int typ = 0; typ < 2; typ++) {
                unsigned c = typ == 0 ? (unsigned)R[pi] : (unsigned)(R[xi] ^ R[pi]);
                unsigned long long d = rowFor(xi, (unsigned)R[xi] ^ c) ^ Nr[xi];
                if (!(__builtin_popcountll(d & z[k]) & 1)) continue;
                dl[k][nd[k]++] = d;
                int cl = 1;
                for (int k2 = 0; k2 < ncy; k2++) if (k2 != k) {
                    unsigned long long p2[64]; memcpy(p2, pivs[k2], sizeof p2); if (!insert(p2, (unsigned long long)R[xi])) cl = 0;
                    memcpy(p2, pivs[k2], sizeof p2); if (!insert(p2, (unsigned long long)(R[xi] ^ c))) cl = 0;
                }
                clean |= cl;
            }
        }
        if (clean) cycClean[L]++; else allClean = 0;
    }
    if (allClean) formsAllClean++; else formsNotAllClean++;
    /* one-per-cycle among odd choices: invertible W? */
    long total = 1; for (int k = 0; k < ncy; k++) total *= nd[k];
    int found = 0;
    for (long code = 0; code < total && !found; code++) {
        long cc = code; unsigned long long W[MAXCY];
        for (int k = 0; k < ncy; k++) { int ch = cc % nd[k]; cc /= nd[k]; W[k] = 0; for (int k2 = 0; k2 < ncy; k2++) if (__builtin_popcountll(dl[k][ch] & z[k2]) & 1) W[k] |= 1ULL << k2;
            for (int k2 = 0; k2 < ncy; k2++) if (k2 != k) { offDiag++; if ((W[k] >> k2) & 1) offDiagNZ++; } }
        if (rankRows(W, ncy) == ncy) found = 1;
    }
    if (found) formsOddInv++; else formsOddNoInv++;
}
static void report(void) {
    printf("forms %ld (skipped %ld), singular %ld (excluded %ld); cycle nodes %ld, lying in the span of another cycle %ld\n", F, skipped, singular, excluded, nodesTot, nodesInOtherSpan);
    printf(" explicit rule (target pred(x) at one node per cycle): %ld combinations, invertible %ld\n", ruleTried, ruleInv);
    for (int L = 3; L <= 8; L++) if (cycTot[L]) printf(" L=%d: cycles %ld, with a clean odd choice %ld\n", L, cycTot[L], cycClean[L]);
    printf(" forms where every cycle has a clean odd choice: %ld; not: %ld\n", formsAllClean, formsNotAllClean);
    printf(" forms with an invertible W among one-per-cycle odd choices: %ld; without: %ld; off-diagonal entries examined %ld, nonzero %ld\n", formsOddInv, formsOddNoInv, offDiag, offDiagNZ);
}
static unsigned long long st;
#define RND() (st ^= st << 13, st ^= st >> 7, st ^= st << 17, st)
static unsigned long long seenK[200000]; static int nseen = 0;
static unsigned long long keyOf(void) { unsigned long long key = 1469598103934665603ULL; for (int b = 0; b < nb; b++) key = (key ^ (unsigned long long)(a[b] + 2 * b + 1)) * 1099511628211ULL; return key; }
static int climb(int restarts, long steps, int maxcollect, void (*cb)(void)) {
    for (int run = 0; run < restarts && nseen < maxcollect; run++) {
        int dens = (run % 3 == 0) ? 50 : (run % 3 == 1 ? 10 : 3);
        for (int b = 0; b < nb; b++) a[b] = (RND() % 100) < (unsigned long long)dens;
        int cur = -1;
        for (long step = 0; step <= steps && nseen < maxcollect; step++) {
            int flip = -1; if (step) { flip = RND() % nb; a[flip] ^= 1; }
            build(); if (overflow) { if (flip >= 0) a[flip] ^= 1; continue; }
            int cork = n - rankRows(Nr, n);
            if (cork >= cur) cur = cork; else if (flip >= 0) { a[flip] ^= 1; continue; }
            if (!cork) continue;
            unsigned long long key = keyOf(); int dup = 0; for (int k = 0; k < nseen; k++) if (seenK[k] == key) { dup = 1; break; }
            if (dup) continue; seenK[nseen++] = key; cb();
        }
    }
    return nseen;
}
static unsigned char store[4000][512]; static int nstore = 0;
static void keep(void) { if (nstore < 4000) { memcpy(store[nstore], a, 512); nstore++; } }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    int dd = atoi(argv[1]); char mode = argv[2][0];
    if (mode == 'E') { setd(dd); for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; process(); } }
    else if (mode == 'H') {
        if (argc < 7) { fprintf(stderr, "H needs restarts steps maxcollect seed\n"); return 1; }
        setd(dd); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), process);
    } else if (mode == 'L') {
        if (argc < 9) { fprintf(stderr, "L needs restarts steps maxcollect seed lifts density\n"); return 1; }
        setd(5); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), keep);
        int K5[64], I5[64], J5[64], nb5 = nb; for (int b = 0; b < nb5; b++) { K5[b] = bk[b]; I5[b] = bi[b]; J5[b] = bj[b]; }
        setd(dd); int lifts = atoi(argv[7]), dens = atoi(argv[8]);
        fprintf(stderr, "collected %d singular d = 5 forms\n", nstore);
        for (int t = 0; t < nstore; t++) for (int l = 0; l < lifts; l++) {
            for (int b = 0; b < nb; b++) a[b] = (bk[b] < 5 && bj[b] < 5) ? 0 : ((RND() % 100) < (unsigned long long)dens);
            for (int b5 = 0; b5 < nb5; b5++) if (store[t][b5]) a[bidx(K5[b5], I5[b5], J5[b5])] = 1;
            process();
        }
    } else if (mode == 'S') {
        if (argc < 9) { fprintf(stderr, "S needs restarts steps maxcollect seed d1 pairs\n"); return 1; }
        int d1 = atoi(argv[7]), d2 = dd - d1, pairs = atoi(argv[8]);
        st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        setd(d1); climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), keep); int n1 = nstore;
        int K1[512], I1[512], J1[512], nb1 = nb; for (int b = 0; b < nb1; b++) { K1[b] = bk[b]; I1[b] = bi[b]; J1[b] = bj[b]; }
        nseen = 0; setd(d2); climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), keep); int n2 = nstore - n1;
        int K2[512], I2[512], J2[512], nb2 = nb; for (int b = 0; b < nb2; b++) { K2[b] = bk[b]; I2[b] = bi[b]; J2[b] = bj[b]; }
        fprintf(stderr, "collected %d forms of dimension %d and %d of dimension %d\n", n1, d1, n2, d2);
        setd(dd);
        if (n1 && n2) for (int p = 0; p < pairs; p++) {
            int t1 = RND() % n1, t2 = n1 + RND() % n2;
            memset(a, 0, sizeof a);
            for (int b = 0; b < nb1; b++) if (store[t1][b]) a[bidx(K1[b], I1[b], J1[b])] = 1;
            for (int b = 0; b < nb2; b++) if (store[t2][b]) a[bidx(K2[b] + d1, I2[b] + d1, J2[b] + d1)] = 1;
            process();
        }
    }
    printf("d=%d mode %c: ", dd, mode);
    report();
    return 0;
}
