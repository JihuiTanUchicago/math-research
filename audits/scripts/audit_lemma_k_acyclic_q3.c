/* Auditor program (run 37). For each support of the input file (lines: ncells nu  a b c  a b c ...; first dimension 4,
   other dimensions <= 4) decide by complete enumeration over F_2 whether T_Z restricts to <3>:
   all A (3 x 4) and B (3 x n2); the image slices M_u = A S_u B^T (3 x 3, u < n3) must contain E_11, E_22, E_33 in their span.
   gcc -O2 -o q3 audit_lemma_k_acyclic_q3.c ; ./q3 exc4.txt     Prints per support Q >= 3 or Q < 3 and a summary.
   Positive control: argument 'control' plants the support {(0,0,0),(1,1,1),(2,2,2),(3,0,1)} (induced 3-matching). */
#include <stdio.h>
#include <string.h>
static int inspan(int *v, int n, int t){ /* 9-bit vectors */
  int b[9], nb = 0;
  for (int i = 0; i < n; i++){ int x = v[i]; for (int j = 0; j < nb; j++) if ((x ^ b[j]) < x) x ^= b[j]; if (x) b[nb++] = x; }
  for (int j = 0; j < nb; j++) if ((t ^ b[j]) < t) t ^= b[j];
  /* reduce properly: repeat until stable */
  for (int r = 0; r < 9; r++) for (int j = 0; j < nb; j++) if ((t ^ b[j]) < t) t ^= b[j];
  return t == 0; }
static int q3(int n, int Z[][3]){
  int n2 = 0, n3 = 0;
  for (int i = 0; i < n; i++){ if (Z[i][1] + 1 > n2) n2 = Z[i][1] + 1; if (Z[i][2] + 1 > n3) n3 = Z[i][2] + 1; }
  for (int A = 0; A < 4096; A++){        /* column p of A = bits 3p..3p+2 */
    for (int B = 0; B < (1 << (3 * n2)); B++){
      int M[4] = {0, 0, 0, 0};
      for (int i = 0; i < n; i++){
        int a = (A >> (3 * Z[i][0])) & 7, b = (B >> (3 * Z[i][1])) & 7;
        if (!a || !b) continue;
        int m = 0; for (int r = 0; r < 3; r++) if ((a >> r) & 1) m |= b << (3 * r);
        M[Z[i][2]] ^= m; }
      if (inspan(M, n3, 1) && inspan(M, n3, 1 << 4) && inspan(M, n3, 1 << 8)) return 1; } }
  return 0; }
int main(int argc, char **argv){
  if (argc > 1 && !strcmp(argv[1], "control")){ int Z[4][3] = {{0,0,0},{1,1,1},{2,2,2},{3,0,1}}; printf("control: Q >= 3 is %d (expected 1)\n", q3(4, Z)); return 0; }
  FILE *f = fopen(argv[1], "r"); int n, nu, Z[8][3], tot = 0, big = 0;
  while (fscanf(f, "%d %d", &n, &nu) == 2){
    for (int i = 0; i < n; i++) fscanf(f, "%d %d %d", &Z[i][0], &Z[i][1], &Z[i][2]);
    int r = q3(n, Z); tot++; big += r;
    if (r){ printf("Q >= 3:"); for (int i = 0; i < n; i++) printf(" (%d,%d,%d)", Z[i][0], Z[i][1], Z[i][2]); printf("\n"); } }
  printf("supports: %d, with Q_F2 >= 3: %d, with Q_F2 < 3: %d\n", tot, big, tot - big); return 0; }
