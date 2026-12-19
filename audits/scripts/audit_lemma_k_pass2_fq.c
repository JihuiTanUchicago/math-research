/* Auditor program (run 298, pass 2 of rows 26c-6a, 26c-6b). Decides Q(T_Z) >= 3 over F_q, q in {2,3,4,5,7}, for
   supports with first dimension 4 and other dimensions <= 4 (input lines: ncells nu  a b c  a b c ...), by a complete
   search that is NOT the enumeration of (A, B) of audit_lemma_k_acyclic_q3.c:
     T_Z restricts to <3>  iff  there are a hyperplane U = kappa^perp of F^4 and vectors b_1, b_2, b_3 in F^{n2},
     c_1, c_2, c_3 in F^{n3} such that  b_j S(Phi) c_k = 0 for all Phi in U, j != k,  and the three functionals
     f_k(Phi) = b_k S(Phi) c_k are linearly independent on U   (S(Phi) = sum_p Phi_p S_p).
   (=>: U = row space of A, rows of B, C. <=: take a_i in U dual to the f_k.)
   For fixed U and (b_1, b_2, b_3) (projective points, unordered) the admissible c_k form the subspace
   W_k = {c : b_j S(u_i) c = 0, j != k, i = 1..3}, the achievable f_k form the subspace L_k = {(b_k S(u_i) c)_i : c in W_k}
   of F^3, and independent f_k in L_k exist iff dim(sum_{k in I} L_k) >= |I| for every I (Rado).  Pruning: W_k != 0 needs
   rank{b_j S(u_i) : j != k} <= n3 - 1 for each pair.
   gcc -O2 -o fq audit_lemma_k_pass2_fq.c ; ./fq q file      ./fq q control      ./fq q cmp N seed (q = 2: compare with
   the brute-force (A, B) enumeration on N random supports). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int q, ADD[8][8], MUL[8][8], INV[8], NEG[8];
static void field(int qq){ q = qq;
  if (q == 4){ int m[4][4] = {{0,0,0,0},{0,1,2,3},{0,2,3,1},{0,3,1,2}};
    for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++){ ADD[a][b] = a ^ b; MUL[a][b] = m[a][b]; } }
  else for (int a = 0; a < q; a++) for (int b = 0; b < q; b++){ ADD[a][b] = (a + b) % q; MUL[a][b] = (a * b) % q; }
  for (int a = 0; a < q; a++) for (int b = 0; b < q; b++){ if (MUL[a][b] == 1) INV[a] = b; if (ADD[a][b] == 0) NEG[a] = b; } }
/* row reduce m rows of length n in place; returns rank; piv[c] = row index of pivot in column c or -1 */
static int rref(int M[][4], int m, int n, int *piv){ int r = 0;
  for (int c = 0; c < n; c++){ piv[c] = -1; int s = -1;
    for (int i = r; i < m; i++) if (M[i][c]){ s = i; break; }
    if (s < 0) continue;
    for (int k = 0; k < n; k++){ int t = M[s][k]; M[s][k] = M[r][k]; M[r][k] = t; }
    int iv = INV[M[r][c]]; for (int k = 0; k < n; k++) M[r][k] = MUL[M[r][k]][iv];
    for (int i = 0; i < m; i++) if (i != r && M[i][c]){ int f = NEG[M[i][c]];
      for (int k = 0; k < n; k++) M[i][k] = ADD[M[i][k]][MUL[f][M[r][k]]]; }
    piv[c] = r; r++; }
  return r; }
static int rank_of(int M[][4], int m, int n){ int T[9][4], piv[4]; memcpy(T, M, sizeof(int) * 4 * m); return rref(T, m, n, piv); }
/* null space of m x n matrix: basis vectors in N, returns dimension */
static int nullsp(int M[][4], int m, int n, int N[][4]){ int T[9][4], piv[4]; memcpy(T, M, sizeof(int) * 4 * m);
  rref(T, m, n, piv); int k = 0;
  for (int c = 0; c < n; c++) if (piv[c] < 0){
    for (int j = 0; j < n; j++) N[k][j] = 0; N[k][c] = 1;
    for (int j = 0; j < n; j++) if (piv[j] >= 0) N[k][j] = NEG[T[piv[j]][c]];
    k++; }
  return k; }
