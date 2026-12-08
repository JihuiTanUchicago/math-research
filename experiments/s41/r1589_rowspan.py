"""Round 1589: R631 check.  With the row configuration of row a fixed (G_L[a,.], h2, h3, h4 on a x D1),
V_a[c,d] = G_R[c,d] Q[c,d] and row c of Q equals sum over b, j of h_j(bc) eta_(b,j)^(c), where
eta_(b,j)^(c)(d) = sum_(k != j) h_k(b,d) nu_(b,jk)^(c)(d),
nu_(b,jk)^(c)(d) = G_L[a,b] sum_(d2) G_R[c,d2] G_R[d2,d] y[b,d2] h_l(a,d2), {j,k,l} = {2,3,4}.
Exact check against the direct formula of R629/R630 (m = 3, 4)."""
import itertools, random
rng = random.Random(1589)
bad = 0; n = 0
for _ in range(10):
    m = rng.choice([3, 4]); B = range(m); C = range(m); D1 = range(m); D2 = range(m)
    GL = [rng.random() < 0.6 for b in B]
    y = [[rng.random() < 0.5 for _ in D1] for b in B]
    GCD1 = [[rng.random() < 0.6 for _ in D1] for c in C]
    GD1D2 = [[rng.random() < 0.6 for _ in D2] for d2 in D1]
    ha = {i: [rng.random() < 0.5 for _ in D1] for i in (2, 3, 4)}
    hbc = {i: [[rng.random() < 0.5 for _ in C] for b in B] for i in (2, 3, 4)}
    hbd = {i: [[rng.random() < 0.5 for _ in D2] for b in B] for i in (2, 3, 4)}
    for c in C:
        for d in D2:
            direct = 0
            for b in B:
                if not GL[b]: continue
                for d2 in D1:
                    if y[b][d2] and GCD1[c][d2] and GD1D2[d2][d]:
                        s = 0
                        for sg in itertools.permutations((2, 3, 4)):
                            s ^= ha[sg[0]][d2] & hbc[sg[1]][b][c] & hbd[sg[2]][b][d]
                        direct ^= s
            via = 0
            for b in B:
                for j in (2, 3, 4):
                    if not hbc[j][b][c]: continue
                    eta = 0
                    for k in (2, 3, 4):
                        if k == j: continue
                        l = ({2, 3, 4} - {j, k}).pop()
                        nu = GL[b] & (sum(GCD1[c][d2] & GD1D2[d2][d] & y[b][d2] & ha[l][d2] for d2 in D1) & 1)
                        eta ^= hbd[k][b][d] & nu
                    via ^= eta
            n += 1
            if direct != via: bad += 1
print('R631 row-span identity: %d entries, failures %d' % (n, bad))
