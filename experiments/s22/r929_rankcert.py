# Round 929: can the forest rank bound (rank S(Phi) = matching number of the forest on supp Phi) refute Q >= d - 1 on
# acyclic tight two-cell supports with nu_ind = d - 2? A restriction to <r>, r = d - 1, needs, for every set S of groups,
# a vector of U vanishing on S with >= r - |S| nonzero diagonal entries, hence nu_match(F minus cells of S) >= r - |S|.
# If this Hall-type condition holds, the rank bound alone cannot refute Q >= r.
import sys, itertools, random, time
from collections import Counter
sys.path.insert(0,'review866')
from pat import support, linear_ok, connected, has_pim, tight
import r663_claw as R
d=int(sys.argv[1]); rng=random.Random(int(sys.argv[2])); LIM=float(sys.argv[3]); T0=time.time(); st=Counter(); seen=set()
def acyclic(cells):
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: x=par[x]
        return x
    for c in cells:
        a,b=f(('b',c[1])),f(('c',c[2]))
        if a==b: return False
        par[a]=b
    return True
def match(cells):
    # bipartite matching on (b,c)
    adj={}
    for c in cells: adj.setdefault(c[1],[]).append(c[2])
    mt={}
    def aug(u,vis):
        for v in adj.get(u,[]):
            if v in vis: continue
            vis.add(v)
            if v not in mt or aug(mt[v],vis): mt[v]=u; return True
        return False
    return sum(aug(u,set()) for u in adj)
def rmatch(n):
    idx=list(range(n)); rng.shuffle(idx); k=rng.randint(n//2-1,n//2)
    return [tuple(sorted((idx[2*i],idx[2*i+1]))) for i in range(k)]
while time.time()-T0<LIM:
    cells=support(d,rmatch(2*d),rmatch(2*d)); key=tuple(sorted(cells))
    if key in seen: continue
    seen.add(key)
    if not linear_ok(cells) or not connected(cells) or not acyclic(cells) or has_pim(cells,d): continue
    H,dims=R.relabel(cells); nu=R.nuind(H)
    if nu!=d-2 or not tight(cells): continue
    r=d-1
    ok=all(match([x for x in H if x[0] not in S])>=r-k for k in range(0,r+1) for S in itertools.combinations(range(d),k))
    st[('Hall-type rank condition for r = d-1 holds',ok)]+=1
print('d',d,'time',round(time.time()-T0)); [print(v,k) for k,v in sorted(st.items(),key=str)]
