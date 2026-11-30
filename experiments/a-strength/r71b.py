# Round 71: minimal killers of T_G for small graphs versus the predicted rule.
import itertools, time, sys
def analyse(name,n,edges,budget=60):
    N=n+len(edges)
    mons={d:[sum(1<<i for i in c) for c in itertools.combinations(range(N),d)] for d in range(3,7)}
    idx={d:{m:i for i,m in enumerate(mons[d])} for d in mons}
    up={d:[[ (idx[d+1][m|(1<<k)] if not (m>>k)&1 else -1) for m in mons[d]] for k in range(N)] for d in range(3,6)}
    def tv(P,d,k):
        out=0; tbl=up[d][k]
        while P:
            b=P&-P; i=b.bit_length()-1; P^=b
            t=tbl[i]
            if t>=0: out^=1<<t
        return out
    def tf(P,d,form):
        out=0
        for k in range(N):
            if (form>>k)&1: out^=tv(P,d,k)
        return out
    T=0
    for k,(i,j) in enumerate(edges): T|=1<<idx[3][(1<<i)|(1<<j)|(1<<(n+k))]
    def rr(vs):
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
    def solve(P,d,base):
        res=set(); piv={}
        null=[]
        for k in range(N):
            v=tv(P,d,k); c=1<<k
            while v:
                h=v.bit_length()-1
                if h in piv: v^=piv[h][0]; c^=piv[h][1]
                else: piv[h]=(v,c); break
            if v==0: null.append(c)
        # all nonzero combinations of the null vectors (null space of c -> P*c)
        for m in range(1,1<<len(null)):
            c=0
            for t in range(len(null)):
                if (m>>t)&1: c^=null[t]
            L=rr(list(base)+[c])
            if len(L)==len(base)+1: res.add(L)
        return res
    t0=time.time(); complete=True
    K=solve(T,3,[])
    lam=1
    if not K:
        lam=2
        for a in range(1,1<<N): K|=solve(tf(T,3,a),4,[a])
    if not K:
        lam=3
        Ta={a:tf(T,3,a) for a in range(1,1<<N)}
        for a in range(1,1<<N):
            if time.time()-t0>budget: complete=False; break
            for b in range(a+1,1<<N):
                if (a^b)<b: continue
                K|=solve(tf(Ta[a],4,b),5,[a,b])
    # prediction
    verts=range(n)
    def is_cover(C): return all(i in C or j in C for i,j in edges)
    vc=next(k for k in range(n+1) if any(is_cover(set(C)) for C in itertools.combinations(verts,k)))
    pred=set()
    # rule S: L (dim vc) meets every P_e = <u_v, u_w, x_e> nontrivially
    opts=[]
    for k,(i,j) in enumerate(edges):
        g=[1<<i,1<<j,1<<(n+k)]
        opts.append([(g[0] if m&1 else 0)^(g[1] if m&2 else 0)^(g[2] if m&4 else 0) for m in range(1,8)])
    def rec(e,basis):
        if len(basis)>vc: return
        if e==len(edges):
            if len(basis)==vc: pred.add(tuple(sorted(basis)))
            return
        seen=set()
        for v in opts[e]:
            L=rr(list(basis)+[v])
            if L in seen: continue
            seen.add(L); rec(e+1,L)
    rec(0,())
    print('%-12s N=%2d vc=%d lambda=%d minimal killers=%4d predicted=%4d  killers==predicted: %s  missing-from-rule=%d extra-in-rule=%d %s %.0fs'%(
        name,N,vc,lam,len(K),len(pred),K==pred,len(K-pred),len(pred-K),'' if complete else '(PARTIAL)',time.time()-t0),flush=True)
    return K,pred,N
names=None
G=[('C6',6,[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)]),('K23',5,[(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)]),('edge',2,[(0,1)]),('P3',3,[(0,1),(1,2)]),('P4',4,[(0,1),(1,2),(2,3)]),('C4',4,[(0,1),(1,2),(2,3),(3,0)]),
   ('K13',4,[(0,1),(0,2),(0,3)]),('triangle',3,[(0,1),(1,2),(0,2)]),('2K2',4,[(0,1),(2,3)]),('P5',5,[(0,1),(1,2),(2,3),(3,4)]),
   ('diamond',4,[(0,1),(1,2),(2,3),(3,0),(0,2)]),('C5',5,[(0,1),(1,2),(2,3),(3,4),(4,0)])]
out={}
G=G[2:]+G[:2]
for name,n,E in G: out[name]=analyse(name,n,E,budget=(150 if name=='C6' else 60))
# show the killers the rule misses for the first graph where it fails
for name,n,E in G:
    K,pred,N=out[name]
    if K-pred:
        lab=['u%d'%(i+1) for i in range(n)]+['x%d%d'%(i+1,j+1) for i,j in E]
        print('rule misses on',name,':')
        for L in sorted(K-pred)[:6]: print('   <',', '.join('+'.join(lab[i] for i in range(N) if (v>>i)&1) for v in L),'>')
        break
