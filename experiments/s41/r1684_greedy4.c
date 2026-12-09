/* Round 1684 (R724): exhaustive check of C1502 (greedy low-rank basis, VC(R_t) <= t for all t) at d = 4 over all 2^24 normal forms
   B(x,z)_k = x_k z_k + A_k(x,z), A_k alternating with 6 pair bits (pairs in lexicographic order (01,02,03,12,13,23)), bit k*6+p.
   Also re-checks rank dominance (C1500). Build: gcc -O2 -o /tmp/r1684 r1684_greedy4.c ; run: /tmp/r1684 */
#include <stdio.h>
#include <stdlib.h>

static const int PI[6] = {0,0,0,1,1,2}, PJ[6] = {1,2,3,2,3,3};

static int rank_rows(int *rows, int n) {
    int basis[8], nb = 0;
    for (int i = 0; i < n; i++) {
        int x = rows[i];
        for (int j = 0; j < nb; j++) { int y = x ^ basis[j]; if (y < x) x = y; }
        if (x) { basis[nb++] = x; /* keep basis sorted descending for min-reduction correctness */
            for (int a = nb - 1; a > 0 && basis[a] > basis[a-1]; a--) { int t = basis[a]; basis[a] = basis[a-1]; basis[a-1] = t; } }
    }
    return nb;
}

static int vc_dim(int *fam, int nf) {
    int best = 0;
    for (int k = 1; k <= 4; k++) {
        int found = 0;
        for (int S = 0; S < 16 && !found; S++) {
            if (__builtin_popcount(S) != k) continue;
            int seen = 0;
            for (int i = 0; i < nf; i++) { int tr = fam[i] & S; int key = _pext(tr, S); seen |= 1 << key; }
            if (__builtin_popcount(seen) == (1 << k)) found = 1;
        }
        if (found) best = k; else break;
    }
    return best;
}

int _pext(int v, int m) { int r = 0, b = 0; for (int i = 0; i < 4; i++) if (m >> i & 1) { if (v >> i & 1) r |= 1 << b; b++; } return r; }

int main(void) {
    const int d = 4; long long fails = 0, domfail = 0, coordfail = 0; const int cum[5] = {1, 5, 11, 15, 16};
    for (long long code = 0; code < (1LL << 24); code++) {
        int A[4][4][4] = {{{0}}};
        for (int k = 0; k < 4; k++) for (int p = 0; p < 6; p++) if (code >> (k * 6 + p) & 1) { A[k][PI[p]][PJ[p]] = 1; A[k][PJ[p]][PI[p]] = 1; }
        int r[16];
        for (int x = 0; x < 16; x++) {
            int rows[4];
            for (int k = 0; k < 4; k++) {
                int row = 0;
                for (int j = 0; j < 4; j++) {
                    int v = 0;
                    for (int i = 0; i < 4; i++) if (x >> i & 1) v ^= A[k][i][j];
                    if (j == k && (x >> k & 1)) v ^= 1;
                    if (v) row |= 1 << j;
                }
                rows[k] = row;
            }
            r[x] = rank_rows(rows, 4);
        }
        int cnt[5] = {0};
        for (int x = 0; x < 16; x++) for (int t = r[x]; t <= 4; t++) cnt[t]++;
        for (int t = 0; t <= 4; t++) if (cnt[t] > cum[t]) { domfail++; break; }
        /* greedy basis: order x != 0 by (rank, x) */
        int order[15], no = 0;
        for (int rk = 0; rk <= 4; rk++) for (int x = 1; x < 16; x++) if (r[x] == rk) order[no++] = x;
        int basis[4], red[4], nb = 0;
        for (int i = 0; i < no && nb < 4; i++) {
            int y = order[i];
            for (int j = 0; j < nb; j++) { int z = y ^ red[j]; if (z < y) y = z; }
            if (y) { basis[nb] = order[i]; red[nb] = y; nb++;
                for (int a = nb - 1; a > 0 && red[a] > red[a-1]; a--) { int t = red[a]; red[a] = red[a-1]; red[a-1] = t; } }
        }
        int coord[16];
        for (int c = 0; c < 16; c++) { int v = 0; for (int i = 0; i < 4; i++) if (c >> i & 1) v ^= basis[i]; coord[v] = c; }
        int bad = 0, badc = 0;
        for (int t = 0; t < 4; t++) {
            int fam[16], famc[16], nf = 0;
            for (int x = 0; x < 16; x++) if (r[x] <= t) { fam[nf] = coord[x]; famc[nf] = x; nf++; }
            if (vc_dim(fam, nf) > t) bad = 1;
            if (vc_dim(famc, nf) > t) badc = 1;
        }
        fails += bad; coordfail += badc;
        if ((code & ((1 << 22) - 1)) == 0) fprintf(stderr, "progress %lld\n", code >> 22);
    }
    printf("d = 4, all 16777216 normal forms: greedy-basis VC failures %lld; coordinate-basis VC failures %lld; dominance failures %lld\n", fails, coordfail, domfail);
    return 0;
}
