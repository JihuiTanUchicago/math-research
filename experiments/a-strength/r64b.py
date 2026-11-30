# Round 64 (b): EXACT exclusion test for the dependent case, modulo L3.
# Four linear forms (l1,m1,l2,m2) spanning a 3-dim killer L3, quadrics (B1,A1,B2,A2).
# Modulo L3 the quadrics are c + kappa*F (c forced, kappa the linear dependency, F a free
# quadric on V/L3), and A1 B1 + A2 B2 = 0 becomes  F * G = c1 c2 + c3 c4  with
# G = kappa2 c1 + kappa1 c2 + kappa4 c3 + kappa3 c4  : a linear system in F.
import json, itertools, time
exec(open('r62b.py').read().split("kill=json.load")[0])     # N, T, mul, rref, forced
kill=json.load(open('r62_killers.json'))['killers']
def add(P,Q): return set(P)^set(Q)
t0=time.time(); tested=0; solvable=[]
for k in kill:
    piv=rref(k); ps=sorted(piv); R=[piv[p] for p in ps]       # RREF basis r_1..r_3 (ordered by pivot)
    C=forced(R)                                               # C_k for r_k, polys on non-pivot variables
    free=[i for i in range(N) if i not in ps]
    qmons=[(1<<i)|(1<<j) for i,j in itertools.combinations(free,2)]
    # all 4-tuples of coordinate vectors in F2^3 spanning F2^3
    for tup in itertools.product(range(8),repeat=4):
        rows=[[(t>>k)&1 for k in range(3)] for t in tup]       # P (4x3)
        # rank 3?
        vs=list(tup); b=[]
        for v in vs:
            for y in b: v=min(v,v^y)
            if v: b.append(v)
        if len(b)<3: continue
        # kappa: nonzero vector in F2^4 with sum_j kappa_j * tup_j = 0
        kap=None
        for c in range(1,16):
            s=0
            for j in range(4):
                if (c>>j)&1: s^=tup[j]
            if s==0: kap=[(c>>j)&1 for j in range(4)]; break
        # particular X (4x3): choose 3 independent forms, invert
        for trip in itertools.combinations(range(4),3):
            vv=[tup[j] for j in trip]
            if len({0,vv[0],vv[1],vv[2],vv[0]^vv[1],vv[0]^vv[2],vv[1]^vv[2],vv[0]^vv[1]^vv[2]})==8: break
        # express each basis vector e_k (1<<k) as combination of vv -> quad_j for j in trip
        quad=[set(),set(),set(),set()]
        for kk in range(3):
            for c in range(1,8):
                s=0
                for a_ in range(3):
                    if (c>>a_)&1: s^=vv[a_]
                if s==(1<<kk):
                    for a_ in range(3):
                        if (c>>a_)&1: quad[trip[a_]]=add(quad[trip[a_]],C[kk])
                    break
        b1,a1,b2,a2=quad                                      # order (l1,m1,l2,m2) -> (B1,A1,B2,A2)
        target=add(mul(b1,a1),mul(b2,a2))
        G=set()
        if kap[1]: G=add(G,b1)
        if kap[0]: G=add(G,a1)
        if kap[3]: G=add(G,b2)
        if kap[2]: G=add(G,a2)
        # solve F*G = target
        idx={}
        def vec(P):
            v=0
            for m in P:
                if m not in idx: idx[m]=len(idx)
                v^=1<<idx[m]
            return v
        pv={}
        for q in qmons:
            v=vec(mul(G,{q}))
            while v:
                h=v.bit_length()-1
                if h in pv: v^=pv[h]
                else: pv[h]=v; break
        t=vec(target); ok=True
        while t:
            h=t.bit_length()-1
            if h not in pv: ok=False; break
            t^=pv[h]
        tested+=1
        if ok: solvable.append((k,tup))
print('dependent configurations tested',tested,'time %.0fs'%(time.time()-t0))
print('configurations passing the mod-L3 test:',len(solvable))
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def show(v): return '+'.join(names[i] for i in range(N) if (v>>i)&1)
for k,tup in solvable[:8]:
    piv=rref(k); R=[piv[p] for p in sorted(piv)]
    def form(t):
        v=0
        for kk in range(3):
            if (t>>kk)&1: v^=R[kk]
        return show(v) or '0'
    print('   (l1,m1,l2,m2) =',tuple(form(t) for t in tup))
json.dump([[k,list(t)] for k,t in solvable],open('r64_dep_pass.json','w'))
