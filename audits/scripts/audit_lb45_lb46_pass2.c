/* Audit run 304 (pass 2 of LB45 and LB46).  Standard C, no libraries.
   Build:  gcc -O2 -DN=9  -o lb45_full audit_lb45_lb46_pass2.c     (mode A, p = 3)
           gcc -O2 -DN=15 -o lb46_int  audit_lb45_lb46_pass2.c     (modes B and C, p = 5)
           gcc -O2 -DN=21 -o lb45_p7   audit_lb45_lb46_pass2.c     (mode C, p = 7)
   Conventions (same as audit_lb45_lb46_lb47.py): F2, exterior algebra = squarefree commutative algebra;
   moving variables y_b = b, z_b = p + b, w_b = 2p + b; row a has the triples (y_b, z_{a+b}, w_{a+lam b}).

   Mode A (N = 9):  ./lb45_full [lam=2] [r1=1]
     For EVERY sum L0 of one line per row-0 block (343), EVERY sum L1 of one line per row-r1 block (343) and
     EVERY basis (b_i) of L1 (168, relative to the fixed basis l_i of L0): is there C_1, C_2, C_3 in
     Lambda^2 F2^9 with  T0 = sum l_i C_i  and  T1 = sum b_i C_i ?   (LB40 + LB45 + LB44 at p = 3 say: never.)
   Mode B (N = 15): ./lb46_int lam nrand seed      (nrand = -1: all 20160 elements of GL4)
     For every ordered pair (A0, A1) of common coordinate transversals with t = dim(A0 cap A1) >= 1 and EVERY
     nonzero u in A0 cap A1 (coordinate or not): bases l_0i of a complement of u in A0, l_1i of a complement of
     u in A1 (all 24 permutation matchings + nrand random elements of GL4): is there F_1..F_4, G_0, G_1 with
     T_r = sum l_ri F_i + u G_r ?   (LB46 says: only if t = 1; with LB47: never.)                              */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define P (N/3)
