/* Second AI audit, pass 2 of proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md Sections 1 to 4 (R237, R238), run 315.
   Finite-field probe of the R238 criterion (the theorem is stated for F infinite, char != 2).
   Truth "Q_F(T) >= 2" is decided FROM THE DEFINITION, with no use of Lemma 1 / Lemma 2:
   (A,B,C).T = <2> iff there are x, y, c1, c2, b1, b2 with
     b1.T(x)c1 = 1, b1.T(x)c2 = b1.T(y)c1 = b1.T(y)c2 = 0,
     b2.T(y)c2 = 1, b2.T(x)c1 = b2.T(x)c2 = b2.T(y)c1 = 0,
   and b1, b2 are found by brute force over F_p^{nb}.  x, y, c1, c2 run over projective representatives
   (scaling x, y, c1, c2 only rescales the conditions).
   Prediction of R238: all flattening ranks >= 2 and (some rank >= 3, or format-(2,2,2) core with Det a nonzero square).
   Usage: prog p na nb nc N [seed]   (N = 0: exhaustive over all p^(na nb nc) tensors; N > 0: N random tensors)
   Build: gcc -O2 -o audit_r238_finite_pass2 audit_r238_finite_pass2.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p, na, nb, nc;
static int T[4][4][4];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int inv(int a){ int r = 1, e = p - 2; a %= p; while (e){ if (e & 1) r = r * a % p; a = a * a % p; e >>= 1; } return r; }
static int rankm(int m[][16], int R, int C){
  int rk = 0;
  for (int c = 0; c < C && rk < R; c++){
    int piv = -1; for (int i = rk; i < R; i++) if (m[i][c] % p){ piv = i; break; }
    if (piv < 0) continue;
    for (int j = 0; j < C; j++){ int t = m[rk][j]; m[rk][j] = m[piv][j]; m[piv][j] = t; }
    int iv = inv(m[rk][c]);
    for (int i = 0; i < R; i++) if (i != rk && m[i][c] % p){
      int f = m[i][c] * iv % p;
      for (int j = 0; j < C; j++) m[i][j] = ((m[i][j] - f * m[rk][j]) % p + p) % p;
    }
    rk++;
  }
  return rk;
}
static void flat(int r[3]){
  int m[16][16];
  for (int i = 0; i < na; i++) for (int j = 0; j < nb; j++) for (int k = 0; k < nc; k++) m[i][j * nc + k] = T[i][j][k];
  r[0] = rankm(m, na, nb * nc);
  for (int i = 0; i < na; i++) for (int j = 0; j < nb; j++) for (int k = 0; k < nc; k++) m[j][i * nc + k] = T[i][j][k];
  r[1] = rankm(m, nb, na * nc);
  for (int i = 0; i < na; i++) for (int j = 0; j < nb; j++) for (int k = 0; k < nc; k++) m[k][i * nb + j] = T[i][j][k];
  r[2] = rankm(m, nc, na * nb);
}
static int nproj(int n, int out[][4]){ /* projective representatives: first nonzero coordinate 1 */
  int cnt = 0, tot = 1; for (int i = 0; i < n; i++) tot *= p;
  for (int v = 1; v < tot; v++){
    int d[4], w = v, first = -1;
    for (int i = 0; i < n; i++){ d[i] = w % p; w /= p; if (first < 0 && d[i]) first = i; }
    if (d[first] != 1) continue;
    for (int i = 0; i < n; i++) out[cnt][i] = d[i];
    cnt++;
  }
  return cnt;
}
static int PX[200][4], PC[200][4], NX, NC, NBV, BV[400][4];
static int Mv[200][200][4]; /* Mv[x][c] = T(x) c in F_p^{nb} */
static int exists_b(const int *one, const int *z1, const int *z2, const int *z3){
  for (int b = 1; b < NBV; b++){
    int s1 = 0, s2 = 0, s3 = 0, s4 = 0;
    for (int j = 0; j < nb; j++){ s1 += BV[b][j] * one[j]; s2 += BV[b][j] * z1[j]; s3 += BV[b][j] * z2[j]; s4 += BV[b][j] * z3[j]; }
    if (s1 % p == 1 && s2 % p == 0 && s3 % p == 0 && s4 % p == 0) return 1;
  }
  return 0;
}
static int truth(void){
  for (int x = 0; x < NX; x++) for (int c = 0; c < NC; c++) for (int j = 0; j < nb; j++){
    int s = 0; for (int i = 0; i < na; i++) for (int k = 0; k < nc; k++) s += PX[x][i] * T[i][j][k] * PC[c][k];
    Mv[x][c][j] = s % p;
  }
  for (int x = 0; x < NX; x++) for (int c1 = 0; c1 < NC; c1++){
    const int *P1 = Mv[x][c1];
    int nz = 0; for (int j = 0; j < nb; j++) nz |= P1[j]; if (!nz) continue;
    for (int c2 = 0; c2 < NC; c2++){ if (c2 == c1) continue;
      const int *V = Mv[x][c2];
      for (int y = 0; y < NX; y++){ if (y == x) continue;
        const int *R = Mv[y][c1], *Q = Mv[y][c2];
        int nq = 0; for (int j = 0; j < nb; j++) nq |= Q[j]; if (!nq) continue;
        if (exists_b(P1, V, R, Q) && exists_b(Q, P1, V, R)) return 1;
      }
    }
  }
  return 0;
}
static int qr(int a){ a = ((a % p) + p) % p; if (!a) return 0; for (int s = 1; s < p; s++) if (s * s % p == a) return 1; return -1; }
int main(int argc, char **argv){
  if (argc < 6){ fprintf(stderr, "usage: p na nb nc N [seed]\n"); return 2; }
  p = atoi(argv[1]); na = atoi(argv[2]); nb = atoi(argv[3]); nc = atoi(argv[4]);
  long long N = atoll(argv[5]); if (argc > 6) rs ^= (unsigned long long)atoll(argv[6]) * 0x9E3779B97F4A7C15ULL;
  NX = nproj(na, PX); NC = nproj(nc, PC);
  NBV = 1; for (int j = 0; j < nb; j++) NBV *= p;
  for (int b = 0; b < NBV; b++){ int w = b; for (int j = 0; j < nb; j++){ BV[b][j] = w % p; w /= p; } }
  int ne = na * nb * nc; long long tot = 1; for (int i = 0; i < ne; i++) tot *= p;
  long long cnt[3][2] = {{0}}; /* class: 0 = some rank <= 1 (predict no), 1 = all >= 2 and some >= 3 (predict yes), 2 = ranks (2,2,2) */
  long long sq[3][2] = {{0}};  /* format 2x2x2 only, class 2: Det class (0 zero, 1 square, 2 nonsquare) x truth */
  long long shown = 0;
  long long total = N ? N : tot;
  for (long long it = 0; it < total; it++){
    long long code = N ? (long long)(rnd() % (unsigned long long)tot) : it;
    for (int i = 0; i < na; i++) for (int j = 0; j < nb; j++) for (int k = 0; k < nc; k++){ T[i][j][k] = code % p; code /= p; }
    int r[3]; flat(r);
    int cls = (r[0] <= 1 || r[1] <= 1 || r[2] <= 1) ? 0 : (r[0] >= 3 || r[1] >= 3 || r[2] >= 3) ? 1 : 2;
    int t = truth();
    cnt[cls][t]++;
    if (cls == 2 && na == 2 && nb == 2 && nc == 2 && p > 2){
      int A = T[0][0][0] * T[0][1][1] - T[0][0][1] * T[0][1][0];
      int C = T[1][0][0] * T[1][1][1] - T[1][0][1] * T[1][1][0];
      int B = T[0][0][0] * T[1][1][1] + T[0][1][1] * T[1][0][0] - T[0][0][1] * T[1][1][0] - T[0][1][0] * T[1][0][1];
      int d = qr(B * B - 4 * A * C); sq[d == 0 ? 0 : d == 1 ? 1 : 2][t]++;
    }
    if (((cls == 0 && t) || (cls == 1 && !t)) && shown < 6){
      shown++; printf("  deviation from the R238 criterion: ranks (%d,%d,%d) truth %d, slices:", r[0], r[1], r[2], t);
      for (int i = 0; i < na; i++){ printf(" ["); for (int j = 0; j < nb; j++){ for (int k = 0; k < nc; k++) printf("%d", T[i][j][k]); if (j < nb - 1) printf("|"); } printf("]"); }
      printf("\n");
    }
  }
  printf("F_%d, format %d x %d x %d, %s %lld tensors\n", p, na, nb, nc, N ? "random" : "all", total);
  printf("  some flattening rank <= 1 : Q>=2 %lld, Q<=1 %lld   (criterion: all Q<=1)\n", cnt[0][1], cnt[0][0]);
  printf("  all >= 2 and some >= 3    : Q>=2 %lld, Q<=1 %lld   (criterion over infinite F: all Q>=2)\n", cnt[1][1], cnt[1][0]);
  printf("  flattening ranks (2,2,2)  : Q>=2 %lld, Q<=1 %lld\n", cnt[2][1], cnt[2][0]);
  if (na == 2 && nb == 2 && nc == 2 && p > 2)
    printf("  2x2x2, ranks (2,2,2): Det = 0: Q>=2 %lld / Q<=1 %lld; Det square: %lld / %lld; Det nonsquare: %lld / %lld\n",
           sq[0][1], sq[0][0], sq[1][1], sq[1][0], sq[2][1], sq[2][0]);
  return 0;
}
