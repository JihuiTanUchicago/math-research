import sys,itertools,collections
src=open('r244.py').read().split("K3=[tuple")[0]; exec(src)
def insp(vecs,target):
    basis={}
    for v in vecs:
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; break
    v=target
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: return False
    return True
def fo2(T0,n,K):
    # all bases (fa,fb,fr) of K; test C_a C_b in C_r * quadrics mod (K). returns number of solvable (plane, r*) cases, total
    S=[x for x in span(list(K)) if x]; ok=0; tot=0; seen=set()
    free=[1<<i for i in range(3,n)]; quads=[x|y for x,y in itertools.combinations(free,2)]
    for fa,fb,fr in itertools.permutations(S,3):
        if fa^fb==fr or fa>fb: continue
        key=(frozenset((fa,fb,fa^fb)),fr)   # C_r depends on plane <fa,fb>; C_aC_b on fr and the plane? keep all (plane, fr) cases
        if key in seen: continue
        seen.add(key)
        C=forced(T0,n,[fa,fb,fr]); P=pm(C[0],C[1])
        monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
        gens=[enc(pm(C[2],{q})) for q in quads]; tot+=1
        if insp(gens,enc(P)): ok+=1
    return ok,tot
if __name__=='__main__':
    rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
    n=10; C5=[(i,(i+1)%5) for i in range(5)]
    T0={(1<<e)|(1<<(5+v))|(1<<(5+w)) for e,(v,w) in enumerate(C5)}
    # control: det_3
    K3=rd('r229_det3_killers.txt'); res=[fo2(det(0),9,k) for k in K3]
    print('control det_3: killers',len(res),'| solvable cases per killer',sorted(collections.Counter(r[0] for r in res).items()),'of',res[0][1])
    res=[fo2(T0,n,k) for k in rd('r242_C5_k3.txt')]
    print('C5 dim 3: killers',len(res),'| solvable cases per killer',sorted(collections.Counter(r[0] for r in res).items()),'of',res[0][1])
    res=[fo(forced(T0,n,list(k))) for k in rd('r242_C5_k4.txt')]
    print('C5 dim 4: killers',len(res),'| (solution dim, max rank) histogram',sorted(collections.Counter(res).items()))
