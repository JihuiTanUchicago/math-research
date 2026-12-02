# For the r639 bipartite-sum supports: is Q > nu_ind correlated with non-tightness (wrap-around mod p)?
import random, sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('r627_tight.py').read().split('rng=random.Random')[0])
    exec(open('r635_selfcheck.py').read().split('def antichain_proj')[0].split('import r625_srasym as A')[0]+'\n'+'def tight'+open('r635_selfcheck.py').read().split('def tight')[1].split('def antichain_proj')[0])
res={}
for seed in (int(sys.argv[1]),):
    rng=random.Random(seed)
    for t in range(60):
        nl=nr=rng.randint(3,5); p=rng.randint(3,6)
        a=[rng.randrange(p) for _ in range(nl)]; b=[rng.randrange(p) for _ in range(nr)]
        E=[(u,v) for u in range(nl) for v in range(nr) if rng.random()<0.45]
        if len(E)<2: continue
        H=[(u,v,(a[u]+b[v])%p) for (u,v) in E]
        vi=nuind(H); v=nu3(H); dims=[nl,nr,p]; Q=vi
        while Q<v and subrank_ge(dims,H,Q+1): Q+=1
        k=(tight(H), Q>vi); res[k]=res.get(k,0)+1
print("(tight, Q>nu_ind):",res)
