# Round 65: second-order test for 4-dim Lsp (r62_bad.json).
# Coordinates: r_1..r_4 = RREF basis of Lsp (pivot variables), the other 6 variables free.
# Unknown quadrics Q_j with  sum_j r_j Q_j = T  and  sum_{i<j} w_ij Q_i Q_j = 0, w nondegenerate.
# Grading by r-degree: Q_j = C_j + Q_j^1 + Q_j^2.  Degree-0 identity = first-order test.
# Second order: linear system in the Q_j^1:
#   (L2) sum_j r_j Q_j^1 = T^(2),   (I1) sum_{i<j} w_ij (C_i Q_j^1 + Q_i^1 C_j) = 0.
import json, itertools, time
N=10
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
T0={(1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges)}
def mul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0:
                x=m|q
                if x in out: out.discard(x)
                else: out.add(x)
    return out
def rref(vs):
    piv={}
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    return piv
def coords(basis):
    piv=rref(basis); ps=sorted(piv); pm=0
    for p in ps: pm|=1<<p
    out=set()
    for m in T0:
        poly={m&~pm}
        for p in ps:
            if (m>>p)&1: poly=mul(poly,{1<<p}|{1<<i for i in range(N) if (piv[p]>>i)&1 and i!=p})
        out^=poly
    return ps,pm,out
def pc(x): return bin(x).count('1')
pairs=list(itertools.combinations(range(4),2))
def pf(w):
    b={p:(w>>n)&1 for n,p in enumerate(pairs)}
    return (b[(0,1)]&b[(2,3)])^(b[(0,2)]&b[(1,3)])^(b[(0,3)]&b[(1,2)])
bad=json.load(open('r62_bad.json'))
t0=time.time(); tested=0; survive=[]; first=0
for key in bad:
    ps,pm,Tn=coords(key)
    free=[i for i in range(N) if not (pm>>i)&1]
    C=[{m^(1<<p) for m in Tn if (m&pm)==(1<<p)} for p in ps]
    T2={m for m in Tn if pc(m&pm)==2}
    prods={pq:mul(C[pq[0]],C[pq[1]]) for pq in pairs}
    for w in range(1,64):
        if not pf(w): continue
        tot=set()
        for n,pq in enumerate(pairs):
            if (w>>n)&1: tot^=prods[pq]
        if tot: continue
        first+=1
        wm=[[0]*4 for _ in range(4)]
        for n,(i,j) in enumerate(pairs):
            if (w>>n)&1: wm[i][j]=wm[j][i]=1
        idx={}
        def vec(P,tag):
            v=0
            for m in P:
                k=(tag,m)
                if k not in idx: idx[k]=len(idx)
                v^=1<<idx[k]
            return v
        pv={}
        for j in range(4):
            for k in range(4):
                for f in free:
                    mono=(1<<ps[k])|(1<<f)
                    v=vec(mul({1<<ps[j]},{mono}),'c')
                    q=set()
                    for i in range(4):
                        if wm[i][j]: q^=mul(C[i],{mono})
                    v^=vec(q,'q')
                    while v:
                        h=v.bit_length()-1
                        if h in pv: v^=pv[h]
                        else: pv[h]=v; break
        t=vec(T2,'c'); ok=True
        while t:
            h=t.bit_length()-1
            if h not in pv: ok=False; break
            t^=pv[h]
        tested+=1
        if ok: survive.append((key,w))
print('4-dim Lsp:',len(bad),'; (Lsp, omega) passing first order:',first,'; tested second order:',tested,'; surviving:',len(survive),'time %.0fs'%(time.time()-t0))
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def show(v): return '+'.join(names[i] for i in range(N) if (v>>i)&1)
for key,w in survive[:6]: print('   <',', '.join(show(x) for x in key),'> omega bits',bin(w))
json.dump([[k,w] for k,w in survive],open('r65_survive4.json','w'))
