/* Auditor program, run 208 (audit pass 47). Independent of r1712_n1.c and r1713_inv.c (not read).
   Forms B(x,z) = x o z + A(x,z) over F2, A_k alternating (C(d,2) bits per coordinate k).
   M_x z = B(x,z). N_1 = #{x : rank M_x <= 1} (x = 0 included), I = #{x : M_x invertible}.
   Checks: R752 (N_1 <= d+1), R753 (I odd), and the auditor lemma N1GAP of this pass: N_1 = d never occurs.
   d = 3, 4 exhaustive; d = 5, 6: random forms plus 'planted' forms having d-2 or d-1 prescribed rank-one
   directions e_1..e_m (A_k(e_i, .) = 0 for k != i and A_i(e_i, e_j) = 0 for j <= m), which is where N_1 = d
   would have to appear.   gcc -O2 -o n1 audit_r1705_r1724_pass47_n1.c && ./n1 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d, P; static int pi_[16], pj_[16];
static unsigned long long s = 88172645463325252ULL;
static unsigned long long rnd(void){ s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
static int rank_(unsigned *r, int nr){ int rk = 0; for (int c = 0; c < d; c++){ int p = -1;
    for (int i = rk; i < nr; i++) if ((r[i] >> c) & 1){ p = i; break; }
    if (p < 0) continue; unsigned t = r[p]; r[p] = r[rk]; r[rk] = t;
    for (int i = 0; i < nr; i++) if (i != rk && ((r[i] >> c) & 1)) r[i] ^= r[rk]; rk++; } return rk; }
/* a[k] = bitmask over pairs p of alternating form A_k */
static void eval(const unsigned *a, int *N1, int *I){ int n1 = 0, inv = 0;
    for (unsigned x = 0; x < (1u << d); x++){ unsigned row[8];
        for (int k = 0; k < d; k++){ unsigned r = ((x >> k) & 1) << k;
            for (int p = 0; p < P; p++) if ((a[k] >> p) & 1){
                if ((x >> pi_[p]) & 1) r ^= 1u << pj_[p];
                if ((x >> pj_[p]) & 1) r ^= 1u << pi_[p]; }
            row[k] = r; }
        int rk = rank_(row, d); if (rk <= 1) n1++; if (rk == d) inv++; }
    *N1 = n1; *I = inv; }
int main(void){
    for (d = 3; d <= 4; d++){ P = 0; for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++){ pi_[P] = i; pj_[P] = j; P++; }
        long long hN[40] = {0}, hI[40] = {0}; unsigned long long tot = 1ULL << (d * P);
        for (unsigned long long c = 0; c < tot; c++){ unsigned a[8]; for (int k = 0; k < d; k++) a[k] = (c >> (k * P)) & ((1u << P) - 1);
            int n1, inv; eval(a, &n1, &inv); hN[n1]++; hI[inv]++; }
        printf("d=%d exhaustive, %llu forms\n  N_1 histogram:", d, tot);
        for (int v = 0; v < 40; v++) if (hN[v]) printf(" %d:%lld", v, hN[v]);
        printf("\n  I histogram:"); for (int v = 0; v < 40; v++) if (hI[v]) printf(" %d:%lld", v, hI[v]); printf("\n"); }
    for (d = 5; d <= 6; d++){ P = 0; for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++){ pi_[P] = i; pj_[P] = j; P++; }
        for (int m = 0; m <= d - 1; m++){ if (m > 0 && m < d - 2) continue;
            long long hN[80] = {0}; long long evenI = 0; long long T = (d == 5) ? 400000 : 100000;
            for (long long t = 0; t < T; t++){ unsigned a[8];
                for (int k = 0; k < d; k++){ a[k] = (unsigned)(rnd() >> 20) & ((1u << P) - 1);
                    if (m && (rnd() & 3) == 0) a[k] &= (unsigned)(rnd() >> 20);   /* some sparse forms */
                    for (int p = 0; p < P; p++){ int i = pi_[p], j = pj_[p];
                        /* e_i, i < m, rank one: A_k(e_i, e_j) = 0 unless k = i and j >= m */
                        if (i < m && !(k == i && j >= m)) a[k] &= ~(1u << p);
                        if (j < m && !(k == j && i >= m)) a[k] &= ~(1u << p); } }
                int n1, inv; eval(a, &n1, &inv); hN[n1]++; if (!(inv & 1)) evenI++; }
            printf("d=%d, %lld forms with %d planted rank-one directions: N_1 histogram:", d, T, m);
            for (int v = 0; v < 80; v++) if (hN[v]) printf(" %d:%lld", v, hN[v]);
            printf("  | I even: %lld\n", evenI); } }
    return 0; }
