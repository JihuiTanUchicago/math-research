"""Round 542b: minUnsat = 2 instance (two disjoint complete 8-clause blocks) for the labelled gadget."""
exec(open('r542_label.py').read().split('\nrng = random')[0])
cl = [[s1 * a, s2 * b, s3 * c] for (a, b, c) in ((1, 2, 3), (4, 5, 6)) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
new3, two, n = bom(cl, 6); E, N, part, c3 = build3(new3, two, n); lab, K = label(E, N, part, c3)
print(check(E, N, part, lab, K), flush=True)
mu = min_unsat(new3 + two, n); v = lo_vc([tuple(e) for e in E], N, 9 * n)
print(f'm={len(cl)} n={n} minUnsat={mu} VC-9n={v-9*n} bounds {mu/3} .. {mu}')
