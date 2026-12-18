/* Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md, LB10.
   Perfect matchings of the code hypergraph {(a,b,a+b,a+2b)} over F_p =
   maps a -> b(a) with b, a+b, a+2b all bijective.  Counts N (all), N_0 (those
   containing the edge (0,0,0,0)), and the number fixed by the involution
   (a,b,c,d) -> (a,-c,-b,-d).  LB10 claims: N even, N_e = N/p even, no fixed one.
   Build: gcc -O2 -o lb10 audit_lb_phase_c_01_pass2.c ; run ./lb10          */
#include <stdio.h>
static int p, bsel[32]; static long long N, N0, Nfix;
static void rec(int a, unsigned ub, unsigned uc, unsigned ud){
  if (a == p){
    N++; if (bsel[0] == 0) N0++;
    /* image matching: edge (a,b) -> (a,-a-b); fixed iff every edge fixed or permuted: same a, so fixed */
    int fx = 1; for (int i = 0; i < p; i++) if ((2 * bsel[i] + i) % p) fx = 0;
    Nfix += fx; return;
  }
  for (int b = 0; b < p; b++){
    int c = (a + b) % p, d = (a + 2 * b) % p;
    if ((ub >> b & 1) || (uc >> c & 1) || (ud >> d & 1)) continue;
    bsel[a] = b; rec(a + 1, ub | 1u << b, uc | 1u << c, ud | 1u << d);
  }
}
int main(void){
  int ps[] = {3, 5, 7, 11, 13, 17};
  for (int i = 0; i < 6; i++){
    p = ps[i]; N = N0 = Nfix = 0; rec(0, 0, 0, 0);
    printf("p = %2d: N = %lld (%s), containing a fixed edge: %lld = N/p %s (%s), invariant under the involution: %lld\n",
           p, N, N % 2 ? "ODD" : "even", N0, N0 * p == N ? "yes" : "NO", N0 % 2 ? "ODD" : "even", Nfix);
  }
  return 0;
}
