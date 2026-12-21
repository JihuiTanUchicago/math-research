/* Second AI audit, run 337 (2026-12-21), pass 2 of papers/subrank_complexity.tex Section 4.
   Written from the statements of the paper only. Standard C.
   mode "mm2":  exhaustive over F_2: no restriction of <2,2,2> (as M(x,z) = x_0 z_0^T + x_1 z_1^T) and of the
                polarised Segre tensor ((a,b),(d,c)) -> a c^T + d b^T to <3>; a restriction to <2> exists.
   mode "ind n target": exact branch and bound for the induced matching number of the support of <n,n,n>
                (cells (ij, jk, ki)): is there an induced matching of size 'target'?  Used with n = 3 (6 yes, 7 no),
                n = 4 (9 yes, 10 no: the SAT value quoted in the paper, never checked by an auditor before).
   Symmetry used: S_n x S_n x S_n acts transitively on cells, so the first cell is (0,0,0).               */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int rank4(const unsigned char *v, int k){ unsigned char b[4]; int n = 0; for (int i = 0; i < k; i++) { unsigned char x = v[i]; for (int j = 0; j < n; j++) if ((x ^ b[j]) < x) x ^= b[j]; if (x) b[n++] = x; } return n; }
static void mm2(void){
  for (int segre = 0; segre < 2; segre++) {
    unsigned char M[16][16];
    for (int x = 0; x < 16; x++) for (int z = 0; z < 16; z++) {
      int x0 = x & 3, x1 = x >> 2, z0 = z & 3, z1 = z >> 2; unsigned char m = 0;
      /* entry (r,s) -> bit 2r+s.  mm: x0 z0^T + x1 z1^T.  Segre: x = (a,b), z = (d,c): a c^T + d b^T */
      for (int r = 0; r < 2; r++) for (int s = 0; s < 2; s++) {
        int e = segre ? ((x0 >> r & 1) & (z1 >> s & 1)) ^ ((z0 >> r & 1) & (x1 >> s & 1))
                      : ((x0 >> r & 1) & (z0 >> s & 1)) ^ ((x1 >> r & 1) & (z1 >> s & 1));
        m |= e << (2*r + s); }
      M[x][z] = m; }
    long long w3 = 0, w2 = 0, tot = 0;
    for (int x1 = 0; x1 < 16; x1++) for (int x2 = 0; x2 < 16; x2++) for (int z1 = 0; z1 < 16; z1++) for (int z2 = 0; z2 < 16; z2++) {
      unsigned char o2[2] = {M[x1][z2], M[x2][z1]}, a2[4] = {o2[0], o2[1], M[x1][z1], M[x2][z2]};
      if (rank4(a2, 4) == rank4(o2, 2) + 2) w2++;
      for (int x3 = 0; x3 < 16; x3++) for (int z3 = 0; z3 < 16; z3++) { tot++;
        unsigned char v[9] = {M[x1][z2], M[x1][z3], M[x2][z1], M[x2][z3], M[x3][z1], M[x3][z2], M[x1][z1], M[x2][z2], M[x3][z3]};
        if (rank4(v, 9) == rank4(v, 6) + 3) w3++; } }
    printf("mm2 %s over F_2: %lld tuples (x_1,x_2,x_3,z_1,z_2,z_3), witnesses of Q >= 3: %lld ; witnesses of Q >= 2 among the 65536 (x_1,x_2,z_1,z_2): %lld\n", segre ? "polarised Segre" : "<2,2,2>", tot, w3, w2);
    if (w3 || !w2) exit(1);
  }
}
#define MAXC 216
static int n, N, target, c1[MAXC], c2[MAXC], c3[MAXC];
static char u1[36], u2[36], u3[36], inS[MAXC];
static int best, sol[MAXC]; static long long nodes;
static int dead(void){ for (int x = 0; x < N; x++) if (!inS[x] && u1[c1[x]] && u2[c2[x]] && u3[c3[x]]) return 1; return 0; }
static int rec(int cnt, const int *cand, int nc){
  nodes++;
  if (cnt >= target) return 1;
  /* bound: one new cell per unused value of each coordinate */
  { char s1[36] = {0}, s2[36] = {0}, s3[36] = {0}; int d1 = 0, d2 = 0, d3 = 0;
    for (int i = 0; i < nc; i++) { int c = cand[i]; if (!s1[c1[c]]) { s1[c1[c]] = 1; d1++; } if (!s2[c2[c]]) { s2[c2[c]] = 1; d2++; } if (!s3[c3[c]]) { s3[c3[c]] = 1; d3++; } }
    int d = d1 < d2 ? d1 : d2; if (d3 < d) d = d3; if (cnt + d < target) return 0; }
  int next[MAXC];
  for (int i = 0; i < nc; i++) { int c = cand[i];
    if (cnt + (nc - i) < target) return 0;
    inS[c] = 1; u1[c1[c]] = u2[c2[c]] = u3[c3[c]] = 1; sol[cnt] = c;
    if (!dead()) { int m = 0;
      for (int j = i + 1; j < nc; j++) { int x = cand[j]; if (u1[c1[x]] || u2[c2[x]] || u3[c3[x]]) continue;
        /* x must not complete a surrounded cell at once: checked when x is added */ next[m++] = x; }
      if (rec(cnt + 1, next, m)) return 1; }
    inS[c] = 0; u1[c1[c]] = u2[c2[c]] = u3[c3[c]] = 0; }
  return 0;
}
int main(int argc, char **argv){
  if (argc >= 2 && !strcmp(argv[1], "mm2")) { mm2(); return 0; }
  if (argc >= 4 && !strcmp(argv[1], "ind")) { n = atoi(argv[2]); target = atoi(argv[3]); N = n*n*n;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) for (int k = 0; k < n; k++) { int c = (i*n + j)*n + k; c1[c] = i*n + j; c2[c] = j*n + k; c3[c] = k*n + i; }
    int cand[MAXC], nc = 0; inS[0] = 1; u1[0] = u2[0] = u3[0] = 1; sol[0] = 0;
    for (int x = 1; x < N; x++) if (c1[x] && c2[x] && c3[x]) cand[nc++] = x;
    int r = rec(1, cand, nc);
    printf("ind n = %d: induced matching of size %d in the support of <n,n,n>: %s (%lld nodes)", n, target, r ? "FOUND" : "NONE", nodes);
    if (r) { printf(" cells (i,j,k):"); for (int t = 0; t < target; t++) printf(" %d%d%d", sol[t]/(n*n), sol[t]/n%n, sol[t]%n);
      /* independent verification of the found set */
      int ok = 1; char a1[36] = {0}, a2[36] = {0}, a3[36] = {0}, in[MAXC] = {0};
      for (int t = 0; t < target; t++) { int c = sol[t]; if (a1[c1[c]] || a2[c2[c]] || a3[c3[c]]) ok = 0; a1[c1[c]] = a2[c2[c]] = a3[c3[c]] = 1; in[c] = 1; }
      for (int x = 0; x < N; x++) if (!in[x] && a1[c1[x]] && a2[c2[x]] && a3[c3[x]]) ok = 0;
      printf(" ; verified: %s", ok ? "yes" : "NO"); }
    printf("\n"); return 0; }
  fprintf(stderr, "usage: mm2 | ind n target\n"); return 2;
}
