# Round 1435: vertex-local detectors (every gate is a function of the edges inside a fixed vertex set).
# For the tree of K, the only gates whose errors can be on at Y are the first discarded unions (T1, T2 inside K);
# their null-side error requires E(T1) cup E(T2) inside X, so E_K[sum q_g] = sum over first discarded unions of
# p^|E(T1) cup E(T2)| (exact). Positive plucking errors: every gate has at most one term, so no plucking: 0.
import itertools, sys
sys.path.insert(0,'experiments/s41')
from r1423_nearexact import structure
def first_discarded(root,L2):
    out=[]
    def walk(node):
        if node[0]=='leaf': return frozenset(node[1])
        us=[walk(c) for c in node[1]]
        if any(u is None for u in us): return None
        U=frozenset().union(*us)
        if len(U)>L2:
            out.append(us); return None
        return U
    walk(root); return out
def esize(us):
    E=set()
    for u in us: E|=set(itertools.combinations(sorted(u),2))
    return len(E)
print("detector k L2 #first-discarded min|E(H)| E_K[sum q_g] at p = 0.43, 0.34, 0.24, 0.14")
for mode in ('chain','balanced','drop3'):
    for k,L2s in [(5,(3,4)),(6,(3,4,5)),(8,(4,6)),(10,(5,8))]:
        if mode=='drop3' and k>8: continue
        for L2 in L2s:
            fd=first_discarded(structure(tuple(range(k)),mode),L2)
            es=[esize(us) for us in fd]
            vals=[sum(p**e for e in es) for p in (0.43,0.34,0.24,0.14)]
            print(mode,k,L2,len(fd),min(es),' '.join(f'{v:.2e}' for v in vals))
