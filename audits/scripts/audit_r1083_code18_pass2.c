/* Second AI audit, pass 2 of proofs/MATMUL_333_F2_CLAUDE.md (round 1083), run 315.
   Independent search (simulated annealing, no LP / IP solver) for a multiset of r nonzero functionals a_l on
   M_3(F_2) with  #{l : a_l(X) = 1} >= 3 rank(X)  for every nonzero X  (the "plain code bound" r_code).
   A functional is M -> parity(M & X) on 9-bit masks.  Prints a certificate when found; the certificate is
   re-verified from scratch before printing.
   Usage: prog r seconds [seed]     Build: gcc -O2 -o audit_r1083_code18_pass2 audit_r1083_code18_pass2.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
static int rk3(int x){
  int r[3] = { x & 7, (x >> 3) & 7, (x >> 6) & 7 }, rk = 0;
  for (int b = 0; b < 3; b++){
    int piv = -1; for (int i = rk; i < 3; i++) if ((r[i] >> b) & 1){ piv = i; break; }
    if (piv < 0) continue;
    int t = r[rk]; r[rk] = r[piv]; r[piv] = t;
    for (int i = 0; i < 3; i++) if (i != rk && ((r[i] >> b) & 1)) r[i] ^= r[rk];
    rk++;
  }
  return rk;
}
static unsigned long long rs = 0x2545F4914F6CDD1DULL;
static unsigned long long rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
int main(int argc, char **argv){
  int r = atoi(argv[1]); double secs = atof(argv[2]); if (argc > 3) rs ^= (unsigned long long)atoll(argv[3]) * 0x9E3779B97F4A7C15ULL;
  int need[512], wt[512], M[64], dist[4] = {0};
  for (int x = 1; x < 512; x++){ need[x] = 3 * rk3(x); dist[rk3(x)]++; }
  printf("rank distribution of the 511 nonzero X: %d %d %d\n", dist[1], dist[2], dist[3]);
  clock_t t0 = clock(); long long it = 0; int best = 1 << 30;
  while ((double)(clock() - t0) / CLOCKS_PER_SEC < secs){
    for (int l = 0; l < r; l++) M[l] = 1 + rnd() % 511;
    for (int x = 1; x < 512; x++){ wt[x] = 0; for (int l = 0; l < r; l++) wt[x] += __builtin_parity(M[l] & x); }
    int cost = 0; for (int x = 1; x < 512; x++) if (wt[x] < need[x]) cost += need[x] - wt[x];
    double Tm = 1.5;
    for (long long step = 0; step < 400000 && cost > 0; step++, it++){
      int l = rnd() % r, nm = 1 + rnd() % 511, om = M[l]; if (nm == om) continue;
      int nc = 0;
      for (int x = 1; x < 512; x++){ int w = wt[x] - __builtin_parity(om & x) + __builtin_parity(nm & x); if (w < need[x]) nc += need[x] - w; }
      if (nc <= cost || (double)(rnd() % 1000000) / 1e6 < exp((cost - nc) / Tm)){
        for (int x = 1; x < 512; x++) wt[x] += __builtin_parity(nm & x) - __builtin_parity(om & x);
        M[l] = nm; cost = nc;
      }
      Tm = 0.15 + 1.35 * (1.0 - (double)step / 400000);
    }
    if (cost < best) best = cost;
    if (cost == 0){
      int ok = 1, tight[4] = {0}, minw[4] = {99, 99, 99, 99};
      for (int x = 1; x < 512; x++){ int w = 0; for (int l = 0; l < r; l++) w += __builtin_parity(M[l] & x);
        int k = rk3(x); if (w < 3 * k) ok = 0; if (w == 3 * k) tight[k]++; if (w < minw[k]) minw[k] = w; }
      printf("r = %d: FEASIBLE (re-verified: %s) after %lld moves; functionals (9-bit masks):", r, ok ? "yes" : "NO", it);
      for (int l = 0; l < r; l++) printf(" %d", M[l]);
      printf("\n  min weight by rank 1,2,3: %d %d %d; X with weight exactly 3 rank(X): %d %d %d\n", minw[1], minw[2], minw[3], tight[1], tight[2], tight[3]);
      return 0;
    }
  }
  printf("r = %d: no feasible point found in %.0f s (%lld moves, best total deficit %d): no information\n", r, secs, it, best);
  return 0;
}
