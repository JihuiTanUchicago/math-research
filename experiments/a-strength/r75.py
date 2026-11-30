# Round 75: killer-level analysis of 3-term decompositions of a(T_C5 + x u v).
# Case B (x,u,v independent mod K): K = <x+al,u+be,v+ga> + K1, K1 in V1, dim K1 <= 3,
# and T1 = al*be*ga mod K1 (nonzero decomposable).  Enumerate all such K1.
import json, itertools
N=10
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
T=set((1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges))
def mul_lin(poly,form):
    out=set(); f=form
    while f:
        b=f&-f; f^=b
        for m in poly:
            if not m&b:
                x=m|b
                if x in out: out.discard(x)
                else: out.add(x)
    return out
def subst(poly,p,form):
    pb=1<<p; out=set()
    for m in poly:
        if m&pb:
            if form:
                for x in mul_lin({m^pb},form): out ^= {x}
        else: out ^= {m}
    return out
def echelon(vs):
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
def modK(poly,K):
    piv=echelon(K); P=set(poly)
    for h,v in piv.items(): P=subst(P,h,v^(1<<h))
    return P,[i for i in range(N) if i not in piv]
def ann_dim(P,free):
    # dim of {l in span(free) : l*P = 0}
    cols=[]
    for i in free:
        cols.append(mul_lin(P,1<<i))
    monos=sorted(set().union(*cols)) if cols else []
    idx={m:j for j,m in enumerate(monos)}
    rows=[sum(1<<idx[m] for m in c) for c in cols]
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return len(free)-r
k3=json.load(open('r62_killers.json'))['killers']
k4=json.load(open('r68_state.json'))['killers4']
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return S
# dim 2 K1 inside 3-dim killers
seen=set(); good2=[]
for els in k3:
    S=set(els)|{0}
    for a,b in itertools.combinations(sorted(els),2):
        key=tuple(sorted({a,b,a^b}))
        if key in seen: continue
        seen.add(key)
        P,free=modK(T,[a,b])
        if P and ann_dim(P,free)==3: good2.append(key)
print('dim-2 K1 with T1 mod K1 nonzero decomposable:',len(good2),'of',len(seen))
seen=set(); good3=[]; zero=0
for B in k4:
    S=sorted(span(B)-{0})
    for a,b,c in itertools.combinations(S,3):
        if a^b==c: continue
        key=tuple(sorted(span([a,b,c])-{0}))
        if key in seen: continue
        seen.add(key)
        P,free=modK(T,[a,b,c])
        if not P: zero+=1; continue
        if ann_dim(P,free)==3: good3.append(key)
print('dim-3 K1 inside 4-dim killers:',len(seen),' already killers:',zero,' nonzero decomposable:',len(good3))
json.dump({'good2':good2,'good3':good3},open('r75_partial.json','w'))
# sanity: every good3 should lie in a 4-dim killer by construction; show one
if good3:
    K=good3[0]; P,free=modK(T,list(K)); print('example K1',K,'T mod K1 =',sorted(P))
if good2:
    K=good2[0]; P,free=modK(T,list(K)); print('example K1(dim2)',K,'T mod K1 =',sorted(P))
