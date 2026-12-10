"""Round 1791 (R831): the reduced equations E_k (2 <= k <= m - 1) of a minimal dependent window with predecessor q = sum over K of p_i inside its span.
T = J + {m} (0 and m in T), K subset of {0..m-1} with q not 0 and not a single p_i. For 2 <= k <= m - 1 the products give
  ([k in T] + [k+1 in T]) p_k + [k-1 in T] p_(k-1) + X_k = 0,
where X_k = B(p_0, p_k) lies in span(p_0, q) and span(p_k, p_(k-1)), hence X_k = 0 unless K minus {0} lies in {k-1, k}, and then X_k is 0 or the
restriction of q to {k-1, k}. The program enumerates all (T, K, choices of X_k) for m = 4 to 12 and lists the solutions; the hand proof (R831) shows the
only solution for m >= 5 is T = {0, m-1, m}, K = {0, m-2}.
Usage: python3 r1791_ek.py mmax"""
import sys
import itertools

mmax = int(sys.argv[1])
for m in range(4, mmax + 1):
    sols = []
    for Tm in range(1 << (m - 1)):          # T intersect {1..m-1}
        T = {0, m} | {i + 1 for i in range(m - 1) if (Tm >> i) & 1}
        if len(T) < 3:                       # J = T minus {m} needs at least 2 elements
            continue
        for K in range(1, 1 << m):
            Ks = {i for i in range(m) if (K >> i) & 1}
            if len(Ks) < 2:
                continue
            Kp = Ks - {0}
            ks = [k for k in range(2, m) if Kp <= {k - 1, k}]
            ok_any = False
            for xs in itertools.product((0, 1), repeat=len(ks)):
                x = dict(zip(ks, xs))
                ok = True
                for k in range(2, m):
                    xk = x.get(k, 0)
                    ck = ((k in T) + (k + 1 in T) + (xk and k in Ks)) % 2
                    ck1 = ((k - 1 in T) + (xk and (k - 1) in Ks)) % 2
                    if ck or ck1:
                        ok = False; break
                if ok:
                    ok_any = True; break
            if ok_any:
                sols.append((sorted(T), sorted(Ks)))
    print("m=%d: solutions of E_2..E_(m-1): %s" % (m, sols))
