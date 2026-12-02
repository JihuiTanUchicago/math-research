import itertools, random
exec(open('r598_cex.py').read().split('H=[(0,0,0)')[0])
def mfree(S):
    best=0
    for f in range(4):
        others=[g for g in range(4) if g!=f]
        for k in range(len(S),0,-1):
            if any(all(len({e[g] for e in M})==k for g in others) for M in itertools.combinations(S,k)): break
        best = k if f==0 else min(best,k)
    return best
rng=random.Random(11); viol=0; cnt=0
for t in range(25):
    S=sorted({tuple(rng.randrange(2) for _ in range(4)) for _ in range(rng.randint(2,8))})
    m=mfree(S)
    if m>=2: continue
    cnt+=1; r=Qge([2,2,2,2],S,m+1,3)[0]; viol+= (str(r)=='sat')
print(f"R119 over F3 on {cnt} random 2x2x2x2 supports with m<2: violations {viol}")
