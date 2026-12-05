/* Second AI audit of proofs/LEMMA_K1_CLAUDE.md: exhaustive test of K1 at d = 3 over F_2.
   Supports: 3 groups (first coordinate), each with 1 or 2 cells, second and third coordinates in {0,1,2},
   linear (cells of a group differ in both coordinates; positions (v,w) distinct), degree two.
   For each: Q >= 2 over F_2 (exhaustive over B, C in M_{2x3}(F_2), then A by linear algebra)
   and nu_ind >= 2.  K1 (with Lemma F for Q = 3) predicts: Q >= 2 implies nu_ind >= 2 on tight supports.
   Build: gcc -O2 -o /tmp/audit_lemma_k1 audit_lemma_k1.c && /tmp/audit_lemma_k1 */
#include <stdio.h>
#include <stdlib.h>
static int grp[27][2][2], gsz[27], ng = 0;
static int tight(int n, int c[][3]) { /* injective labels in [-L, L] with sum zero on every cell */
  int L = 6, u2[3], u3[3];
  for (u2[0] = 0; u2[0] <= 0; u2[0]++) for (u2[1] = -L; u2[1] <= L; u2[1]++) for (u2[2] = -L; u2[2] <= L; u2[2]++) {
    if (u2[1] == 0 || u2[2] == 0 || u2[1] == u2[2]) continue;
    for (u3[0] = -L; u3[0] <= L; u3[0]++) for (u3[1] = -L; u3[1] <= L; u3[1]++) for (u3[2] = -L; u3[2] <= L; u3[2]++) {
      if (u3[0] == u3[1] || u3[0] == u3[2] || u3[1] == u3[2]) continue;
      int u1[3], set[3] = {0, 0, 0}, ok = 1;
      for (int i = 0; i < n && ok; i++) { int g = c[i][0], s = -(u2[c[i][1]] + u3[c[i][2]]);
        if (set[g] && u1[g] != s) ok = 0; u1[g] = s; set[g] = 1; }
      if (ok && u1[0] != u1[1] && u1[0] != u1[2] && u1[1] != u1[2]) return 1;
    } }
  return 0;
}
int main(void) {
  for (int v = 0; v < 3; v++) for (int w = 0; w < 3; w++) { grp[ng][0][0] = v; grp[ng][0][1] = w; gsz[ng++] = 1; }
  for (int p = 0; p < 9; p++) for (int q = p + 1; q < 9; q++) { int v = p / 3, w = p % 3, v2 = q / 3, w2 = q % 3;
    if (v == v2 || w == w2) continue;
    grp[ng][0][0] = v; grp[ng][0][1] = w; grp[ng][1][0] = v2; grp[ng][1][1] = w2; gsz[ng++] = 2; }
  long nsupp = 0, nQ2 = 0, nind2 = 0, viol = 0, violtight = 0, ntight = 0, tQ2 = 0, tind2 = 0, conv = 0;
  for (int a = 0; a < ng; a++) for (int b = 0; b < ng; b++) for (int c = 0; c < ng; c++) {
    int cells[6][3], n = 0, gi[3] = {a, b, c}, pos[9] = {0}, dv[3] = {0}, dw[3] = {0}, ok = 1;
    for (int g = 0; g < 3; g++) for (int k = 0; k < gsz[gi[g]]; k++) {
      int v = grp[gi[g]][k][0], w = grp[gi[g]][k][1];
      cells[n][0] = g; cells[n][1] = v; cells[n][2] = w; n++;
      if (pos[3 * v + w]++) ok = 0; if (++dv[v] > 2) ok = 0; if (++dw[w] > 2) ok = 0; }
    if (!ok) continue;
    nsupp++;
    /* nu_ind >= 2 */
    int ind2 = 0;
    for (int i = 0; i < n && !ind2; i++) for (int j = i + 1; j < n && !ind2; j++) {
      if (cells[i][0] == cells[j][0] || cells[i][1] == cells[j][1] || cells[i][2] == cells[j][2]) continue;
      int sur = 0;
      for (int y = 0; y < n; y++) { if (y == i || y == j) continue;
        if ((cells[y][0] == cells[i][0] || cells[y][0] == cells[j][0]) && (cells[y][1] == cells[i][1] || cells[y][1] == cells[j][1])
            && (cells[y][2] == cells[i][2] || cells[y][2] == cells[j][2])) sur = 1; }
      if (!sur) ind2 = 1; }
    /* Q >= 2 over F_2: B, C as 2x3 (bits: row r, col v -> bit 3r+v) */
    int Q2 = 0;
    for (int B = 0; B < 64 && !Q2; B++) for (int C = 0; C < 64 && !Q2; C++) {
      int M[3] = {0, 0, 0}; /* 2x2 as 4 bits: bit 2j+k */
      for (int i = 0; i < n; i++) { int v = cells[i][1], w = cells[i][2];
        for (int j = 0; j < 2; j++) for (int k = 0; k < 2; k++)
          if (((B >> (3 * j + v)) & 1) && ((C >> (3 * k + w)) & 1)) M[cells[i][0]] ^= 1 << (2 * j + k); }
      int has1 = 0, has8 = 0;
      for (int l = 1; l < 8; l++) { int s = ((l & 1) ? M[0] : 0) ^ ((l & 2) ? M[1] : 0) ^ ((l & 4) ? M[2] : 0);
        if (s == 1) has1 = 1; if (s == 8) has8 = 1; }
      if (has1 && has8) Q2 = 1; }
    int t = tight(n, cells);
    nQ2 += Q2; nind2 += ind2; ntight += t; tQ2 += t && Q2; tind2 += t && ind2;
    if (ind2 && !Q2) conv++;
    if (Q2 && !ind2) { viol++; if (t) { violtight++; printf("TIGHT VIOLATION:"); for (int i = 0; i < n; i++) printf(" (%d,%d,%d)", cells[i][0], cells[i][1], cells[i][2]); printf("\n"); }
      else if (viol <= 3) { printf("non-tight violation:"); for (int i = 0; i < n; i++) printf(" (%d,%d,%d)", cells[i][0], cells[i][1], cells[i][2]); printf("\n"); } }
  }
  printf("supports %ld  Q>=2: %ld  nu_ind>=2: %ld  tight: %ld (Q>=2: %ld, nu_ind>=2: %ld)\n", nsupp, nQ2, nind2, ntight, tQ2, tind2);
  printf("Q>=2 but nu_ind<2: %ld (tight among them: %ld)   nu_ind>=2 but Q<2 (must be 0): %ld\n", viol, violtight, conv);
  return 0;
}
