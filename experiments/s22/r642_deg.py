# Tight (constant-sum) supports filtered by maximum coordinate-value degree; compare Q_F2 with nu_ind.
import random, itertools, sys, time
from collections import Counter
exec(open('r627_tight.py').read().split('rng=random.Random')[0])
rng=random.Random(int(sys.argv[1])); stats={}; ex=[]; t0=time.time()
while time.time()-t0<float(sys.argv[2]):
    n=rng.randint(4,6)
    A=sorted(rng.sample(range(4*n),n)); B=sorted(rng.sample(range(4*n),n)); K=rng.randrange(2*n,8*n)
    Cv=sorted({K-a-b for a in A for b in B})
    H=[(A.index(a),B.index(b),Cv.index(K-a-b)) for a in A for b in B]
    H=rng.sample(H,min(len(H),rng.randint(4,int(sys.argv[4]) if len(sys.argv)>4 else 9)))
    deg=max(max(Counter(e[f] for e in H).values()) for f in range(3))
    if deg>int(sys.argv[3]) if len(sys.argv)>3 else deg>3: continue
    # relabel
    maps=[{v:i for i,v in enumerate(sorted({e[f] for e in H}))} for f in range(3)]
    H=[tuple(maps[f][e[f]] for f in range(3)) for e in H]; dims=[len(m) for m in maps]
    vi=nuind(H); v=nu3(H); Q=vi
    while Q<v and subrank_ge(dims,H,Q+1): Q+=1
    k=(deg,Q==vi); stats[k]=stats.get(k,0)+1
    print('case',len(H),dims,'deg',deg,'nu_ind',vi,'Q',Q,'nu',v,flush=True)
    if Q>vi and len(ex)<3: ex.append((H,vi,Q))
print("(max degree, Q==nu_ind):",dict(sorted(stats.items())))
print("examples Q>nu_ind:",ex)
