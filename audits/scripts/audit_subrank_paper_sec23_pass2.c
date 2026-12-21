/* Second AI audit, run 337 (2026-12-21), pass 2 of papers/subrank_complexity.tex Sections 2 and 3.
   Written from the statements of the paper only. Standard C, no library beyond libc.
   Part A: thm:det.  Exact Q(T) (witness criterion, all (A_1, A_2)) against m_f(T) for each choice
           of the free factor f, 3x3x3 tensors over F_2 (thresholds 2 and 3) and F_3 (threshold 2).
   Part B: thm:TH at order 4.  All 256 tripartite 3-uniform hypergraphs on parts of size 2:
           Q(T_H) >= 2 iff nu(H) >= 2, over F_2 and F_3 (all triples (A_1, A_2, A_3)).
   Part C: lem:proj with ALL THREE factors larger than mu = 4 (item left open by pass 1):
           5x5x5 tensors over F_2, Q(T) >= 2 iff some 4x4x4 coordinate subtensor has Q >= 2.
   Usage: ./a.out [seed]   (about 20 s)                                                        */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long rs = 88172645463325252ULL;
static unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }

/* ---------- linear algebra over F_p on short vectors ---------- */
#define MAXL 8
static int P;
static int inv_[5];
typedef struct { int n, len; int row[MAXL][MAXL]; int lead[MAXL]; } Basis;
static void b_init(Basis *b, int len){ b->n = 0; b->len = len; }
static int b_add(Basis *b, const int *v0){ /* returns 1 if v increases the rank */
  int v[MAXL]; memcpy(v, v0, sizeof(int)*b->len);
  for (int k = 0; k < b->n; k++){ int c = v[b->lead[k]]; if (c) for (int j = 0; j < b->len; j++) v[j] = (v[j] + (P - c) * b->row[k][j]) % P; }
  int l = -1; for (int j = 0; j < b->len; j++) if (v[j]) { l = j; break; }
  if (l < 0) return 0;
  int s = inv_[v[l]]; for (int j = 0; j < b->len; j++) b->row[b->n][j] = v[j] * s % P;
  b->lead[b->n++] = l; return 1;
}

/* ---------- Part A ---------- */
static int T3[3][3][3];
static int matching(int f){ /* m(T) with free factor f: max matching in the bipartite graph of the other two coordinates */
  int adj[3][3]; memset(adj, 0, sizeof adj);
  for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) for (int c = 0; c < 3; c++) if (T3[a][b][c]) {
    int x[3] = {a, b, c}; int u = x[(f+1)%3], v = x[(f+2)%3]; adj[u][v] = 1; }
  int best = 0; int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for (int s = 0; s < 6; s++) for (int mask = 0; mask < 8; mask++) { int ok = 1, cnt = 0;
    for (int u = 0; u < 3; u++) if (mask >> u & 1) { if (!adj[u][perm[s][u]]) ok = 0; cnt++; }
    if (ok && cnt > best) best = cnt; }
  return best;
}
static int Qge(int r){ /* exact: is Q(T3) >= r over F_P ?  enumerate A_1, A_2 in F_P^{r x 3} */
  int na = 1; for (int i = 0; i < 3*r; i++) na *= P;
  static int U[19683][3][3][3]; /* U[A1][i][b][c] = sum_a A1[i][a] T[a][b][c] */
  for (int x = 0; x < na; x++) { int y = x; for (int i = 0; i < r; i++) { int a[3]; for (int j = 0; j < 3; j++) { a[j] = y % P; y /= P; }
      for (int b = 0; b < 3; b++) for (int c = 0; c < 3; c++) U[x][i][b][c] = (a[0]*T3[0][b][c] + a[1]*T3[1][b][c] + a[2]*T3[2][b][c]) % P; } }
  for (int x = 0; x < na; x++) for (int z = 0; z < na; z++) {
    int B[3][3]; int y = z; for (int i = 0; i < r; i++) for (int j = 0; j < 3; j++) { B[i][j] = y % P; y /= P; }
    int v[3][3][3];
    for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) for (int c = 0; c < 3; c++)
      v[i][j][c] = (B[j][0]*U[x][i][0][c] + B[j][1]*U[x][i][1][c] + B[j][2]*U[x][i][2][c]) % P;
    Basis b; b_init(&b, 3);
    for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) if (i != j) b_add(&b, v[i][j]);
    int ok = 1; for (int i = 0; i < r && ok; i++) if (!b_add(&b, v[i][i])) ok = 0;
    if (ok) return 1;
  }
  return 0;
}
static void partA(void){
  for (P = 2; P <= 3; P++) {
    int ntens = (P == 2) ? 400 : 250, viol = 0; int hist[4][4]; memset(hist, 0, sizeof hist);
    for (int t = 0; t < ntens; t++) {
      memset(T3, 0, sizeof T3);
      int cells = 1 + rnd() % 7; /* sparse supports give all values of m */
      for (int k = 0; k < cells; k++) T3[rnd()%3][rnd()%3][rnd()%3] = 1 + rnd() % (P - 1);
      if (t % 5 == 4) { /* a change of basis in one factor: denser support, same Q */
        int S[3][3][3]; memset(S, 0, sizeof S); int g[3][3]; for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) g[i][j] = rnd() % P;
        for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) for (int c = 0; c < 3; c++) for (int a2 = 0; a2 < 3; a2++) S[a2][b][c] = (S[a2][b][c] + g[a2][a]*T3[a][b][c]) % P;
        memcpy(T3, S, sizeof S); }
      int m = 3; for (int f = 0; f < 3; f++) { int x = matching(f); if (x < m) m = x; }
      int nz = 0; for (int i = 0; i < 27; i++) if (((int*)T3)[i]) nz = 1;
      int q = nz ? 1 : 0;
      if (Qge(2)) { q = 2; if (P == 2 && Qge(3)) q = 3; }
      if (P == 3 && q == 2 && m == 3) q = 2; /* threshold 3 not computed over F_3: Q recorded as 'at least 2' */
      if (q > m) viol++;
      hist[m][q]++;
    }
    printf("A  F_%d: %d tensors 3x3x3, violations of Q <= min_f m_f(T): %d ; table rows m = 0..3, columns Q = 0..3%s:", P, ntens, viol, P == 3 ? " (Q capped at 2)" : "");
    for (int m = 0; m < 4; m++) { printf(" ["); for (int q = 0; q < 4; q++) printf("%d%s", hist[m][q], q < 3 ? " " : ""); printf("]"); }
    printf("\n"); if (viol) exit(1);
  }
}

