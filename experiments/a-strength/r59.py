import itertools, time, sys
exec(open('r58.py').read().split("# sanity")[0])
C5=[(0,1),(1,2),(2,3),(3,4),(4,0)]
targets=[1<<cidx[(1<<a)|(1<<i)|(1<<j)] for i,j in C5]
def table(l):
    tab=[]
    for bits in range(1<<10):
        A={quad[k] for k in range(10) if (bits>>k)&1}
        for i in range(5):
            if (l>>i)&1: A^={(1<<a)|(1<<i)}
        g=gens(A)
        # reduced basis as dict for fast merge
        tab.append(g)
    return tab
# enumerate 2-dim subspaces L of F2^5 (as pairs of forms) and also (l,0)
subs=set()
for l1 in range(1,32):
    for l2 in range(l1+1,32):
        subs.add(frozenset([l1,l2,l1^l2]))
pairs=[tuple(sorted(s))[:2] for s in subs]+[(l,0) for l in range(1,32)]
tabs={}
t0=time.time(); done=0; tested=0; found=None
for (l1,l2) in pairs[94:]:
    if time.time()-t0>275: break
    for l in (l1,l2):
        if l not in tabs: tabs[l]=table(l)
    T1,T2=tabs[l1],tabs[l2]
    for b1 in range(1<<10):
        g1=T1[b1]
        # pre-eliminate g1
        piv={}
        for r in g1:
            while r:
                h=r.bit_length()-1
                if h in piv: r^=piv[h]
                else: piv[h]=r; break
        # quick necessary test: targets reduced mod piv must be coverable by 6 more vectors
        for b2 in range(1<<10):
            p=dict(piv)
            for r in T2[b2]:
                while r:
                    h=r.bit_length()-1
                    if h in p: r^=p[h]
                    else: p[h]=r; break
            ok=True
            for t in targets:
                while t:
                    h=t.bit_length()-1
                    if h not in p: ok=False; break
                    t^=p[h]
                if not ok: break
            tested+=1
            if ok: found=(l1,l2,b1,b2); break
        if found: break
    done+=1
    if found: break
print('subspace cases finished',done,'of',len(pairs),'; pairs of quadrics tested',tested,'; time %.0fs'%(time.time()-t0))
print('FOUND' if found else 'no decomposition found in the part covered', found if found else '')
if found:
    l1,l2,b1,b2=found; print('A1 =',show(b1,l1)); print('A2 =',show(b2,l2))
