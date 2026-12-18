/* Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md, LB05 at t = 1, dim W = 6
   (the item left by pass 1).  Q = zT, z = variable 7, T a cubic in variables 1..6.
   gamma_2(T) in Lambda^6 W is one bit: the parity of the number of complementary
   pairs of monomials of T.  The exact decider sigma_le1 of
   audit_item23_pass2b_nmin.c (run 274) is reused unchanged.
   Build (in audits/scripts): gcc -O2 -o t1 audit_lb_phase_b_pass2_t1.c ; run ./t1 */
#define main nmin_main
#include "audit_item23_pass2b_nmin.c"
#undef main
int main(void){
  setup(7);
  int cub[20], nc = 0;
  for (int m = 0; m < 64; m++) if (__builtin_popcount(m) == 3) cub[nc++] = m;
  int N = 3000, g1 = 0, g1prod = 0, g0 = 0, g0prod = 0, kd;
  for (int s = 0; s < N; s++){
    unsigned T = rnd() & 0xfffff; u128 Q = 0; int par = 0;
    for (int i = 0; i < 20; i++) if (T >> i & 1){
      Q |= (u128)1 << id4[cub[i] | 64];
      for (int j = i + 1; j < 20; j++) if ((T >> j & 1) && (cub[i] ^ cub[j]) == 63) par ^= 1;
    }
    int r = sigma_le1(Q, &kd);
    if (par){ g1++; g1prod += r; } else { g0++; g0prod += r; }
  }
  printf("random cubics T in 6 variables, Q = zT (n = 7):\n");
  printf("  gamma_2(T) != 0: %d, of which a single product: %d (Theorem M at t = 1 predicts 0)\n", g1, g1prod);
  printf("  gamma_2(T) == 0: %d, of which a single product: %d (no prediction; converse not claimed)\n", g0, g0prod);
  return g1prod != 0;
}
