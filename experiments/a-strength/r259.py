import sys,itertools,collections,time,random
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
def rk(vs):
    b={}; r=0
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in b: v^=b[h]
            else: b[h]=v; r+=1; break
    return r
K3=rd('r242_C5_k3.txt'); K4=rd('r242_C5_k4.txt')
ys=[1<<i for i in range(14)]; quads=[a|b for a,b in itertools.combinations(ys,2)]
def cls4(k):
    N,d=reduced(forced(T0,n,list(k))); return (d,len(N)-maxrank(N))
def is_cover(k): return all(x%32==0 for x in k) and len([x for x in span(list(k)) if x and bin(x).count('1')==1])==3
def test(k3,k4):
    """number of u (of 127) admitting a nondegenerate pi on D/u with P(pi) in ideal(C(u)) mod (K)"""
    C=[{t>>3 for t in c} for c in forced(T0,n,list(k3))]+[{(t>>4)<<7 for t in c} for c in forced(T0,n,list(k4))]
    # side 2 has 6 free vars (bits 4..9 -> 7..12); 13 free variables in total
    def lin(code):
        s=set()
        for k in range(7):
            if code>>k&1: s^=C[k]
        return s
    hits=[]
    for u in range(1,128):
        cb=[]; cur=[u]
        for k in range(7):
            if rk(cur+[1<<k])>len(cur): cur.append(1<<k); cb.append(1<<k)
        A=[lin(c) for c in cb]; U=lin(u)
        monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
        basis={}
        if U:
            for q in quads:
                v=enc(pm(U,{q}))
                while v:
                    h=v.bit_length()-1
                    if h in basis: v^=basis[h]
                    else: basis[h]=v; break
        def red(v):
            for h in sorted(basis,reverse=True):
                if v>>h&1: v^=basis[h]
            return v
        idx=[(a,b) for a in range(6) for b in range(a+1,6)]
        ok,null,_=solve_aff([red(enc(pm(A[a],A[b]))) for a,b in idx],0)
        good=False
        if len(null)>=3:
            rng=range(1,1<<len(null)) if len(null)<=12 else [random.getrandbits(len(null)) for _ in range(4096)]
            for c in rng:
                code=0
                for k in range(len(null)):
                    if c>>k&1: code^=null[k]
                M=[0]*6
                for k,(a,b) in enumerate(idx):
                    if code>>k&1: M[a]|=1<<b; M[b]|=1<<a
                if rank(M)==6: good=True; break
        if good: hits.append(u)
    return hits
if __name__=='__main__':
    t0=time.time()
    # (a) C5 modulo a 2-dim space: essential variables
    ess=collections.Counter(); cnt=0
    for f1 in range(1,1024):
        for f2 in range(f1+1,1024):
            f3=f1^f2
            if f3<f2: continue           # each subspace once: f1<f2<f1^f2 ordering picks one basis
            T=conv(T0,n,[f1,f2]); T={t>>2 for t in T if not t&3}
            monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
            ess[rk([enc({t&~(1<<v) for t in T if t>>v&1}) for v in range(8)])]+=1; cnt+=1
        if time.time()-t0>150: break
    print('(a) 2-dim subspaces processed',cnt,'of 174251 | essential variables histogram',sorted(ess.items()),'| t=%.0f'%(time.time()-t0),flush=True)
    # (b) sample test of the hand classification
    random.seed(259); cl=collections.defaultdict(list)
    for k in K4: cl[cls4(k)].append(k)
    covers=[k for k in K3 if is_cover(k)]; non=[k for k in K3 if not is_cover(k)]
    print('covers',len(covers),'| dim-4 classes',{c:len(v) for c,v in cl.items()},flush=True)
    res=collections.Counter()
    for c,v in sorted(cl.items()):
        for k3,tag in ((random.choice(covers),'cover'),(random.choice(non),'non-cover')):
            for k4 in random.sample(v,min(3,len(v))):
                if time.time()-t0>500: break
                h=test(k3,k4); res[(tag,c,'survives' if h else 'excluded')]+=1
    for key,v in sorted(res.items(),key=str): print('  ',key,v)
    print('t=%.0f'%(time.time()-t0))
