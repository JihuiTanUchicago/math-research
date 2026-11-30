import sys,json,os,random
ARGV302=list(sys.argv)
exec(open('r300.py').read().split("\nif __name__=='__main__'")[0])
import time,itertools,collections
ALLV=allv; Q2=QUADS; Q4=[a|b|c|d for a,b,c,d in itertools.combinations(ALLV,4)]
def mkbasis(vecs):
    basis={}
    for v in vecs:
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; break
    return basis
def red(v,basis):
    r=0
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: r|=1<<h; v^=1<<h
    return r
def nullsp(cols):
    basis={}; null=[]
    for i,v in enumerate(cols):
        c=1<<i
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0]; c^=basis[h][1]
            else: basis[h]=(v,c); break
        else: null.append(c)
    return null
def solve(cols,target):
    basis={}
    for i,v in enumerate(cols):
        c=1<<i
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0]; c^=basis[h][1]
            else: basis[h]=(v,c); break
    v=target; c=0
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h][0]; c^=basis[h][1]
        else: return None
    return c
B4=[]  # nondegenerate alternating 4x4 as sets of index pairs
IDX4=[(a,b) for a in range(4) for b in range(a+1,4)]
for code in range(1,64):
    M=[0]*4
    for k,(a,b) in enumerate(IDX4):
        if code>>k&1: M[a]|=1<<b; M[b]|=1<<a
    if rank(M)==4: B4.append([IDX4[k] for k in range(6) if code>>k&1])
assert len(B4)==28
def caseU(i,j,u1,u2,stats):
    C=CRR[i]+[{q<<10 for q in c} for c in CRR[j]]
    def lin(code):
        s=set()
        for k in range(6):
            if code>>k&1: s^=C[k]
        return s
    cb=[]; cur=[u1,u2]
    for k in range(6):
        if rk(cur+[1<<k])>len(cur): cur.append(1<<k); cb.append(1<<k)
    A=[lin(c) for c in cb]; U=[lin(u1),lin(u2)]
    m4={}; e4=lambda s: sum(1<<m4.setdefault(q,len(m4)) for q in s)
    m6={}; e6=lambda s: sum(1<<m6.setdefault(q,len(m6)) for q in s)
    b4=mkbasis([e4(pm(u,{q})) for u in U for q in Q2])
    b6=mkbasis([e6(pm(u,{q})) for u in U for q in Q4])
    prod={(a,b):pm(A[a],A[b]) for a,b in IDX4}
    for B in B4:
        P=set()
        for ab in B: P^=prod[ab]
        if red(e4(P),b4)==0: stats['P in ideal(U)']+=1; continue
        null=nullsp([red(e6(pm(P,{q})),b6) for q in Q2])
        # quotient by span(U) in degree 2: represent null vectors as quadrics, reduce modulo U
        quad=[]
        for c in null:
            s=set(Q2[k] for k in range(len(Q2)) if c>>k&1); quad.append(s)
        m2={}; e2=lambda s: sum(1<<m2.setdefault(q,len(m2)) for q in s)
        ub=mkbasis([e2(u) for u in U]); bas=[]; qb=dict(ub)
        for s in quad:
            v=e2(s)
            while v:
                h=v.bit_length()-1
                if h in qb: v^=qb[h]
                else: qb[h]=v; bas.append(s); break
        d=len(bas); stats['dimAnn',d]+=1
        if d<2: continue
        pr={}
        for a in range(d):
            for b in range(a+1,d): pr[(a,b)]=red(e4(pm(bas[a],bas[b])),b4)
        tgt=red(e4(P),b4); found=False
        if d>12:
            if solve(list(pr.values()),tgt) is None: stats['T1dead']+=1
            else: stats['big']+=1; stats['bigdim',d]+=1
            continue
        for am in range(1,1<<d):
            cols=[]
            for b in range(d):
                v=0
                for a in range(d):
                    if am>>a&1 and a!=b: v^=pr[(min(a,b),max(a,b))]
                cols.append(v)
            if solve(cols,tgt) is not None: found=True; break
        stats['FACTOR' if found else 'nofactor']+=1
if __name__=='__main__':
    mode=ARGV302[1]; t0=time.time()
    allU=[]; subs=set()
    for u1 in range(1,64):
        for u2 in range(u1+1,64):
            key=frozenset((u1,u2,u1^u2))
            if key not in subs: subs.add(key); allU.append((u1,u2))
    def summ(stats):
        dl=sum(v for k,v in stats.items() if isinstance(k,tuple) and k[0]=='dimAnn' and k[1]<2)
        return {'Pin':stats['P in ideal(U)'],'dead':dl,'nofactor':stats['nofactor'],'T1dead':stats['T1dead'],'FACTOR':stats['FACTOR'],'undecided':stats['big']}
    if mode=='sample':
        rnd=random.Random(301)
        for (i,j) in [(0,0),(0,3),(3,3),(1,2),(4,4)]:
            stats=collections.Counter()
            for u1,u2 in rnd.sample(allU,40): caseU(i,j,u1,u2,stats)
            print('pair',i,j,summ(stats),'t=%.0f'%(time.time()-t0),flush=True)
    else:
        sh=int(mode); pairs=[(0,0),(0,1),(0,2),(0,4),(1,1),(1,2),(1,4),(2,2),(2,4),(4,4)][sh::2]
        fn='r302_done_%d.json'%sh; done=json.load(open(fn)) if os.path.exists(fn) else {}
        for (i,j) in pairs:
            if '%d%d'%(i,j) in done: continue
            stats=collections.Counter()
            for u1,u2 in allU: caseU(i,j,u1,u2,stats)
            done['%d%d'%(i,j)]=summ(stats); json.dump(done,open(fn,'w'))
            print('pair',i,j,summ(stats),'t=%.0f'%(time.time()-t0),flush=True)