#define NP (N*(N-1)/2)
#define NC (N*(N-1)*(N-2)/6)
#define NB (2*NC)
#define W ((NB+63)/64)
typedef struct { uint64_t w[W]; } vec;
static int pa[NP], pb[NP], tri[N][N][N];
static int mono[N][NP];           /* index of the cubic c * pair q, or -1 */
static vec basis[NB]; static unsigned char has[NB];
static uint64_t rs = 88172645463325252ULL;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void init(void){
  int q = 0, t = 0;
  for (int a = 0; a < N; a++) for (int b = a+1; b < N; b++){ pa[q] = a; pb[q] = b; q++; }
  for (int a = 0; a < N; a++) for (int b = a+1; b < N; b++) for (int c = b+1; c < N; c++){
    tri[a][b][c]=tri[a][c][b]=tri[b][a][c]=tri[b][c][a]=tri[c][a][b]=tri[c][b][a]=t++; }
  for (int c = 0; c < N; c++) for (q = 0; q < NP; q++)
    mono[c][q] = (c == pa[q] || c == pb[q]) ? -1 : tri[c][pa[q]][pb[q]];
}
static void reset(void){ memset(has, 0, sizeof has); }
static inline int top(const vec *v){
  for (int i = W-1; i >= 0; i--) if (v->w[i]) return 64*i + 63 - __builtin_clzll(v->w[i]);
  return -1;
}
/* reduce v against the basis; returns pivot bit or -1 if v became zero */
static int reduce(vec *v){
  int h;
  while ((h = top(v)) >= 0){
    if (!has[h]) return h;
    for (int i = 0; i <= h/64; i++) v->w[i] ^= basis[h].w[i];
  }
  return -1;
}
static void add(vec *v){ int h = reduce(v); if (h >= 0){ basis[h] = *v; has[h] = 1; } }
static inline void flip(vec *v, int bit){ v->w[bit/64] ^= 1ULL << (bit%64); }
/* insert the vectors (l0*q, l1*q) for all pairs q (a shared quadric multiplied into both rows) */
static void add_shared(int l0, int l1){
  for (int q = 0; q < NP; q++){
    vec v; memset(&v, 0, sizeof v);
    for (int c = 0; c < N; c++){
      if (mono[c][q] < 0) continue;
      if (l0 >> c & 1) flip(&v, mono[c][q]);
      if (l1 >> c & 1) flip(&v, NC + mono[c][q]);
    }
    add(&v);
  }
}
static void target(vec *v, int rows[2][P][3]){
  memset(v, 0, sizeof *v);
  for (int r = 0; r < 2; r++) for (int i = 0; i < P; i++)
    flip(v, r*NC + tri[rows[r][i][0]][rows[r][i][1]][rows[r][i][2]]);
}
static void mkrow(int R[P][3], int lam, int a){
  for (int b = 0; b < P; b++){ R[b][0] = b; R[b][1] = P + (a+b)%P; R[b][2] = 2*P + (a+lam*b)%P; }
}
static int indep(int *rows, int k){        /* rows: masks; independent? */
  int b[16], nb = 0;
  for (int i = 0; i < k; i++){
    int v = rows[i];
    for (int j = 0; j < nb; j++) if ((v ^ b[j]) < v) v ^= b[j];
    if (!v) return 0;
    b[nb++] = v;
  }
  return 1;
}
#if N == 9
int main(int argc, char **argv){
  int lam = argc > 1 ? atoi(argv[1]) : 2, r1 = argc > 2 ? atoi(argv[2]) : 1;
  int rows[2][P][3]; init(); mkrow(rows[0], lam, 0); mkrow(rows[1], lam, r1);
  vec T; target(&T, rows);
  /* controls */
  { int same[2][P][3]; mkrow(same[0], lam, 0); mkrow(same[1], lam, 0); vec TT; target(&TT, same);
    reset(); for (int i = 0; i < 3; i++) add_shared(1 << i, 1 << i);
    vec v = TT; printf("control: one row twice, coordinate cover y: %s\n", reduce(&v) < 0 ? "solvable (expected)" : "NOT solvable (BUG)");
    reset(); for (int i = 0; i < 3; i++) add_shared(1 << i, 1 << i);
    v = T; printf("control: rows 0, %d with the y cover for both: %s\n", r1, reduce(&v) < 0 ? "solvable (BUG?)" : "not solvable (expected)");
    /* planted */
    int ok = 1;
    for (int it = 0; it < 200; it++){
      int l0[3], l1[3];
      do { for (int i = 0; i < 3; i++) l0[i] = 1 + rnd() % 511; } while (!indep(l0, 3));
      do { for (int i = 0; i < 3; i++) l1[i] = 1 + rnd() % 511; } while (!indep(l1, 3));
      vec Pl; memset(&Pl, 0, sizeof Pl);
      for (int i = 0; i < 3; i++) for (int q = 0; q < NP; q++) if (rnd() & 1)
        for (int c = 0; c < N; c++) if (mono[c][q] >= 0){
          if (l0[i] >> c & 1) flip(&Pl, mono[c][q]);
          if (l1[i] >> c & 1) flip(&Pl, NC + mono[c][q]); }
      reset(); for (int i = 0; i < 3; i++) add_shared(l0[i], l1[i]);
      vec v2 = Pl; if (reduce(&v2) >= 0) ok = 0;
    }
    printf("control: 200 planted right-hand sides: %s\n", ok ? "all solvable (expected)" : "BUG");
  }
  int g[168][3], ng = 0;
  for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) for (int c = 1; c < 8; c++){
    int m[3] = {a, b, c}; if (indep(m, 3)){ g[ng][0]=a; g[ng][1]=b; g[ng][2]=c; ng++; } }
  long tot = 0, sol = 0; int minrank = 1 << 30, maxrank = 0;
  for (int c0 = 0; c0 < 343; c0++){
    int l0[3], x = c0;
    for (int i = 0; i < 3; i++){ int m = 1 + x % 7; x /= 7; l0[i] = 0; for (int k = 0; k < 3; k++) if (m >> k & 1) l0[i] |= 1 << rows[0][i][k]; }
    for (int c1 = 0; c1 < 343; c1++){
      int v1[3]; x = c1;
      for (int i = 0; i < 3; i++){ int m = 1 + x % 7; x /= 7; v1[i] = 0; for (int k = 0; k < 3; k++) if (m >> k & 1) v1[i] |= 1 << rows[1][i][k]; }
      for (int gi = 0; gi < ng; gi++){
        reset();
        for (int i = 0; i < 3; i++){
          int b = 0; for (int j = 0; j < 3; j++) if (g[gi][i] >> j & 1) b ^= v1[j];
          add_shared(l0[i], b);
        }
        int rk = 0; for (int h = 0; h < NB; h++) rk += has[h];
        if (rk < minrank) minrank = rk; if (rk > maxrank) maxrank = rk;
        vec v = T; tot++;
        if (reduce(&v) < 0){ sol++; if (sol <= 5) printf("SOLVABLE: c0=%d c1=%d g=%d%d%d\n", c0, c1, g[gi][0], g[gi][1], g[gi][2]); }
      }
    }
  }
  printf("mode A p=3 lam=%d rows (0,%d): covers 343 x 343, bases %d: systems %ld, solvable %ld (rank of the system between %d and %d of %d unknowns)\n",
         lam, r1, ng, tot, sol, minrank, maxrank, 3*NP);
  return 0;
}
#else
/* Mode C (any N = 3p):  ./prog C lam count seed
   Random instances of the pure-dimension-p system of LB45: L0 = random sum of one line per row-0 block, L1 the
   same for row 1 (every third instance: both covers are coordinate common transversals, the only covers that
   pass the quotient test of LB45), random basis of L1; is there C_1..C_p with
   T0 = sum l_i C_i, T1 = sum b_i C_i ?  (LB45: never.)  A sample, not an enumeration.                       */
