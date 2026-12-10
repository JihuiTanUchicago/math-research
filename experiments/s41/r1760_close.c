/* Round 1760 (R800): closure at depth 2 (C1527) and a native d = 6 search. For each level-2 node w with parent s (attached at c): witnesses v with M_(w+s) v outside span(c, w + s) by category, and the support of row_w off w (B(v, C) = 0, B(v, S) = 0, parity of arcs from T2). Mode N: lifted singular forms, then hill climbing over all coefficients staying singular; a form is native if none of the d coordinate-deletion cores (coefficients touching that coordinate zeroed) is singular. Built from r1759_level2.c.
/* Round 1759 (R799): level 2 of the pendant tree. For every 3-cycle C with selected pendants S: Z2 = (1_C + 1_S) N (R798); level-2 candidates L2 (no arc to or from C, none to S, exactly one arc from S, parent p); T2 = candidates with w + p not in R_2; e3 = (1_C + 1_S + 1_T2) N and the structure of its support (B(w, C) = 0, B(w, S) = 0, arcs from T2). Built from r1758_selrow.c.
/* Round 1758 (R798): cross terms of the selected-row identity C1526 (b). For each selected pendant s of a 3-cycle C, the points w with row_s(w) = 1 outside the pendant coset of s are classified: w in s + span(C) (offset t), or w outside s + span(C) with B(w, x) = B(w, y) = B(w, z) = 0 (forced by the rank bound), or other; and the multiplicity of each such w over all selected s (cancellation). Built from r1757_walk.c.
/* Round 1757 (R797): checks of the walk lemma. For every pendant u at c: (a) u + c + pred(c) not in R_2; (b) beta = [B(u, succ c) = c]; the pendants in the coset u + span(C) are among u, u + c, u + succ(c), with u + succ(c) only if beta = 0. Built from r1756_cosets.c.
/* Round 1756 (R796): pendants of a 3-cycle C = {x, y, z} grouped by cosets u + span(C). Checks: (i) rank M_u = 2 and im M_u = span(u, c); (ii) B(u, pred c) = 0, B(u, succ c) in {0, c}; (iii) u + c in R_2 implies u + c is a pendant at pred(c); per coset: pendants form a path along the walk u -> u + c(u), number of selected pendants, and whether the row of each selected pendant equals the indicator of the pendants of its coset. Built from r1755_rowsum.c.
/* Round 1755 (R795): the 3-cycle row-sum lemma. For every directed 3-cycle C = {x, y, z} of the arc graph on R_2 (every form, singular or not): check sum over v in C of row_v = indicator of Q(C) = {w not in C : exactly one arc from C to w}; classify Q(C) (pendants = no arc back to C; others), selected (u + c not in R_2) and unselected pendants, and for unselected pendants whether u + c is itself in Q(C), a selected pendant, or on C. Built from r1751_tree.c.
/* Round 1751 (R791): pendant trees (C1525t). v_C = 1_C + 1_T(C) with T(C) built level by level: level 1 = nodes off C with exactly one arc from C (from c) and none back to C, selected iff u + c not in R_2; level k >= 2 = unselected nodes with no arc from or to C, no arc to selected nodes, and exactly one arc from the selected nodes of level k - 1 (from p), selected iff w + p not in R_2. Built from r1750_predicate.c.
/* Round 1750 (R790): direct test of C1525e as a predicate. For every singular form (t = 2, evaluation matrix N on R_2, arcs x -> y iff y != x and M_x y = x):
   for every directed cycle C of length 3, 4 and of the shortest length g (if g >= 5, up to 6), v_C = 1_C + 1_S(C), where S(C) = pendants u of C
   (exactly one arc c -> u from C, no arc from u to C) with u + c not in R_2. Checks: v_C in the left kernel of N; the v_C of shortest cycles span the left kernel.
   Modes: ./r1750 d E (exhaustive, d <= 4); ./r1750 d H restarts steps maxcollect seed (hill climbing on the corank, distinct singular forms);
          ./r1750 6 L restarts steps maxcollect seed lifts density (collect singular d = 5 forms by hill climbing, lift each to d = 6 with random new coefficients). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d, nb; static int bk[512], bi[512], bj[512]; static unsigned char a[512];
static void setd(int dd) { d = dd; nb = 0; for (int k = 0; k < d; k++) for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { bk[nb] = k; bi[nb] = i; bj[nb] = j; nb++; } }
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
static int n; static int R[64]; static unsigned rowsR[64][8]; static int pos[64]; static unsigned long long Nr[64]; static unsigned char arc[64][64];
static void build(void) {
    n = 0; for (int x = 0; x < (1 << d); x++) pos[x] = -1;
    for (int x = 0; x < (1 << d); x++) {
        unsigned rows[8]; matrix(x, rows);
        unsigned long long piv[64] = {0}; int r = 0; for (int i = 0; i < d; i++) r += insert(piv, rows[i]);
        if (r > 2) continue;
        for (int i = 0; i < d; i++) rowsR[n][i] = rows[i];
        R[n] = x; pos[x] = n; n++;
    }
    for (int i = 0; i < n; i++) { Nr[i] = 0; for (int j = 0; j < n; j++) if (apply(rowsR[i], R[j]) == (unsigned)R[i]) Nr[i] |= 1ULL << j; }
}
/* cycles of exact length L as node sets */
static unsigned long long cyc[8192]; static int ncyc; static int path[8];
static void addc(unsigned long long m) { for (int k = 0; k < ncyc; k++) if (cyc[k] == m) return; if (ncyc < 8192) cyc[ncyc++] = m; }
static void dfs(int start, int cur, int len, int L) {
    if (len == L) { if (arc[cur][start]) { unsigned long long m = 0; for (int p = 0; p < L; p++) m |= 1ULL << path[p]; addc(m); } return; }
    for (int v = start + 1; v < n; v++) if (arc[cur][v]) { int used = 0; for (int p = 0; p < len; p++) if (path[p] == v) used = 1; if (used) continue; path[len] = v; dfs(start, v, len + 1, L); }
}
static void cycles(int L) { ncyc = 0; for (int s = 0; s < n; s++) { path[0] = s; dfs(s, s, 1, L); } }
static unsigned long long vC(unsigned long long C) {
    unsigned long long v = C;
    for (int u = 0; u < n; u++) if (!((C >> u) & 1)) {
        int in = 0, out = 0, c = -1;
        for (int i = 0; i < n; i++) if ((C >> i) & 1) { if (arc[i][u]) { in++; c = i; } out += arc[u][i]; }
        if (in == 1 && out == 0 && pos[R[u] ^ R[c]] < 0) v |= 1ULL << u;
    }
    return v;
}