/* ---------- Part B ---------- */
static void partB(void){
  for (P = 2; P <= 3; P++) {
    int nm = 1; for (int i = 0; i < 4; i++) nm *= P; /* 2x2 matrices */
    int bad = 0, pos = 0;
    for (int H = 0; H < 256; H++) {
      int E[8][3], ne = 0; for (int e = 0; e < 8; e++) if (H >> e & 1) { E[ne][0] = e & 1; E[ne][1] = e >> 1 & 1; E[ne][2] = e >> 2 & 1; ne++; }
      int nu = ne ? 1 : 0; for (int a = 0; a < ne; a++) for (int b = a + 1; b < ne; b++) if (E[a][0] != E[b][0] && E[a][1] != E[b][1] && E[a][2] != E[b][2]) nu = 2;
      int found = 0;
      for (int x = 0; x < nm && !found; x++) for (int y = 0; y < nm && !found; y++) for (int z = 0; z < nm && !found; z++) {
        int M[3][2][2]; int w[3] = {x, y, z}; for (int f = 0; f < 3; f++) { int u = w[f]; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) { M[f][i][j] = u % P; u /= P; } }
        int v[8][MAXL];
        for (int i = 0; i < 8; i++) for (int e = 0; e < ne; e++)
          v[i][e] = M[0][i & 1][E[e][0]] * M[1][i >> 1 & 1][E[e][1]] * M[2][i >> 2 & 1][E[e][2]] % P;
        if (ne == 0) continue;
        Basis b; b_init(&b, ne);
        for (int i = 1; i < 7; i++) b_add(&b, v[i]);
        if (b_add(&b, v[0]) && b_add(&b, v[7])) found = 1;
      }
      if (found != (nu >= 2)) bad++;
      pos += found;
    }
    printf("B  F_%d: 256 hypergraphs on 2+2+2 vertices, Q(T_H) >= 2 iff nu(H) >= 2: %d disagreements (%d with Q >= 2)\n", P, bad, pos);
    if (bad) exit(1);
  }
}

