/* Audit run 157 (R751; MILESTONE_B Section 579). Independent of r1711_dom5.c (not read).
   Normal forms on F2^d: B(x,z)_k = x_k z_k + A_k(x,z), A_k alternating. M_x = matrix of z -> B(x,z).
   N_t = #{x : rank M_x <= t}, Z = sum_x 2^(d - rank M_x).
   Claims tested: Z <= 3^d (C1496) and N_t <= sum_{j<=t} C(d,j) for EVERY t separately (C1500).
   Mode ex d (d <= 4): exhaustive over all forms; prints max Z and max N_t for each t.
   Mode hc d restarts steps seed: for each single objective (Z, and N_t for each t = 0..d-1 with ties broken by Z)
     a plateau-accepting single-flip search (equal moves accepted, random double flips as kicks) from
     random starts of densities 1/2, 1/4, 1/10, 1/30 and from the zero form (= diagonal form);
     prints the best value of each objective and whether any bound was exceeded.
   gcc -O2 -o dom audit_r1711_dominance.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int d;
static unsigned A[7][7]; /* A[k][i] = bitmask over j of A_k(e_i, e_j) */
static u64 s = 88172645463325252ULL;
static u64 rnd(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
static int rk(unsigned *r)
{
    int n = 0;
    for (int c = 0; c < d; c++) {
        int p = -1;
        for (int i = n; i < d; i++) if ((r[i] >> c) & 1) { p = i; break; }
        if (p < 0) continue;
        unsigned t = r[p]; r[p] = r[n]; r[n] = t;
        for (int i = n + 1; i < d; i++) if ((r[i] >> c) & 1) r[i] ^= r[n];
        n++;
    }
    return n;
}
static void stats(int *N, long *Z)
{
    int cnt[8] = {0};
    for (unsigned x = 0; x < (1u << d); x++) {
        unsigned r[7];
        for (int k = 0; k < d; k++) {
            unsigned v = ((x >> k) & 1) << k;
            for (int i = 0; i < d; i++) if ((x >> i) & 1) v ^= A[k][i];
            r[k] = v;
        }
        cnt[rk(r)]++;
    }
    *Z = 0; int a = 0;
    for (int t = 0; t <= d; t++) { a += cnt[t]; N[t] = a; *Z += (long)cnt[t] << (d - t); }
}
static void flip(int b)
{ /* bit index -> (k, i<j) */
    int np = d * (d - 1) / 2, k = b / np, q = b % np, i = 0, j;
    while (q >= d - 1 - i) { q -= d - 1 - i; i++; }
    j = i + 1 + q;
    A[k][i] ^= 1u << j; A[k][j] ^= 1u << i;
}
int main(int argc, char **argv)
{
    d = atoi(argv[2]);
    int nb = d * d * (d - 1) / 2, bin[8], N[8]; long Z, p3 = 1;
    for (int t = 0, c = 1, a = 0; t <= d; t++) { a += c; bin[t] = a; c = c * (d - t) / (t + 1); }
    for (int i = 0; i < d; i++) p3 *= 3;
    if (!strcmp(argv[1], "ex")) {
        long mz = 0; int mN[8] = {0}; long eqZ = 0;
        for (u64 f = 0; f < (1ULL << nb); f++) {
            if (f) { int b = __builtin_ctzll(f); flip(b); } /* Gray code */
            stats(N, &Z);
            if (Z > mz) mz = Z;
            if (Z == p3) eqZ++;
            for (int t = 0; t <= d; t++) if (N[t] > mN[t]) mN[t] = N[t];
        }
        printf("d = %d exhaustive (%d bits): max Z = %ld (3^d = %ld, attained by %ld forms); max N_t:", d, nb, mz, p3, eqZ);
        for (int t = 0; t <= d; t++) printf(" %d/%d", mN[t], bin[t]);
        printf("\n");
        return 0;
    }
    int restarts = atoi(argv[3]), steps = atoi(argv[4]); s ^= (u64)atoi(argv[5]) * 2654435761ULL;
    int viol = 0;
    for (int obj = -1; obj < d; obj++) { /* -1: Z; t: N_t */
        long best = -1, bestZ = 0; int dens[5] = {2, 4, 10, 30, 0};
        for (int r = 0; r < restarts; r++) {
            memset(A, 0, sizeof A);
            int dn = dens[r % 5];
            if (dn) for (int b = 0; b < nb; b++) if (rnd() % dn == 0) flip(b);
            else for (int q = 0; q < 1 + (r / 5) % 6; q++) flip(rnd() % nb);
            stats(N, &Z);
            long cur = obj < 0 ? Z : (long)N[obj] * 100000 + Z;
            for (int st = 0; st < steps; st++) {
                int b1 = rnd() % nb, b2 = (rnd() % 4 == 0) ? (int)(rnd() % nb) : -1;
                flip(b1); if (b2 >= 0) flip(b2);
                stats(N, &Z);
                for (int t = 0; t < d; t++) if (N[t] > bin[t]) viol++;
                if (Z > p3) viol++;
                long v = obj < 0 ? Z : (long)N[obj] * 100000 + Z;
                if (v >= cur) cur = v; else { flip(b1); if (b2 >= 0) flip(b2); }
            }
            if (cur > best) best = cur;
        }
        if (obj < 0) printf("d = %d objective Z: best %ld (3^d = %ld)\n", d, best, p3);
        else printf("d = %d objective N_%d: best %ld (binomial sum %d), Z at best %ld\n", d, obj, best / 100000, bin[obj], best % 100000);
        fflush(stdout);
    }
    printf("violations seen in all visited forms: %d\n", viol);
    return 0;
}