static int npts, PT[400][4];
static void points(int n){ npts = 0; int tot = 1; for (int i = 0; i < n; i++) tot *= q;
  for (int x = 1; x < tot; x++){ int v[4], y = x, lead = 0; for (int i = 0; i < n; i++){ v[i] = y % q; y /= q; }
    for (int i = 0; i < n; i++) if (v[i]){ lead = v[i]; break; }
    if (lead != 1) continue; for (int i = 0; i < 4; i++) PT[npts][i] = i < n ? v[i] : 0; npts++; } }
static int q3(int n, int Z[][3]){
  int n2 = 0, n3 = 0;
  for (int i = 0; i < n; i++){ if (Z[i][1] + 1 > n2) n2 = Z[i][1] + 1; if (Z[i][2] + 1 > n3) n3 = Z[i][2] + 1; }
  static int KP[400][4]; points(4); int nk = npts; memcpy(KP, PT, sizeof(int) * 4 * nk);
  points(n2); int nb = npts;
  static int R[400][3][4]; static char ok[400][400];
  for (int ki = 0; ki < nk; ki++){
    int K[1][4], Ub[4][4]; memcpy(K[0], KP[ki], sizeof(int) * 4);
    if (nullsp(K, 1, 4, Ub) != 3) return -1;
    for (int b = 0; b < nb; b++) for (int i = 0; i < 3; i++){ for (int u = 0; u < 4; u++) R[b][i][u] = 0;
      for (int x = 0; x < n; x++){ int co = MUL[Ub[i][Z[x][0]]][PT[b][Z[x][1]]]; R[b][i][Z[x][2]] = ADD[R[b][i][Z[x][2]]][co]; } }
    for (int b = 0; b < nb; b++) for (int e = b + 1; e < nb; e++){ int M[6][4];
      memcpy(M, R[b], sizeof(int) * 12); memcpy(M + 3, R[e], sizeof(int) * 12);
      ok[b][e] = rank_of(M, 6, n3) <= n3 - 1; }
    for (int b1 = 0; b1 < nb; b1++) for (int b2 = b1 + 1; b2 < nb; b2++) if (ok[b1][b2])
      for (int b3 = b2 + 1; b3 < nb; b3++) if (ok[b1][b3] && ok[b2][b3]){
        int bb[3] = {b1, b2, b3}, L[3][4][4], dl[3];
        for (int k = 0; k < 3; k++){ int M[6][4], N[4][4], j1 = bb[(k + 1) % 3], j2 = bb[(k + 2) % 3];
          memcpy(M, R[j1], sizeof(int) * 12); memcpy(M + 3, R[j2], sizeof(int) * 12);
          int dw = nullsp(M, 6, n3, N);
          for (int w = 0; w < dw; w++) for (int i = 0; i < 4; i++){ L[k][w][i] = 0;
            if (i < 3) for (int u = 0; u < n3; u++) L[k][w][i] = ADD[L[k][w][i]][MUL[R[bb[k]][i][u]][N[w][u]]]; }
          dl[k] = dw; }
        int good = 1;
        for (int I = 1; I < 8 && good; I++){ int M[12][4], m = 0, sz = 0;
          for (int k = 0; k < 3; k++) if ((I >> k) & 1){ sz++; for (int w = 0; w < dl[k]; w++){ memcpy(M[m], L[k][w], sizeof(int) * 4); m++; } }
          int T[12][4], piv[4]; memcpy(T, M, sizeof(int) * 4 * m);
          if (m == 0 || rref(T, m, 3, piv) < sz) good = 0; }
        if (good) return 1; } }
  return 0; }
