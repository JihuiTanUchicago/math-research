/* Auditor program for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 62 to 66
   (R060, R061, R062 and the lemma of section 66): one orbit product whose pure
   part P' is a cross monomial m0 = (u0, v0), P an ARBITRARY sum of cross
   monomials sharing a variable with m0 (kinds alpha = (u0,v), beta = (u,v0),
   gamma = (u0,w), delta = (v0,w); 4p - 2 monomials, all 2^(4p-2) subsets).
   Independent of r424.py to r426.py (not read).

   build: gcc -O2 -o sec62_66 audit_r034_claude_sec62_66.c
   usage: ./sec62_66 p lam type      (type 0: m0 = y0 z0, 1: y0 w0, 2: z0 w0)

   Rows are computed literally: the generators are the grounded unit vectors
   [t m0] (t not in m0) and E_t = sum over m in P, t not in m, of [t m]; a row
   is covered iff its unit vector lies in their span (Gaussian elimination
   over F2 after deleting the grounded coordinates).  Subsets are visited in
   Gray code order.  p <= 7. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#define NW 4
typedef struct { u64 w[NW]; } vec;
static int p, lam, sh[3];
static int act(int v, int j) { int G = v / p; return G * p + ((v % p + j * sh[G]) % p + p) % p; }
static int *cidtab, ncls;
static int key3(int a, int b, int c) { int t; if (a > b) { t = a; a = b; b = t; } if (b > c) { t = b; b = c; c = t; } if (a > b) { t = a; a = b; b = t; } return (a * 3 * p + b) * 3 * p + c; }
static int canon(int a, int b, int c) {
    int best = -1, j;
    for (j = 0; j < p; j++) { int k = key3(act(a, j), act(b, j), act(c, j)); if (best < 0 || k < best) best = k; }
    if (cidtab[best] < 0) cidtab[best] = ncls++;
    return cidtab[best];
}
int main(int argc, char **argv) {
    p = atoi(argv[1]); lam = atoi(argv[2]); int type = atoi(argv[3]);
    sh[0] = 1; sh[1] = 1; sh[2] = lam % p;
    int nv = 3 * p, i, j, t;
    cidtab = malloc(sizeof(int) * nv * nv * nv); memset(cidtab, -1, sizeof(int) * nv * nv * nv);
    int GU = type == 2 ? 1 : 0, GV = type == 0 ? 1 : 2, GW = 3 - GU - GV;
    int u0 = GU * p, v0 = GV * p;
    /* monomials */
    int nm = 0, ma[64], mb[64], kind[64], idx[64];
    for (i = 1; i < p; i++) { ma[nm] = u0; mb[nm] = GV * p + i; kind[nm] = 0; idx[nm++] = i; }
    for (i = 1; i < p; i++) { ma[nm] = GU * p + i; mb[nm] = v0; kind[nm] = 1; idx[nm++] = i; }
    for (i = 0; i < p; i++) { ma[nm] = u0; mb[nm] = GW * p + i; kind[nm] = 2; idx[nm++] = i; }
    for (i = 0; i < p; i++) { ma[nm] = v0; mb[nm] = GW * p + i; kind[nm] = 3; idx[nm++] = i; }
    /* line index of an alpha or beta monomial: the c with m a translate of (u0, g^c v0) */
    int lineidx[64];
    for (i = 0; i < nm; i++) {
        lineidx[i] = -1;
        if (kind[i] < 2) for (j = 0; j < p; j++) if (act(ma[i], j) == u0) lineidx[i] = (act(mb[i], j) - v0) % p;
    }
    /* classes */
    static int cls[64][32];
    for (i = 0; i < nm; i++) for (t = 0; t < nv; t++) cls[i][t] = (t == ma[i] || t == mb[i]) ? -1 : canon(ma[i], mb[i], t);
    int ground[32]; for (t = 0; t < nv; t++) ground[t] = (t == u0 || t == v0) ? -1 : canon(u0, v0, t);
    int rowc[8]; for (i = 0; i < p; i++) rowc[i] = canon(0, p + i, 2 * p + i);
    if (ncls > 64 * NW) { printf("too many classes\n"); return 1; }
    static char isg[64 * NW]; for (t = 0; t < nv; t++) if (ground[t] >= 0) isg[ground[t]] = 1;
    int nfree = 0; for (i = 0; i < p; i++) if (!isg[rowc[i]]) nfree++;
    if (nfree != p - 1) { printf("unexpected: %d rows off the grounded line\n", nfree); return 1; }
    vec E[32]; memset(E, 0, sizeof E);
    /* statistics: case, flag full (Gamma_W = W or Delta_W = W), rows */
    static u64 hist[8][2][8]; static u64 viol[8]; static u64 ex[8];
    const char *cname[6] = { "R060 (Gamma = Delta = 0)", "R061(a) (Gamma, Delta nonempty)", "R061(b) (only gamma, or only delta)",
        "R062 (one of Gamma, Delta nonempty, with alpha/beta), |.|_W = 1", "same, |.|_W = 2", "same, |.|_W >= 3 (section 66)" };
    u64 N = 1ULL << nm, g, prev = 0;
    int cnt[4] = { 0, 0, 0, 0 };
    for (g = 1; g < N; g++) {
        u64 gray = g ^ (g >> 1), diff = gray ^ prev; prev = gray;
        int m = __builtin_ctzll(diff);
        if (gray >> m & 1) cnt[kind[m]]++; else cnt[kind[m]]--;
        for (t = 0; t < nv; t++) { int c = cls[m][t]; if (c >= 0 && !isg[c]) E[t].w[c >> 6] ^= 1ULL << (c & 63); }
        /* elimination */
        vec B[32]; int piv[32], nb = 0, k, q;
        for (t = 0; t < nv; t++) {
            vec v = E[t];
            for (k = 0; k < nb; k++) if (v.w[piv[k] >> 6] >> (piv[k] & 63) & 1) for (q = 0; q < NW; q++) v.w[q] ^= B[k].w[q];
            for (q = 0; q < NW; q++) if (v.w[q]) break;
            if (q == NW) continue;
            piv[nb] = q * 64 + __builtin_ctzll(v.w[q]); B[nb++] = v;
        }
        int rows = 1;
        for (i = 0; i < p; i++) {
            int c = rowc[i]; if (isg[c]) continue;
            vec v; memset(&v, 0, sizeof v); v.w[c >> 6] = 1ULL << (c & 63);
            for (k = 0; k < nb; k++) if (v.w[piv[k] >> 6] >> (piv[k] & 63) & 1) for (q = 0; q < NW; q++) v.w[q] ^= B[k].w[q];
            for (q = 0; q < NW; q++) if (v.w[q]) break;
            if (q == NW) rows++;
        }
        int cs, full = (cnt[2] == p || cnt[3] == p), bad = 0, ab = cnt[0] + cnt[1];
        if (!cnt[2] && !cnt[3]) {
            cs = 0;
            if (rows > 2) bad = 1;
            if (rows == 2) { int L = -1; for (i = 0; i < nm; i++) if (gray >> i & 1) { if (L < 0) L = lineidx[i]; else if (L != lineidx[i]) bad = 1; } }
        } else if (cnt[2] && cnt[3]) { cs = 1; if (rows > 2) bad = 1; }
        else if (!ab) { cs = 2; if (rows > 2 || (rows == 2 && cnt[2] + cnt[3] >= 2)) bad = 1; }
        else { int s = cnt[2] + cnt[3]; cs = s == 1 ? 3 : s == 2 ? 4 : 5; if (rows > 3 || (cs == 5 && rows > 2)) bad = 1; }
        hist[cs][full][rows]++;
        if (bad) { if (!viol[cs]) ex[cs] = gray; viol[cs]++; }
    }
    printf("p %d lambda %d type %d: %d monomials, %d classes\n", p, lam, type, nm, ncls);
    int cs, f, r;
    for (cs = 0; cs < 6; cs++) for (f = 0; f < 2; f++) {
        u64 tot = 0; for (r = 0; r < 8; r++) tot += hist[cs][f][r];
        if (!tot) continue;
        printf("  %-66s %s rows 1/2/3/4+: %llu / %llu / %llu / %llu\n", cname[cs], f ? "[a full W-set]" : "              ",
               hist[cs][f][1], hist[cs][f][2], hist[cs][f][3], hist[cs][f][4] + hist[cs][f][5] + hist[cs][f][6] + hist[cs][f][7]);
    }
    for (cs = 0; cs < 6; cs++) if (viol[cs]) {
        printf("  VIOLATION of the statement for case %s: %llu subsets; first:", cname[cs], viol[cs]);
        for (i = 0; i < nm; i++) if (ex[cs] >> i & 1) printf(" %c%d%c%d", "yzw"[ma[i] / p], ma[i] % p, "yzw"[mb[i] / p], mb[i] % p);
        printf("\n");
    }
    u64 tv = 0; for (cs = 0; cs < 6; cs++) tv += viol[cs];
    printf("  total violations: %llu\n", tv);
    return 0;
}
