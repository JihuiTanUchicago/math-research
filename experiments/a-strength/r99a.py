# the missed killer K0 = <u0+u1,u0+u2,u0+u3,u0+u4>: C5 2-term check (rank 4, 28 structures)
import json
exec(open('r97.py').read().split("\nif __name__=='__main__':")[0])
K0=[3,5,9,17]
prs=list(itertools.combinations(range(4),2)); forms=[]
for c in range(1,64):
    pi=[[0]*4 for _ in range(4)]
    for n,(j,k) in enumerate(prs):
        if (c>>n)&1: pi[j][k]=pi[k][j]=1
    form=lambda x,y: sum(pi[i][j] for i in range(4) for j in range(4) if (x>>i)&1 and (y>>j)&1)&1
    space=[1,2,4,8]; M=[]; ok=True
    while space:
        x=space.pop(0); k=next((i for i,y in enumerate(space) if form(x,y)),None)
        if k is None: ok=False; break
        y=space.pop(k); M+=[x,y]
        space=[v^(x if form(v,y) else 0)^(y if form(v,x) else 0) for v in space]
    if ok: forms.append(M)
Tc,L=coordinatise(TC5,K0); insts=[([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,M)) for M in forms]
sts,ms=batch_sat(insts,'k0'); import collections; print('C5, 2 terms, Lsp = K0:',dict(collections.Counter(sts)))
for m,(sl,Tn) in zip(ms,insts):
    if m: print('  SAT verified:',verify(m,sl,Tn)); json.dump(dict(slots=sl,Tn=sorted(Tn),model=m),open('r99_c5_hit.json','w')); break
