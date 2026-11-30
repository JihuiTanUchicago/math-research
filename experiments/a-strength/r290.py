import sys,json,time,itertools,collections
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
def rkk(vs):
    b={}; r=0
    for x in vs:
        while x:
            h=x.bit_length()-1
            if h in b: x^=b[h]
            else: b[h]=x; r+=1; break
    return r
t0=time.time(); found=set(); seen=set()
def rref(basis):
    b=[]; 
    for x in sorted(span(list(basis)),reverse=True):
        pass
    return frozenset(span(list(basis)))
for K in rd('r242_C5_k4.txt'):
    S=[z for z in span(list(K)) if z]
    for a,b,c in itertools.combinations(S,3):
        if a^b==c: continue
        H=frozenset(span([a,b,c]))
        if len(H)!=8 or H in seen: continue
        seen.add(H); T=conv(T0,n,[a,b,c]); F=[t>>3 for t in T if not t&7]
        if not F: continue
        monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
        if rkk([enc({t&~(1<<w) for t in F if t>>w&1}) for w in range(7)])==3: found.add(H)
L3={frozenset(span(list(k))) for k in rd('r283_ess3.txt')}
print('3-dim subspaces with 3 essential variables found as hyperplanes of dim-4 killers (python route):',len(found),'| ess3 list:',len(L3),'| equal sets:',found==L3,'| t=%.0f'%(time.time()-t0))
