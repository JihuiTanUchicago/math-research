import sys,itertools,collections
exec(open('r247.py').read().split("\nif __name__=='__main__'")[0])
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
K1=[1<<5,1<<6,1<<8]   # u0,u1,u3
Cs=forced(T0,n,K1); nm=lambda t:''.join(('x%d'%(i-3+0) if False else 'v%d'%i) for i in range(20) if t>>i&1)
print('forced quadrics side 1 (variables after change: v3..v9):',[sorted(nm(t) for t in c) for c in Cs])
C=Cs+[{q<<10 for q in c} for c in Cs]
ys=[1<<i for i in range(3,10)]; zs=[y<<10 for y in ys]; allv=ys+zs
quads=[a|b for a,b in itertools.combinations(allv,2)]
def lin(code):
    s=set()
    for k in range(6):
        if code>>k&1: s^=C[k]
    return s
subs=set(); found=[]
for u1 in range(1,64):
    for u2 in range(u1+1,64):
        key=frozenset((u1,u2,u1^u2))
        if key in subs: continue
        subs.add(key)
        cb=[]; cur=[u1,u2]
        for k in range(6):
            if rk(cur+[1<<k])>len(cur): cur.append(1<<k); cb.append(1<<k)
        A=[lin(c) for c in cb]; U1,U2=lin(u1),lin(u2)
        monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
        basis={}
        for v in [enc(pm(U1,{q})) for q in quads]+[enc(pm(U2,{q})) for q in quads]:
            while v:
                h=v.bit_length()-1
                if h in basis: v^=basis[h]
                else: basis[h]=v; break
        def red(v):
            for h in sorted(basis,reverse=True):
                if v>>h&1: v^=basis[h]
            return v
        idx=[(a,b) for a in range(4) for b in range(a+1,4)]
        ok,null,_=solve_aff([red(enc(pm(A[a],A[b]))) for a,b in idx],0)
        sols=[]
        for c in range(1,1<<len(null)):
            code=0
            for k in range(len(null)):
                if c>>k&1: code^=null[k]
            M=[0]*4
            for k,(a,b) in enumerate(idx):
                if code>>k&1: M[a]|=1<<b; M[b]|=1<<a
            sols.append((rank(M),[(cb[a],cb[b]) for k,(a,b) in enumerate(idx) if code>>k&1]))
        if any(r==4 for r,_ in sols): found.append((sorted(key),cb,len(null),sols))
for key,cb,d,sols in found:
    print('U (codes: bits 0-2 = c1..c3 side 1, bits 3-5 = e1..e3 side 2):',key,'| complement basis',cb,'| pi-solution dim',d)
    for r,s in sols: print('   rank',r,'pairs (quadric codes multiplied):',s)
