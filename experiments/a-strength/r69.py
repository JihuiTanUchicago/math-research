# Round 69: dependent case in normal form l1 = 0.
# RREF basis R_1..R_3 of a 3-dim killer, quadrics Q_j with sum R_j Q_j = T.
# A1 = alpha.Q (alpha in F2^3 nonzero), B2 = beta.Q, A2 = gamma.Q (alpha,beta,gamma a basis),
# B1 free:   A1 B1 + B2 A2 = 0.   Graded by r-degree; orders 0 and 1 tested exactly.
import json, itertools, time, sys
exec(open('r65.py').read().split("bad=json.load")[0])     # mul, rref, coords, pc, T0, N
kill=[tuple(sorted(rref(k).values())) for k in json.load(open('r62_killers.json'))['killers']]
def comb(vec,Qs):
    out=set()
    for j in range(3):
        if (vec>>j)&1: out^=Qs[j]
    return out
t0=time.time(); stats={'I0 unsolvable':0,'order1 excluded':0,'order1 SURVIVES':0,'large (not enumerated)':0}
surv=[]; large=[]; detail=[]
for L in kill:
    ps,pm,Tn=coords(list(L)); free=[i for i in range(N) if not (pm>>i)&1]
    C=[{m^(1<<p) for m in Tn if (m&pm)==(1<<p)} for p in ps]
    T2={m for m in Tn if pc(m&pm)==2}
    fq=[(1<<i)|(1<<j) for i,j in itertools.combinations(free,2)]          # 21 free quadric monomials
    rf=[(1<<ps[k])|(1<<f) for k in range(3) for f in free]                # 21 r*f monomials
    for alpha in range(1,8):
        # complete to a basis
        beta=next(b for b in range(1,8) if b not in (alpha,))
        gamma=next(g for g in range(1,8) if g not in (alpha,beta,alpha^beta))
        aC=comb(alpha,C); bC=comb(beta,C); gC=comb(gamma,C)
        target=mul(bC,gC)
        # I0: aC * B0 = target
        idx={}
        def vec(P,tag='q'):
            v=0
            for m in P:
                k=(tag,m)
                if k not in idx: idx[k]=len(idx)
                v^=1<<idx[k]
            return v
        pv={}; null=[]
        for n,q in enumerate(fq):
            v=vec(mul(aC,{q})); c=1<<n
            while v:
                h=v.bit_length()-1
                if h in pv: v^=pv[h][0]; c^=pv[h][1]
                else: pv[h]=(v,c); break
            if v==0: null.append(c)
        t=vec(target); part=0; ok=True
        while t:
            h=t.bit_length()-1
            if h not in pv: ok=False; break
            t^=pv[h][0]; part^=pv[h][1]
        if not ok: stats['I0 unsolvable']+=1; continue
        d0=len(null)
        if d0>14:
            stats['large (not enumerated)']+=1; large.append((list(L),alpha,d0)); continue
        # fixed columns (independent of B0)
        idx={}
        fixed=[]
        for j in range(3):
            for mono in rf:
                v=vec(mul({1<<ps[j]},{mono}),'c')
                q=set()
                if (beta>>j)&1: q^=mul(gC,{mono})
                if (gamma>>j)&1: q^=mul(bC,{mono})
                fixed.append((v^vec(q,'q'), mono if (alpha>>j)&1 else None))
        b1cols=[vec(mul(aC,{mono}),'q') for mono in rf]
        t2=vec(T2,'c')
        survives=False
        for it in range(1<<d0):
            s=part
            for b in range(d0):
                if (it>>b)&1: s^=null[b]
            B0={fq[n] for n in range(21) if (s>>n)&1}
            piv={}
            for v in b1cols:
                while v:
                    h=v.bit_length()-1
                    if h in piv: v^=piv[h]
                    else: piv[h]=v; break
            for v,mono in fixed:
                if mono is not None: v^=vec(mul(B0,{mono}),'q')
                while v:
                    h=v.bit_length()-1
                    if h in piv: v^=piv[h]
                    else: piv[h]=v; break
            t=t2; good=True
            while t:
                h=t.bit_length()-1
                if h not in piv: good=False; break
                t^=piv[h]
            if good: survives=True; surv.append((list(L),alpha,s)); break
        stats['order1 SURVIVES' if survives else 'order1 excluded']+=1
        detail.append((d0,survives))
print('classes (L3, alpha):',30*7,stats,'time %.0fs'%(time.time()-t0))
from collections import Counter
print('degree-0 solution dims among enumerated:',Counter(d for d,_ in detail))
print('large classes dims:',Counter(d for _,_,d in large))
json.dump({'surv':surv,'large':large},open('r69_out.json','w'))
