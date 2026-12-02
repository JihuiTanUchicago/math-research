# Is Q(S) <= nu(supp S) for 3-tensors (subrank vs matching number of support)? F2, 0/1 coefficients.
import itertools, random, sys, time
exec(open('r572_subrank.py').read().split('tests = {')[0])
def nu3(H):
    for k in range(len(H),0,-1):
        for M in itertools.combinations(H,k):
            if all(len({e[i] for e in M})==k for i in range(3)): return k
    return 0
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); viol=0
for t in range(int(sys.argv[3])):
    H=sorted({tuple(rng.randrange(n) for _ in range(3)) for _ in range(rng.randint(n,3*n))})
    v=nu3(H); t0=time.time(); big=subrank_ge([n]*3,H,v+1) if v<n else False
    viol+=big; print(f"|H|={len(H)} nu={v} Q_F2>{v}? {big} [{time.time()-t0:.0f}s]",flush=True)
print("violations",viol)
