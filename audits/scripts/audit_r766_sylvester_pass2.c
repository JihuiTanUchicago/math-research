/* Second AI audit, run 334 (pass 2 of row 26c-21ai): Sylvester rule R174 of round 766,
   proofs/SLICE_STRENGTH_FQ_CLAUDE.md. Lemma: b_1 c_1^T + b_2 c_2^T + N (b_3 c_3^T + b_4 c_4^T) = s E_kk
   (N, s nonzero) implies rank B + rank C <= 5, and: if rank B <= 2 the b_i that are not supported in {k}
   have the same support outside k (dually for C); hence the pattern rule (one side has equal supports).
   Run 178 checked F_2, r = 3, N = 1 only. Here, complete enumerations (k = 0 and s = 1 without loss:
   permute coordinates, scale b_1, b_2 and N b_3... i.e. divide the equation by s on the b side):
     mode 2: F_2, r = 4 (2^32 tuples, as 16^6 triples and completion of the fourth term);
     mode 3: F_3, r = 3, N = 1 and N = 2 (3^24 tuples each, as 27^6 triples and completion).
   Also counted: solutions with rank B + rank C = 5 (the bound is attained), solutions in which only ONE side
   has equal supports, and violations of the sharper statement 'rank B <= 2 implies the B side rule'.
   Build: gcc -O2 -o sylv audit_r766_sylvester_pass2.c ; run: ./sylv 2 ; ./sylv 3 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int P, R, NV; static int vec[81][4];
static int rankv(int v[4][4]) { int M[4][4], rk = 0; memcpy(M, v, sizeof M);
  for (int c = 0; c < R; c++) { int piv = -1; for (int i = rk; i < 4; i++) if (M[i][c]) { piv = i; break; }
    if (piv < 0) continue; int t[4]; memcpy(t, M[piv], sizeof t); memcpy(M[piv], M[rk], sizeof t); memcpy(M[rk], t, sizeof t);
    int inv = 1; while ((inv * M[rk][c]) % P != 1) inv++;
    for (int j = 0; j < R; j++) M[rk][j] = M[rk][j] * inv % P;
    for (int i = 0; i < 4; i++) if (i != rk && M[i][c]) { int f = M[i][c]; for (int j = 0; j < R; j++) M[i][j] = ((M[i][j] - f * M[rk][j]) % P + P) % P; }
    rk++; }
  return rk; }
static int side(int v[4][4]) { /* 1 iff the vectors with a nonzero coordinate outside k = 0 have equal supports outside k */
  int s = -1; for (int i = 0; i < 4; i++) { int m = 0; for (int j = 1; j < R; j++) if (v[i][j]) m |= 1 << j; if (!m) continue; if (s < 0) s = m; else if (s != m) return 0; } return 1; }
static long long tot, vrank, vrule, vsharp, eq5, oneside, rb3;
static void check(int *b[4], int *c[4]) { int B[4][4], C[4][4];
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) { B[i][j] = j < R ? b[i][j] : 0; C[i][j] = j < R ? c[i][j] : 0; }
  int rB = rankv(B), rC = rankv(C), sB = side(B), sC = side(C); tot++;
  if (rB + rC > 5) vrank++; if (rB + rC == 5) eq5++; if (!sB && !sC) vrule++; if (sB != sC) oneside++;
  if ((rB <= 2 && !sB) || (rC <= 2 && !sC)) vsharp++; if (rB >= 3) rb3++; }
int main(int argc, char **argv) { P = atoi(argv[1]); R = P == 2 ? 4 : 3; NV = 1; for (int i = 0; i < R; i++) NV *= P;
  for (int v = 0; v < NV; v++) { int x = v; for (int j = 0; j < R; j++) { vec[v][j] = x % P; x /= P; } }
  for (int N = 1; N < P; N++) { tot = vrank = vrule = vsharp = eq5 = oneside = rb3 = 0; int Ninv = 1; while (Ninv * N % P != 1) Ninv++;
    int M1[16], M2[16], M3[16];
    for (int b1 = 0; b1 < NV; b1++) for (int c1 = 0; c1 < NV; c1++) {
      for (int i = 0; i < R; i++) for (int j = 0; j < R; j++) M1[i * R + j] = ((i == 0 && j == 0) - vec[b1][i] * vec[c1][j] + P * P) % P;
      for (int b2 = 0; b2 < NV; b2++) for (int c2 = 0; c2 < NV; c2++) {
        for (int i = 0; i < R; i++) for (int j = 0; j < R; j++) M2[i * R + j] = (M1[i * R + j] - vec[b2][i] * vec[c2][j] + P * P) % P;
        for (int b3 = 0; b3 < NV; b3++) for (int c3 = 0; c3 < NV; c3++) {
          /* b4 c4^T must equal Ninv * (E_00 - M_p) - b3 c3^T */
          int zero = 1; for (int i = 0; i < R; i++) for (int j = 0; j < R; j++) { int x = (Ninv * M2[i * R + j] - vec[b3][i] * vec[c3][j] + P * P) % P; M3[i * R + j] = x; if (x) zero = 0; }
          int *b[4] = { vec[b1], vec[b2], vec[b3], 0 }, *c[4] = { vec[c1], vec[c2], vec[c3], 0 };
          if (zero) { for (int v = 0; v < NV; v++) { b[3] = vec[0]; c[3] = vec[v]; check(b, c); if (v) { b[3] = vec[v]; c[3] = vec[0]; check(b, c); } } continue; }
          /* rank one test: take a nonzero row i0 as c4 (up to scalar), b4[i] = M3[i][j0] / c4[j0] */
          int i0 = 0; for (;; i0++) { int any = 0; for (int j = 0; j < R; j++) if (M3[i0 * R + j]) any = 1; if (any) break; }
          int j0 = 0; while (!M3[i0 * R + j0]) j0++; int inv = 1; while (inv * M3[i0 * R + j0] % P != 1) inv++;
          int c4[4] = {0,0,0,0}, b4[4] = {0,0,0,0}, ok = 1;
          for (int j = 0; j < R; j++) c4[j] = M3[i0 * R + j]; for (int i = 0; i < R; i++) b4[i] = M3[i * R + j0] * inv % P;
          for (int i = 0; i < R && ok; i++) for (int j = 0; j < R; j++) if (b4[i] * c4[j] % P != M3[i * R + j]) { ok = 0; break; }
          if (!ok) continue;
          for (int t = 1; t < P; t++) { int bb[4], cc[4], ti = 1; while (ti * t % P != 1) ti++;
            for (int j = 0; j < R; j++) { bb[j] = b4[j] * t % P; cc[j] = c4[j] * ti % P; } b[3] = bb; c[3] = cc; check(b, c); } } } }
    printf("F_%d, r = %d, N = %d: solutions %lld; rank B + rank C > 5: %lld; = 5: %lld; pattern rule violated: %lld; sharp form violated: %lld; exactly one side with equal supports: %lld; rank B >= 3: %lld\n", P, R, N, tot, vrank, eq5, vrule, vsharp, oneside, rb3); }
  return 0; }
