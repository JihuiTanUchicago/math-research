# Round 74: do killers of a disjoint union T1 + T2 always contain a killer of T1 inside V1
# and a killer of T2 inside V2?  Exhaustive for small cases, all killers of dim lambda, lambda+1.
import itertools, time
def subspaces(N,k):
    # all k-dim subspaces of F2^N as RREF bases (tuples of ints)
    out=[]
    def rec(pivs,rows,start):
        if len(rows)==k: out.append(tuple(rows)); return
        for p in range(start,N):
            # new row with pivot p (highest bit p), free bits below p except at earlier... build RREF by pivots descending
            pass
    # simple method: enumerate by spanning sets with canonical reduced form
    seen=set()
    def red(vs):
        piv={}
        for v in vs:
            while v:
                h=v.bit_length()-1
                if h in piv: v^=piv[h]
                else: piv[h]=v; break
        for h in sorted(piv):
            for g in piv:
                if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
        return tuple(sorted(piv.values()))
    level={()}
    for d in range(k):
        nxt=set()
        for B in level:
            for v in range(1,1<<N):
                R=red(list(B)+[v])
                if len(R)==d+1: nxt.add(R)
        level=nxt
    return sorted(level)
def mulp(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0:
                x=m|q
                if x in out: out.discard(x)
                else: out.add(x)
    return out
def kills(T,L,N):
    P=set(T)
    for v in L:
        P=mulp(P,{1<<i for i in range(N) if (v>>i)&1})
        if not P: return True
    return not P
def test(name,T1,V1,T2,V2,N,lam):
    T=set(T1)|set(T2); m1=sum(1<<i for i in V1); m2=sum(1<<i for i in V2)
    for k in (lam,lam+1):
        t0=time.time(); tot=0; dec=0; ex=None
        for L in subspaces(N,k):
            if not kills(T,L,N): continue
            tot+=1
            span=set()
            for c in range(1<<k):
                v=0
                for i in range(k):
                    if (c>>i)&1: v^=L[i]
                span.add(v)
            L1=[v for v in span if v and v&~m1==0]; L2=[v for v in span if v and v&~m2==0]
            # is L cap V1 a killer of T1 and L cap V2 a killer of T2 ?
            def red(vs):
                piv={}
                for v in vs:
                    while v:
                        h=v.bit_length()-1
                        if h in piv: v^=piv[h]
                        else: piv[h]=v; break
                return list(piv.values())
            ok=kills(T1,red(L1),N) and kills(T2,red(L2),N)
            dec+=ok
            if not ok and ex is None: ex=L
        print('%-10s dim %d: killers %5d, decomposable %5d'%(name,k,tot,dec),'' if ex is None else ' example non-decomposable: '+str([bin(v) for v in ex]),'%.0fs'%(time.time()-t0),flush=True)
def mono(*idx): return sum(1<<i for i in idx)
# 2K2: variables u1 v1 x1 | u2 v2 x2
test('2K2',[mono(0,1,2)],[0,1,2],[mono(3,4,5)],[3,4,5],6,2)
# K2 + P3: (u v x) | (p q r y1 y2), T2 = y1 p q + y2 q r
test('K2+P3',[mono(0,1,2)],[0,1,2],[mono(3,4,6),mono(4,5,7)],[3,4,5,6,7],8,2)
