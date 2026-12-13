/* Audit run 209, second unit (audit pass 50): machine check of the induction of R818 to R821 (Sections 646 to 649)
   at the steps k = 2 and k = 3 with beta free, asked for by the checklist row 26c-42-r152 ("a tree of depth 3 with
   beta free (d = 7) for an independent machine check of the steps k >= 3"). Written from the definitions of 646.1;
   shares no code with the author programs or with audit_r1775_r1781_tree.c.
   B symmetric bilinear on F2^7, B(e_i, e_i) = e_i; R_2 = {x : rank B(x, .) <= 2}; N[x][y] = [B(x, y) = x] on R_2;
   arc x -> y iff x != 0, y != x, B(x, y) = x.
   Planted chain: e0 -> e1 -> e2 -> e0 (cycle C), e0 -> e3 (pendant), e3 -> e4, e4 -> e5; B(e3, e1) = beta e0 with a
   random bit beta; the other products among e0..e5 are 0 with probability keep/1000 and random sparse otherwise;
   B(e_i, e6) is with probability 3/4 a random element of span(e_i, parent of e_i) and random sparse otherwise.
   For EVERY directed 3-cycle of each form (not only the planted one) the program builds, with the literal
   definitions, T(1) = S, and for k >= 2: L(k), T(k), Z(k), and tests
     F(k): (1_C + 1_T1 + ... + 1_Tk) N = 1_Z(k+1);   Z(k) = L(k) = T(k);   (I_k): E(k) + T(k) independent;
     (N_k): Z(k) disjoint from span(E(k));   P1 (run 152): T(k) nodes are annihilated by all levels <= k - 2;
     final tree vector in the left kernel.
   Usage: ./depth3 nforms seed pm keep        gcc -O2 -o depth3 audit_r1765_r1784_pass50_depth3.c */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 M; typedef uint64_t u64;
#define D 7
#define NP 128
static uint8_t Bee[D][D], Bt[NP][NP]; static M R, row[NP], out[NP], in_[NP];
static u64 S; static u64 rnd(void){ S ^= S << 13; S ^= S >> 7; S ^= S << 17; return S; }
static inline M bit(int x){ return (M)1 << x; }
static inline int has(M m, int x){ return (int)(m >> x & 1); }
static inline int pc(M m){ return __builtin_popcountll((u64)m) + __builtin_popcountll((u64)(m >> 64)); }
static inline int lo(M m){ return (u64)m ? __builtin_ctzll((u64)m) : 64 + __builtin_ctzll((u64)(m >> 64)); }
static int rk(const uint8_t *v, int k){ uint8_t b[8]; int r = 0, i, j; for (i = 0; i < k; i++){ uint8_t x = v[i];
  for (j = 0; j < r; j++) if ((x ^ b[j]) < x) x ^= b[j]; if (x) b[r++] = x; } return r; }
static int indep(M set){ uint8_t v[NP]; int k = 0, x; for (x = 0; x < NP; x++) if (has(set, x)) v[k++] = x; return rk(v, k) == k; }
static M spanof(M set){ M sp = bit(0); int x, y; for (x = 1; x < NP; x++) if (has(set, x) && !has(sp, x)){ M add = 0;
  for (y = 0; y < NP; y++) if (has(sp, y)) add |= bit(y ^ x); sp |= add; } return sp; }
static void build(void){ int x, y, i;
  for (i = 0; i < D; i++){ Bt[1 << i][0] = 0; for (y = 1; y < NP; y++) Bt[1 << i][y] = Bt[1 << i][y & (y - 1)] ^ Bee[i][__builtin_ctz(y)]; }
  for (y = 0; y < NP; y++) Bt[0][y] = 0;
  for (x = 1; x < NP; x++) if (x & (x - 1)) for (y = 0; y < NP; y++) Bt[x][y] = Bt[x & (x - 1)][y] ^ Bt[x & -x][y];
  R = 0; for (x = 0; x < NP; x++){ uint8_t v[D]; for (i = 0; i < D; i++) v[i] = Bt[x][1 << i]; if (rk(v, D) <= 2) R |= bit(x); }
  for (x = 0; x < NP; x++){ row[x] = 0; out[x] = 0; in_[x] = 0; }
  for (x = 0; x < NP; x++) if (has(R, x)){ for (y = 0; y < NP; y++) if (has(R, y) && Bt[x][y] == x) row[x] |= bit(y);
    if (x) out[x] = row[x] & ~bit(x); }
  for (x = 0; x < NP; x++) for (y = 0; y < NP; y++) if (has(out[x], y)) in_[y] |= bit(x); }
