/* Auditor check of the DATA block of proofs/DIRECT_SUM_2C5.md, section 4.
   Independent method: T = T_C5 as a symmetric trilinear form t on the dual
   space F2^10 (t(a,a,b) = 0). For a subspace L of V, T mod L is the
   restriction of t to W = L^perp, and ess(T mod L) = dim W - dim rad(t|W).
   We enumerate all subspaces W of dimension 9,8,7 (ess distribution for
   dim L = 1,2,3) and 6,5 (killers of dim 4,5: t|W = 0), in RREF.
   Variables: bits 0..4 = x_e, e = (i, i+1 mod 5); bits 5..9 = u_i.
   Output: counts on stdout; file argv[1] gets the lines
   "<dim L> <ess> <basis of W as integers>" for ess = 0 or 3.
   Build: gcc -O2 -o audit_2c5_data audit_2c5_data.c */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define N 10
static int k; static int piv[N]; static unsigned row[N]; static unsigned fm[N];
static long hist[N+1]; static long total; static FILE *out;
static inline int tri(unsigned a, unsigned b, unsigned c){
  int s = 0;
  for (int e = 0; e < 5; e++){
    int v = 5 + e, w = 5 + (e + 1) % 5;
    int a0=(a>>e)&1,a1=(a>>v)&1,a2=(a>>w)&1,b0=(b>>e)&1,b1=(b>>v)&1,b2=(b>>w)&1,c0=(c>>e)&1,c1=(c>>v)&1,c2=(c>>w)&1;
    s ^= (a0&((b1&c2)^(b2&c1))) ^ (a1&((b0&c2)^(b2&c0))) ^ (a2&((b0&c1)^(b1&c0)));
  }
  return s;
}
static void visit(void){
  total++;
  uint64_t m[N]; memset(m, 0, sizeof m);
  int idx[N][N]; int p = 0;
  for (int i = 0; i < k; i++) for (int j = i+1; j < k; j++) idx[i][j] = p++;
  int any = 0;
  for (int i = 0; i < k; i++) for (int j = i+1; j < k; j++) for (int l = j+1; l < k; l++)
    if (tri(row[i], row[j], row[l])){
      any = 1; if (k <= 6) goto done;
      m[i] |= 1ULL << idx[j][l]; m[j] |= 1ULL << idx[i][l]; m[l] |= 1ULL << idx[i][j];
    }
done:;
  int rk = 0;
  if (any && k <= 6) rk = 1; /* only killer test for dim W <= 6 */
  else if (any){
    for (int i = 0; i < k; i++){
      if (!m[i]) continue;
      uint64_t low = m[i] & -m[i]; rk++;
      for (int j = i+1; j < k; j++) if (m[j] & low) m[j] ^= m[i];
    }
  }
  hist[rk]++;
  if (rk == 0 || (k >= 7 && rk == 3)){
    fprintf(out, "%d %d", N - k, rk);
    for (int i = 0; i < k; i++) fprintf(out, " %u", row[i]);
    fprintf(out, "\n");
  }
}
static void fill(int i){
  if (i == k){ visit(); return; }
  unsigned s = 0;
  for (;;){ row[i] = (1u << piv[i]) | s; fill(i+1); if (s == fm[i]) break; s = (s - fm[i]) & fm[i]; }
}
static void choose(int i, int start){
  if (i == k){
    unsigned pm = 0; for (int j = 0; j < k; j++) pm |= 1u << piv[j];
    for (int j = 0; j < k; j++) fm[j] = (~pm) & ((1u << N) - 1) & ~((1u << (piv[j]+1)) - 1);
    fill(0); return;
  }
  for (int c = start; c < N; c++){ piv[i] = c; choose(i+1, c+1); }
}
int main(int argc, char **argv){
  out = fopen(argc > 1 ? argv[1] : "/dev/null", "w");
  for (k = 9; k >= 5; k--){
    memset(hist, 0, sizeof hist); total = 0; choose(0, 0);
    printf("dim L = %d: %ld subspaces;", N - k, total);
    if (k >= 7){ printf(" ess histogram:"); for (int r = 0; r <= N; r++) if (hist[r]) printf(" %d:%ld", r, hist[r]); }
    else printf(" killers: %ld", hist[0]);
    printf("\n"); fflush(stdout);
  }
  fclose(out); return 0;
}
