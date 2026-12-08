# Round 1461: fraction of graphs (alternating GF(2) matrices) admitting a complete no-fill pivot sequence (class NF), N <= 6.
import itertools, sys
sys.path.insert(0,'experiments/s41')
from r1461_pivot import adj_from, schur, sub_rank
from functools import lru_cache
def key(a): return tuple(a)
@lru_cache(maxsize=None)
def nf(a):
    a=list(a); N=len(a)
    if all(x==0 for x in a): return True
    for u in range(N):
        for v in range(u+1,N):
            if a[u]>>v&1:
                b,fill=schur(a,u,v)
                rest=[i for i in range(N) if i not in (u,v)]
                same=all(((b[s]>>t)&1)==((a[rest[s]]>>rest[t])&1) for s in range(len(rest)) for t in range(len(rest)))
                if same and nf(tuple(b)): return True
    return False
for N in range(2,7):
    pairs=list(itertools.combinations(range(N),2)); tot=0; good=0
    for code in range(1,1<<len(pairs)):
        a=adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]); tot+=1; good+=nf(tuple(a))
    print(f"N={N}: {good}/{tot} labelled nonempty graphs admit a complete no-fill pivot sequence ({good/tot:.3f})")
