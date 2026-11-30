# Round 70 (2): the forced quadrics in the dependent case, for representative killers.
import json, itertools
exec(open('r65.py').read().split("bad=json.load")[0])
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def show(v): return '+'.join(names[i] for i in range(N) if (v>>i)&1)
def showq(P): return ' + '.join('.'.join(names[i] for i in range(N) if (m>>i)&1) for m in sorted(P)) or '0'
V={n:i for i,n in enumerate(names)}
def form(*ns):
    r=0
    for n in ns: r|=1<<V[n]
    return r
reps=[('<u1,u3,x45>',[form('u1'),form('u3'),form('x45')]),('<u1,u3,u4>',[form('u1'),form('u3'),form('u4')]),
      ('<u1,u3,u4+u5>',[form('u1'),form('u3'),form('u4','u5')]),('<u1,u3,u4+x45>',[form('u1'),form('u3'),form('u4','x45')]),
      ('<u1,u3,u4+u5+x45>',[form('u1'),form('u3'),form('u4','u5','x45')])]
for label,L in reps:
    ps,pm,Tn=coords(L); free=[i for i in range(N) if not (pm>>i)&1]
    R=rref(L); Rb=[R[p] for p in ps]
    C=[{m^(1<<p) for m in Tn if (m&pm)==(1<<p)} for p in ps]
    print(label,' RREF basis:',[show(x) for x in Rb])
    for j in range(3): print('    forced quadric for',show(Rb[j]),':',showq(C[j]))
    fq=[(1<<i)|(1<<j) for i,j in itertools.combinations(free,2)]
    res=[]
    for alpha in range(1,8):
        beta=next(b for b in range(1,8) if b!=alpha); gamma=next(g for g in range(1,8) if g not in (alpha,beta,alpha^beta))
        def comb(v):
            o=set()
            for j in range(3):
                if (v>>j)&1: o^=C[j]
            return o
        aC=comb(alpha); target=mul(comb(beta),comb(gamma))
        idx={}
        def vec(P):
            v=0
            for m in P:
                if m not in idx: idx[m]=len(idx)
                v^=1<<idx[m]
            return v
        pv={}
        for q in fq:
            v=vec(mul(aC,{q}))
            while v:
                h=v.bit_length()-1
                if h in pv: v^=pv[h]
                else: pv[h]=v; break
        t=vec(target); ok=True
        while t:
            h=t.bit_length()-1
            if h not in pv: ok=False; break
            t^=pv[h]
        res.append((alpha,ok))
    print('    alpha (bits over the basis) -> order-zero divisibility:',res)
