# Round 1258: counterexample to C1257 as stated (F181).
# D = OR_{w not in U0} AND_{u in U0} x_{uw} ("some vertex adjacent to all of U0"), U = U0, |U0| = m.
# Pr[D(W) = 0] = (1 - p'^m)^(n - m).  On {D fails}, every w with at least one missing pair to U0 is a cheap choice (new = {w}),
# so the weight is a * #{w : term T_w incomplete} = a (n - m) on {D fails}. Ratio weight-expectation / Pr[fail] = a (n - m) ~ kappa.
import mpmath as mp
mp.mp.dps = 30
for pp in [0.5, 0.25]:
    for e in [6, 9, 12]:
        n = mp.mpf(10)**e; kappa = 3*mp.log(n)
        for c in [1.5, 2.0]:
            m = int(mp.ceil(c*mp.log(n)/mp.log(1/mp.mpf(pp))))
            pf = (1 - mp.mpf(pp)**m)**(n - m)
            ratio = kappa/n*(n - m)
            print(f"p'={pp} n=1e{e} |U0|={m}: Pr[D fails]={mp.nstr(pf,6)}, E[1_fail * weight]/Pr[fail]={mp.nstr(ratio,5)} (kappa={mp.nstr(kappa,4)}); "
                  f"true cost of the repair U0+{{w}}: n a^(m+1)={mp.nstr(n*(kappa/n)**(m+1),3)}", flush=True)
