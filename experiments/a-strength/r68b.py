# Round 68 (b): exotic 4-dim killers (containing no 3-dim killer) and orders one and two.
import json, itertools, time
exec(open('r65.py').read().split("bad=json.load")[0])     # mul, rref, coords, pc, pairs, pf, T0, N
st=json.load(open('r68_state.json')); K4=[tuple(k) for k in st['killers4']]
K3=[tuple(sorted(rref(k).values())) for k in json.load(open('r62_killers.json'))['killers']]
def span(basis):
    s=set()
    for c in range(1<<len(basis)):
        v=0
        for i,b in enumerate(basis):
            if (c>>i)&1: v^=b
        s.add(v)
    return s
K3s=[span(k) for k in K3]
exotic=[]
for L in K4:
    S=span(L)
    if not any(k<=S for k in K3s): exotic.append(L)
print('4-dim killers',len(K4),'; containing a 3-dim killer',len(K4)-len(exotic),'; exotic',len(exotic),flush=True)
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def show(v): return '+'.join(names[i] for i in range(N) if (v>>i)&1)
for L in exotic[:5]: print('   <',', '.join(show(x) for x in L),'>')
t0=time.time(); first=0; survive=[]
for key in exotic:
    ps,pm,Tn=coords(list(key))
    assert all(m&pm for m in Tn)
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
                    v=vec(mul({1<<ps[j]},{mono}),'c'); q=set()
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
        if ok: survive.append((list(key),w))
print('exotic: (Lsp,w) passing order one:',first,'; passing order two:',len(survive),'time %.0fs'%(time.time()-t0))
json.dump(survive,open('r68_survive.json','w'))
