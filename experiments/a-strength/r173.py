import json,subprocess,sys,itertools,collections
src=open('r169.py').read(); src=src[:src.index("GR={'W5'")]
src=src.replace("        out.append((d,r,forms,sorted(T)))","        out.append((d,r,forms,sorted(T))); BAS.append((NB,XB))")
BAS=[]; exec(src)
nv,ed=6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; ne=len(ed); n=15
C=candidates(nv,ed,6)
target=span([9,18,36]); hits=[i for i,(d,r,f,T) in enumerate(C) if d==3 and span(BAS[i][0][:3])==target]
print('symmetric contraction killer: candidate indices',hits,[(C[i][0],C[i][1]) for i in hits])
quad=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(quad)
nm=lambda m:''.join(['x%d%d'%ed[i] for i in range(ne) if m>>i&1]+['u%d'%v for v in range(nv) if m>>(ne+v)&1])
fm=lambda P:' + '.join(nm(m) for m in sorted(P)) or '0'
T0={(1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(ed)}
for idx in hits:
    d,r,forms,T=C[idx]; NB,XB=BAS[idx]
    def form_of(var): return {1<<e for e in range(ne) if XB[var]>>e&1} if var<ne else {1<<(ne+v) for v in range(nv) if NB[var-ne]>>v&1}
    def back(P):
        R=set()
        for mono in P:
            prod={0}
            for i in range(n):
                if mono>>i&1: prod=pm(prod,form_of(i))
            R^=prod
        return R
    ps=list(pairings(forms)); res=batch([(n,list(p),T) for p in ps],'r173',5)
    print('pairings SAT:',[ [(fm(form_of(p[2*i])) if p[2*i]>=0 else '0', fm(form_of(p[2*i+1])) if p[2*i+1]>=0 else '0') for i in range(3)] for p,x in zip(ps,res) if x=='s SATISFIABLE'])
    for p,x in zip(ps,res):
        if x!='s SATISFIABLE': continue
        open('sat/r173.q','w').write('%d '%n+' '.join(map(str,p))+' %d '%len(T)+' '.join(map(str,T))+'\n')
        o=subprocess.run(['sat/cdcl4','-q','sat/r173.q','30'],capture_output=True,text=True).stdout
        vl=' '.join(l[1:] for l in o.split('\n') if l.startswith('v')).split()
        val=[c=='1' for c in vl[0]] if len(vl)==1 and set(vl[0])<={'0','1'} else None
        if val is None:
            val=[False]*(6*nq+1)
            for b in vl:
                if b!='0' and abs(int(b))<=6*nq: val[abs(int(b))-1]=int(b)>0
        Qd=[{quad[k] for k in range(nq) if val[nq*i+k]} for i in range(6)]
        lf=[form_of(s) if s>=0 else set() for s in p]; Qo=[back(q) for q in Qd]
        a=1<<n; rhs=set()
        for i in range(3): rhs^=pm(pm({a},lf[2*i])^Qo[2*i+1], pm({a},lf[2*i+1])^Qo[2*i])
        print('verified:',rhs==pm({a},T0))
        for i in range(3): print('  (a*(%s) + [%s]) * (a*(%s) + [%s])'%(fm(lf[2*i]),fm(Qo[2*i+1]),fm(lf[2*i+1]),fm(Qo[2*i])))
        break
