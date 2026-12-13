/* Audit run 209 (audit pass 49): independent test of R794 "trees sharing nodes: 0" (Section 622.1, never checked
   before) and of R795 (c), R796, R797, R798 and the tree rule of 619.1 on a NEW distribution: d = 6 forms with a
   planted directed 3-cycle e0 -> e1 -> e2 -> e0 (optionally a second one on e3, e4, e5) and random sparse remaining
   coefficients. Written from the definitions; shares no code with the earlier audit programs.
   Definitions: B symmetric bilinear on F2^d with B(e_i, e_i) = e_i; M_x = B(x, .); R_2 = {x : rank M_x <= 2};
   N[x][y] = [B(x, y) = x] for x, y in R_2; arc x -> y iff x != 0, y != x, B(x, y) = x (x, y in R_2).
   Usage: ./share E            exhaustive d = 4 (control: 53760 cycles, 40320 pendants, 20160 selected)
          ./share P n seed pm two   n planted d = 6 forms, sparse density pm/1000, two = 0/1 second planted cycle
   gcc -O2 -o share audit_r1745_r1764_pass49_share.c */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int d, n; static uint8_t Bee[6][6], Bt[64][64]; static u64 R, row[64], out[64], in_[64];
static u64 S; static u64 rnd(void){ S ^= S << 13; S ^= S >> 7; S ^= S << 17; return S; }
static int rk(const uint8_t *v, int k){ uint8_t b[6]; int r = 0, i, j; for (i = 0; i < k; i++){ uint8_t x = v[i];
  for (j = 0; j < r; j++) if ((x ^ b[j]) < x) x ^= b[j]; if (x) b[r++] = x; } return r; }
static void build(void){ int x, y, i;
  for (i = 0; i < d; i++) for (y = 0; y < n; y++){ if (!y) { Bt[1 << i][0] = 0; continue; }
    int l = __builtin_ctz(y); Bt[1 << i][y] = Bt[1 << i][y & (y - 1)] ^ Bee[i][l]; }
  for (y = 0; y < n; y++) Bt[0][y] = 0;
  for (x = 1; x < n; x++) if (x & (x - 1)){ int l = __builtin_ctz(x); for (y = 0; y < n; y++) Bt[x][y] = Bt[x & (x - 1)][y] ^ Bt[1 << l][y]; }
  R = 0; for (x = 0; x < n; x++){ uint8_t v[6]; for (i = 0; i < d; i++) v[i] = Bt[x][1 << i]; if (rk(v, d) <= 2) R |= 1ULL << x; }
  for (x = 0; x < n; x++){ row[x] = 0; out[x] = 0; in_[x] = 0; }
  for (x = 0; x < n; x++) if (R >> x & 1){ for (y = 0; y < n; y++) if ((R >> y & 1) && Bt[x][y] == x) row[x] |= 1ULL << y;
    if (x) out[x] = row[x] & ~(1ULL << x); }
  for (x = 0; x < n; x++) for (y = 0; y < n; y++) if (out[x] >> y & 1) in_[y] |= 1ULL << x; }
static long nform, ncyc, npend, nsel, bad_c, bad796, bad797, bad798, bad_tree, depth[8], cos1, cos2,
  pairs, sh_cyc, sh_pend, sh_sel, sh_treecyc, sing, twoarc, three, selb1, pend_on_cyc;
static int rankN(void){ u64 b[64]; int r = 0, x, j; for (x = 0; x < n; x++) if (R >> x & 1){ u64 v = row[x];
  for (j = 0; j < r; j++) if ((v ^ b[j]) < v) v ^= b[j]; if (v) b[r++] = v; } return r; }