/* ---------- Part C ---------- */
static unsigned char T5[5][5]; /* T5[a][b] = bitmask over c */
static int Q2_555(int ma, int mb, int mc){ /* Q >= 2 over F_2 of the coordinate subtensor (masks), all (A_1, A_2) */
  unsigned char R[32][5]; /* R[x][b] = sum_{a in x} T[a][b] & mc */
  for (int x = 0; x < 32; x++) for (int b = 0; b < 5; b++) { unsigned char s = 0; for (int a = 0; a < 5; a++) if ((x & ma) >> a & 1) s ^= T5[a][b]; R[x][b] = s & mc; }
  unsigned char V[32][32]; /* V[x][y] = T(x, y, .) */
  for (int x = 0; x < 32; x++) for (int y = 0; y < 32; y++) { unsigned char s = 0; for (int b = 0; b < 5; b++) if ((y & mb) >> b & 1) s ^= R[x][b]; V[x][y] = s; }
  for (int x1 = 1; x1 < 32; x1++) for (int x2 = x1 + 1; x2 < 32; x2++) for (int y1 = 1; y1 < 32; y1++) for (int y2 = 1; y2 < 32; y2++) {
    unsigned char d1 = V[x1][y1], d2 = V[x2][y2], o1 = V[x1][y2], o2 = V[x2][y1];
    /* d1, d2 independent modulo span(o1, o2): none of d1, d2, d1^d2 lies in {0, o1, o2, o1^o2} */
    unsigned char o3 = o1 ^ o2, d3 = d1 ^ d2;
    if (d1 && d2 && d3 && d1 != o1 && d1 != o2 && d1 != o3 && d2 != o1 && d2 != o2 && d2 != o3 && d3 != o1 && d3 != o2 && d3 != o3) return 1;
  }
  return 0;
}
static void randgl5(unsigned char g[5]){ for (;;) { for (int i = 0; i < 5; i++) g[i] = rnd() & 31; unsigned char b[5]; int n = 0, ok = 1;
    for (int i = 0; i < 5 && ok; i++) { unsigned char v = g[i]; for (int k = 0; k < n; k++) if ((v ^ b[k]) < v) v ^= b[k]; if (!v) ok = 0; else b[n++] = v; } if (ok) return; } }
static void partC(void){
  P = 2; int npos = 0, nneg = 0, bad = 0, need4 = 0;
  int masks4[5] = {30, 29, 27, 23, 15};
  for (int t = 0; t < 260; t++) {
    /* a sparse tensor moved by random changes of basis in all three factors: no coordinate structure */
    int S[5][5][5]; memset(S, 0, sizeof S); int cells = 1 + rnd() % 6; for (int k = 0; k < cells; k++) S[rnd()%5][rnd()%5][rnd()%5] ^= 1;
    if (t % 4 == 0) { /* slice-rank-one part added: keeps many tensors at Q = 1 */ int a = rnd() % 5; for (int b = 0; b < 5; b++) for (int c = 0; c < 5; c++) S[a][b][c] ^= rnd() & 1; }
    unsigned char g1[5], g2[5], g3[5]; randgl5(g1); randgl5(g2); randgl5(g3);
    memset(T5, 0, sizeof T5);
    for (int a = 0; a < 5; a++) for (int b = 0; b < 5; b++) for (int c = 0; c < 5; c++) if (S[a][b][c])
      for (int a2 = 0; a2 < 5; a2++) if (g1[a] >> a2 & 1) for (int b2 = 0; b2 < 5; b2++) if (g2[b] >> b2 & 1) T5[a2][b2] ^= g3[c];
    int full = Q2_555(31, 31, 31), sub = 0;
    for (int i = 0; i < 5 && !sub; i++) for (int j = 0; j < 5 && !sub; j++) for (int k = 0; k < 5 && !sub; k++) sub = Q2_555(masks4[i], masks4[j], masks4[k]);
    if (full != sub) bad++;
    if (full) { npos++;
      /* is the count mu = 4 needed in the last factor? (some 4x4x3 ... no: test 3 coordinates in every factor) */
      int s3 = 0; for (int ma = 0; ma < 32 && !s3; ma++) if (__builtin_popcount(ma) == 3) for (int mb = 0; mb < 32 && !s3; mb++) if (__builtin_popcount(mb) == 3)
        for (int mc = 0; mc < 32 && !s3; mc++) if (__builtin_popcount(mc) == 3) s3 = Q2_555(ma, mb, mc);
      if (!s3) need4++; }
    else nneg++;
  }
  printf("C  F_2, 5x5x5, threshold 2 (mu = 4): %d tensors with Q >= 2, %d with Q <= 1; disagreements with 'some 4x4x4 coordinate subtensor has Q >= 2': %d ; positives with no 3x3x3 coordinate subtensor of subrank 2: %d\n", npos, nneg, bad, need4);
  if (bad) exit(1);
}
int main(int argc, char **argv){
  if (argc > 1) rs ^= strtoull(argv[1], 0, 10) * 0x9E3779B97F4A7C15ULL;
  inv_[1] = 1; inv_[2] = 2; /* 2*2 = 4 = 1 mod 3; unused for p = 2 */
  partA(); partB(); partC(); printf("ALL OK\n"); return 0;
}
