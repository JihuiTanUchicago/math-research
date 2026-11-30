# r405.py (round 390): single orbit product with P' = m0 + m0' and P = m1 + m2 (all cross monomials), Tr(P P') = 0.
# Graph criterion: edges {[t m0],[t m0']} and {[t m1],[t m2]} (a zero term makes the other grounded); row covered iff its
# component contains a grounded class.  m0 up to translation and scaling; all m0', m1 < m2.
# Validity: the XOR of the quartic classes [m m'] (m in P, m' in P', no shared variable) is empty.
import sys,time
p,lam=int(sys.argv[1]),int(sys.argv[2])
exec(open('r398.py').read().split("hist={}; t0=time.time(); best=(0,None)")[0].replace("p,lam=int(sys.argv[1]),int(sys.argv[2])",""))
def q(m,mm): return None if set(m)&set(mm) else canon(m+mm)
rowc=[canon((0,p+a,2*p+a)) for a in range(p)]
def rows(pairs):
    parent={}
    def find(x):
        while parent.setdefault(x,x)!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    ground=set()
    for (a,b) in pairs:
        for t in range(n):
            ca=None if t in a else canon((t,)+a); cb=None if t in b else canon((t,)+b)
            if ca is not None and cb is not None:
                if ca!=cb:
                    ra,rb=find(ca),find(cb)
                    if ra!=rb: parent[ra]=rb
            elif ca is not None: ground.add(ca)
            elif cb is not None: ground.add(cb)
    g={find(x) for x in ground}
    return [a for a in range(p) if find(rowc[a]) in g]
hist={}; best=(0,None); t0=time.time(); cnt=0
for m0 in reps:
    for m0b in cross:
        if m0b==m0: continue
        groups={}
        for m in cross:
            s=set()
            for mm in (m0,m0b):
                k=q(m,mm)
                if k is not None: s^={k}
            groups.setdefault(frozenset(s),[]).append(m)
        for L in groups.values():
            for i in range(len(L)):
                for j in range(i+1,len(L)):
                    r=rows(((m0,m0b),(L[i],L[j]))); cnt+=1
                    hist[len(r)]=hist.get(len(r),0)+1
                    if len(r)>best[0]: best=(len(r),(m0,m0b,L[i],L[j],r))
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda m:nm(m[0])+nm(m[1])
b=best[1]
print('p',p,'lambda',lam,'configurations',cnt,'rows histogram',dict(sorted(hist.items())),"| best P' =",fm(b[0]),'+',fm(b[1]),'P =',fm(b[2]),'+',fm(b[3]),'rows',b[4],'| %.0fs'%(time.time()-t0),flush=True)