static long lvlHist[8];
static unsigned long long vTree(unsigned long long C) {
    unsigned long long sel = C, prev = C; int level = 1;
    while (prev && level < 8) {
        unsigned long long nw = 0;
        for (int u = 0; u < n; u++) if (!((sel >> u) & 1)) {
            int inC = 0, outC = 0, inPrev = 0, outSel = 0, par = -1;
            for (int i = 0; i < n; i++) {
                if ((C >> i) & 1) { inC += arc[i][u]; outC += arc[u][i]; }
                if ((sel >> i) & 1) outSel += arc[u][i];
                if (((prev >> i) & 1) && arc[i][u]) { inPrev++; par = i; }
            }
            if (level == 1) { if (inC == 1 && outC == 0 && pos[R[u] ^ R[par]] < 0) nw |= 1ULL << u; }
            else { if (inC == 0 && outC == 0 && outSel == 0 && inPrev == 1 && pos[R[u] ^ R[par]] < 0) nw |= 1ULL << u; }
        }
        if (nw) lvlHist[level]++;
        sel |= nw; prev = nw; level++;
    }
    return sel;
}
static int inLeft(unsigned long long v) { unsigned long long s = 0; for (int i = 0; i < n; i++) if ((v >> i) & 1) s ^= Nr[i]; return s == 0; }
static void diagnose(unsigned long long C, unsigned long long v, int cork) {
    /* candidate set Q: nodes off C with at least one arc from C and none to C; search subsets T with 1_C + 1_T in the left kernel */
    int q[24], nq = 0;
    for (int u = 0; u < n && nq < 24; u++) if (!((C >> u) & 1)) { int in = 0, out = 0; for (int i = 0; i < n; i++) if ((C >> i) & 1) { in += arc[i][u]; out += arc[u][i]; } if (in >= 1 && out == 0) q[nq++] = u; }
    int nsol = 0, best = -1;
    if (nq <= 20) for (int m = 0; m < (1 << nq); m++) { unsigned long long w = C; for (int t = 0; t < nq; t++) if ((m >> t) & 1) w |= 1ULL << q[t]; if (inLeft(w)) { nsol++; if (best < 0) best = m; } }
    printf("  FAIL cycle: corank %d, n %d, |v \\ C| %d, candidates (in >= 1, out 0) %d, subsets that work %d", cork, n, __builtin_popcountll(v & ~C), nq, nsol);
    if (best >= 0) { printf(", first solution:"); for (int t = 0; t < nq; t++) if ((best >> t) & 1) { int u = q[t], in = 0, c = -1; for (int i = 0; i < n; i++) if (((C >> i) & 1) && arc[i][u]) { in++; c = i; } printf(" u%d(in %d, rank-check u+c in R %d, in v %d)", u, in, pos[R[u] ^ R[c]] >= 0, (int)((v >> u) & 1)); } }
    if (cork == 1) {
        /* the left-kernel vector by brute elimination: solve Nr^T y = 0 */
        unsigned long long T[64]; for (int j = 0; j < n; j++) { T[j] = 0; for (int i = 0; i < n; i++) if ((Nr[i] >> j) & 1) T[j] |= 1ULL << i; }
        unsigned long long r[64]; int pc[64], rk = 0; for (int j = 0; j < n; j++) r[j] = T[j];
        for (int c = 0; c < n && rk < n; c++) { int p = -1; for (int i = rk; i < n; i++) if ((r[i] >> c) & 1) { p = i; break; } if (p < 0) continue; unsigned long long tt = r[p]; r[p] = r[rk]; r[rk] = tt; for (int i = 0; i < n; i++) if (i != rk && ((r[i] >> c) & 1)) r[i] ^= r[rk]; pc[rk++] = c; }
        int isp[64] = {0}; for (int i = 0; i < rk; i++) isp[pc[i]] = 1; unsigned long long y = 0;
        for (int f = 0; f < n; f++) if (!isp[f]) { y = 1ULL << f; for (int i = 0; i < rk; i++) if ((r[i] >> f) & 1) y |= 1ULL << pc[i]; break; }
        printf(" ; kernel vector contains C %d; off-C support:", (y & C) == C);
        for (int u = 0; u < n; u++) if (((y & ~C) >> u) & 1) { int in = 0, out = 0, inP = 0; for (int i = 0; i < n; i++) { if ((C >> i) & 1) { in += arc[i][u]; out += arc[u][i]; } else if (((y >> i) & 1) && arc[i][u]) inP++; }
            printf(" u%d(in %d out %d, arcs from other support nodes %d, rank of x: R=%u", u, in, out, inP, R[u]); for (int i = 0; i < n; i++) if (((y >> i) & 1) && i != u && arc[i][u]) printf(" parent u%d: M_p w = %u, w+p in R %d", i, apply(rowsR[i], R[u]), pos[R[u] ^ R[i]] >= 0); printf(")"); }
    }
    printf(" ; v-only nodes:"); for (int u = 0; u < n; u++) if (((v & ~C) >> u) & 1) { int inb = 0; for (int t = 0; t < nq; t++) if (q[t] == u && best >= 0 && ((best >> t) & 1)) inb = 1; if (!inb) printf(" u%d", u); }
    printf("\n");
}
static long F = 0, sing = 0, gH[8], tot[8], ok[8], spanOK[8], spanTot[8], corkH[8];
static long longForms = 0, longCork[8];

