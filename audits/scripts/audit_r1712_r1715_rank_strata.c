/* Audit run 144 (2026-12-11): independent checks for MILESTONE_B Sections 580 to 583 (R752 to R755).
   gcc -O2 -o /tmp/rs audits/scripts/audit_r1712_r1715_rank_strata.c; /tmp/rs      (about 1 minute)
   Normal form B(x,z)_k = x_k z_k + A_k(x,z), A_k alternating; M_x z = B(x,z).
   Exhaustive d = 3 (512 forms), d = 4 (2^24 forms); random forms d = 5, 6, 7; random SYMMETRIC B (no normal form)
   for the last sentence of R753.  Columns of M_x are stored as bitmasks: col[j] = B(x, e_j). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int d;
static unsigned Bee[8][8];              /* B(e_i, e_j) as bitmask over k */
static unsigned long long rs = 88172645463325252ULL;
static unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 20); }
static unsigned Bxz(unsigned x, unsigned z){ unsigned r = 0; for (int i = 0; i < d; i++) if (x >> i & 1) for (int j = 0; j < d; j++) if (z >> j & 1) r ^= Bee[i][j]; return r; }
static int rank_rows(unsigned *v, int n){ int r = 0; for (int i = 0; i < n; i++){ unsigned p = v[i]; if (!p) continue; r++; unsigned low = p & -p; for (int j = i + 1; j < n; j++) if (v[j] & low) v[j] ^= p; } return r; }
static void set_normal(unsigned long long code){ /* code: C(d,2) bits per coordinate k */
  int np = d * (d - 1) / 2; memset(Bee, 0, sizeof Bee);
  for (int i = 0; i < d; i++) Bee[i][i] = 1u << i;
  for (int k = 0; k < d; k++){ int b = 0; for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++, b++) if (code >> (k * np + b) & 1){ Bee[i][j] ^= 1u << k; Bee[j][i] ^= 1u << k; } } }
static long long hN1[10], hI[70], zm4[4], zm8[8], depX[8], depK[8], domfail, bio, idfail, n1eq_notdiag;
static int stats(int full){
  int n = 1 << d, rk[128]; unsigned T[128][128]; int Z = 0, I = 0, J = 0, N[9] = {0};
  for (int x = 0; x < n; x++){ unsigned c[8]; for (int j = 0; j < d; j++) c[j] = Bxz(x, 1u << j);
    for (int z = 0; z < n; z++){ unsigned r = 0; for (int j = 0; j < d; j++) if (z >> j & 1) r ^= c[j]; T[x][z] = r; if (!r) Z++; }
    rk[x] = rank_rows(c, d); N[rk[x]]++; if (rk[x] == d) I++; if (rk[x] == d - 1) J++; }
  int cum = 0, binom = 0, c = 1;
  for (int t = 0; t <= d; t++){ cum += N[t]; binom += c; c = c * (d - t) / (t + 1); if (cum > binom) domfail++; if (t == 1 && full) hN1[cum]++; }
  /* biorthogonality on X_1 and independence */
  for (int x = 1; x < n; x++) if (rk[x] == 1) for (int y = 1; y < n; y++) if (y != x && rk[y] == 1 && T[x][y]) bio++;
  if (full){ hI[I]++; zm4[Z & 3]++; zm8[Z & 7]++; if (((Z - I - 2 * J) & 3)) idfail++;
    /* polynomial-method families on R_t, t = 2 .. d-1: truth tables as bit vectors of length 2^d */
    for (int t = 0; t < d; t++){ unsigned a[16], b[16]; int m = 0;
      for (int x = 0; x < n; x++) if (rk[x] <= t){ unsigned u = 0, v = 0; for (int z = 0; z < n; z++){ if (T[x][z] == (unsigned)x) u |= 1u << z; if (!T[x][z]) v |= 1u << z; } a[m] = u; b[m] = v; m++; }
      if (rank_rows(a, m) < m) depX[t]++; if (rank_rows(b, m) < m) depK[t]++; } }
  if ((Z & 1) == 0 || (I & 1) == 0) return 1;
  return 0; }
int main(void){
  for (d = 3; d <= 4; d++){ memset(hN1, 0, sizeof hN1); memset(hI, 0, sizeof hI); memset(zm4, 0, sizeof zm4); memset(zm8, 0, sizeof zm8); memset(depX, 0, sizeof depX); memset(depK, 0, sizeof depK); domfail = bio = idfail = 0;
    long long even = 0, tot = 1LL << (d * d * (d - 1) / 2);
    for (long long code = 0; code < tot; code++){ set_normal(code); even += stats(1); }
    printf("d=%d forms %lld: N_1 histogram", d, tot); for (int i = 0; i <= d + 2; i++) if (hN1[i]) printf(" %d: %lld", i, hN1[i]);
    printf("\n  I histogram"); for (int i = 0; i < 20; i++) if (hI[i]) printf(" %d: %lld", i, hI[i]);
    printf("\n  |Z| or I even: %lld; biorthogonality violations %lld; dominance failures %lld; |Z| = I + 2J mod 4 failures %lld\n", even, bio, domfail, idfail);
    printf("  |Z| mod 4 (1,3): %lld %lld; mod 8 (1,3,5,7): %lld %lld %lld %lld\n", zm4[1], zm4[3], zm8[1], zm8[3], zm8[5], zm8[7]);
    for (int t = 0; t < d; t++) printf("  t=%d: [M_x z = x] dependent in %lld forms, [M_x z = 0] dependent in %lld forms\n", t, depX[t], depK[t]); }
  for (d = 5; d <= 7; d++){ long long even = 0; domfail = bio = 0; int trials = d == 5 ? 200000 : d == 6 ? 40000 : 6000; int np = d * (d - 1) / 2;
    for (int s = 0; s < trials; s++){ memset(Bee, 0, sizeof Bee); for (int i = 0; i < d; i++) Bee[i][i] = 1u << i;
      /* mixture: dense random A, and sparse A (few bits), to reach low-rank M_x */
      int sparse = s & 1, w = 1 + rnd() % (2 * d);
      if (!sparse){ for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++){ unsigned v = rnd() & ((1u << d) - 1); Bee[i][j] ^= v; Bee[j][i] ^= v; } }
      else for (int q = 0; q < w; q++){ int i = rnd() % d, j = rnd() % d, k = rnd() % d; if (i == j) continue; Bee[i][j] ^= 1u << k; Bee[j][i] ^= 1u << k; }
      (void)np; even += stats(0); }
    printf("d=%d, %d random normal forms (half sparse): |Z| or I even %lld; biorthogonality violations %lld; dominance failures (any t) %lld\n", d, trials, even, bio, domfail); }
  /* last sentence of R753: I = #{x : B(x,x) = 0} mod 2 for every symmetric B */
  for (d = 2; d <= 6; d++){ long long bad = 0; for (int s = 0; s < 20000; s++){ for (int i = 0; i < d; i++) for (int j = i; j < d; j++){ unsigned v = rnd() & ((1u << d) - 1); Bee[i][j] = Bee[j][i] = v; }
      int n = 1 << d, I = 0, Q = 0; for (int x = 0; x < n; x++){ unsigned c[8]; for (int j = 0; j < d; j++) c[j] = Bxz(x, 1u << j); if (rank_rows(c, d) == d) I++; if (!Bxz(x, x)) Q++; }
      if ((I ^ Q) & 1) bad++; }
    printf("symmetric B, d=%d, 20000 random: I != #{B(x,x)=0} mod 2 in %lld cases\n", d, bad); }
  return 0; }