static int modeC(int lam, long count){
  int rows[2][P][3]; mkrow(rows[0], lam, 0); mkrow(rows[1], lam, 1);
  vec T; target(&T, rows);
  long sol = 0, solc = 0, nc = 0;
  for (long it = 0; it < count; it++){
    int l0[P], v1[P], M[P], coord = (it % 3 == 0);
    for (int r = 0; r < 2; r++) for (;;){
      int sel = 0;
      for (int i = 0; i < P; i++){
        int m = coord ? 1 << (rnd() % 3) : 1 + rnd() % 7, v = 0;
        for (int k = 0; k < 3; k++) if (m >> k & 1) v |= 1 << rows[r][i][k];
        if (r == 0) l0[i] = v; else v1[i] = v;
        sel |= v;
      }
      if (!coord) break;
      int ok = 1;                      /* coordinate case: keep only common transversals of both rows */
      for (int j = 0; j < P; j++){ int c = 0; for (int k = 0; k < 3; k++) c += sel >> rows[1-r][j][k] & 1; if (c != 1) ok = 0; }
      if (ok) break;
    }
    do { for (int i = 0; i < P; i++) M[i] = 1 + rnd() % ((1 << P) - 1); } while (!indep(M, P));
    reset();
    for (int i = 0; i < P; i++){
      int b = 0; for (int j = 0; j < P; j++) if (M[i] >> j & 1) b ^= v1[j];
      add_shared(l0[i], b);
    }
    vec v = T; int s = reduce(&v) < 0;
    sol += s; nc += coord; solc += s && coord;
  }
  /* control: one row twice with the same random cover and the identity matching is solvable */
  { int same[2][P][3]; mkrow(same[0], lam, 0); mkrow(same[1], lam, 0); vec TT; target(&TT, same); int ok = 1;
    for (int it = 0; it < 20; it++){
      reset();
      for (int i = 0; i < P; i++){ int m = 1 + rnd() % 7, v = 0; for (int k = 0; k < 3; k++) if (m >> k & 1) v |= 1 << same[0][i][k]; add_shared(v, v); }
      vec v = TT; if (reduce(&v) >= 0) ok = 0;
    }
    printf("mode C control: one row twice, 20 random covers: %s\n", ok ? "all solvable (expected)" : "BUG"); }
  printf("mode C p=%d lam=%d: random (L0, L1, basis): systems %ld, solvable %ld (both covers coordinate common transversals: %ld, solvable %ld)\n",
         P, lam, count, sol, nc, solc);
  return 0;
}
int main(int argc, char **argv){
  if (argc > 1 && argv[1][0] == 'C'){
    init(); if (argc > 4) rs ^= (uint64_t)atoll(argv[4]) * 0x9E3779B97F4A7C15ULL;
    return modeC(atoi(argv[2]), atol(argv[3]));
  }
#if N != 15
  fprintf(stderr, "mode B needs N = 15\n"); return 1;
#else
  int lam = argc > 1 ? atoi(argv[1]) : 2, nrand = argc > 2 ? atoi(argv[2]) : 50;
  if (argc > 3) rs ^= (uint64_t)atoll(argv[3]) * 0x9E3779B97F4A7C15ULL;
  int rows[2][P][3]; init(); mkrow(rows[0], lam, 0); mkrow(rows[1], lam, 1);
  vec T; target(&T, rows);
  /* controls */
  { int same[2][P][3]; mkrow(same[0], lam, 0); mkrow(same[1], lam, 0); vec TT; target(&TT, same);
    reset(); for (int i = 0; i < 4; i++) add_shared(1 << i, 1 << i);
    for (int q = 0; q < NP; q++) for (int r = 0; r < 2; r++){ vec v; memset(&v, 0, sizeof v); if (mono[4][q] >= 0){ flip(&v, r*NC + mono[4][q]); add(&v); } }
    vec v = TT; printf("control: one row twice (y cover, u = y_4): %s\n", reduce(&v) < 0 ? "solvable (expected)" : "NOT solvable (BUG)");
  }
  /* common coordinate transversals */
  int tr[243], nt = 0;
  for (int ch = 0; ch < 243; ch++){
    int x = ch, sel = 0;
    for (int i = 0; i < P; i++){ sel |= 1 << rows[0][i][x % 3]; x /= 3; }
    int ok = 1;
    for (int j = 0; j < P; j++){ int c = 0; for (int k = 0; k < 3; k++) c += sel >> rows[1][j][k] & 1; if (c != 1) ok = 0; }
    if (ok) tr[nt++] = sel;
  }
  int perms[24][4], np = 0;
  for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) for (int c = 0; c < 4; c++) for (int d = 0; d < 4; d++)
    if (a!=b && a!=c && a!=d && b!=c && b!=d && c!=d){ perms[np][0]=1<<a; perms[np][1]=1<<b; perms[np][2]=1<<c; perms[np][3]=1<<d; np++; }
  long tot[P+1], sol[P+1], cfg[P+1], totnc[P+1], solnc[P+1];
  for (int t = 0; t <= P; t++) tot[t] = sol[t] = cfg[t] = totnc[t] = solnc[t] = 0;
  for (int i0 = 0; i0 < nt; i0++) for (int i1 = 0; i1 < nt; i1++){
    int I = tr[i0] & tr[i1], t = __builtin_popcount(I);
    if (t == 0) continue;
    cfg[t]++;
    for (int u = I; u; u = (u - 1) & I){          /* all nonzero subsets of the intersection = all nonzero vectors */
      int piv = u & -u, a[4], b[4], k = 0, noncoord = __builtin_popcount(u) > 1;
      for (int c = 0; c < N; c++) if ((tr[i0] >> c & 1) && (1 << c) != piv) a[k++] = 1 << c;
      k = 0;
      for (int c = 0; c < N; c++) if ((tr[i1] >> c & 1) && (1 << c) != piv) b[k++] = 1 << c;
      for (int m = 0; m < (nrand < 0 ? 65536 : np + nrand); m++){
        int M[4];
        if (nrand < 0){ for (int i = 0; i < 4; i++) M[i] = m >> (4*i) & 15; if (!indep(M, 4)) continue; }   /* all of GL4 */
        else if (m < np) memcpy(M, perms[m], sizeof M);
        else do { for (int i = 0; i < 4; i++) M[i] = 1 + rnd() % 15; } while (!indep(M, 4));
        reset();
        for (int q = 0; q < NP; q++) for (int r = 0; r < 2; r++){
          vec v; memset(&v, 0, sizeof v); int any = 0;
          for (int c = 0; c < N; c++) if ((u >> c & 1) && mono[c][q] >= 0){ flip(&v, r*NC + mono[c][q]); any = 1; }
          if (any) add(&v);
        }
        for (int i = 0; i < 4; i++){
          int l1 = 0; for (int j = 0; j < 4; j++) if (M[i] >> j & 1) l1 ^= b[j];
          add_shared(a[i], l1);
        }
        vec v = T; int s = reduce(&v) < 0;
        tot[t]++; sol[t] += s;
        if (noncoord){ totnc[t]++; solnc[t] += s; }
      }
    }
  }
  if (nrand < 0) printf("mode B p=5 lam=%d: common coordinate transversals %d; per (pair, u): ALL 20160 elements of GL4\n", lam, nt);
  else printf("mode B p=5 lam=%d: common coordinate transversals %d; per (pair, u): 24 permutation matchings + %d random elements of GL4\n", lam, nt, nrand);
  for (int t = 1; t <= P; t++) if (cfg[t])
    printf("  t=%d: ordered pairs %ld, systems %ld, solvable %ld (of which u not a coordinate: systems %ld, solvable %ld)\n",
           t, cfg[t], tot[t], sol[t], totnc[t], solnc[t]);
  return 0;
#endif
}
#endif
