"""SO5 control: planted rank-5 decompositions (as r510_control); the (P, pi) for which fixed-form SAT finds a decomposition must pass SO5;
also report how many FO5-surviving (P, pi) SO5 excludes."""
import random, itertools
import r488
from r488 import rref, mul_lin
from r510_rank5 import fo5, hyperplanes, sat5, N
from r511_so5 import so5_passes
r488.N = N
rng = random.Random(4); rq = lambda: {(1 << a) | (1 << b) for a, b in itertools.combinations(range(N), 2) if rng.random() < 0.15}
true_pass = true_tot = excl = tot = 0
for t in range(3):
    while True:
        F = [rng.randrange(1, 1 << N) for _ in range(5)]
        if len(rref(F)) == 5: break
    m1, l2, m2, l3, m3 = F; R1, R2, X = rq(), rq(), rq()
    T = mul_lin(R1, m1) ^ mul_lin(R2 ^ X, l2) ^ mul_lin(R1, m2) ^ mul_lin(R1, l3) ^ mul_lin(X, m3)
    K = sorted(rref(F)); Ptrue = sorted(rref([l2, m2, l3, m3]))
    for P in hyperplanes(K):
        mm, good = fo5(T, K, P)
        for bits in good:
            tot += 1; p = so5_passes(T, mm, P, bits); excl += (p is False)
            if sorted(rref(P)) == Ptrue:
                if sat5(T, mm, P, bits, 10**5) == 'SAT': true_tot += 1; true_pass += (p is not False)
print(f'SO5 control: on the true hyperplane, {true_tot} (P, pi) with a SAT decomposition, SO5 passes {true_pass}; overall SO5 excluded {excl}/{tot} FO5 survivors')
