/* Auditor script, run 207 (audit pass 45), 2026-12-13.  gcc -O2 -o diag audit_r1665_r1684_pass45_diag.c ; ./diag
   Independent of the author's numpy scripts.  First audit of: R711 (iii) (coordinate rules, Section 535.3),
   R714 at d = 4, 5 (Section 538.1), R713 (iv) / R715 (F_q counts, Sections 537.3, 540).
   Normal form over F2: B_k(x,z) = x_k z_k + x^T A_k z, A_k alternating, coded as a bit mask over pairs i<j (lexicographic).
   |Z| = sum_x 2^(d - rank M_x), row k of M_x = x_k e_k + A_k x.
   Part A: whole GL orbit of x o z (unordered bases of functionals), all one-entry flips, d = 3, 4, 5.
   Part B: rules BEST / AVG / SPARSE, exhaustive at d = 3 and d = 4 (integer form: p_t >= (4/3) Pr  <=>  3 |Z_t| >= |Z|).
   Part C: F_q normal forms (q = 3, 4, 5, 8), |Z| = sum_x q^(d - rank M_x), exhaustive except (q, d) = (8, 3). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int d, e, pi_[10], pj_[10], verbose;
static unsigned char AX[1024][32];
static void setd(int dd) {
  d = dd; e = 0;
  for (int i = 0; i < d; i++) for (int j = i + 1; j < d; j++) { pi_[e] = i; pj_[e] = j; e++; }
  for (int m = 0; m < (1 << e); m++) for (int x = 0; x < (1 << d); x++) {
    int r = 0;
    for (int t = 0; t < e; t++) if (m >> t & 1) { if (x >> pi_[t] & 1) r ^= 1 << pj_[t]; if (x >> pj_[t] & 1) r ^= 1 << pi_[t]; }
    AX[m][x] = (unsigned char)r;
  }
}
static int rk(int *rows, int n) {
  int r = 0;
  for (int i = 0; i < n; i++) {
    int v = rows[i]; if (!v) continue;
    int low = v & -v; r++;
    for (int j = i + 1; j < n; j++) if (rows[j] & low) rows[j] ^= v;
  }
  return r;
}
static int zsize(const int *code, int keepmask) {
  int nk = __builtin_popcount(keepmask), tot = 0, rows[5];
  for (int x = 0; x < (1 << d); x++) {
    if (x & ~keepmask) continue;
    int n = 0;
    for (int k = 0; k < d; k++) if (keepmask >> k & 1) rows[n++] = ((x & (1 << k)) ^ AX[code[k]][x]) & keepmask;
    tot += 1 << (nk - rk(rows, n));
  }
  return tot;
}
static int cmpu(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }
static u64 pack(const int *c) { u64 r = 0; for (int k = 0; k < d; k++) r |= (u64)c[k] << (10 * k); return r; }
static u64 *orb; static int norb;
static void rec(int start, int depth, int *l) {
  if (depth == d) {
    u64 a[5];
    for (int i = 0; i < d; i++) a[i] = (u64)l[i] | (1ULL << (d + i));
    for (int c = 0; c < d; c++) {
      int r = -1; for (int i = c; i < d; i++) if (a[i] >> c & 1) { r = i; break; }
      if (r < 0) return;
      u64 t = a[c]; a[c] = a[r]; a[r] = t;
      for (int i = 0; i < d; i++) if (i != c && (a[i] >> c & 1)) a[i] ^= a[c];
    }
    int code[5];
    for (int k = 0; k < d; k++) {
      int m = 0;
      for (int t = 0; t < e; t++) { int b = 0; for (int i = 0; i < d; i++) if (a[k] >> (d + i) & 1) b ^= (l[i] >> pi_[t] & 1) & (l[i] >> pj_[t] & 1); m |= b << t; }
      code[k] = m;
      int dg = 0; for (int j = 0; j < d; j++) { int b = 0; for (int i = 0; i < d; i++) if (a[k] >> (d + i) & 1) b ^= l[i] >> j & 1; dg |= b << j; }
      if (dg != (1 << k)) { printf("DIAGONAL NOT IDENTITY\n"); exit(1); }
    }
    orb[norb++] = pack(code); return;
  }
  for (int v = start; v < (1 << d); v++) { l[depth] = v; rec(v + 1, depth + 1, l); }
}
static void partA(void) {
  for (int dd = 3; dd <= 5; dd++) {
    setd(dd); orb = malloc(sizeof(u64) * 200000); norb = 0; int l[5]; rec(1, 0, l);
    qsort(orb, norb, sizeof(u64), cmpu);
    int uniq = 1; for (int i = 1; i < norb; i++) if (orb[i] != orb[i - 1]) uniq++;
    int full = 1; for (int i = 0; i < d; i++) full *= 3;
    static long long hist[300]; memset(hist, 0, sizeof hist);
    long long flips = 0, zero_in = 0, zero_out = 0, notfull = 0;
    for (int o = 0; o < norb; o++) {
      int code[5]; for (int k = 0; k < d; k++) code[k] = (int)(orb[o] >> (10 * k) & 1023);
      if (zsize(code, (1 << d) - 1) != full) notfull++;
      for (int k = 0; k < d; k++) for (int t = 0; t < e; t++) {
        code[k] ^= 1 << t; int s = zsize(code, (1 << d) - 1); flips++;
        if (s > full) { printf("VIOLATION |Z| > 3^d\n"); exit(1); }
        hist[full - s]++;
        if (s == full) { u64 p = pack(code); if (bsearch(&p, orb, norb, sizeof(u64), cmpu)) zero_in++; else zero_out++; }
        code[k] ^= 1 << t;
      }
    }
    printf("A d=%d: orbit %d (distinct %d), elements below 3^d: %lld, flips %lld, drop 0 in orbit %lld, drop 0 outside orbit %lld\n   drops:", d, norb, uniq, notfull, flips, zero_in, zero_out);
    for (int i = 0; i < 300; i++) if (hist[i]) printf(" %d:%lld", i, hist[i]);
    printf("\n"); free(orb);
  }
}
static void partB(void) {
  for (int dd = 3; dd <= 4; dd++) {
    setd(dd); int full = (1 << d) - 1, ne = e, sub_e = (d - 1) * (d - 2) / 2;
    /* table of |Z_t| by restricted code */
    static int tab[4][1 << 9]; int pos[4][6];
    for (int t = 0; t < d; t++) { int c = 0; for (int p = 0; p < ne; p++) pos[t][p] = (pi_[p] != t && pj_[p] != t) ? c++ : -1; }
    for (int t = 0; t < d; t++) for (int idx = 0; idx < (1 << (sub_e * (d - 1))); idx++) {
      int code[5] = {0}, kk = 0;
      for (int k = 0; k < d; k++) { if (k == t) continue; int bits = idx >> (sub_e * kk) & ((1 << sub_e) - 1); kk++;
        for (int p = 0; p < ne; p++) if (pos[t][p] >= 0 && (bits >> pos[t][p] & 1)) code[k] |= 1 << p; }
      tab[t][idx] = zsize(code, full & ~(1 << t));
    }
    long long n = 0, fb = 0, fa = 0, fs = 0, fa_eq = 0, fa_orbit_total = 0; long long wn = 0, wd = 1; int f3 = 1; for (int i = 0; i < d; i++) f3 *= 3;
    long long tot = 1LL << (ne * d); static long long bh[100]; memset(bh, 0, sizeof bh);
    for (long long c = 0; c < tot; c++) {
      int code[5]; for (int k = 0; k < d; k++) code[k] = (int)(c >> (ne * k) & ((1 << ne) - 1));
      int Z = zsize(code, full), zt[4], sum = 0, best = 0, touch[4];
      for (int t = 0; t < d; t++) {
        int idx = 0, kk = 0;
        for (int k = 0; k < d; k++) { if (k == t) continue; int bits = 0; for (int p = 0; p < ne; p++) if (pos[t][p] >= 0 && (code[k] >> p & 1)) bits |= 1 << pos[t][p]; idx |= bits << (sub_e * kk); kk++; }
        zt[t] = tab[t][idx]; sum += zt[t]; if (zt[t] > best) best = zt[t];
        int tc = 0;
        for (int k = 0; k < d; k++) for (int p = 0; p < ne; p++) if ((code[k] >> p & 1) && (pi_[p] == t || pj_[p] == t)) tc++;
        tc += 2 * __builtin_popcount(code[t]); touch[t] = tc;
      }
      int ts = 0; for (int t = 1; t < d; t++) if (touch[t] < touch[ts]) ts = t;
      n++; if (3 * best < Z) { fb++; bh[Z]++; if (fb <= 3 || verbose) { printf("   BEST failure: codes"); for (int k = 0; k < d; k++) printf(" %d", code[k]); printf("  |Z| = %d, |Z_t| =", Z); for (int t = 0; t < d; t++) printf(" %d", zt[t]); printf("\n"); } }
      if (3 * sum < d * Z) { fa++; if (Z == f3) fa_eq++; }
      if (Z == f3) fa_orbit_total++;
      if (3 * zt[ts] < Z) fs++;
      if ((long long)d * Z * wd > wn * 4LL * sum) { wn = (long long)d * Z; wd = 4LL * sum; }
    }
    printf("B d=%d: forms %lld (all); failures BEST %lld, AVG %lld (of which |Z| = 3^d: %lld; forms with |Z| = 3^d: %lld), SPARSE %lld; max Pr/mean p_t = %lld/%lld = %.4f\n", d, n, fb, fa, fa_eq, fa_orbit_total, fs, wn, wd, (double)wn / wd);
    if (fb) { printf("   |Z| of the BEST failures:"); for (int i = 0; i < 100; i++) if (bh[i]) printf(" %d:%lld", i, bh[i]); printf("\n"); }
  }
}
static int Q, ADD[8][8], MUL[8][8], INV[8], NEG[8];
static void setq(int q) {
  Q = q;
  for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
    if (q == 4 || q == 8) {
      ADD[a][b] = a ^ b; int r = 0;
      for (int i = 0; i < 3; i++) if (b >> i & 1) r ^= a << i;
      if (q == 4) { if (r & 8) r ^= 8 ^ 4 ^ 2; if (r & 4) r ^= 4 ^ 2 ^ 1; }          /* x^2 = x + 1 */
      else { if (r & 16) r ^= 16 ^ 4 ^ 2; if (r & 8) r ^= 8 ^ 2 ^ 1; }                /* x^3 = x + 1 */
      MUL[a][b] = r;
    } else { ADD[a][b] = (a + b) % q; MUL[a][b] = a * b % q; }
  }
  for (int a = 0; a < q; a++) { for (int b = 0; b < q; b++) { if (MUL[a][b] == 1) INV[a] = b; if (ADD[a][b] == 0) NEG[a] = b; } }
  for (int a = 1; a < q; a++) for (int b = 1; b < q; b++) if (MUL[a][b] == 0) { printf("NOT A FIELD\n"); exit(1); }
}
static int rkq(int M[3][3], int n) {
  int r = 0;
  for (int c = 0; c < n && r < n; c++) {
    int p = -1; for (int i = r; i < n; i++) if (M[i][c]) { p = i; break; }
    if (p < 0) continue;
    for (int j = 0; j < n; j++) { int t = M[r][j]; M[r][j] = M[p][j]; M[p][j] = t; }
    int iv = INV[M[r][c]];
    for (int i = r + 1; i < n; i++) if (M[i][c]) { int f = MUL[M[i][c]][iv]; for (int j = 0; j < n; j++) M[i][j] = ADD[M[i][j]][NEG[MUL[f][M[r][j]]]]; }
    r++;
  }
  return r;
}
static int zq(const int *a, int dd, int ee, const int *qi, const int *qj) {   /* a[k*ee + t] */
  int nx = 1; for (int i = 0; i < dd; i++) nx *= Q; int tot = 0, pw[4] = {1, Q, Q * Q, Q * Q * Q};
  for (int xi = 0; xi < nx; xi++) {
    int x[3], v = xi; for (int i = 0; i < dd; i++) { x[i] = v % Q; v /= Q; }
    int M[3][3];
    for (int k = 0; k < dd; k++) { for (int j = 0; j < dd; j++) M[k][j] = (k == j) ? x[k] : 0;
      for (int t = 0; t < ee; t++) { int c = a[k * ee + t]; if (!c) continue;
        M[k][qj[t]] = ADD[M[k][qj[t]]][MUL[c][x[qi[t]]]]; M[k][qi[t]] = ADD[M[k][qi[t]]][MUL[c][x[qj[t]]]]; } }
    tot += pw[dd - rkq(M, dd)];
  }
  return tot;
}
static void partC(void) {
  int cfg[8][3] = {{3, 2, 0}, {3, 3, 0}, {4, 2, 0}, {4, 3, 0}, {5, 2, 0}, {5, 3, 0}, {8, 2, 0}, {8, 3, 300000}};
  unsigned s = 20261213u;
  for (int c = 0; c < 8; c++) {
    int q = cfg[c][0], dd = cfg[c][1], sample = cfg[c][2], ee = dd * (dd - 1) / 2, qi[3], qj[3], t = 0;
    for (int i = 0; i < dd; i++) for (int j = i + 1; j < dd; j++) { qi[t] = i; qj[t] = j; t++; }
    setq(q); int bound = 1; for (int i = 0; i < dd; i++) bound *= 2 * q - 1;
    long long total = 1; for (int i = 0; i < dd * ee; i++) total *= q;
    long long n = sample ? sample : total, viol = 0, atmax = 0, atbound = 0; int mx = 0, mn = 1 << 30; static long long hist[40000]; memset(hist, 0, sizeof hist);
    int first[9]; int havefirst = 0;
    for (long long f = 0; f < n; f++) {
      int a[9]; long long v = f;
      for (int i = 0; i < dd * ee; i++) { if (sample) { s = s * 1664525u + 1013904223u; a[i] = (s >> 16) % q; } else { a[i] = (int)(v % q); v /= q; } }
      int z = zq(a, dd, ee, qi, qj); hist[z]++;
      if (z > bound) { viol++; if (!havefirst) { memcpy(first, a, sizeof first); havefirst = 1; } }
      if (z > mx) mx = z; if (z < mn) mn = z; if (z == bound) atbound++;
    }
    atmax = hist[mx]; int distinct = 0; for (int i = 0; i < 40000; i++) if (hist[i]) distinct++;
    printf("C q=%d d=%d (%s %lld of %lld): bound (2q-1)^d = %d, min %d, max %d (attained by %lld), at bound %lld, violations %lld, distinct values %d\n",
           q, dd, sample ? "random" : "all", n, total, bound, mn, mx, atmax, atbound, viol, distinct);
    if (distinct <= 12) { printf("   spectrum:"); for (int i = 0; i < 40000; i++) if (hist[i]) printf(" %d:%lld", i, hist[i]); printf("\n"); }
    else { printf("   top values:"); int cnt = 0; for (int i = 39999; i >= 0 && cnt < 8; i--) if (hist[i]) { printf(" %d:%lld", i, hist[i]); cnt++; } printf("\n"); }
    if (havefirst) { printf("   first violating form a ="); for (int i = 0; i < dd * ee; i++) printf(" %d", first[i]); printf("\n"); }
  }
}
int main(int argc, char **argv) { int only = argc > 1 ? argv[1][0] : 0; verbose = argc > 2; if (!only || only == 'A') partA(); fflush(stdout); if (!only || only == 'B') partB(); fflush(stdout); if (!only || only == 'C') partC(); return 0; }
