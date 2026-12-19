/* Auditor program, pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md sections 44 to 52 (run 287).
   C99, no library beyond libc.   gcc -O2 -o a44 audit_r034_claude_sec44_52_pass2.c

   Mode A (sections 46, 47; also a test of R062 / R063 of sections 64, 67):
       a44 A p lam kmax
     P' = m0 a cross monomial (three representatives y0z0, y0w0, z0w0), EVERY valid P with |P| <= kmax,
     m0 not in P.  Valid: Tr(P m0) = 0, i.e. the monomials of P disjoint from m0 hit every quartic class
     [m m0] an even number of times.  Rows by F2 elimination on the generators Tr(t P) modulo the unit
     vectors Tr(t m0) (no graph criterion).  Output per size k: all valid P and the subfamily "every
     monomial of P shares a variable with m0" (the family of r408.py).
   Mode B (section 44, 45, R057 for larger primes):
       a44 B p lam
     P' = m0 + m0' (m0 the three representatives, every m0' != m0), P = m1 + m2 (unordered), Tr(P P') = 0.
     Rows by the component criterion with two edge families (validated against elimination in pass 1 for
     p = 5, 7, 11, and here by option 'B p lam check' for small p).
   Mode C (section 47, in place of the hill climbing):   a44 C p lam
     P' = m0 + m0' as in mode B, EVERY valid P with |P| = 3, rows by literal elimination.
   Variables: v = G p + i, G = 0, 1, 2 for y, z, w; g: i -> i + sh[G], sh = (1, 1, lam).               */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 129
#define MAXW 96
static int p, lam, n, sh[3], inv[3], NC, W;
static int *cls3; /* n^3 */
static int rowc[64];
static int tr(int v, int j) { int G = v / p, i = v % p; return G * p + (int)((i + (long)j * sh[G]) % p); }
static int C3(int a, int b, int c) { return cls3[(a * n + b) * n + c]; }
static int modinv(int a) { int r = 1, e = p - 2, b = a % p; while (e) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } return r; }
static void build(void) {
    n = 3 * p; sh[0] = 1; sh[1] = 1; sh[2] = lam % p;
    for (int G = 0; G < 3; G++) inv[G] = modinv(sh[G]);
    cls3 = malloc(sizeof(int) * n * n * n);
    for (long i = 0; i < (long)n * n * n; i++) cls3[i] = -1;
    NC = 0;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
        if (C3(a, b, c) >= 0) continue;
        for (int j = 0; j < p; j++) {
            int x = tr(a, j), y = tr(b, j), z = tr(c, j);
            int q[6][3] = {{x,y,z},{x,z,y},{y,x,z},{y,z,x},{z,x,y},{z,y,x}};
            for (int k = 0; k < 6; k++) cls3[(q[k][0] * n + q[k][1]) * n + q[k][2]] = NC;
        }
        NC++;
    }
    W = (NC + 63) / 64;
    for (int a = 0; a < p; a++) rowc[a] = C3(0, p + a, 2 * p + a);
}
static uint32_t qkey(int a, int b, int c, int d) { /* canonical key of a quartic with 4 distinct variables */
    int v[4] = {a, b, c, d}; uint32_t best = 0xffffffffu;
    for (int k = 0; k < 4; k++) {
        int G = v[k] / p, i = v[k] % p, j = (int)((long)(p - i) % p * inv[G] % p), w[4];
        for (int t = 0; t < 4; t++) w[t] = tr(v[t], j);
        for (int s = 0; s < 4; s++) for (int t = s + 1; t < 4; t++) if (w[t] < w[s]) { int x = w[s]; w[s] = w[t]; w[t] = x; }
        uint32_t key = ((uint32_t)(w[0] * n + w[1]) * n + w[2]) * n + w[3] + 1;
        if (key < best) best = key;
    }
    return best;
}
static int nm, mu[3 * 64 * 64], mv[3 * 64 * 64];
static void monos(void) { nm = 0; for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (a / p != b / p) { mu[nm] = a; mv[nm] = b; nm++; } }
static const int REP[3][2] = {{0, 1}, {0, 2}, {1, 2}}; /* groups of m0 = (G0, 0)(G1, 0) */

