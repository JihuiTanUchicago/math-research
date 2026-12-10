/* Round 1805 (R845): F396-type forms, classification of two-modification repairs and the off-support criterion. Round 1804 (R844): dump of F396-type forms and the bounded search up to KMAX modifications. Round 1797 (R837): minimum repair search for N_t (C1543). Round 1796 (R836): the t = 3 analogue: R_t = {x : rank M_x <= t} (t from the environment variable TT, default 3), N_t, arc graph, corank against nu and tau, predecessor rule. Built from r1784_nutau.c. Round 1784 (R824): nu = tau test (corank N against the maximum number of node-disjoint directed cycles nu and the feedback vertex number tau). Built from r1783_span.c. Round 1783 header: spanning test C1525e. For every singular form, the full pendant-tree vectors (uniform rule) of all directed cycles of length 3 to 6 are computed; reports whether they lie in the left kernel of N and whether they span it (rank deficit histogram). Built from r1782_rowsL.c (round 1782 header: depth-1 formula F(1) and row categories). Original header of r1779_tree.c follows.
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
static int TT = 3; /* rank threshold t */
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
        if (r > TT) continue;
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
/* nu (maximum number of node-disjoint directed cycles, lengths 3 to 8 enumerated) versus tau (minimum feedback vertex set, exact by acyclicity test) versus corank N */
static unsigned long long cmask[20000]; static int ncm; static int pathL[9]; static int cord[2000][9], clen[2000];
static void addm(unsigned long long m) { for (int k = 0; k < ncm; k++) if (cmask[k] == m) return; if (ncm < 20000) cmask[ncm++] = m; }
static void dfsL(int start, int cur, int len, int L) {
    if (len == L) { if (arc[cur][start]) { unsigned long long m = 0; for (int p = 0; p < L; p++) m |= 1ULL << pathL[p]; int before = ncm; addm(m); if (ncm > before && ncm <= 2000) { clen[ncm - 1] = L; for (int p = 0; p < L; p++) cord[ncm - 1][p] = pathL[p]; } } return; }
    for (int v = start + 1; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (pathL[p] == v) used = 1; if (used) continue; pathL[len] = v; dfsL(start, v, len + 1, L); }
}
static int acyclicWithout(unsigned long long rem) {
    int indeg[64] = {0}; for (int i = 0; i < n; i++) if (!((rem >> i) & 1)) for (int j = 0; j < n; j++) if (!((rem >> j) & 1) && arc[i][j]) indeg[j]++;
    int stack[64], sp = 0, seen = 0; for (int i = 0; i < n; i++) if (!((rem >> i) & 1) && !indeg[i]) stack[sp++] = i;
    while (sp) { int i = stack[--sp]; seen++; for (int j = 0; j < n; j++) if (!((rem >> j) & 1) && arc[i][j] && !--indeg[j]) stack[sp++] = j; }
    return seen == n - __builtin_popcountll(rem);
}
static int best;
static void pack(int from, unsigned long long used, int cnt) { if (cnt > best) best = cnt; for (int k = from; k < ncm; k++) if (!(cmask[k] & used)) pack(k + 1, used | cmask[k], cnt + 1); }
static int cand[64], ncand;
static int hit(int k, int from, unsigned long long rem) {
    if (k == 0) return acyclicWithout(rem);
    for (int i = from; i < ncand; i++) if (hit(k - 1, i + 1, rem | (1ULL << cand[i]))) return 1;
    return 0;
}
/* round 1797: minimum number of modified witnesses (x in R_t, c in im M_x nonzero, new row [M_x y = x + c]) making N_t invertible */
static unsigned long long rowFor(int xi, unsigned target) { unsigned long long r = 0; for (int j = 0; j < n; j++) if (apply(rowsR[xi], R[j]) == target) r |= 1ULL << j; return r; }
static long fF396 = 0, gBothIn = 0, gMixed = 0, gBothOut = 0, gMixedTot = 0, gMixedAgree = 0;
static long singular = 0, corkH[8], minH[8], noRepair = 0, singleSucc = 0, catRank[4], catCyc[2], catTarget[3];
static int optX[512]; static unsigned long long optRow[512]; static int optRank[512], optCyc[512], optTyp[512]; static int nopt;
static long progress = 0;
static int tryCombo(int k, int from, unsigned long long *Np, int depth) {
    if (depth == k) return rankRows(Np, n) == n;
    for (int o = from; o < nopt; o++) {
        int xi = optX[o]; int dup = 0; for (int q = 0; q < depth; q++) {} /* rows may repeat only once: skip if same fibre already modified */
        unsigned long long save = Np[xi];
        if (save != Nr[xi]) continue;
        Np[xi] = optRow[o];
        if (tryCombo(k, o + 1, Np, depth + 1)) { Np[xi] = save; return 1; }
        Np[xi] = save; (void)dup;
    }
    return 0;
}
static void process(void) {
    build(); F++;
    if (overflow) { skipped++; return; }
    int cork = n - rankRows(Nr, n);
    if (!cork) return;
    singular++; corkH[cork < 7 ? cork : 7]++;
    if (++progress % 200000 == 0) { fprintf(stderr, "progress %ld singular forms\n", progress); }
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && ((Nr[i] >> j) & 1);
    ncm = 0; for (int L = 2; L <= 8; L++) for (int s = 0; s < n; s++) { pathL[0] = s; dfsL(s, s, 1, L); }
    unsigned long long uni = 0; for (int k = 0; k < ncm; k++) uni |= cmask[k];
    /* options */
    nopt = 0;
    for (int xi = 0; xi < n; xi++) {
        unsigned long long piv[64] = {0}; unsigned gens[8]; int ng = 0;
        for (int j = 0; j < d; j++) { unsigned v = apply(rowsR[xi], 1u << j); if (insert(piv, v)) gens[ng++] = v; }
        for (int m = 1; m < (1 << ng); m++) {
            unsigned c = 0; for (int q = 0; q < ng; q++) if ((m >> q) & 1) c ^= gens[q];
            if (nopt >= 512) break;
            optX[nopt] = xi; optRow[nopt] = rowFor(xi, (unsigned)R[xi] ^ c); optRank[nopt] = ng; optCyc[nopt] = (int)((uni >> xi) & 1);
            int typ = 2; if (c == (unsigned)R[xi]) typ = 0; else { for (int u = 0; u < n; u++) if (arc[u][xi] && (unsigned)R[u] == ((unsigned)R[xi] ^ c) && ((uni >> u) & 1)) typ = 1; }
            optTyp[nopt] = typ; nopt++;
        }
    }
    unsigned long long Np[64]; for (int i = 0; i < n; i++) Np[i] = Nr[i];
    int found = 0;
    if (cork == 1) {
        for (int o = 0; o < nopt; o++) { Np[optX[o]] = optRow[o]; if (rankRows(Np, n) == n) { found = 1; singleSucc++; catRank[optRank[o]]++; catCyc[optCyc[o]]++; catTarget[optTyp[o]]++; } Np[optX[o]] = Nr[optX[o]]; }
        if (found) { minH[1]++; return; }
    }
    if (cork == 1) {
        /* round 1804: dump the F396-type form (corank 1, no single repair) */
        unsigned long long NT[64]; for (int j = 0; j < n; j++) { NT[j] = 0; for (int i = 0; i < n; i++) if ((Nr[i] >> j) & 1) NT[j] |= 1ULL << i; }
        /* left kernel by brute force over vectors is too large; use elimination on N^T */
        unsigned long long Mt[64]; for (int i = 0; i < n; i++) Mt[i] = NT[i]; int pc[64], rk = 0;
        for (int c = 0; c < n && rk < n; c++) { int p = -1; for (int i = rk; i < n; i++) if ((Mt[i] >> c) & 1) { p = i; break; } if (p < 0) continue; unsigned long long t = Mt[p]; Mt[p] = Mt[rk]; Mt[rk] = t; for (int i = 0; i < n; i++) if (i != rk && ((Mt[i] >> c) & 1)) Mt[i] ^= Mt[rk]; pc[rk++] = c; }
        int isp[64] = {0}; for (int i = 0; i < rk; i++) isp[pc[i]] = 1; unsigned long long v = 0;
        for (int f = 0; f < n; f++) if (!isp[f]) { v = 1ULL << f; for (int i = 0; i < rk; i++) if ((Mt[i] >> f) & 1) v |= 1ULL << pc[i]; break; }
        unsigned long long M2[64]; for (int i = 0; i < n; i++) M2[i] = Nr[i]; rk = 0;
        for (int c = 0; c < n && rk < n; c++) { int p = -1; for (int i = rk; i < n; i++) if ((M2[i] >> c) & 1) { p = i; break; } if (p < 0) continue; unsigned long long t = M2[p]; M2[p] = M2[rk]; M2[rk] = t; for (int i = 0; i < n; i++) if (i != rk && ((M2[i] >> c) & 1)) M2[i] ^= M2[rk]; pc[rk++] = c; }
        int isp2[64] = {0}; for (int i = 0; i < rk; i++) isp2[pc[i]] = 1; unsigned long long rho = 0;
        for (int f = 0; f < n; f++) if (!isp2[f]) { rho = 1ULL << f; for (int i = 0; i < rk; i++) if ((M2[i] >> f) & 1) rho |= 1ULL << pc[i]; break; }
        /* round 1805: classify two-modification repairs and test the off-support criterion:
           for x2 outside supp v with change delta2 and x1 in supp v with change delta1, N' is invertible iff
           delta2 . rho = 1 and delta1 . rho2 = 1, where rho2 is the solution of N z = e_x2 with delta2 . z = 1 */
        fF396++;
        long both_in = 0, mixed = 0, both_out = 0, mixedPred = 0, mixedAgree = 0, mixedTot = 0;
        for (int o1 = 0; o1 < nopt; o1++) for (int o2 = o1 + 1; o2 < nopt; o2++) if (optX[o1] != optX[o2]) {
            for (int i = 0; i < n; i++) Np[i] = Nr[i]; Np[optX[o1]] = optRow[o1]; Np[optX[o2]] = optRow[o2];
            int inv = rankRows(Np, n) == n;
            int in1 = (v >> optX[o1]) & 1, in2 = (v >> optX[o2]) & 1;
            if (inv) { if (in1 && in2) both_in++; else if (!in1 && !in2) both_out++; else mixed++; }
            if (in1 != in2) {
                int oi = in1 ? o1 : o2, oo = in1 ? o2 : o1; int x2 = optX[oo];
                unsigned long long d1 = optRow[oi] ^ Nr[optX[oi]], d2 = optRow[oo] ^ Nr[x2];
                int pred = 0;
                if (__builtin_popcountll(d2 & rho) & 1) {
                    /* solve N z = e_x2 */
                    unsigned long long A[64]; for (int i = 0; i < n; i++) A[i] = Nr[i];
                    unsigned long long rhs = 1ULL << x2; int pc2[64], rk2 = 0; unsigned long long rb[64]; for (int i = 0; i < n; i++) rb[i] = (rhs >> i) & 1;
                    for (int c = 0; c < n && rk2 < n; c++) { int p = -1; for (int i = rk2; i < n; i++) if ((A[i] >> c) & 1) { p = i; break; } if (p < 0) continue;
                        unsigned long long t = A[p]; A[p] = A[rk2]; A[rk2] = t; unsigned long long tb = rb[p]; rb[p] = rb[rk2]; rb[rk2] = tb;
                        for (int i = 0; i < n; i++) if (i != rk2 && ((A[i] >> c) & 1)) { A[i] ^= A[rk2]; rb[i] ^= rb[rk2]; } pc2[rk2++] = c; }
                    int consistent = 1; for (int i = rk2; i < n; i++) if (rb[i]) consistent = 0;
                    if (consistent) { unsigned long long z = 0; for (int i = 0; i < rk2; i++) if (rb[i]) z |= 1ULL << pc2[i];
                        if (!(__builtin_popcountll(d2 & z) & 1)) z ^= rho;
                        pred = __builtin_popcountll(d1 & z) & 1; }
                }
                mixedTot++; mixedPred += pred; if (pred == inv) mixedAgree++;
            }
        }
        for (int i = 0; i < n; i++) Np[i] = Nr[i];
        gBothIn += both_in; gMixed += mixed; gBothOut += both_out; gMixedTot += mixedTot; gMixedAgree += mixedAgree;
        int prof[4] = {0}; for (int i = 0; i < n; i++) { unsigned long long pv[64] = {0}; int r = 0; for (int j = 0; j < d; j++) r += insert(pv, apply(rowsR[i], 1u << j)); prof[r < 4 ? r : 3]++; }
        unsigned ssum = 0; for (int i = 0; i < n; i++) if ((rho >> i) & 1) ssum ^= (unsigned)R[i];
        printf("F396-type: |R_t| %d, ranks 0/1/2/3: %d %d %d %d, |supp v| %d, |supp rho| %d, s %s; two-repairs in/in %ld, mixed %ld, out/out %ld; mixed pairs %ld, criterion agrees %ld\n",
            n, prof[0], prof[1], prof[2], prof[3], __builtin_popcountll(v), __builtin_popcountll(rho), ssum ? "nonzero" : "zero", both_in, mixed, both_out, mixedTot, mixedAgree);
    }
    { int kmax = getenv("KMAX") ? atoi(getenv("KMAX")) : 3;
      for (int k = cork > 1 ? cork : 2; k <= cork + 1 && k <= kmax; k++) if (tryCombo(k, 0, Np, 0)) { minH[k < 8 ? k : 7]++; return; } }
    noRepair++;
}
static void report(void) {
    printf("t=%d: forms %ld (skipped %ld), singular N_t %ld; corank histogram:", TT, F, skipped, singular);
    for (int k = 0; k < 8; k++) if (corkH[k]) printf(" %d:%ld", k, corkH[k]); printf("\n");
    printf(" minimum number of modified witnesses: 1: %ld, 2: %ld, 3: %ld, 4: %ld, 5: %ld, not found with <= corank + 1 (max KMAX): %ld\n", minH[1], minH[2], minH[3], minH[4], minH[5], noRepair);
    printf(" round 1805: F396-type forms %ld; two-modification repairs in/in %ld, mixed %ld, out/out %ld; mixed pairs %ld, off-support criterion agrees %ld\n", fF396, gBothIn, gMixed, gBothOut, gMixedTot, gMixedAgree);
    printf(" successful single modifications in corank-1 forms: %ld; fibre rank 1/2/3: %ld %ld %ld; on a cycle no/yes: %ld %ld; target 0 / cycle predecessor / other: %ld %ld %ld\n",
        singleSucc, catRank[1], catRank[2], catRank[3], catCyc[0], catCyc[1], catTarget[0], catTarget[1], catTarget[2]);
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
    int dd = atoi(argv[1]); char mode = argv[2][0]; if (getenv("TT")) TT = atoi(getenv("TT"));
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
