# Check of the pasted 12-variable example: 12 internal quadrics + 3 mixed colour quadrics
# should generate all of Lambda^4(F2^12) (dimension 495).
import itertools
N=12
def var(group,col): return 3*group+col          # 4 groups x 3 colours
P=[]
for g in range(4):
    for c1,c2 in itertools.combinations(range(3),2): P.append({(1<<var(g,c1))|(1<<var(g,c2))})
for c in range(3):
    P.append({(1<<var(g1,c))|(1<<var(g2,c)) for g1,g2 in itertools.combinations(range(4),2)})
quart={sum(1<<i for i in cc):k for k,cc in enumerate(itertools.combinations(range(N),4))}
piv={}; rk=0
for A in P:
    for q in (sum(1<<i for i in cc) for cc in itertools.combinations(range(N),2)):
        v=0
        for m in A:
            if m&q==0: v^=1<<quart[m|q]
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; rk+=1; break
print('factors',len(P),' rank of P*E:',rk,' of',len(quart))
