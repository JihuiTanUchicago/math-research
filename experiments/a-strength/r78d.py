import json
exec(open('r78c.py').read().split("\nif __name__=='__main__':")[0])
import re
src=open('r78c.py').read()
def finish2(g,s,R,mode):
    S=R['S']; L=S['L']; D0=S['D0']; unk=R['unk']
    vec=R['part']
    for k,v in enumerate(R['sig']):
        if (s>>k)&1: vec^=v
    D1=polys(vec,unk,L); PT=[polys(v,unk,L) for v in R['tau']]; nt=len(PT)
    pairsL=[(c1,c2) for c1 in range(6) for c2 in range(c1+1,6)]
    eq={}
    def addc(key,bit): eq[key]=eq.get(key,0)^bit
    for i in range(3):
        A1=D1[2*i+1]; B1=D1[2*i]
        for m in mul(A1,B1): addc(('2',m),1)
        for j in range(nt):
            for m in mul(A1,PT[j][2*i]): addc(('2',m),1<<(j+1))
        for n,(c1,c2) in enumerate(pairsL):
            mm=(1<<L[c1])|(1<<L[c2])
            for q in D0[2*i]: addc(('2',mm|q),1<<(nt+15*(2*i+1)+n+1))
    for m in S['T3']: addc(('3',m),1)
    for a in range(6):
        for n,(c1,c2) in enumerate(pairsL):
            if a in (c1,c2): continue
            addc(('3',(1<<L[a])|(1<<L[c1])|(1<<L[c2])),1<<(nt+15*a+n+1))
    if mode=='2': eqs=[v for k,v in eq.items() if k[0]=='2']
    elif mode=='3': eqs=[v for k,v in eq.items() if k[0]=='3']
    else: eqs=list(eq.values())
    return consistent(eqs)
out=json.load(open('r78_order2.json'))
tot={}
for g,ns,ng,good in out:
    g=tuple(g); R=run(g,verbose=False)
    for s in R['good']:
        key=(finish2(g,s,R,'2'),finish2(g,s,R,'3'),finish2(g,s,R,'both'))
        tot[key]=tot.get(key,0)+1
print('(deg2 ok, T3 ok, both ok) counts over all 24 x 256:',tot)
S=R['S']; print('T3 monomials',[bin(m) for m in S['T3']],'L',S['L'])
