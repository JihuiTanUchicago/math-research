import random, itertools, time, sys, collections, json
n=7; tri=[sum(1<<i for i in c) for c in itertools.combinations(range(n),3)]
def rank_alt(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def sig(w):
    # coefficient table
    co=[[0]*n for _ in range(n)]   # co[i][a] = mask of b with {i,a,b} in w
    for m in w:
        i,a,b=[k for k in range(n) if (m>>k)&1]
        for (p,q,r_) in ((i,a,b),(a,i,b),(b,i,a)):
            co[p][q]^=1<<r_; co[p][r_]^=1<<q
    cnt=[0,0,0,0]
    for v in range(1,128):
        rows=[0]*n
        for i in range(n):
            if (v>>i)&1:
                for a in range(n): rows[a]^=co[i][a]
        cnt[rank_alt(rows)//2]+=1
    return tuple(cnt)
rng=random.Random(103); bins={}; freq=collections.Counter()
def add(w,src):
    s=sig(w)
    if s not in bins: bins[s]=[]
    if len(bins[s])<3 and w not in bins[s]: bins[s].append(w)
    if src=='rand': freq[s]+=1
# structured: sums of up to 4 monomials (sampled), sparse randoms
for k in (1,2,3,4):
    for c in (itertools.combinations(tri,k) if k<=2 else (rng.sample(tri,k) for _ in range(3000))):
        add(frozenset(c),'struct')
for dens in (0.15,0.3):
    for _ in range(1500): add(frozenset(m for m in tri if rng.random()<dens),'sparse')
N=4000
for _ in range(N): add(frozenset(m for m in tri if rng.random()<0.5),'rand')
print('bins found:',len(bins))
out=[]
for s in sorted(bins):
    est=freq[s]/N*2**35
    print(s,'random freq %d/%d'%(freq[s],N),'est orbit size %.3g'%est,' rep:',sorted(bins[s][0])[:8],flush=True)
    out.append(dict(sig=s,freq=freq[s],reps=[sorted(w) for w in bins[s]]))
json.dump(out,open('r103_bins.json','w'))