static long L_cyc = 0, L_ok = 0, L_Qhist[16], L_back = 0, L_pend = 0, L_sel = 0, L_unsel = 0, L_unselPartner[6], L_in3 = 0;
static long L_selRowOK = 0, L_selRowTot = 0;
static void cyc3analysis(void) {
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int k = i + 1; k < n; k++) if (k != j && arc[i][j] && arc[j][k] && arc[k][i]) {
        unsigned long long C = (1ULL << i) | (1ULL << j) | (1ULL << k);
        unsigned long long sum = Nr[i] ^ Nr[j] ^ Nr[k], Q = 0, sel = 0;
        int cnodes[3] = {i, j, k};
        for (int w = 0; w < n; w++) if (!((C >> w) & 1)) {
            int in = 0, back = 0, c = -1; for (int q = 0; q < 3; q++) { if (arc[cnodes[q]][w]) { in++; c = cnodes[q]; } back += arc[w][cnodes[q]]; }
            if (in == 3) L_in3++;
            if (in == 1) {
                Q |= 1ULL << w;
                if (back) L_back++; else {
                    L_pend++;
                    int partner = pos[R[w] ^ R[c]];
                    if (partner < 0) { L_sel++; sel |= 1ULL << w; }
                    else {
                        L_unsel++;
                        int cls = 5;
                        if ((C >> partner) & 1) cls = 0;
                        else { int in2 = 0, back2 = 0; for (int q = 0; q < 3; q++) { in2 += arc[cnodes[q]][partner]; back2 += arc[partner][cnodes[q]]; }
                               if (in2 == 1 && back2 == 0) cls = (pos[R[partner] ^ R[c]] < 0) ? 1 : 2; else if (in2 == 1) cls = 3; else cls = 4; }
                        L_unselPartner[cls]++;
                    }
                }
            }
        }
        L_cyc++; if (sum == Q) L_ok++;
        int qs = __builtin_popcountll(Q); L_Qhist[qs < 15 ? qs : 15]++;
        /* depth-1 identity: rows of the selected pendants sum to 1_Q? */
        unsigned long long ssum = 0; for (int u = 0; u < n; u++) if ((sel >> u) & 1) ssum ^= Nr[u];
        L_selRowTot++; if (ssum == Q) L_selRowOK++;
    }
}

