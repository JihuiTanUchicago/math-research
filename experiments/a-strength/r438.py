# r438.py: independent check of a k-product configuration: rows whose T_a lies in the span (dense GF(2) elimination
# over explicit cubic monomial orbit sums, no shared code with r399/r436) and the joint validity condition.
import sys
p,lam=int(sys.argv[1]),int(sys.argv[2]); spec=sys.argv[3]
G={'y':0,'z':1,'w':2}; sh=(1,1,lam)
def var(s): return G[s[0]]*p+int(s[1:])%p
def shift(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
def orbit_sum(mon):
    out=set()
    for j in range(p):
        m=frozenset(shift(v,j) for v in mon)
        if len(m)==len(mon): out^={m}
    return out
prods=[]
for part in spec.split(';'):
    a,b=part.split('|'); Pp=[tuple(var(t) for t in m.split('*')) for m in a.split('+')]; P=[tuple(var(t) for t in m.split('*')) for m in b.split('+')]
    prods.append((Pp,P))
# validity: sum_i Tr(P_i P'_i) as a set of quartic monomials
val=set()
for Pp,P in prods:
    for m in P:
        for mm in Pp:
            if set(m)&set(mm): continue
            val^=orbit_sum(m+mm)
print('joint validity (Tr sum empty):',not val)
gens=[]
for Pp,P in prods:
    for Q in (Pp,P):
        for t in range(3*p):
            v=set()
            for m in Q:
                if t in m: continue
                v^=orbit_sum((t,)+m)
            if v: gens.append(v)
idx={}
def tob(S):
    x=0
    for m in S:
        if m not in idx: idx[m]=len(idx)
        x|=1<<idx[m]
    return x
B={}
def reduce(x):
    while x:
        h=x.bit_length()-1
        if h in B: x^=B[h]
        else: return x
    return 0
for g in gens:
    x=reduce(tob(g))
    if x: B[x.bit_length()-1]=x
rows=[a for a in range(p) if reduce(tob(orbit_sum((0,p+a,2*p+a))))==0]
print('rows',rows)
