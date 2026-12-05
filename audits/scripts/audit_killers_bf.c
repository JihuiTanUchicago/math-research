/* Auditor (run 53): brute-force list of ALL d-dimensional subspaces U of F_2^n (dual space) on which a
   squarefree cubic S vanishes as an alternating trilinear form.  The annihilator K = U^perp (dim n-d) is then
   a killer of S (S in the ideal (K)), and every killer arises this way.  Independent of experiments/s22/r488.py.
   usage: ./a.out n d m1 m2 ...   (monomials as bitmasks of 3 variables); prints one line per U: its rref basis. */
#include <stdio.h>
#include <stdlib.h>
static int n, d, nm; static unsigned mon[64]; static unsigned row[16]; static long cnt;
static int tri(unsigned a, unsigned b, unsigned c){
  int s = 0;
  for (int t = 0; t < nm; t++){
    int idx[3], k = 0; for (int i = 0; i < n; i++) if (mon[t] >> i & 1) idx[k++] = i;
    int a0=a>>idx[0]&1,a1=a>>idx[1]&1,a2=a>>idx[2]&1,b0=b>>idx[0]&1,b1=b>>idx[1]&1,b2=b>>idx[2]&1,
        c0=c>>idx[0]&1,c1=c>>idx[1]&1,c2=c>>idx[2]&1;
    s ^= (a0&b1&c2)^(a0&b2&c1)^(a1&b0&c2)^(a1&b2&c0)^(a2&b0&c1)^(a2&b1&c0);
  }
  return s;
}
static void rec(int k, int lastpiv, unsigned pivmask){
  if (k == d){ cnt++; for (int i = 0; i < d; i++) printf("%u ", row[i]); printf("\n"); return; }
  for (int p = lastpiv + 1; p <= n - (d - k); p++){
    unsigned freecols = ((1u << p) - 1) & ~pivmask; int f[16], nf = 0;
    for (int i = 0; i < p; i++) if (freecols >> i & 1) f[nf++] = i;
    for (unsigned c = 0; c < (1u << nf); c++){
      unsigned r = 1u << p; for (int i = 0; i < nf; i++) if (c >> i & 1) r |= 1u << f[i];
      int ok = 1;
      for (int i = 0; i < k && ok; i++) for (int j = i + 1; j < k && ok; j++) if (tri(row[i], row[j], r)) ok = 0;
      if (!ok) continue;
      row[k] = r; rec(k + 1, p, pivmask | 1u << p);
    }
  }
}
int main(int argc, char **argv){
  n = atoi(argv[1]); d = atoi(argv[2]); nm = argc - 3; for (int i = 0; i < nm; i++) mon[i] = atoi(argv[3 + i]);
  rec(0, -1, 0); fprintf(stderr, "n=%d d=%d isotropic subspaces: %ld\n", n, d, cnt); return 0;
}
