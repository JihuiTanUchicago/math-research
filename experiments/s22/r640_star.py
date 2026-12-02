# For random 0/1 supports in small formats: if nu_ind <= 1, is the support inside a slice or a 'star'
# (a point (a0,b0,c0) such that every cell agrees with it in at least two coordinates)? Split by tight / not tight.
import random, itertools, sys, numpy as np
exec(open('r627_tight.py').read().split('rng=random.Random')[0])
src=open('r635_selfcheck.py').read(); exec('def tight'+src.split('def tight')[1].split('def antichain_proj')[0])
def slice_or_star(H,dims):
    for f in range(3):
        if len({e[f] for e in H})==1: return 'slice'
    for c in itertools.product(*[range(d) for d in dims]):
        if all(sum(e[f]==c[f] for f in range(3))>=2 for e in H): return 'star'
    return None
rng=random.Random(int(sys.argv[1])); stats={}; ex=[]
for t in range(int(sys.argv[2])):
    dims=[rng.randint(2,4) for _ in range(3)]
    cells=list(itertools.product(*[range(d) for d in dims]))
    H=sorted(rng.sample(cells,rng.randint(2,min(7,len(cells)))))
    if nuind(H)>1: continue
    k=(tight(H), slice_or_star(H,dims) is not None); stats[k]=stats.get(k,0)+1
    if k==(True,False) and len(ex)<5: ex.append(H)
print("(tight, in slice or star) among nu_ind<=1:",stats)
print("tight counterexamples:",ex)
# Validation of R135 on tight supports: Q_F2 >= 2 iff nu_ind >= 2.
if len(sys.argv)>3:
    rng=random.Random(7); agree=tot=0
    while tot<300:
        dims=[rng.randint(2,4) for _ in range(3)]
        cells=list(itertools.product(*[range(d) for d in dims]))
        H=sorted(rng.sample(cells,rng.randint(2,min(6,len(cells)))))
        if not tight(H): continue
        tot+=1; agree+= (subrank_ge(dims,H,2)==(nuind(H)>=2))
    print(f"R135 check on tight supports: Q>=2 iff nu_ind>=2 in {agree}/{tot}")