static M rowsum(M set){ M v = 0; int x; for (x = 0; x < NP; x++) if (has(set, x)) v ^= row[x]; return v; }
static int annih(int v, M set){ int q; for (q = 0; q < NP; q++) if (has(set, q) && Bt[v][q]) return 0; return 1; }
static long nform, ncyc, dep[9], fF, fZ, fI, fN, fP1, fker, selb1, deep_b1, nlev[9], twoarc;
static void analyse(void){ int x, y, z, u, w, k;
  build(); nform++;
  for (x = 1; x < NP; x++) if (out[x]) for (y = x + 1; y < NP; y++) if (has(out[x], y)) for (z = x + 1; z < NP; z++)
    if (has(out[y], z) && has(out[z], x)){
      int c[3] = { x, y, z }, b1 = 0; M C = bit(x) | bit(y) | bit(z), P = 0, T[9], E; ncyc++;
      for (k = 0; k < 9; k++) T[k] = 0; T[0] = C;
      for (u = 1; u < NP; u++) if (has(R, u) && !has(C, u)){ int cnt = pc(in_[u] & C); if (cnt >= 2) twoarc++;
        if (cnt == 1){ int ci = lo(in_[u] & C), i = ci == x ? 0 : ci == y ? 1 : 2; P |= bit(u);
          if (!has(R, u ^ ci)){ T[1] |= bit(u); if (Bt[u][c[(i + 1) % 3]] == ci){ selb1++; b1 = 1; } } } }
      /* F(1) with Z(2) */
      E = C; /* E = E(k) = C + T(1) + ... + T(k-1) */
      for (k = 1; k < 8; k++){ /* T[k] is known; compute Z(k+1), L(k+1), T(k+1) and test F(k) */
        M Ek1 = E | T[k], Z = 0, L = 0, Tn = 0, low2 = E; /* E(k+1); levels <= (k+1) - 2 = E(k) */
        for (w = 1; w < NP; w++) if (has(R, w) && !has(Ek1, w) && !has(P, w)){
          int odd = pc(in_[w] & T[k]) & 1;
          if (odd && annih(w, low2)) Z |= bit(w);
          if (pc(in_[w] & T[k]) == 1 && !(out[w] & Ek1) && !(in_[w] & low2)){ int p = lo(in_[w] & T[k]); L |= bit(w);
            if (!has(R, w ^ p)){ Tn |= bit(w); if (!annih(w, low2)) fP1++; } } }
        if (rowsum(Ek1) != Z) fF++;
        if (Z != L || L != Tn) fZ++;
        if (!indep(Ek1 | Tn)) fI++;
        if (Z & spanof(Ek1)) fN++;
        nlev[k] += pc(T[k]);
        if (!Tn){ if (rowsum(Ek1)) fker++; break; }
        E = Ek1; T[k + 1] = Tn; }
      { int depth = 0; for (k = 1; k < 9; k++) if (T[k]) depth = k; dep[depth]++; if (depth >= 3 && b1) deep_b1++; } } }
int main(int argc, char **argv){ long nf = atol(argv[1]), t; int i, j, b, pm = atoi(argv[3]), keep = atoi(argv[4]);
  static const int par[6] = { 2, 0, 1, 0, 3, 4 }; S = strtoull(argv[2], 0, 10) * 0x9E3779B97F4A7C15ULL + 1;
  for (t = 0; t < nf; t++){
    for (i = 0; i < D; i++){ Bee[i][i] = 1 << i; for (j = i + 1; j < D; j++){ int v = 0;
      if (j < 6 && (int)(rnd() % 1000) < keep) v = 0; else for (b = 0; b < D; b++) if ((int)(rnd() % 1000) < pm) v |= 1 << b;
      Bee[i][j] = Bee[j][i] = v; } }
    Bee[0][1] = Bee[1][0] = 1; Bee[1][2] = Bee[2][1] = 2; Bee[2][0] = Bee[0][2] = 4;
    Bee[0][3] = Bee[3][0] = 1; Bee[3][4] = Bee[4][3] = 8; Bee[4][5] = Bee[5][4] = 16;
    if ((int)(rnd() % 1000) < keep) Bee[1][3] = Bee[3][1] = rnd() & 1;
    for (i = 0; i < 6; i++) if (rnd() % 4){ int a = 1 << i, p = 1 << par[i], r = rnd() % 6;
      Bee[i][6] = Bee[6][i] = r < 3 ? 0 : r == 3 ? a : r == 4 ? p : a ^ p; }
    analyse(); }
  printf("forms %ld | 3-cycles %ld | tree depth 0..8:", nform, ncyc); for (i = 0; i < 9; i++) printf(" %ld", dep[i]);
  printf("\nnodes of T(1)..T(5): %ld %ld %ld %ld %ld | selected pendants with beta = 1: %ld | trees of depth >= 3 with such a pendant: %ld | nodes with >= 2 arcs from C: %ld\n",
    nlev[1], nlev[2], nlev[3], nlev[4], nlev[5], selb1, deep_b1, twoarc);
  printf("failures: F(k) %ld | Z = L = T %ld | (I_k) %ld | (N_k) %ld | P1 %ld | tree vector not in left kernel %ld\n", fF, fZ, fI, fN, fP1, fker);
  return 0; }
