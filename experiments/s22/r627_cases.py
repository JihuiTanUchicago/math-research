import random, sys
exec(open('r627_tight.py').read().split('rng=random.Random')[0])
for seed,n,tr in [(1,4,40),(2,5,25)]:
    rng=random.Random(seed)
    for t in range(tr):
        A=sorted(rng.sample(range(3*n),n)); B=sorted(rng.sample(range(3*n),n)); K=rng.randrange(2*n,6*n)
        Cv=sorted({K-a-b for a in A for b in B if 0<=K-a-b<3*n})
        if len(Cv)>n: Cv=sorted(rng.sample(Cv,n))
        H=[(A.index(a),B.index(b),Cv.index(K-a-b)) for a in A for b in B if (K-a-b) in Cv]
        H=[e for e in H if rng.random()<0.7]
        if len(H)<2: continue
        v=nu3(H); vi=nuind(H)
        if vi<v:
            dims=[n,n,max(1,len(Cv))]; Q=vi
            while Q<v and subrank_ge(dims,H,Q+1): Q+=1
            print(seed,t,"nu",v,"nu_ind",vi,"Q",Q,"H",H)