static long K_pend = 0, K_i = 0, K_ii = 0, K_iii = 0, K_iiiTot = 0, K_cos = 0, K_cosSel[8], K_rowCos = 0, K_rowTot = 0, K_cosSize[8], K_sumOK = 0, K_sumTot = 0;
static unsigned long long K_cosRowOK = 0;
static long Y_nodes = 0, Y_rank3 = 0, Y_cat[8], Y_rowExtra = 0, Y_rowAnn = 0, Y_rowEven = 0;
static long N_native = 0, N_tot = 0;
static long V_cyc = 0, V_Z2eqL2 = 0, V_Z2inL2 = 0, V_nZ2 = 0, V_nL2 = 0, V_nT2 = 0, V_zw = 0, V_zC = 0, V_zIm = 0, V_e3zero = 0, V_e3non = 0;
static long X_tot = 0, X_onC = 0, X_coset[8], X_cosetP = 0, X_zero = 0, X_other = 0, X_otherP = 0, X_pts = 0, X_even = 0, X_inP = 0;
static long W_tot = 0, W_a = 0, W_beta[2], W_cosOK = 0, W_cosBad = 0;
static void cosetanalysis(void) {
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) for (int k = 0; k < n; k++) if (i < j && i < k && j != k && arc[i][j] && arc[j][k] && arc[k][i]) {
        unsigned long long C = (1ULL << i) | (1ULL << j) | (1ULL << k);
        int nodes[3] = {i, j, k}; /* x = i -> y = j -> z = k -> x ; succ(x) = y, pred(x) = z */
        unsigned span[8]; for (int m = 0; m < 8; m++) span[m] = ((m & 1) ? R[i] : 0) ^ ((m & 2) ? R[j] : 0) ^ ((m & 4) ? R[k] : 0);
        unsigned long long P = 0, S = 0; int att[64];
        for (int w = 0; w < n; w++) if (!((C >> w) & 1)) {
            int in = 0, c = -1; for (int q = 0; q < 3; q++) if (arc[nodes[q]][w]) { in++; c = q; }
            if (in != 1) continue;
            P |= 1ULL << w; att[w] = c; K_pend++;
            int cn = nodes[c], pr = nodes[(c + 2) % 3], su = nodes[(c + 1) % 3];
            unsigned long long piv[64] = {0}; int r = 0; for (int t = 0; t < d; t++) r += insert(piv, rowsR[w][t]);
            /* im M_u = span(u, c): check every image vector lies in span */
            int inspan = (r == 2); for (unsigned z = 0; z < (1u << d) && inspan; z++) { unsigned v = apply(rowsR[w], z); if (v != 0 && v != (unsigned)R[w] && v != (unsigned)R[cn] && v != ((unsigned)R[w] ^ (unsigned)R[cn])) inspan = 0; }
            K_i += inspan;
            unsigned bp = apply(rowsR[w], R[pr]), bs = apply(rowsR[w], R[su]);
            K_ii += (bp == 0 && (bs == 0 || bs == (unsigned)R[cn]));
            W_tot++; if (pos[R[w] ^ R[cn] ^ R[pr]] < 0) W_a++;
            { int beta = (bs == (unsigned)R[cn]); W_beta[beta]++;
              /* other pendants in the coset of w, as offsets s in span(C) */
              for (int v = 0; v < n; v++) if (v != w && !((C >> v) & 1)) { int inv = 0; for (int q = 0; q < 3; q++) inv += arc[nodes[q]][v]; if (inv != 1) continue;
                  unsigned sdiff = (unsigned)R[v] ^ (unsigned)R[w]; int m = -1; for (int t = 0; t < 8; t++) if (span[t] == sdiff) m = t; if (m < 0) continue;
                  int okc = (sdiff == (unsigned)R[cn]) || (sdiff == (unsigned)R[su] && beta == 0); if (okc) W_cosOK++; else W_cosBad++; } }
            int partner = pos[R[w] ^ R[cn]];
            if (partner >= 0) { K_iiiTot++; int in2 = 0, fromPred = 0; for (int q = 0; q < 3; q++) if (arc[nodes[q]][partner]) { in2++; if (nodes[q] == pr) fromPred = 1; } if (in2 == 1 && fromPred) K_iii++; }
            else S |= 1ULL << w;
        }
        /* cosets */
        unsigned long long done = 0;
        for (int w = 0; w < n; w++) if (((P >> w) & 1) && !((done >> w) & 1)) {
            unsigned long long cos = 0; for (int u = 0; u < n; u++) if ((P >> u) & 1) { for (int m = 0; m < 8; m++) if (((unsigned)R[u] ^ (unsigned)R[w]) == span[m]) { cos |= 1ULL << u; break; } }
            done |= cos; K_cos++;
            int sz = __builtin_popcountll(cos), ns = __builtin_popcountll(cos & S); K_cosSize[sz < 7 ? sz : 7]++; K_cosSel[ns < 7 ? ns : 7]++;
            for (int u = 0; u < n; u++) if (((cos & S) >> u) & 1) { K_rowTot++; if ((Nr[u] & ~0ULL) == cos) K_rowCos++; }
        }
        unsigned long long ssum = 0; for (int u = 0; u < n; u++) if ((S >> u) & 1) ssum ^= Nr[u];
        K_sumTot++; if (ssum == P) K_sumOK++;
        {
            unsigned long long rowC = Nr[i] ^ Nr[j] ^ Nr[k];
            unsigned long long Z2 = rowC ^ ssum;
            unsigned long long L2 = 0, T2 = 0;
            for (int w = 0; w < n; w++) if (!((C >> w) & 1) && !((S >> w) & 1)) {
                int inC = 0, outC = 0, inS = 0, outS = 0, par = -1;
                for (int q = 0; q < n; q++) { if ((C >> q) & 1) { inC += arc[q][w]; outC += arc[w][q]; } if ((S >> q) & 1) { if (arc[q][w]) { inS++; par = q; } outS += arc[w][q]; } }
                if (inC == 0 && outC == 0 && outS == 0 && inS == 1) { L2 |= 1ULL << w; if (pos[R[w] ^ R[par]] < 0) T2 |= 1ULL << w; }
            }
            if (Z2) {
                V_cyc++; if (Z2 == L2) V_Z2eqL2++; if ((Z2 & ~L2) == 0) V_Z2inL2++;
                V_nZ2 += __builtin_popcountll(Z2); V_nL2 += __builtin_popcountll(L2); V_nT2 += __builtin_popcountll(T2);
                /* im M_w = span(w, s) and B(w, C) = 0 for w in Z2 */
                for (int w = 0; w < n; w++) if ((Z2 >> w) & 1) { V_zw++; int par = -1; for (int q = 0; q < n; q++) if (((S >> q) & 1) && arc[q][w]) par = q;
                    int okC = !apply(rowsR[w], R[i]) && !apply(rowsR[w], R[j]) && !apply(rowsR[w], R[k]);
                    int okIm = 0; if (par >= 0) { okIm = 1; for (unsigned zz = 0; zz < (1u << d) && okIm; zz++) { unsigned v = apply(rowsR[w], zz); if (v && v != (unsigned)R[w] && v != (unsigned)R[par] && v != ((unsigned)R[w] ^ (unsigned)R[par])) okIm = 0; } }
                    V_zC += okC; V_zIm += okIm; }
                unsigned long long t2sum = 0; for (int w = 0; w < n; w++) if ((T2 >> w) & 1) t2sum ^= Nr[w];
                unsigned long long e3 = Z2 ^ t2sum;
                for (int w = 0; w < n; w++) if ((T2 >> w) & 1) {
                    int par = -1; for (int q = 0; q < n; q++) if (((S >> q) & 1) && arc[q][w]) par = q;
                    int cc = -1; for (int q = 0; q < 3; q++) if (arc[(q == 0) ? i : (q == 1) ? j : k][par]) cc = (q == 0) ? i : (q == 1) ? j : k;
                    unsigned W = R[w], Sv = R[par], Cv = R[cc];
                    /* witnesses: v with M_w v + M_s v not in span(c, w + s) */
                    int cat[8] = {0}; long nwit = 0;
                    for (unsigned v = 0; v < (1u << d); v++) { unsigned img = apply(rowsR[w], v) ^ apply(rowsR[par], v);
                        if (img == 0 || img == Cv || img == (W ^ Sv) || img == (Cv ^ W ^ Sv)) continue;
                        nwit++; int pv = pos[v]; int c8 = 7;
                        if (pv >= 0) { if ((C >> pv) & 1) c8 = 0; else if ((S >> pv) & 1) c8 = 1; else if ((P >> pv) & 1) c8 = 2; else if ((Z2 >> pv) & 1) c8 = 3; else c8 = 4; }
                        else c8 = 5;
                        cat[c8] = 1; }
                    Y_nodes++; if (nwit) Y_rank3++; for (int q = 0; q < 8; q++) Y_cat[q] += cat[q];
                    /* row_w support off w */
                    for (int v = 0; v < n; v++) if (v != w && ((Nr[w] >> v) & 1)) { Y_rowExtra++;
                        int cC = !apply(rowsR[v], R[i]) && !apply(rowsR[v], R[j]) && !apply(rowsR[v], R[k]);
                        int cS = 1; for (int q = 0; q < n; q++) if (((S >> q) & 1) && apply(rowsR[v], R[q])) cS = 0;
                        int hits = 0; for (int q = 0; q < n; q++) if (((T2 >> q) & 1) && arc[q][v]) hits++;
                        if (cC && cS) Y_rowAnn++; if (hits % 2 == 0) Y_rowEven++; }
                }
                if (!e3) V_e3zero++;
                else { V_e3non++; for (int w = 0; w < n; w++) if ((e3 >> w) & 1) { int cC = !apply(rowsR[w], R[i]) && !apply(rowsR[w], R[j]) && !apply(rowsR[w], R[k]); int cS = 1; for (int q = 0; q < n; q++) if (((S >> q) & 1) && apply(rowsR[w], R[q])) cS = 0; int hits = 0; for (int q = 0; q < n; q++) if (((T2 >> q) & 1) && arc[q][w]) hits++; printf("  e3 support point: B(w,C)=0 %d, B(w,S)=0 %d, arcs from T2 %d, in L2 %d\n", cC, cS, hits, (int)((L2 >> w) & 1)); } }
            }
        }
        {
            unsigned long long cross = 0; int mult[64] = {0};
            for (int u = 0; u < n; u++) if ((S >> u) & 1) {
                /* own coset of pendants */
                unsigned long long own = 0; for (int v = 0; v < n; v++) if ((P >> v) & 1) for (int m = 0; m < 8; m++) if (((unsigned)R[v] ^ (unsigned)R[u]) == span[m]) own |= 1ULL << v;
                unsigned long long extra = Nr[u] & ~own;
                for (int w = 0; w < n; w++) if ((extra >> w) & 1) {
                    X_tot++; mult[w]++; cross |= 1ULL << w;
                    int t = -1; for (int m = 0; m < 8; m++) if (((unsigned)R[w] ^ (unsigned)R[u]) == span[m]) t = m;
                    if ((C >> w) & 1) X_onC++;
                    else if (t >= 0) { X_coset[t]++; if ((P >> w) & 1) X_cosetP++; }
                    else { unsigned bx = apply(rowsR[w], R[i]), by = apply(rowsR[w], R[j]), bz = apply(rowsR[w], R[k]);
                           if (!bx && !by && !bz) X_zero++; else X_other++; if ((P >> w) & 1) X_otherP++; }
                }
            }
            for (int w = 0; w < n; w++) if ((cross >> w) & 1) { X_pts++; if (mult[w] % 2 == 0) X_even++; if ((P >> w) & 1) X_inP++; }
        }
    }
}
static void cosetreport(void) {
    printf("pendants %ld: (i) rank 2 and im M_u = span(u, c): %ld; (ii) B(u, pred) = 0 and B(u, succ) in {0, c}: %ld; (iii) u + c in R_2: %ld, of which a pendant attached at pred(c): %ld\n", K_pend, K_i, K_ii, K_iiiTot, K_iii);
    printf("cosets of pendants %ld; size:", K_cos); for (int q = 0; q < 8; q++) if (K_cosSize[q]) printf(" %d: %ld", q, K_cosSize[q]);
    printf("; selected per coset:"); for (int q = 0; q < 8; q++) if (K_cosSel[q]) printf(" %d: %ld", q, K_cosSel[q]);
    printf("\nrow of a selected pendant equals the indicator of its coset of pendants: %ld of %ld; rows of selected sum to 1_P: %ld of %ld\n", K_rowCos, K_rowTot, K_sumOK, K_sumTot);
}
static void process(void) {
    build(); F++;
    int rk = rankRows(Nr, n), cork = n - rk;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) arc[i][j] = (i != j) && ((Nr[i] >> j) & 1);
    cyc3analysis(); cosetanalysis();
    /* note: arc i -> j iff M_i R_j = R_i, i.e. Nr[i] bit j; i == j excluded */
    int g = 0; for (int L = 2; L <= 6 && !g; L++) { cycles(L); if (ncyc) g = L; }
    if (!cork) { if (g && g <= 4) { cycles(g); for (int k = 0; k < ncyc; k++) { tot[7]++; ok[7] += inLeft(vC(cyc[k])); } } return; }
    sing++; corkH[cork < 7 ? cork : 7]++; gH[g]++;
    if (g >= 5 || g == 0) { longForms++; longCork[cork < 7 ? cork : 7]++; }
    for (int L = 3; L <= 6; L++) {
        if (L >= 5 && L != g) continue;
        cycles(L); if (!ncyc) continue;
        unsigned long long V[8192]; int m = 0;
        for (int k = 0; k < ncyc; k++) { unsigned long long v = vTree(cyc[k]); tot[L]++; if (inLeft(v)) ok[L]++; else diagnose(cyc[k], v, cork); V[m++] = v; }
        if (L == g) { spanTot[L]++; unsigned long long G[8192]; int mg = 0; for (int k = 0; k < m; k++) if (inLeft(V[k])) G[mg++] = V[k]; if (rankRows(G, mg) == cork) spanOK[L]++;
            if (mg < m) { int overlap = 0; for (int k = 0; k < ncyc; k++) for (int l = k + 1; l < ncyc; l++) if (cyc[k] & cyc[l]) overlap = 1;
                printf("  failing form: %d cycles of length %d, overlap %d, corank %d, good vectors span left kernel %d\n", ncyc, L, overlap, cork, rankRows(G, mg) == cork); } }
    }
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
            build(); int cork = n - rankRows(Nr, n);
            if (cork >= cur) cur = cork; else if (flip >= 0) { a[flip] ^= 1; continue; }
            if (!cork) continue;
            unsigned long long key = keyOf(); int dup = 0; for (int k = 0; k < nseen; k++) if (seenK[k] == key) { dup = 1; break; }
            if (dup) continue; seenK[nseen++] = key; cb();
        }
    }
    return nseen;
}
static unsigned char store5[4000][64]; static int nstore = 0;
static void keep5(void) { if (nstore < 4000) { memcpy(store5[nstore], a, 64); nstore++; } }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    int dd = atoi(argv[1]); char mode = argv[2][0];
    if (mode == 'E') { setd(dd); for (unsigned long long f = 0; f < (1ULL << nb); f++) { for (int b = 0; b < nb; b++) a[b] = (f >> b) & 1; process(); } }
    else if (mode == 'H') {
        if (argc < 7) { fprintf(stderr, "H needs restarts steps maxcollect seed\n"); return 1; }
        setd(dd); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), process);
    } else if (mode == 'N') {
        if (argc < 10) { fprintf(stderr, "N needs restarts steps maxcollect seed lifts density walksteps\n"); return 1; }
        setd(5); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), keep5);
        int K5[64], I5[64], J5[64], nb5 = nb; for (int b = 0; b < nb5; b++) { K5[b] = bk[b]; I5[b] = bi[b]; J5[b] = bj[b]; }
        setd(dd); int lifts = atoi(argv[7]), dens = atoi(argv[8]); long wsteps = atol(argv[9]);
        static unsigned long long seenN[400000]; int nN = 0;
        for (int t = 0; t < nstore; t++) for (int l = 0; l < lifts; l++) {
            for (int b = 0; b < nb; b++) a[b] = (bk[b] < 5 && bj[b] < 5) ? 0 : ((RND() % 100) < (unsigned long long)dens);
            for (int b5 = 0; b5 < nb5; b5++) if (store5[t][b5]) for (int b = 0; b < nb; b++) if (bk[b] == K5[b5] && bi[b] == I5[b5] && bj[b] == J5[b5]) a[b] = 1;
            build(); if (n - rankRows(Nr, n) == 0) continue;
            for (long stp = 0; stp < wsteps; stp++) {
                int fl = RND() % nb; a[fl] ^= 1; build();
                if (n - rankRows(Nr, n) == 0) { a[fl] ^= 1; continue; }
                unsigned long long key = keyOf(); int dup = 0; for (int q = 0; q < nN; q++) if (seenN[q] == key) { dup = 1; break; } if (dup) continue;
                if (nN < 400000) seenN[nN++] = key;
                /* native test */
                unsigned char save[512]; memcpy(save, a, nb); int native = 1;
                for (int r = 0; r < d && native; r++) { for (int b = 0; b < nb; b++) if (bk[b] == r || bi[b] == r || bj[b] == r) a[b] = 0; build(); if (n - rankRows(Nr, n) > 0) native = 0; memcpy(a, save, nb); }
                N_tot++; N_native += native;
                if (native) process();
            }
        }
    } else if (mode == 'L') {
        if (argc < 9) { fprintf(stderr, "L needs restarts steps maxcollect seed lifts density\n"); return 1; }
        setd(5); st = 88172645463325252ULL ^ (unsigned long long)atol(argv[6]) * 2654435761ULL;
        climb(atoi(argv[3]), atol(argv[4]), atoi(argv[5]), keep5);
        int K5[64], I5[64], J5[64], nb5 = nb; for (int b = 0; b < nb5; b++) { K5[b] = bk[b]; I5[b] = bi[b]; J5[b] = bj[b]; }
        setd(dd); int lifts = atoi(argv[7]), dens = atoi(argv[8]);
        fprintf(stderr, "collected %d singular d = 5 forms\n", nstore);
        for (int t = 0; t < nstore; t++) for (int l = 0; l < lifts; l++) {
            for (int b = 0; b < nb; b++) a[b] = (bk[b] < 5 && bj[b] < 5) ? 0 : ((RND() % 100) < (unsigned long long)dens);
            for (int b5 = 0; b5 < nb5; b5++) if (store5[t][b5]) for (int b = 0; b < nb; b++) if (bk[b] == K5[b5] && bi[b] == I5[b5] && bj[b] == J5[b5]) a[b] = 1;
            process();
        }
    }
    printf("3-cycles %ld: sum of cycle rows = 1_Q(C) for %ld; cycles with in-degree-3 nodes %ld; |Q| histogram:", L_cyc, L_ok, L_in3);
    for (int q = 0; q < 16; q++) if (L_Qhist[q]) printf(" %d: %ld", q, L_Qhist[q]);
    printf("\n  Q nodes with an arc back to C %ld; pendants %ld (selected %ld, unselected %ld); unselected partner u + c: on C %ld, selected pendant %ld, unselected pendant %ld, in Q with arc back %ld, not in Q %ld\n",
           L_back, L_pend, L_sel, L_unsel, L_unselPartner[0], L_unselPartner[1], L_unselPartner[2], L_unselPartner[3], L_unselPartner[4]);
    printf("  depth-1 identity (rows of selected pendants sum to 1_Q(C)): %ld of %ld\n", L_selRowOK, L_selRowTot);
    cosetreport();
    printf("cross terms (row_s = 1 outside the pendant coset of s): %ld; on C %ld; in s + span(C) by offset t (bits x, y, z):", X_tot, X_onC);
    for (int m = 0; m < 8; m++) if (X_coset[m]) printf(" t%d: %ld", m, X_coset[m]);
    printf(" (of which pendants %ld); outside s + span(C): with B(w, C) = 0 %ld, other %ld (pendants %ld); distinct cross points %ld, with even multiplicity %ld, in P(C) %ld\n", X_cosetP, X_zero, X_other, X_otherP, X_pts, X_even, X_inP);
    printf("level 2: cycles with Z2 nonempty %ld; Z2 = L2 %ld, Z2 in L2 %ld; sizes Z2 %ld, L2 %ld, T2 %ld; Z2 points %ld with B(w, C) = 0 %ld and im M_w = span(w, parent) %ld; e3 = 0 for %ld, nonzero for %ld\n",
           V_cyc, V_Z2eqL2, V_Z2inL2, V_nZ2, V_nL2, V_nT2, V_zw, V_zC, V_zIm, V_e3zero, V_e3non);
    printf("closure: level-2 nodes %ld, rank M_(w+s) >= 3 %ld; witness categories present (node counts): on C %ld, in S %ld, pendant %ld, level-2 %ld, other R_2 %ld, outside R_2 %ld; row_w extra points %ld, annihilated by C and S %ld, hit an even number of times by T2 %ld\n",
           Y_nodes, Y_rank3, Y_cat[0], Y_cat[1], Y_cat[2], Y_cat[3], Y_cat[4], Y_cat[5], Y_rowExtra, Y_rowAnn, Y_rowEven);
    if (N_tot) printf("native search: singular forms processed %ld, native (no singular coordinate-deletion core) %ld\n", N_tot, N_native);
    printf("walk lemma: pendants %ld, u + c + pred(c) not in R_2: %ld; beta = 0 / 1: %ld / %ld; other pendants in the coset at offset c or (succ c, beta = 0): %ld, at other offsets: %ld\n", W_tot, W_a, W_beta[0], W_beta[1], W_cosOK, W_cosBad);
    printf("d=%d mode %c: forms %ld, singular %ld; corank:", dd, mode, F, sing); for (int k = 0; k < 8; k++) if (corkH[k]) printf(" %d: %ld", k, corkH[k]);
    printf("; shortest cycle length:"); for (int k = 0; k < 8; k++) if (gH[k]) printf(" %d: %ld", k, gH[k]); printf("\n");
    for (int L = 3; L <= 6; L++) if (tot[L]) printf("  length %d cycles in singular forms: v_C in left kernel %ld of %ld; forms with shortest length %d where the v_C span the left kernel: %ld of %ld\n", L, ok[L], tot[L], L, spanOK[L], spanTot[L]);
    printf("  cycles whose tree reached level k (k = 1..):"); for (int k = 1; k < 8; k++) if (lvlHist[k]) printf(" %d: %ld", k, lvlHist[k]); printf("\n");
    if (tot[7]) printf("  invertible forms with short cycles: v_C in left kernel %ld of %ld (must be 0)\n", ok[7], tot[7]);
    printf("  singular forms with shortest cycle >= 5 or none found up to 6: %ld; corank:", longForms); for (int k = 0; k < 8; k++) if (longCork[k]) printf(" %d: %ld", k, longCork[k]); printf("\n");
    return 0;
}
