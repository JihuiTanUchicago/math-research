import sys,itertools,collections,time
exec(open('r247.py').read().split("\nif __name__=='__main__'")[0])
rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
def rk(vs):
    b={}; r=0
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in b: v^=b[h]
            else: b[h]=v; r+=1; break
    return r
# essential variables of C5 modulo one form
ess=collections.Counter()
for f in range(1,1024):
    T=conv(T0,n,[f]); T={t for t in T if not t&1}
    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    ess[rk([enc({t&~(1<<v) for t in T if t>>v&1}) for v in range(1,n)])]+=1
print('essential variables of C5 mod one form:',sorted(ess.items()))
if __name__=='__main__':
    K3=rd('r242_C5_k3.txt')
    # dihedral reps
    perms=[]
    eidx={frozenset(e):k for k,e in enumerate(C5)}
    for sg in (1,-1):
        for t in range(5):
            pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
            for k,(a,b) in enumerate(C5): p[k]=eidx[frozenset((pv[a],pv[b]))]
            for i in range(5): p[5+i]=5+pv[i]
            perms.append(p)
    act=lambda m,p: sum(1<<p[v] for v in range(10) if m>>v&1)
    reps={}
    for k in K3:
        S=frozenset(span(list(k))); key=min(tuple(sorted(act(x,p) for x in S)) for p in perms); reps.setdefault(key,k)
    reps=list(reps.values()); nm=lambda x:'+'.join(('x%d'%i if i<5 else 'u%d'%(i-5)) for i in range(10) if x>>i&1)
    print('reps:',[[nm(x) for x in k] for k in reps])
    CR=[forced(T0,n,list(k)) for k in reps]   # quadrics in vars 3..9 (7 vars)
    ys=[1<<i for i in range(3,10)]; zs=[y<<10 for y in ys]; allv=ys+zs
    quads=[a|b for a,b in itertools.combinations(allv,2)]
    t0=time.time()
    for i in range(len(reps)):
        for j in range(i,len(reps)):
            C=CR[i]+[{q<<10 for q in c} for c in CR[j]]   # 6 quadrics
            comb=lambda code: set().union() if False else None
            def lin(code):
                s=set()
                for k in range(6):
                    if code>>k&1: s^=C[k]
                return s
            hits=0; tested=0; ex=None
            subs=set()
            for u1 in range(1,64):
                for u2 in range(u1+1,64):
                    key=frozenset((u1,u2,u1^u2))
                    if key in subs: continue
                    subs.add(key)
                    # complement basis of U in F2^6
                    cb=[]; cur=[u1,u2]
                    for k in range(6):
                        if rk(cur+[1<<k])>len(cur): cur.append(1<<k); cb.append(1<<k)
                    A=[lin(c) for c in cb]; U1,U2=lin(u1),lin(u2)
                    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
                    gens=[enc(pm(U1,{q})) for q in quads]+[enc(pm(U2,{q})) for q in quads]
                    basis={}
                    for v in gens:
                        while v:
                            h=v.bit_length()-1
                            if h in basis: v^=basis[h]
                            else: basis[h]=v; break
                    def red(v):
                        for h in sorted(basis,reverse=True):
                            if v>>h&1: v^=basis[h]
                        return v
                    idx=[(a,b) for a in range(4) for b in range(a+1,4)]
                    cols=[red(enc(pm(A[a],A[b]))) for a,b in idx]
                    ok,null,_=solve_aff(cols,0); tested+=1; good=False
                    for c in range(1,1<<len(null)):
                        code=0
                        for k in range(len(null)):
                            if c>>k&1: code^=null[k]
                        M=[0]*4
                        for k,(a,b) in enumerate(idx):
                            if code>>k&1: M[a]|=1<<b; M[b]|=1<<a
                        if rank(M)==4: good=True; break
                    if good:
                        hits+=1
                        if ex is None: ex=(u1,u2)
                    if time.time()-t0>400: break
                if time.time()-t0>400: break
            print('pair reps',i,j,': U tested',tested,'| U with admissible rank-4 pi',hits,'| example U',ex,flush=True)
