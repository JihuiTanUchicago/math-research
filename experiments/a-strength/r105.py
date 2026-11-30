import random, itertools, collections, json, time
exec(open('r103.py').read().split("rng=random.Random(103)")[0])      # n, tri, rank_alt, sig
exec(open('r87.py').read().split("class CNF")[0].split("def graph_tensor")[0])   # pmul
quad=[(1<<i)|(1<<j) for i in range(7) for j in range(i+1,7)]
def qrank(A):
    rows=[0]*7
    for m in A:
        i,j=[k for k in range(7) if (m>>k)&1]; rows[i]^=1<<j; rows[j]^=1<<i
    return rank_alt(rows)
rng=random.Random(105)
def rq(r):
    while True:
        A={m for m in quad if rng.random()<rng.choice([0.1,0.3,0.5])}
        if A and qrank(A)==r: return A
names={}
bins=json.load(open('r103_bins.json'))
tab=collections.defaultdict(collections.Counter); t0=time.time()
for ra,rb in ((2,2),(2,4),(2,6),(4,4),(4,6),(6,6)):
    for _ in range(1500):
        A,B=rq(ra),rq(rb); Q=pmul(A,B); w=frozenset(127^m for m in Q); tab[(ra,rb)][sig(w)]+=1
    print((ra,rb),dict(tab[(ra,rb)]),'%.0fs'%(time.time()-t0),flush=True)
reached=set()
for v in tab.values(): reached|=set(v)
nonprod={(0,0,63,64),(0,7,56,64),(1,0,126,0),(1,28,98,0)}
print('orbits reached by products:',sorted(reached)); print('non-product orbits reached (must be empty):',reached&nonprod)
allb={tuple(b['sig']) for b in bins}; print('product orbits never reached in the sample:',sorted(allb-reached-nonprod))
# invariants per orbit: number of linear forms l with l*Q = 0, dim of degree-2 annihilator
for b in bins:
    s=tuple(b['sig'])
    if not b['reps'][0]: continue
    Q={127^m for m in b['reps'][0]}
    lin0=sum(1 for l in range(1,128) if not pmul(Q,{1<<i for i in range(7) if (l>>i)&1}))
    cols=[pmul({q},Q) for q in quad]; mon=sorted(set().union(*cols)); ix={m:i for i,m in enumerate(mon)}
    rk=rank_alt([sum(1<<ix[m] for m in c) for c in cols])
    print(s,'NOT product' if s in nonprod else 'product    ','#linear annihilators',lin0,' dim Ann_2',21-rk)
