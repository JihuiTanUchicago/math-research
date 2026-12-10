/* Round 1803 (R843): C1545 and C1546 counters for every corank-1 form. Round 1802 (R842): the case s = 0, quadratic tests. Round 1801 (R841): characterises the forms with Phi = 0 and tests direct rules (max-rank fibre, fibres with M_x s != 0). Round 1800 (R840): adds mode R (random symmetric bilinear maps with arbitrary diagonal, not normal form) and mode Q (random normal forms) to test which axioms C1545 prime needs. Round 1799 (R839): identities for the row changes and the pushforward reformulation of C1545. Round 1798 (R838): the k-row modification lemma at t = 3. Round 1797 (R837): minimum repair search for N_t (C1543). Round 1796 (R836): the t = 3 analogue: R_t = {x : rank M_x <= t} (t from the environment variable TT, default 3), N_t, arc graph, corank against nu and tau, predecessor rule. Built from r1784_nutau.c. Round 1784 (R824): nu = tau test (corank N against the maximum number of node-disjoint directed cycles nu and the feedback vertex number tau). Built from r1783_span.c. Round 1783 header: spanning test C1525e. For every singular form, the full pendant-tree vectors (uniform rule) of all directed cycles of length 3 to 6 are computed; reports whether they lie in the left kernel of N and whether they span it (rank deficit histogram). Built from r1782_rowsL.c (round 1782 header: depth-1 formula F(1) and row categories). Original header of r1779_tree.c follows.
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
static unsigned Ldiag[8] = {1, 2, 4, 8, 16, 32, 64, 128}; /* B(e_i, e_i) = Ldiag[i]; normal form: e_i */
static void matrix(int x, unsigned rows[]) {
    for (int k = 0; k < d; k++) { rows[k] = 0; for (int i = 0; i < d; i++) if (((x >> i) & 1) && ((Ldiag[i] >> k) & 1)) rows[k] ^= 1u << i; }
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
/* round 1798: the k-row modification lemma at t = 3: (a) left-kernel restriction to the modified rows invertible, (b) row changes independent modulo the row space */
static int kernelOf(unsigned long long *rows, int m, unsigned long long *basis) {
    unsigned long long M[64]; for (int i = 0; i < m; i++) M[i] = rows[i];
    int pc[64], rk = 0;
    for (int c = 0; c < n && rk < m; c++) { int p = -1; for (int i = rk; i < m; i++) if ((M[i] >> c) & 1) { p = i; break; } if (p < 0) continue;
        unsigned long long t = M[p]; M[p] = M[rk]; M[rk] = t; for (int i = 0; i < m; i++) if (i != rk && ((M[i] >> c) & 1)) M[i] ^= M[rk]; pc[rk++] = c; }
    int isp[64] = {0}; for (int i = 0; i < rk; i++) isp[pc[i]] = 1; int nb2 = 0;
    for (int f = 0; f < n; f++) if (!isp[f]) { unsigned long long z = 1ULL << f; for (int i = 0; i < rk; i++) if ((M[i] >> f) & 1) z |= 1ULL << pc[i]; basis[nb2++] = z; }
    return nb2;
}
static long c46forms = 0, c46ok = 0, c45ok = 0;
static long s0forms = 0, s0S[70], s0span[9], s0sub = 0, s0fib = 0, s0odd = 0, s0quad = 0, s0cubic = 0, s0formsQuad = 0, s0formsCubicOnly = 0, s0PinS = 0, s0Ptot = 0;
static long z_forms = 0, z_P[70], z_S[70], z_rank[4], z_goodRank[4], z_goodMs = 0, z_msTot = 0, z_maxRankGood = 0, z_goodTot = 0, z_cork = 0, rMsGood = 0, rMsTot = 0, rMsFormsOK = 0, rMsForms = 0, rMaxRankOK = 0, rAnyOdd = 0;
static long pairAllEven = 0, pairForms = 0, pairOddX = 0, bpsNonzero = 0, phiZeroBps = 0;
static long idSumOK = 0, idSumTot = 0, rhoEven = 0, rhoTot = 0, pfEvenIn = 0, pfEvenOut = 0, pfTotIn = 0, pfTotOut = 0, msZeroIn = 0, msZeroOut = 0, msZeroPfIn = 0, sZero = 0;
static long singular = 0, corkH[8], c1forms = 0, c1supp[70], c1suppFibresAll = 0, c1suppFibresSome = 0, c1suppFibresNone = 0, c1fibreOdd = 0, c1fibreTot = 0, offSuppOK = 0;
static long c2forms = 0, c2pairsA = 0, c2pairsAB = 0, c2formsAllA = 0, c2formsSomeA = 0, c2formsNoA = 0, lemmaCheck = 0, lemmaAgree = 0;
static void process(void) {
    build(); F++;
    if (overflow) { skipped++; return; }
    int cork = n - rankRows(Nr, n);
    if (!cork) return;
    singular++; corkH[cork < 7 ? cork : 7]++;
    unsigned long long NT[64]; for (int j = 0; j < n; j++) { NT[j] = 0; for (int i = 0; i < n; i++) if ((Nr[i] >> j) & 1) NT[j] |= 1ULL << i; }
    unsigned long long lk[64], rk2[64]; int nl = kernelOf(NT, n, lk), nr = kernelOf(Nr, n, rk2);
    if (nl != cork || nr != cork) return;
    /* shifts per fibre */
    unsigned long long dl[64][8]; int nd[64];
    for (int xi = 0; xi < n; xi++) {
        unsigned long long piv[64] = {0}; unsigned gens[8]; int ng = 0;
        for (int j = 0; j < d; j++) { unsigned v = apply(rowsR[xi], 1u << j); if (insert(piv, v)) gens[ng++] = v; }
        nd[xi] = 0;
        for (int m = 1; m < (1 << ng) && nd[xi] < 8; m++) { unsigned c = 0; for (int q = 0; q < ng; q++) if ((m >> q) & 1) c ^= gens[q]; dl[xi][nd[xi]++] = rowFor(xi, (unsigned)R[xi] ^ c) ^ Nr[xi]; }
    }
    if (cork == 1) {
        c1forms++; unsigned long long v = lk[0], rho = rk2[0]; c1supp[__builtin_popcountll(v)]++;
        int good = 0, tot = 0;
        for (int xi = 0; xi < n; xi++) {
            int odd = 0; for (int q = 0; q < nd[xi]; q++) if (__builtin_popcountll(dl[xi][q] & rho) & 1) odd = 1;
            if ((v >> xi) & 1) { tot++; good += odd; c1fibreTot++; c1fibreOdd += odd; }
            else if (odd) offSuppOK++;
            /* lemma check on single modifications */
            for (int q = 0; q < nd[xi]; q++) { unsigned long long Np[64]; for (int i = 0; i < n; i++) Np[i] = Nr[i]; Np[xi] ^= dl[xi][q];
                int inv = rankRows(Np, n) == n; int pred = ((v >> xi) & 1) && (__builtin_popcountll(dl[xi][q] & rho) & 1); lemmaCheck++; if (inv == pred) lemmaAgree++; }
        }
        if (good == tot) c1suppFibresAll++; else if (good) c1suppFibresSome++; else c1suppFibresNone++;
        /* round 1800: double counting, parity of #{(x, y) in supp v x supp rho : B(x, y) = w} for every w */
        { int cnt2[256]; memset(cnt2, 0, sizeof cnt2); for (int x2 = 0; x2 < n; x2++) if ((v >> x2) & 1) for (int y = 0; y < n; y++) if ((rho >> y) & 1) cnt2[apply(rowsR[x2], R[y])] ^= 1;
          int ev = 1; for (int w = 0; w < (1 << d); w++) if (cnt2[w]) ev = 0; pairForms++; pairAllEven += ev;
          int cx = 0; for (int w = 0; w < (1 << d); w++) if (cnt2[w]) cx++; pairOddX += cx;
          unsigned pp = 0, ss = 0; for (int q = 0; q < n; q++) { if ((v >> q) & 1) pp ^= (unsigned)R[q]; if ((rho >> q) & 1) ss ^= (unsigned)R[q]; }
          unsigned rws[8]; matrix((int)pp, rws); unsigned bps = apply(rws, ss); if (bps) bpsNonzero++; if (ev && bps) phiZeroBps++;
          /* round 1801: per support fibre: rank, odd pushforward, M_x s != 0 */
          int maxr = 0, maxrGood = 0, msAny = 0, msGoodAll = 1, anyGood = 0;
          for (int x2 = 0; x2 < n; x2++) if ((v >> x2) & 1) { unsigned long long pv[64] = {0}; int r = 0; for (int j = 0; j < d; j++) r += insert(pv, apply(rowsR[x2], 1u << j)); if (r > maxr) maxr = r; }
          for (int x2 = 0; x2 < n; x2++) if ((v >> x2) & 1) {
              unsigned long long pv[64] = {0}; int r = 0; for (int j = 0; j < d; j++) r += insert(pv, apply(rowsR[x2], 1u << j));
              int c3[256]; memset(c3, 0, sizeof c3); for (int y = 0; y < n; y++) if ((rho >> y) & 1) c3[apply(rowsR[x2], R[y])] ^= 1;
              int good = 0; for (int w = 0; w < (1 << d); w++) if (c3[w]) good = 1;
              int ms = apply(rowsR[x2], ss) != 0;
              anyGood |= good; if (r == maxr && good) maxrGood = 1;
              if (ms) { msAny = 1; rMsTot++; rMsGood += good; if (!good) msGoodAll = 0; }
              if (ev) { z_rank[r < 4 ? r : 3]++; z_goodRank[r < 4 ? r : 3] += good; if (ms) { z_msTot++; z_goodMs += good; } }
          }
          rMsForms++; if (msAny && msGoodAll) rMsFormsOK++; rMaxRankOK += maxrGood; rAnyOdd += anyGood;
          /* round 1803: C1546 (degree-2 form) and C1545 for every corank-1 form */
          { int ok46 = 0, ok45 = 0;
            for (int x2 = 0; x2 < n; x2++) if ((v >> x2) & 1) {
                int c5[256]; memset(c5, 0, sizeof c5); for (int y = 0; y < n; y++) if ((rho >> y) & 1) c5[apply(rowsR[x2], R[y])] ^= 1;
                int odd = 0; for (int w = 0; w < (1 << d); w++) if (c5[w]) odd = 1;
                int lin = 0; for (int i = 0; i < d && !lin; i++) { int sm = 0; for (int w = 0; w < (1 << d); w++) if (c5[w] && ((w >> i) & 1)) sm ^= 1; if (sm) lin = 1; }
                int quad = 0; for (int i = 0; i < d && !quad; i++) for (int j = i + 1; j < d && !quad; j++) { int sm = 0; for (int w = 0; w < (1 << d); w++) if (c5[w] && ((w >> i) & 1) && ((w >> j) & 1)) sm ^= 1; if (sm) quad = 1; }
                if (lin || quad) ok46 = 1; if (odd) ok45 = 1;
            }
            c46forms++; c46ok += ok46; c45ok += ok45; }
          /* round 1802: the case s = 0 */
          if (ss == 0) {
              s0forms++; s0S[__builtin_popcountll(rho)]++;
              unsigned long long pv2[64] = {0}; int dimS = 0; for (int y = 0; y < n; y++) if ((rho >> y) & 1) dimS += insert(pv2, (unsigned long long)R[y]);
              s0span[dimS]++;
              /* is S + {0} a subspace? */
              int closed = 1; for (int y = 0; y < n && closed; y++) if ((rho >> y) & 1) for (int y2 = y + 1; y2 < n; y2++) if ((rho >> y2) & 1) { int sm = pos[R[y] ^ R[y2]]; if (sm < 0 || !((rho >> sm) & 1)) { closed = 0; break; } }
              s0sub += closed;
              int quadForm = 0, cubicOnlyForm = 1, anyOddF = 0;
              for (int x2 = 0; x2 < n; x2++) if ((v >> x2) & 1) {
                  s0Ptot++; if ((rho >> x2) & 1) s0PinS++;
                  int c4[256]; memset(c4, 0, sizeof c4); for (int y = 0; y < n; y++) if ((rho >> y) & 1) c4[apply(rowsR[x2], R[y])] ^= 1;
                  int odd = 0; for (int w = 0; w < (1 << d); w++) if (c4[w]) odd = 1;
                  int quad = 0; for (int i = 0; i < d && !quad; i++) for (int j = i + 1; j < d && !quad; j++) { int sm = 0; for (int w = 0; w < (1 << d); w++) if (c4[w] && ((w >> i) & 1) && ((w >> j) & 1)) sm ^= 1; if (sm) quad = 1; }
                  s0fib++; s0odd += odd; s0quad += quad; if (odd && !quad) s0cubic++;
                  if (quad) quadForm = 1; if (odd) anyOddF = 1;
              }
              s0formsQuad += quadForm; if (!quadForm && anyOddF) s0formsCubicOnly++;
          }
          if (ev) { z_forms++; z_P[__builtin_popcountll(v)]++; z_S[__builtin_popcountll(rho)]++; z_maxRankGood += maxrGood; } }
        /* round 1799: identities and the pushforward reformulation */
        rhoTot++; if (!(__builtin_popcountll(rho) & 1)) rhoEven++;
        unsigned s = 0; for (int y = 0; y < n; y++) if ((rho >> y) & 1) s ^= (unsigned)R[y];
        if (!s) sZero++;
        for (int xi = 0; xi < n; xi++) {
            unsigned long long sum = 0; for (int q = 0; q < nd[xi]; q++) sum ^= dl[xi][q];
            idSumTot++; if (nd[xi] == 0 || sum == ((1ULL << n) - 1)) idSumOK++;
            /* pushforward of 1_S under M_x: all fibres even? */
            int cnt[256]; memset(cnt, 0, sizeof cnt);
            for (int y = 0; y < n; y++) if ((rho >> y) & 1) cnt[apply(rowsR[xi], R[y])] ^= 1;
            int even = 1; for (int w = 0; w < (1 << d); w++) if (cnt[w]) even = 0;
            int ms = apply(rowsR[xi], s) == 0;
            if ((v >> xi) & 1) { pfTotIn++; pfEvenIn += even; msZeroIn += ms; if (even && ms) msZeroPfIn++; }
            else { pfTotOut++; pfEvenOut += even; msZeroOut += ms; }
        }
    } else if (cork == 2) {
        c2forms++; int pairsA = 0, pairsAB = 0;
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
            int m00 = (lk[0] >> a) & 1, m01 = (lk[1] >> a) & 1, m10 = (lk[0] >> b) & 1, m11 = (lk[1] >> b) & 1;
            if (!((m00 & m11) ^ (m01 & m10))) continue;
            pairsA++; int okp = 0;
            for (int p = 0; p < nd[a] && !okp; p++) for (int q = 0; q < nd[b] && !okp; q++) {
                int w00 = __builtin_popcountll(dl[a][p] & rk2[0]) & 1, w01 = __builtin_popcountll(dl[a][p] & rk2[1]) & 1;
                int w10 = __builtin_popcountll(dl[b][q] & rk2[0]) & 1, w11 = __builtin_popcountll(dl[b][q] & rk2[1]) & 1;
                if ((w00 & w11) ^ (w01 & w10)) okp = 1;
            }
            pairsAB += okp;
        }
        c2pairsA += pairsA; c2pairsAB += pairsAB;
        if (pairsA && pairsAB == pairsA) c2formsAllA++; else if (pairsAB) c2formsSomeA++; else c2formsNoA++;
    }
}
static void report(void) {
    printf("t=%d: forms %ld (skipped %ld), singular %ld; corank histogram:", TT, F, skipped, singular);
    for (int k = 0; k < 8; k++) if (corkH[k]) printf(" %d:%ld", k, corkH[k]); printf("\n");
    printf(" lemma check on single modifications (corank 1): %ld, prediction (x in supp v and odd pairing) agrees with invertibility %ld\n", lemmaCheck, lemmaAgree);
    printf(" corank 1: forms %ld; support size of the left-kernel vector:", c1forms); for (int k = 0; k < 70; k++) if (c1supp[k]) printf(" %d:%ld", k, c1supp[k]); printf("\n");
    printf("   support fibres with an odd shift: %ld of %ld; forms where all / some / no support fibres admit an odd shift: %ld %ld %ld; off-support fibres with an odd shift (useless by (a)): %ld\n",
        c1fibreOdd, c1fibreTot, c1suppFibresAll, c1suppFibresSome, c1suppFibresNone, offSuppOK);
    printf(" round 1803: corank-1 forms %ld: C1545 (some support fibre odd) %ld; C1546 (some support fibre detected by a test of degree <= 2) %ld\n", c46forms, c45ok, c46ok);
    printf(" round 1802: s = 0 forms %ld; |S| hist:", s0forms); for (int k = 0; k < 70; k++) if (s0S[k]) printf(" %d:%ld", k, s0S[k]);
    printf("; dim span S hist:"); for (int k = 0; k < 9; k++) if (s0span[k]) printf(" %d:%ld", k, s0span[k]);
    printf("; S + 0 a subspace in %ld\n", s0sub);
    printf("   support fibres %ld (in S: %ld), odd %ld, detected by a quadratic test %ld, odd but not quadratic (cubic only) %ld; forms with a quadratic-detected fibre %ld, cubic only %ld\n", s0fib, s0PinS, s0odd, s0quad, s0cubic, s0formsQuad, s0formsCubicOnly);
    printf(" round 1801: all corank-1 forms %ld: some support fibre odd %ld; a max-rank support fibre odd %ld; support fibres with M_x s != 0: %ld, of which odd %ld; forms where some x in P has M_x s != 0 and all such are odd %ld\n", rMsForms, rAnyOdd, rMaxRankOK, rMsTot, rMsGood, rMsFormsOK);
    printf("   Phi = 0 forms %ld: |P| hist:", z_forms); for (int k = 0; k < 70; k++) if (z_P[k]) printf(" %d:%ld", k, z_P[k]);
    printf("; |S| hist:"); for (int k = 0; k < 70; k++) if (z_S[k]) printf(" %d:%ld", k, z_S[k]);
    printf("; support fibres by rank (total/odd): r1 %ld/%ld r2 %ld/%ld r3 %ld/%ld; with M_x s != 0: %ld/%ld; forms with an odd max-rank fibre %ld\n", z_rank[1], z_goodRank[1], z_rank[2], z_goodRank[2], z_rank[3], z_goodRank[3], z_msTot, z_goodMs, z_maxRankGood);
    printf(" round 1800: forms with all pair counts #{(x, y) in supp v x supp rho : B(x, y) = w} even: %ld of %ld (odd values in total %ld); B(sum supp v, sum supp rho) nonzero in %ld (inconsistent with Phi = 0: %ld)\n", pairAllEven, pairForms, pairOddX, bpsNonzero, phiZeroBps);
    printf(" round 1799: identity sum over c != 0 of delta = all-ones holds for %ld of %ld fibres; |supp rho| even in %ld of %ld; s = sum of supp rho is 0 in %ld\n", idSumOK, idSumTot, rhoEven, rhoTot, sZero);
    printf("   pushforward of 1_(supp rho) under M_x with all fibres even: support fibres %ld of %ld (exactly the fibres without odd shift), others %ld of %ld; M_x s = 0: support %ld, others %ld\n", pfEvenIn, pfTotIn, pfEvenOut, pfTotOut, msZeroIn, msZeroOut);
    printf(" corank 2: forms %ld; fibre pairs satisfying (a) %ld, of which admitting shifts with (b) %ld; forms where all / some / no (a)-pairs work: %ld %ld %ld\n",
        c2forms, c2pairsA, c2pairsAB, c2formsAllA, c2formsSomeA, c2formsNoA);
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
    if (mode == 'R' || mode == 'Q') {
        /* R: random symmetric bilinear maps with random diagonal B(e_i, e_i) (not normal form); Q: random normal forms (control) */
        if (argc < 5) { fprintf(stderr, "R and Q need samples seed\n"); return 1; }
        setd(dd); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[4]) * 2654435761ULL; long samples = atol(argv[3]);
        for (long s = 0; s < samples; s++) { for (int b = 0; b < nb; b++) a[b] = RND() & 1; for (int i = 0; i < dd; i++) Ldiag[i] = (mode == 'R') ? (unsigned)(RND() % (1u << dd)) : (1u << i); process(); }
    } else if (mode == 'E') { setd(dd); for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; process(); } }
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
