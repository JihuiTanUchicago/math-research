# Order-3 exploration: for TIGHT 0/1 supports (sub-supports of {a+b+c=K} restricted to random subsets),
# compare Q_F2 with nu (3D matching) and nu_ind (induced = free diagonal). Is Q = nu on tight supports?
import itertools, random, sys, time
exec(open('r572_subrank.py').read().split('tests = {')[0])
def nu3(H):
    for k in range(len(H),0,-1):
        for M in itertools.combinations(H,k):
            if all(len({e[i] for e in M})==k for i in range(3)): return k
    return 0
def nuind(H):
    S=set(H)
    for k in range(len(H),0,-1):
        for M in itertools.combinations(H,k):
            if all(len({e[i] for e in M})==k for i in range(3)):
                P=[{e[i] for e in M} for i in range(3)]
                if all(not(x[0] in P[0] and x[1] in P[1] and x[2] in P[2]) or x in M for x in S): return k
    return 0
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); trials=int(sys.argv[3]); stats={}
for t in range(trials):
    A=sorted(rng.sample(range(3*n),n)); B=sorted(rng.sample(range(3*n),n)); K=rng.randrange(2*n,6*n)
    Cv=sorted({K-a-b for a in A for b in B if 0<=K-a-b<3*n})
    if len(Cv)>n: Cv=sorted(rng.sample(Cv,n))
    H=[(A.index(a),B.index(b),Cv.index(K-a-b)) for a in A for b in B if (K-a-b) in Cv]
    H=[e for e in H if rng.random()<0.7]
    if len(H)<2: continue
    v=nu3(H); vi=nuind(H); dims=[n,n,max(1,len(Cv))]
    t0=time.time()
    Q=vi
    while Q<v and subrank_ge(dims,H,Q+1): Q+=1
    above = subrank_ge(dims,H,v+1) if v<min(dims) else False
    key=(Q==v, above); stats[key]=stats.get(key,0)+1
    print(f"|H|={len(H)} nu_ind={vi} Q={Q}{'+' if above else ''} nu={v} [{time.time()-t0:.0f}s]",flush=True)
print("stats (Q==nu, Q>nu):",stats)
