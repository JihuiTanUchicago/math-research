/* Auditor run 64: independent check (no SAT solver) of the n = 4 line of experiments/s37/r1140_out.txt:
   for every monotone function on 4 variables, minimum size over {AND2, OR2, NOT} (every gate counted, any number of
   NOT gates) equals the minimum monotone size.  Enumeration as in audit_r1127_slice_min.c (general up to 6 gates,
   monotone up to 7).  L_gen <= L_1 <= L_0, so L_gen = L_0 gives L_1 = L_0.
   gcc -O2 -o negsave4 audit_r1140_negsave4.c ; ./negsave4                                                     */
#include <stdio.h>
#include <string.h>
static unsigned char best[2][65536];
static unsigned short w[16];
static int maxg, mono;
static void rec(int nw, int g) {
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
int main(void) {
    unsigned short in[4] = {0xAAAA, 0xCCCC, 0xF0F0, 0xFF00};
    int v, t, nm = 0, bad = 0, undec = 0, mx = 0, hist[10] = {0};
    memset(best, 99, sizeof best);
    for (mono = 0; mono < 2; mono++) {
        for (v = 0; v < 4; v++) { w[v] = in[v]; best[mono][in[v]] = 0; }
        maxg = mono ? 7 : 6; rec(4, 0);
    }
    for (t = 0; t < 65536; t++) {
        int x, i, ok = 1;
        for (x = 0; x < 16 && ok; x++) if (t >> x & 1) for (i = 0; i < 4; i++) if (!(t >> (x | 1 << i) & 1)) ok = 0;
        if (!ok || t == 0 || t == 65535) continue;
        nm++;
        if (best[1][t] > 7) { undec++; continue; }
        if (best[1][t] > mx) mx = best[1][t];
        hist[best[1][t]]++;
        if (best[0][t] <= 6 && best[0][t] < best[1][t]) bad++;       /* a general circuit strictly smaller */
        /* if best[0][t] > 6 then L_gen >= 7 >= L_mon, equal */
    }
    printf("nonconstant monotone functions on 4 variables: %d; monotone size > 7: %d; max L_0 = %d; "
           "functions with L_gen < L_0: %d\nhistogram of L_0 (0..7):", nm, undec, mx, bad);
    for (v = 0; v <= 7; v++) printf(" %d", hist[v]);
    printf("\n");
    return 0;
}
