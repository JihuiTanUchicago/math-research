# Round 62 (2): for every 4-dim Lsp = L3 + <z> (L3 a 3-dim killer of T_{C5}), compute the
# forced quadrics C_i (T = sum b_i C_i modulo Lambda^2(Lsp)) and test whether some
# NONDEGENERATE omega = sum w_ij beta_i^beta_j satisfies sum w_ij C_i C_j = 0 in Lambda^4(V/Lsp).
import json, itertools, time
N=10
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
T={(1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges)}
def mul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0:
                x=m|q
                if x in out: out.discard(x)
                else: out.add(x)
    return out
def rref(vs):
    piv={}
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    return piv
def forced(basis):
    piv=rref(basis)             # pivot -> vector (pivot bit set, other pivots cleared)
    ps=sorted(piv)
    pm=0
    for p in ps: pm|=1<<p
    # substitute e_p -> B_p + f_p  (B_p reuses index p)
    out=set()
    for m in T:
        poly={m&~pm}
        for p in ps:
            if (m>>p)&1: poly=mul(poly,{1<<p}|{1<<i for i in range(N) if (piv[p]>>i)&1 and i!=p})
        out^=poly
    assert all(m&pm for m in out), 'not a killer'
    C=[]
    for p in ps:
        C.append({m^(1<<p) for m in out if (m&pm)==(1<<p)})
    return C
kill=json.load(open('r62_killers.json'))['killers']
seen=set(); bad=[]; t0=time.time(); stats={}
for k in kill:
    L3=rref(k); span3=set()
    b3=list(L3.values())
    for c in range(8):
        v=0
        for i in range(3):
            if (c>>i)&1: v^=b3[i]
        span3.add(v)
    for z in range(1,1<<N):
        if z in span3: continue
        key=tuple(sorted(rref(b3+[z]).values()))
        if key in seen: continue
        seen.add(key)
        C=forced(list(key))
        prods={}
        for i,j in itertools.combinations(range(4),2): prods[(i,j)]=mul(C[i],C[j])
        nd=0; kerdim=0
        for w in range(1,64):
            idx=[p for n,p in enumerate(itertools.combinations(range(4),2)) if (w>>n)&1]
            tot=set()
            for p in idx: tot^=prods[p]
            if not tot:
                kerdim+=1
                bits={p:1 for p in idx}
                pf=(bits.get((0,1),0)&bits.get((2,3),0))^(bits.get((0,2),0)&bits.get((1,3),0))^(bits.get((0,3),0)&bits.get((1,2),0))
                if pf: nd+=1
        stats[kerdim]=stats.get(kerdim,0)+1
        if nd: bad.append((key,nd))
print('4-dim Lsp tested',len(seen),'time %.0fs'%(time.time()-t0))
print('number of nonzero kernel elements -> count of Lsp:',dict(sorted(stats.items())))
print('Lsp with a NONDEGENERATE omega in the kernel:',len(bad))
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def show(v): return '+'.join(names[i] for i in range(N) if (v>>i)&1)
for key,nd in bad[:6]: print('   <',', '.join(show(x) for x in key),'> nondegenerate omegas:',nd)
json.dump([list(k) for k,_ in bad],open('r62_bad.json','w'))
