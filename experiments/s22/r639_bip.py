# Order-3 tensors from bipartite graphs B: cells (u, v, w(uv)), w(uv) = (a_u + b_v) mod p (tight support).
# Compare Q over F2 with: nu(B), graph induced matching number im(B), and nu_ind of the tensor support.
import itertools, random, sys, time
exec(open('r627_tight.py').read().split('rng=random.Random')[0])
def im(E):
    for k in range(len(E),0,-1):
        for M in itertools.combinations(E,k):
            L={e[0] for e in M}; R={e[1] for e in M}
            if len(L)==k and len(R)==k and all(not(e[0] in L and e[1] in R) or e in M for e in E): return k
    return 0
rng=random.Random(int(sys.argv[1])); stats={}
for t in range(int(sys.argv[2])):
    nl=nr=rng.randint(3,5); p=rng.randint(3,6)
    a=[rng.randrange(p) for _ in range(nl)]; b=[rng.randrange(p) for _ in range(nr)]
    E=[(u,v) for u in range(nl) for v in range(nr) if rng.random()<0.45]
    if len(E)<2: continue
    H=[(u,v,(a[u]+b[v])%p) for (u,v) in E]
    vi=nuind(H); v=nu3(H); g=im(E); dims=[nl,nr,p]
    Q=vi
    while Q<v and subrank_ge(dims,H,Q+1): Q+=1
    key=(Q==vi, Q==g); stats[key]=stats.get(key,0)+1
    print(f"|E|={len(E)} p={p} im(B)={g} nu_ind={vi} Q={Q} nu={v}",flush=True)
print("stats (Q==nu_ind, Q==im):",stats)
