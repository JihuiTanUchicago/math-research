# char 2: search tensors (F2 coefficients) with nu(supp)=1 and Q_F2 >= 2, sizes 2x2x2 and 3x3x3 (random)
import itertools, random
exec(open('r572_subrank.py').read().split('tests = {')[0])
exec(open('r598_qnu.py').read().split('rng=random.Random')[0].split("exec(")[0])
def nu3(H):
    for k in range(len(H),0,-1):
        for M in itertools.combinations(H,k):
            if all(len({e[i] for e in M})==k for i in range(3)): return k
    return 0
cells=list(itertools.product(range(2),repeat=3)); bad=0; tot=0
for mask in range(1,256):
    H=[c for j,c in enumerate(cells) if mask>>j&1]
    v=nu3(H)
    if v<2:
        tot+=1
        if subrank_ge([2,2,2],H,2): bad+=1; print("F2 counterexample 2x2x2:",H)
print(f"2x2x2 over F2: {tot} supports with nu=1, counterexamples {bad}")
rng=random.Random(7); bad=0; tot=0
for t in range(400):
    H=sorted({tuple(rng.randrange(3) for _ in range(3)) for _ in range(rng.randint(3,12))})
    v=nu3(H)
    if v<3:
        tot+=1
        if subrank_ge([3]*3,H,v+1): bad+=1; print("F2 counterexample 3x3x3:",H,"nu",v)
print(f"3x3x3 over F2: {tot} random supports with nu<3, counterexamples {bad}")