/* ---------------- mode A ---------------- */
static uint64_t cur[MAXN][MAXW], basis[MAXN][MAXW];
static char grounded[1 << 15]; static int piv[1 << 15], used[MAXN];
static int ncl, clstart[1 << 14], clfree[1 << 14], member[1 << 14]; /* classes of atoms */
static long cnt[2][16][8]; static int kmaxA; static long firstex[2][16];
static int evalA(void) {
    int nb = 0, rows = 0; uint64_t v[MAXW];
    for (int t = 0; t < n; t++) {
        memcpy(v, cur[t], 8 * W);
        for (;;) { int h = -1; for (int w = 0; w < W; w++) if (v[w]) { h = w * 64 + __builtin_ctzll(v[w]); break; }
            if (h < 0) break;
            if (piv[h] >= 0) { for (int w = h / 64; w < W; w++) v[w] ^= basis[piv[h]][w]; }
            else { piv[h] = nb; memcpy(basis[nb], v, 8 * W); used[nb++] = h; break; } }
    }
    for (int a = 0; a < p; a++) {
        int c = rowc[a]; if (grounded[c]) { rows++; continue; }
        memset(v, 0, 8 * W); v[c / 64] = 1ull << (c % 64);
        for (;;) { int h = -1; for (int w = 0; w < W; w++) if (v[w]) { h = w * 64 + __builtin_ctzll(v[w]); break; }
            if (h < 0) { rows++; break; }
            if (piv[h] >= 0) { for (int w = h / 64; w < W; w++) v[w] ^= basis[piv[h]][w]; } else break; }
    }
    for (int i = 0; i < nb; i++) piv[used[i]] = -1;
    return rows;
}
static void flip(int m) { int a = mu[m], b = mv[m]; for (int t = 0; t < n; t++) if (t != a && t != b) { int c = C3(t, a, b); if (!grounded[c]) cur[t][c / 64] ^= 1ull << (c % 64); } }
static void dfsA(int size, int lastc, int lastend, int allshare) {
    if (size > 0) { int r = evalA(); if (r > 7) r = 7; cnt[0][size][r]++; if (allshare) cnt[1][size][r]++; }
    if (size >= kmaxA) return;
    for (int c = lastc; c < ncl; c++) {
        int lo = clstart[c], hi = clstart[c + 1];
        if (clfree[c]) { if (c == lastc) continue;
            flip(member[lo]); dfsA(size + 1, c, 0, allshare); flip(member[lo]); }
        else { if (size + 2 > kmaxA) continue;
            for (int i = (c == lastc ? lastend + 1 : lo); i < hi; i++) for (int j = i + 1; j < hi; j++) {
                flip(member[i]); flip(member[j]); dfsA(size + 2, c, j, 0); flip(member[i]); flip(member[j]); } }
    }
}
static int cmpkey(const void *a, const void *b) { const uint64_t *x = a, *y = b; return (*x > *y) - (*x < *y); }
static void modeA(void) {
    memset(piv, -1, sizeof piv);
    for (int rep = 0; rep < 3; rep++) {
        int a0 = REP[rep][0] * p, b0 = REP[rep][1] * p;
        memset(grounded, 0, sizeof grounded); memset(cur, 0, sizeof cur);
        for (int t = 0; t < n; t++) if (t != a0 && t != b0) grounded[C3(t, a0, b0)] = 1;
        ncl = 0; int pos = 0; static uint64_t ks[1 << 14]; int nk = 0;
        for (int m = 0; m < nm; m++) { if (mu[m] == a0 && mv[m] == b0) continue;
            if (mu[m] == a0 || mu[m] == b0 || mv[m] == a0 || mv[m] == b0) { clfree[ncl] = 1; clstart[ncl++] = pos; member[pos++] = m; }
            else ks[nk++] = ((uint64_t)qkey(mu[m], mv[m], a0, b0) << 20) | m; }
        qsort(ks, nk, 8, cmpkey);
        for (int i = 0; i < nk; i++) { if (i == 0 || (ks[i] >> 20) != (ks[i - 1] >> 20)) { clfree[ncl] = 0; clstart[ncl++] = pos; } member[pos++] = (int)(ks[i] & 0xfffff); }
        clstart[ncl] = pos;
        dfsA(0, -1, 0, 1);
    }
    for (int f = 0; f < 2; f++) for (int k = 1; k <= kmaxA; k++) {
        long tot = 0; int mx = 0; for (int r = 0; r < 8; r++) { tot += cnt[f][k][r]; if (cnt[f][k][r]) mx = r; }
        printf("A p %d lam %d %s |P| = %d: %ld configurations, max rows %d, histogram", p, lam, f ? "all-sharing" : "all valid  ", k, tot, mx);
        for (int r = 0; r <= mx; r++) printf(" %d:%ld", r, cnt[f][k][r]); printf("\n");
    }
}
/* ---------------- mode B ---------------- */
static int par[1 << 15], stamp[1 << 15], gst[1 << 15], rcount[1 << 15], rst[1 << 15], now;
static int find(int x) { if (stamp[x] != now) { stamp[x] = now; par[x] = x; } while (par[x] != x) { int y = par[x]; if (stamp[y] != now) { stamp[y] = now; par[y] = y; } par[x] = par[y]; x = par[x]; } return x; }
static int glist[16], ng;
static void family(int A, int B) {
    int a1 = mu[A], a2 = mv[A], b1 = mu[B], b2 = mv[B];
    for (int t = 0; t < n; t++) { int iA = (t == a1 || t == a2), iB = (t == b1 || t == b2);
        if (!iA && !iB) { int x = find(C3(t, a1, a2)), y = find(C3(t, b1, b2)); if (x != y) par[x] = y; }
        else if (iA && !iB) glist[ng++] = C3(t, b1, b2);
        else if (iB && !iA) glist[ng++] = C3(t, a1, a2); }
}
static int shares(int A, int B) { return mu[A] == mu[B] || mu[A] == mv[B] || mv[A] == mu[B] || mv[A] == mv[B]; }
static int rowsB(int m0, int m0p, int m1, int m2, int *maxpercomp) {
    now++; ng = 0; family(m0, m0p); family(m1, m2);
    for (int i = 0; i < ng; i++) gst[find(glist[i])] = now;
    int rows = 0, mpc = 0;
    for (int a = 0; a < p; a++) { int r = find(rowc[a]); if (gst[r] == now) { rows++; if (rst[r] != now) { rst[r] = now; rcount[r] = 0; } if (++rcount[r] > mpc) mpc = rcount[r]; } }
    *maxpercomp = mpc; return rows;
}
static int rowsElimN(const int *Q, int nq, const int *P, int np) { /* literal: span of Tr(t P'), Tr(t P) */
    memset(grounded, 0, NC); memset(cur, 0, sizeof(cur[0]) * n); uint64_t (*c2)[MAXW] = calloc(n, sizeof(cur[0]));
    for (int i = 0; i < nq; i++) flip(Q[i]);
    memcpy(c2, cur, sizeof(cur[0]) * n); memset(cur, 0, sizeof(cur[0]) * n);
    for (int i = 0; i < np; i++) flip(P[i]);
    int nb = 0, rows = 0; uint64_t v[MAXW];
    for (int t = 0; t < 2 * n; t++) {
        memcpy(v, t < n ? cur[t] : c2[t - n], 8 * W);
        for (;;) { int h = -1; for (int w = 0; w < W; w++) if (v[w]) { h = w * 64 + __builtin_ctzll(v[w]); break; }
            if (h < 0) break;
            if (piv[h] >= 0) { for (int w = h / 64; w < W; w++) v[w] ^= basis[piv[h]][w]; }
            else { piv[h] = nb; memcpy(basis[nb], v, 8 * W); used[nb++] = h; break; } }
    }
    for (int a = 0; a < p; a++) { int c = rowc[a]; memset(v, 0, 8 * W); v[c / 64] = 1ull << (c % 64);
        for (;;) { int h = -1; for (int w = 0; w < W; w++) if (v[w]) { h = w * 64 + __builtin_ctzll(v[w]); break; }
            if (h < 0) { rows++; break; }
            if (piv[h] >= 0) { for (int w = h / 64; w < W; w++) v[w] ^= basis[piv[h]][w]; } else break; } }
    for (int i = 0; i < nb; i++) piv[used[i]] = -1; free(c2); return rows;
}
static int rowsElim(int m0, int m0p, int m1, int m2) { int Q[2] = {m0, m0p}, P[2] = {m1, m2}; return rowsElimN(Q, 2, P, 2); }
typedef struct { uint64_t s; int m; } SM;
static int cmpsm(const void *a, const void *b) { const SM *x = a, *y = b; return (x->s > y->s) - (x->s < y->s); }
static void modeB(int check) {
    long hist[3][8] = {{0}}, total = 0, dis = 0, c1viol = 0; SM *sm = malloc(sizeof(SM) * nm);
    memset(piv, -1, sizeof piv);
    for (int rep = 0; rep < 3; rep++) {
        int m0 = -1; for (int m = 0; m < nm; m++) if (mu[m] == REP[rep][0] * p && mv[m] == REP[rep][1] * p) m0 = m;
        for (int m0p = 0; m0p < nm; m0p++) { if (m0p == m0) continue;
            for (int m = 0; m < nm; m++) {
                uint32_t qa = shares(m, m0) ? 0 : qkey(mu[m], mv[m], mu[m0], mv[m0]);
                uint32_t qb = shares(m, m0p) ? 0 : qkey(mu[m], mv[m], mu[m0p], mv[m0p]);
                if (qa == qb) qa = qb = 0; if (qa > qb) { uint32_t x = qa; qa = qb; qb = x; }
                sm[m].s = ((uint64_t)qa << 32) | qb; sm[m].m = m; }
            qsort(sm, nm, sizeof(SM), cmpsm);
            int sh0 = shares(m0, m0p);
            for (int i = 0; i < nm; ) { int j = i; while (j < nm && sm[j].s == sm[i].s) j++;
                for (int x = i; x < j; x++) for (int y = x + 1; y < j; y++) {
                    int mpc, r = rowsB(m0, m0p, sm[x].m, sm[y].m, &mpc); total++;
                    int kind = sh0 + shares(sm[x].m, sm[y].m); /* 2: both pairs share */
                    hist[kind][r > 7 ? 7 : r]++; if (mpc > 1) c1viol++;
                    if (check && r != rowsElim(m0, m0p, sm[x].m, sm[y].m)) dis++; }
                i = j; }
        }
    }
    printf("B p %d lam %d: %ld configurations (three representatives of m0); grounded components with >= 2 rows: %ld\n", p, lam, total, c1viol);
    const char *nmk[3] = {"no pair shares", "one pair shares", "both pairs share"};
    for (int k = 0; k < 3; k++) { printf("   %-16s rows -> count:", nmk[k]); for (int r = 0; r < 8; r++) if (hist[k][r]) printf(" %d:%ld", r, hist[k][r]); printf("\n"); }
    long two = hist[0][2] + hist[1][2] + hist[2][2], more = 0; for (int k = 0; k < 3; k++) for (int r = 3; r < 8; r++) more += hist[k][r];
    printf("   two-row configurations: %ld = %ld (p-1) + %ld; more than two rows: %ld", two, two / (p - 1), two % (p - 1), more);
    if (check) printf("; component criterion != elimination: %ld", dis); printf("\n");
}
/* ---------------- mode C: P' = m0 + m0', |P| = 3, every valid P, literal elimination ---------------- */
static void modeC(void) {
    long hist[8] = {0}, total = 0; SM *sm = malloc(sizeof(SM) * nm); uint32_t (*sg)[2] = malloc(sizeof(uint32_t[2]) * nm);
    memset(piv, -1, sizeof piv);
    for (int rep = 0; rep < 3; rep++) {
        int m0 = -1; for (int m = 0; m < nm; m++) if (mu[m] == REP[rep][0] * p && mv[m] == REP[rep][1] * p) m0 = m;
        for (int m0p = 0; m0p < nm; m0p++) { if (m0p == m0) continue;
            for (int m = 0; m < nm; m++) {
                uint32_t qa = shares(m, m0) ? 0 : qkey(mu[m], mv[m], mu[m0], mv[m0]);
                uint32_t qb = shares(m, m0p) ? 0 : qkey(mu[m], mv[m], mu[m0p], mv[m0p]);
                if (qa == qb) qa = qb = 0; if (qa > qb) { uint32_t x = qa; qa = qb; qb = x; }
                sg[m][0] = qa; sg[m][1] = qb; sm[m].s = ((uint64_t)qa << 32) | qb; sm[m].m = m; }
            qsort(sm, nm, sizeof(SM), cmpsm);
            for (int m1 = 0; m1 < nm; m1++) for (int m2 = m1 + 1; m2 < nm; m2++) {
                uint32_t k[4] = {sg[m1][0], sg[m1][1], sg[m2][0], sg[m2][1]}, o[4]; int no = 0;
                for (int i = 0; i < 4; i++) { if (!k[i]) continue; int c = 0; for (int j = 0; j < 4; j++) c += (k[j] == k[i]); if (c & 1) o[no++] = k[i]; }
                if (no > 2) continue;
                uint32_t qa = no > 0 ? o[0] : 0, qb = no > 1 ? o[1] : 0; if (qa > qb) { uint32_t x = qa; qa = qb; qb = x; }
                uint64_t key = ((uint64_t)qa << 32) | qb; int lo = 0, hi = nm;
                while (lo < hi) { int mid = (lo + hi) / 2; if (sm[mid].s < key) lo = mid + 1; else hi = mid; }
                for (; lo < nm && sm[lo].s == key; lo++) { int m3 = sm[lo].m; if (m3 <= m2) continue;
                    int Q[2] = {m0, m0p}, P[3] = {m1, m2, m3}; int r = rowsElimN(Q, 2, P, 3); total++; hist[r > 7 ? 7 : r]++; }
            }
        }
    }
    printf("C p %d lam %d: |P'| = 2, |P| = 3: %ld valid configurations; rows -> count:", p, lam, total);
    for (int r = 0; r < 8; r++) if (hist[r]) printf(" %d:%ld", r, hist[r]); printf("\n");
}
int main(int argc, char **argv) {
    if (argc < 4) return 1;
    p = atoi(argv[2]); lam = atoi(argv[3]); build(); monos();
    if (n > MAXN || W > MAXW || NC >= (1 << 15)) { fprintf(stderr, "p too large\n"); return 1; }
    if (argv[1][0] == 'A') { kmaxA = atoi(argv[4]); modeA(); } else if (argv[1][0] == 'C') modeC(); else modeB(argc > 4);
    return 0;
}
