# How often is nu_ind (= Q on the data of rounds 627-628) strictly below the slice rank tau
# (antichain supports: sr = slice covering number, Sawin-Tao)? If often, every known upper bound
# (sr, GR, Q~-type functionals) fails to certify Q there.
import random, itertools
exec(open('r627_tight.py').read().split('rng=random.Random')[0])
def tau3(H):
    for k in range(0,10):
        for C in itertools.combinations(sorted({(f,e[f]) for e in H for f in range(3)}),k):
            S=set(C)
            if all(any((f,e[f]) in S for f in range(3)) for e in H): return k
cnt={}; tot=0
for seed,n,tr in [(1,4,40),(2,5,25),(11,5,66),(12,4,111)]:
    rng=random.Random(seed)
    for t in range(tr):
        A=sorted(rng.sample(range(3*n),n)); B=sorted(rng.sample(range(3*n),n)); K=rng.randrange(2*n,6*n)
        Cv=sorted({K-a-b for a in A for b in B if 0<=K-a-b<3*n})
        if len(Cv)>n: Cv=sorted(rng.sample(Cv,n))
        H=[(A.index(a),B.index(b),Cv.index(K-a-b)) for a in A for b in B if (K-a-b) in Cv]
        H=[e for e in H if rng.random()<0.7]
        if len(H)<2: continue
        k=(nuind(H),nu3(H),tau3(H)); cnt[k]=cnt.get(k,0)+1; tot+=1
print("total",tot)
for k in sorted(cnt): print("nu_ind,nu,tau =",k,":",cnt[k])
print("cases nu_ind < tau:",sum(v for k,v in cnt.items() if k[0]<k[2]))