static void analyse(void){ int x, y, z, u, w, k; u64 Cm[64], Pm[64], Tm[64]; int nc = 0;
  build(); nform++; if (rankN() < __builtin_popcountll(R)) sing++;
  for (x = 1; x < n; x++) if (out[x]) for (y = x + 1; y < n; y++) if (out[x] >> y & 1) for (z = x + 1; z < n; z++)
    if ((out[y] >> z & 1) && (out[z] >> x & 1)){
      int c[3] = { x, y, z }; u64 C = (1ULL << x) | (1ULL << y) | (1ULL << z), L1 = 0, sel = 0, all, prev; int par[64];
      ncyc++;
      for (u = 1; u < n; u++) if ((R >> u & 1) && !(C >> u & 1)){ int cnt = __builtin_popcountll(in_[u] & C);
        if (cnt == 2) twoarc++; if (cnt == 3) three++;
        if (cnt == 1){ int ci = __builtin_ctzll(in_[u] & C); L1 |= 1ULL << u; par[u] = ci; npend++;
          int i = ci == x ? 0 : ci == y ? 1 : 2, pr = c[(i + 2) % 3], su = c[(i + 1) % 3], ok = 1;
          if (!(R >> (u ^ ci) & 1)){ sel |= 1ULL << u; nsel++; if (Bt[u][su] == ci) selb1++; }
          if (Bt[u][pr] != 0) ok = 0; if (Bt[u][su] != 0 && Bt[u][su] != ci) ok = 0; if (out[u] & C) ok = 0;
          for (w = 0; w < n; w++){ int v = Bt[u][w]; if (v != 0 && v != u && v != ci && v != (u ^ ci)) ok = 0; }
          if (!ok) bad796++; } }
      if ((row[x] ^ row[y] ^ row[z]) != L1) bad_c++;
      { u64 seen = 0; for (u = 1; u < n; u++) if ((L1 >> u & 1) && !(seen >> u & 1)){ u64 co = 0; int s;
          for (s = 0; s < 8; s++){ int t = u ^ ((s & 1) * x) ^ ((s >> 1 & 1) * y) ^ ((s >> 2 & 1) * z); if (L1 >> t & 1) co |= 1ULL << t; }
          seen |= co; int sz = __builtin_popcountll(co); if (sz == 1) cos1++; else if (sz == 2) cos2++;
          if (sz > 2 || __builtin_popcountll(co & sel) != 1) bad797++; } }
      { u64 lhs = row[x] ^ row[y] ^ row[z], Z = 0; for (u = 0; u < n; u++) if (sel >> u & 1) lhs ^= row[u];
        for (w = 0; w < n; w++) if ((R >> w & 1) && !Bt[w][x] && !Bt[w][y] && !Bt[w][z] && (__builtin_popcountll(in_[w] & sel) & 1)) Z |= 1ULL << w;
        if (lhs != Z) bad798++; }
      all = L1; prev = sel; k = 1;
      while (prev){ u64 nsl = 0, nall = 0;
        for (w = 1; w < n; w++) if ((R >> w & 1) && !(C >> w & 1) && !(all >> w & 1) && !(in_[w] & C) && !(out[w] & C)
            && !(out[w] & sel) && __builtin_popcountll(in_[w] & prev) == 1){ int p = __builtin_ctzll(in_[w] & prev);
          nall |= 1ULL << w; if (!(R >> (w ^ p) & 1)) nsl |= 1ULL << w; }
        all |= nall; sel |= nsl; prev = nsl; if (nsl) k++; }
      depth[sel ? (k > 7 ? 7 : k) : 0]++;
      { u64 v = row[x] ^ row[y] ^ row[z]; for (u = 0; u < n; u++) if (sel >> u & 1) v ^= row[u]; if (v) bad_tree++; }
      if (nc < 64){ Cm[nc] = C; Pm[nc] = all; Tm[nc] = sel; nc++; } }
  for (x = 0; x < nc; x++) for (y = x + 1; y < nc; y++){ pairs++; if (Cm[x] & Cm[y]) sh_cyc++; if (Pm[x] & Pm[y]) sh_pend++;
    if (Tm[x] & Tm[y]) sh_sel++; if ((Tm[x] & Cm[y]) || (Tm[y] & Cm[x])) sh_treecyc++;
    if ((Pm[x] & Cm[y]) || (Pm[y] & Cm[x])) pend_on_cyc++; } }
int main(int argc, char **argv){ int i, j; 
  if (argv[1][0] == 'E'){ d = 4; n = 16; uint32_t f; for (f = 0; f < (1u << 24); f++){ int b = 0;
      for (i = 0; i < 4; i++){ Bee[i][i] = 1 << i; for (j = i + 1; j < 4; j++){ Bee[i][j] = Bee[j][i] = f >> b & 15; b += 4; } } analyse(); } }
  else { long nf = atol(argv[2]), t; S = strtoull(argv[3], 0, 10) * 0x9E3779B97F4A7C15ULL + 1; int pm = atoi(argv[4]), two = atoi(argv[5]);
    d = 6; n = 64; for (t = 0; t < nf; t++){
      for (i = 0; i < 6; i++){ Bee[i][i] = 1 << i; for (j = i + 1; j < 6; j++){ int v = 0, b; for (b = 0; b < 6; b++) if ((int)(rnd() % 1000) < pm) v |= 1 << b; Bee[i][j] = Bee[j][i] = v; } }
      int nb = two ? 2 : 1, q; for (q = 0; q < nb; q++){ int o = 3 * q;
        Bee[o][o + 1] = Bee[o + 1][o] = 1 << o; Bee[o + 1][o + 2] = Bee[o + 2][o + 1] = 1 << (o + 1); Bee[o + 2][o] = Bee[o][o + 2] = 1 << (o + 2);
        for (i = 0; i < 3; i++) for (j = 0; j < 6; j++) if (j < o || j >= o + 3){ /* keep e_{o+i} in R_2 with probability 3/4 */
          if (rnd() % 4){ int a = 1 << (o + i), p = 1 << (o + (i + 2) % 3), r = rnd() % 6, v = r < 3 ? 0 : r == 3 ? a : r == 4 ? p : a ^ p;
            if (two && j >= 3 * (1 - q) && j < 3 * (1 - q) + 3 && q == 1) continue; /* do not overwrite block 0 choices */
            Bee[o + i][j] = Bee[j][o + i] = v; } } }
      analyse(); } }
  printf("forms %ld singular %ld | 3-cycles %ld | pendants %ld selected %ld | 2 arcs from C %ld, 3 arcs %ld\n", nform, sing, ncyc, npend, nsel, twoarc, three);
  printf("violations: R795(c) %ld  R796 %ld  R797 %ld  R798 %ld  tree vector not in left kernel %ld\n", bad_c, bad796, bad797, bad798, bad_tree);
  printf("selected pendants with beta = 1: %ld | pairs with a tree node (selected or not) on the other cycle: %ld\n", selb1, pend_on_cyc);
  printf("cosets size 1 / 2: %ld / %ld | tree depth 0..7:", cos1, cos2); for (i = 0; i < 8; i++) printf(" %ld", depth[i]); printf("\n");
  printf("pairs of 3-cycles in one form %ld | sharing a cycle node %ld | pendant-tree node sets meet %ld | selected sets meet %ld | selected node on the other cycle %ld\n",
    pairs, sh_cyc, sh_pend, sh_sel, sh_treecyc); return 0; }
