/* Auditor program for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 67, 68
   (R063): one orbit product with pure part P' = m0 = (u0, v0) a cross monomial,
   in the case Gamma nonempty, Delta empty, |Gamma_W| = 1 or 2:
       P = A + B + Gamma,  A = monomials (u0, v), B = monomials (u, v0),
       Gamma = monomials (u0, w).
   Independent of r424.py to r427.py (not read).  Same literal model as
   audit_r034_claude_sec62_66.c: generators = grounded unit vectors [t m0] and
   E_t = sum over m in P, t not in m, of [t m]; a row is covered iff its unit
   vector is in the span.

   build: gcc -O2 -o sec67 audit_r034_claude_sec67_68.c
   usage: ./sec67 p lam GU GV k nsamp seed
       GU, GV in {0,1,2} (0 = y, 1 = z, 2 = w), GU != GV: groups of u0 and v0
       (all six ordered choices are meaningful, the kinds are not symmetric);
       k = |Gamma_W| (1 or 2); all Gamma_W of that size are visited;
       nsamp = 0: all 2^(2p-2) pairs (A, B) for each Gamma_W (Gray code);
       nsamp > 0: that many random (A, B) for each Gamma_W.

   Tested statements (section 67):
     k = 2: at most 2 rows, for every lambda.
     k = 1: at most 3 rows; 3 rows only if lambda in {2, 1/2, -1}, |B| = 1,
            B = {(u1, v0)}, u1 = g^e u0, A_V inside {g^e v0}, and the rows are
            d(m0), G = [w1 u1 v0], [(g^e v0) u0 w1].
   Also printed: for k = 1, B = {(u1, v0)}, A = 0 or {(u0, g^e v0)}: number of
   three-row products, and whether "G and [(g^e v0) u0 w1] both on the
   diagonal" coincides with "three rows" (the converse direction). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#define NW 24
typedef struct { u64 w[NW]; } vec;
static int p, lam, sh[3];
static int act(int v, int j) { int G = v / p; return G * p + (((v % p + j * sh[G]) % p) + p) % p; }
static int *cidtab, ncls;
static int key3(int a, int b, int c) { int t; if (a > b) { t = a; a = b; b = t; } if (b > c) { t = b; b = c; c = t; } if (a > b) { t = a; a = b; b = t; } return (a * 3 * p + b) * 3 * p + c; }
static int canon(int a, int b, int c) {
    int best = -1, j;
    for (j = 0; j < p; j++) { int k = key3(act(a, j), act(b, j), act(c, j)); if (best < 0 || k < best) best = k; }
    if (cidtab[best] < 0) cidtab[best] = ncls++;
    return cidtab[best];
}
static u64 rs = 88172645463325252ULL;
static u64 rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(int argc, char **argv) {
    if (argc < 8) { printf("usage: p lam GU GV k nsamp seed\n"); return 1; }
    p = atoi(argv[1]); lam = atoi(argv[2]); int GU = atoi(argv[3]), GV = atoi(argv[4]), K = atoi(argv[5]);
    long nsamp = atol(argv[6]); rs ^= (u64)atol(argv[7]) * 0x9E3779B97F4A7C15ULL; rnd(); rnd();
    sh[0] = 1; sh[1] = 1; sh[2] = lam % p;
    int nv = 3 * p, i, j, t, GW = 3 - GU - GV;
    cidtab = malloc(sizeof(int) * nv * nv * nv); memset(cidtab, -1, sizeof(int) * nv * nv * nv);
    int u0 = GU * p, v0 = GV * p;
    int inv2 = (p + 1) / 2, harmonic = (lam % p == 2 || lam % p == inv2 || lam % p == p - 1);
    /* monomials: 0..p-2 alpha (u0, v_i), p-1..2p-3 beta (u_i, v0), then gamma (u0, w_i) */
    int nab = 2 * (p - 1), nm = nab + p, ma[64], mb[64];
    for (i = 1; i < p; i++) { ma[i - 1] = u0; mb[i - 1] = GV * p + i; }
    for (i = 1; i < p; i++) { ma[p - 2 + i] = GU * p + i; mb[p - 2 + i] = v0; }
    for (i = 0; i < p; i++) { ma[nab + i] = u0; mb[nab + i] = GW * p + i; }
    static int cls[64][48];
    for (i = 0; i < nm; i++) for (t = 0; t < nv; t++) cls[i][t] = (t == ma[i] || t == mb[i]) ? -1 : canon(ma[i], mb[i], t);
    int ground[48]; for (t = 0; t < nv; t++) ground[t] = (t == u0 || t == v0) ? -1 : canon(u0, v0, t);
    int rowc[16]; for (i = 0; i < p; i++) rowc[i] = canon(0, p + i, 2 * p + i);
    if (ncls > 64 * NW) { printf("too many classes (%d)\n", ncls); return 1; }
    static char isg[64 * NW], isrow[64 * NW];
    for (t = 0; t < nv; t++) if (ground[t] >= 0) isg[ground[t]] = 1;
    for (i = 0; i < p; i++) isrow[rowc[i]] = 1;
    int d0 = -1; for (i = 0; i < p; i++) if (isg[rowc[i]]) d0 = rowc[i];
    int nwords = (ncls + 63) / 64;
    u64 hist[8]; memset(hist, 0, sizeof hist);
    u64 viol = 0, three_struct_ok = 0, total = 0, conv_cases = 0, conv_three = 0, conv_mismatch = 0;
    int a, b;
    for (a = 0; a < p; a++) for (b = (K == 2 ? a + 1 : a); b < (K == 2 ? p : a + 1); b++) {
        vec E[48]; memset(E, 0, sizeof E);
        /* gamma part */
        int gm[2] = { nab + a, nab + b }, ng = K, q, k;
        for (i = 0; i < ng; i++) for (t = 0; t < nv; t++) { int c = cls[gm[i]][t]; if (c >= 0 && !isg[c]) E[t].w[c >> 6] ^= 1ULL << (c & 63); }
        u64 N = nsamp ? (u64)nsamp : (1ULL << nab), g, cur = 0;
        for (g = 0; g < N; g++) {
            u64 next = nsamp ? (rnd() >> 7) & ((1ULL << nab) - 1) : (g ^ (g >> 1));
            u64 diff = next ^ cur; cur = next;
            while (diff) { int m = __builtin_ctzll(diff); diff &= diff - 1;
                for (t = 0; t < nv; t++) { int c = cls[m][t]; if (c >= 0 && !isg[c]) E[t].w[c >> 6] ^= 1ULL << (c & 63); } }
            vec B[48]; int piv[48], nb = 0;
            for (t = 0; t < nv; t++) {
                vec v = E[t];
                for (k = 0; k < nb; k++) if (v.w[piv[k] >> 6] >> (piv[k] & 63) & 1) for (q = 0; q < nwords; q++) v.w[q] ^= B[k].w[q];
                for (q = 0; q < nwords; q++) if (v.w[q]) break;
                if (q == nwords) continue;
                piv[nb] = q * 64 + __builtin_ctzll(v.w[q]); B[nb++] = v;
            }
            int rows = 1, cov[4], nc = 0;
            for (i = 0; i < p; i++) {
                int c = rowc[i]; if (isg[c]) continue;
                vec v; memset(&v, 0, sizeof v); v.w[c >> 6] = 1ULL << (c & 63);
                for (k = 0; k < nb; k++) if (v.w[piv[k] >> 6] >> (piv[k] & 63) & 1) for (q = 0; q < nwords; q++) v.w[q] ^= B[k].w[q];
                for (q = 0; q < nwords; q++) if (v.w[q]) break;
                if (q == nwords) { rows++; if (nc < 4) cov[nc++] = c; }
            }
            total++; hist[rows < 7 ? rows : 7]++;
            int bad = 0;
            u64 Aset = cur & ((1ULL << (p - 1)) - 1), Bset = cur >> (p - 1);
            if (K == 2) { if (rows > 2) bad = 1; }
            else {
                if (rows > 3) bad = 1;
                if (rows == 3) {
                    if (!harmonic) bad = 1;
                    if (__builtin_popcountll(Bset) != 1) bad = 1;
                    else {
                        int bi = __builtin_ctzll(Bset) + 1, u1 = GU * p + bi, e = -1;
                        for (j = 0; j < p; j++) if (act(u0, j) == u1) e = j;
                        int gev0 = act(v0, e), w1 = GW * p + a;
                        if (Aset & ~(1ULL << (gev0 % p - 1))) bad = 1;
                        int G = canon(w1, u1, v0), R = canon(gev0, u0, w1);
                        if (!((cov[0] == G && cov[1] == R) || (cov[0] == R && cov[1] == G))) bad = 1;
                        if (!bad) three_struct_ok++;
                    }
                }
                /* converse: B a single monomial, A inside {g^e v0} */
                if (__builtin_popcountll(Bset) == 1) {
                    int bi = __builtin_ctzll(Bset) + 1, u1 = GU * p + bi, e = -1;
                    for (j = 0; j < p; j++) if (act(u0, j) == u1) e = j;
                    int gev0 = act(v0, e), w1 = GW * p + a;
                    if (!(Aset & ~(1ULL << (gev0 % p - 1)))) {
                        int G = canon(w1, u1, v0), R = canon(gev0, u0, w1);
                        if (G >= 64 * NW || R >= 64 * NW) { printf("class overflow\n"); return 1; }
                        int diag = isrow[G] && isrow[R] && G != d0 && R != d0 && G != R;
                        conv_cases++; if (rows == 3) conv_three++;
                        if (diag != (rows == 3)) conv_mismatch++;
                    }
                }
            }
            if (bad) { if (!viol) { printf("  FIRST VIOLATION: Gamma_W = {%d%s}, rows %d, P =", a, K == 2 ? ",." : "", rows);
                    for (i = 0; i < nab; i++) if (cur >> i & 1) printf(" %c%d%c%d", "yzw"[ma[i] / p], ma[i] % p, "yzw"[mb[i] / p], mb[i] % p); printf("\n"); }
                viol++; }
        }
    }
    printf("p %d lambda %d (%s) u0 in %c, v0 in %c, |Gamma_W| = %d, %s, %llu products, %d classes\n", p, lam, harmonic ? "harmonic" : "not harmonic",
           "yzw"[GU], "yzw"[GV], K, nsamp ? "random (A,B)" : "all (A,B)", total, ncls);
    printf("  rows 1/2/3/4+: %llu / %llu / %llu / %llu\n", hist[1], hist[2], hist[3], hist[4] + hist[5] + hist[6] + hist[7]);
    if (K == 1) printf("  three-row products with the predicted structure: %llu of %llu;  converse family: %llu products, %llu with three rows, %llu mismatches with the diagonal test\n",
                       three_struct_ok, hist[3], conv_cases, conv_three, conv_mismatch);
    printf("  violations: %llu\n", viol);
    return 0;
}
