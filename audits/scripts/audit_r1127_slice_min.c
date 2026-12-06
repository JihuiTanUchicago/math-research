/* Auditor (run 63 numbering: run 62, second file): exact minimum circuit size of all 16-bit truth tables on 4
   variables by exhaustive enumeration of circuits (no SAT solver): general {AND2, OR2, NOT} with every gate counted,
   up to G gates, and monotone {AND2, OR2} up to M gates.  Pruning: in a minimum circuit all wires compute pairwise
   different functions (also different from the inputs); nothing else is assumed.
   gcc -O2 -o slice_min audit_r1127_slice_min.c ; ./slice_min 6 7                                              */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned char best[2][65536];
static unsigned short w[16];
static int maxg, mono;
static void rec(int nw, int g) {           /* nw wires, g gates used so far */
    int i, j, k, last = (g + 1 == maxg);
    for (i = 0; i < nw; i++) for (j = i; j < nw; j++) for (k = 0; k < 3; k++) {
        unsigned short t;
        if (k == 2) { if (mono || j != i) continue; t = (unsigned short)~w[i]; }
        else { if (j == i) continue; t = k ? (w[i] | w[j]) : (w[i] & w[j]); }
        if (best[mono][t] > g + 1) best[mono][t] = (unsigned char)(g + 1);
        if (last) continue;
        { int d = 0, q; for (q = 0; q < nw; q++) if (w[q] == t) { d = 1; break; } if (d) continue; }
        w[nw] = t; rec(nw + 1, g + 1);
    }
}
int main(int argc, char **argv) {
    int G = atoi(argv[1]), M = atoi(argv[2]), x, v, cls = 0, tot[2] = {0, 0}, mx[2] = {0, 0}, gap = 0;
    unsigned short in[4] = {0xAAAA, 0xCCCC, 0xF0F0, 0xFF00};
    memset(best, 99, sizeof best);
    for (mono = 0; mono < 2; mono++) {
        for (v = 0; v < 4; v++) { w[v] = in[v]; best[mono][in[v]] = 0; }
        maxg = mono ? M : G; rec(4, 0);
    }
    /* 2-slice functions on 4 variables: 0 on weight < 2, 1 on weight > 2, free on the 6 inputs of weight 2 */
    {
        int w2[6], n2 = 0, s, seen[64]; memset(seen, 0, sizeof seen);
        unsigned short hi = 0;
        for (x = 0; x < 16; x++) { int c = __builtin_popcount(x); if (c == 2) w2[n2++] = x; if (c > 2) hi |= 1 << x; }
        for (s = 0; s < 64; s++) {
            if (seen[s]) continue;
            /* orbit under the 24 permutations of the variables */
            int p[4], a, b, c, d;
            for (a = 0; a < 4; a++) for (b = 0; b < 4; b++) for (c = 0; c < 4; c++) for (d = 0; d < 4; d++) {
                if (a == b || a == c || a == d || b == c || b == d || c == d) continue;
                p[0] = a; p[1] = b; p[2] = c; p[3] = d;
                int s2 = 0, i2, bit;
                for (i2 = 0; i2 < 6; i2++) if (s >> i2 & 1) {
                    int y = 0; for (bit = 0; bit < 4; bit++) if (w2[i2] >> bit & 1) y |= 1 << p[bit];
                    int q; for (q = 0; q < 6; q++) if (w2[q] == y) s2 |= 1 << q;
                }
                seen[s2] = 1;
            }
            unsigned short t = hi; int i2; for (i2 = 0; i2 < 6; i2++) if (s >> i2 & 1) t |= 1 << w2[i2];
            cls++;
            printf("class %2d  weight-2 minterms %d  table %04x  L = %s%d  L_mon = %s%d\n", cls, __builtin_popcount(s), t,
                   best[0][t] == 99 ? "> " : "", best[0][t] == 99 ? G : best[0][t],
                   best[1][t] == 99 ? "> " : "", best[1][t] == 99 ? M : best[1][t]);
            if (best[0][t] != 99) { tot[0] += best[0][t]; if (best[0][t] > mx[0]) mx[0] = best[0][t]; }
            if (best[1][t] != 99) { tot[1] += best[1][t]; if (best[1][t] > mx[1]) mx[1] = best[1][t]; }
            if (best[0][t] != 99 && best[1][t] != 99 && best[1][t] - best[0][t] > gap) gap = best[1][t] - best[0][t];
        }
    }
    printf("classes %d  sum L (found) %d  sum L_mon (found) %d  max %d %d  max gap among found %d\n", cls, tot[0], tot[1], mx[0], mx[1], gap);
    { int c[2] = {0, 0}; for (x = 0; x < 65536; x++) { if (best[0][x] != 99) c[0]++; if (best[1][x] != 99) c[1]++; }
      printf("functions reached: general (<= %d gates) %d of 65536; monotone (<= %d gates) %d\n", G, c[0], M, c[1]); }
    return 0;
}