/* brute force over F_2, as in audit_lemma_k_acyclic_q3.c */
static int inspan(int *v, int n, int t){ int b[9], nb = 0;
  for (int i = 0; i < n; i++){ int x = v[i]; for (int j = 0; j < nb; j++) if ((x ^ b[j]) < x) x ^= b[j]; if (x) b[nb++] = x; }
  for (int r = 0; r < 9; r++) for (int j = 0; j < nb; j++) if ((t ^ b[j]) < t) t ^= b[j];
  return t == 0; }
static int brute(int n, int Z[][3]){ int n2 = 0, n3 = 0;
  for (int i = 0; i < n; i++){ if (Z[i][1] + 1 > n2) n2 = Z[i][1] + 1; if (Z[i][2] + 1 > n3) n3 = Z[i][2] + 1; }
  for (int A = 0; A < 4096; A++) for (int B = 0; B < (1 << (3 * n2)); B++){ int M[4] = {0, 0, 0, 0};
    for (int i = 0; i < n; i++){ int a = (A >> (3 * Z[i][0])) & 7, b = (B >> (3 * Z[i][1])) & 7; if (!a || !b) continue;
      int m = 0; for (int r = 0; r < 3; r++) if ((a >> r) & 1) m |= b << (3 * r); M[Z[i][2]] ^= m; }
    if (inspan(M, n3, 1) && inspan(M, n3, 1 << 4) && inspan(M, n3, 1 << 8)) return 1; }
  return 0; }
int main(int argc, char **argv){ field(atoi(argv[1]));
  if (!strcmp(argv[2], "control")){ int Z[4][3] = {{0,0,0},{1,1,1},{2,2,2},{3,0,1}}; printf("q = %d control (induced 3-matching): Q >= 3 is %d (expected 1)\n", q, q3(4, Z));
    int Y[8][3] = {{0,0,0},{0,1,1},{1,0,1},{1,1,0},{2,2,2},{2,3,3},{3,2,3},{3,3,2}};
    printf("q = %d control (two copies of a 2x2x2 tensor of two cells per slice): Q >= 3 is %d\n", q, q3(8, Y)); return 0; }
  if (!strcmp(argv[2], "cmp")){ int N = atoi(argv[3]); srand(atoi(argv[4])); int agree = 0, yes = 0;
    for (int t = 0; t < N; t++){ int Z[8][3], n = 0, used[4][3][3]; memset(used, 0, sizeof used);
      int n2 = 2 + rand() % 2, n3 = 2 + rand() % 2, want = 4 + rand() % 4;
      for (int tries = 0; tries < 200 && n < want; tries++){ int a = rand() % 4, b = rand() % n2, c = rand() % n3; if (used[a][b][c]) continue; used[a][b][c] = 1; Z[n][0] = a; Z[n][1] = b; Z[n][2] = c; n++; }
      Z[n][0] = 3; Z[n][1] = n2 - 1; Z[n][2] = n3 - 1; if (!used[3][n2-1][n3-1]) n++;
      int x = q3(n, Z), y = brute(n, Z); agree += x == y; yes += y; }
    printf("q = 2 cmp: %d random supports (arbitrary, not nec. linear), agreement %d, of which Q >= 3: %d\n", N, agree, yes); return 0; }
  FILE *f = fopen(argv[2], "r"); int n, nu, Z[8][3], tot = 0, big = 0;
  while (fscanf(f, "%d %d", &n, &nu) == 2){ for (int i = 0; i < n; i++) fscanf(f, "%d %d %d", &Z[i][0], &Z[i][1], &Z[i][2]);
    int r = q3(n, Z); tot++; big += r == 1;
    if (r){ printf("Q >= 3 (%d):", r); for (int i = 0; i < n; i++) printf(" (%d,%d,%d)", Z[i][0], Z[i][1], Z[i][2]); printf("\n"); } }
  printf("q = %d: supports %d, with Q >= 3: %d, with Q < 3: %d\n", q, tot, big, tot - big); return 0; }
