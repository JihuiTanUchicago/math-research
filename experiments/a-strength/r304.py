import sys
exec(open('r301.py').read().split("\nif __name__=='__main__'")[0].replace("ARGV301=list(sys.argv)\n",""))
ys=[1<<i for i in range(3,10)]; q1=[a|b for a,b in itertools.combinations(ys,2)]
def lin3(Cs,code):
    s=set()
    for k in range(3):
        if code>>k&1: s^=Cs[k]
    return s
res={}
for rep in range(5):
    Cs=CRR[rep]; sols=[]
    for rho in range(1,8):
        # complement plane: alpha, alpha' with span(rho, alpha, alpha') = F2^3 ; product C(a)C(a') modulo: depends on plane only up to adding rho
        for al in range(1,8):
            for al2 in range(al+1,8):
                if rk([rho,al,al2])<3: continue
                m={}; e=lambda s: sum(1<<m.setdefault(q,len(m)) for q in s)
                c=solve([e(pm(lin3(Cs,rho),{q})) for q in q1], e(pm(lin3(Cs,al),lin3(Cs,al2))))
                if c is not None: sols.append((rho,al,al2,c))
    res[rep]=sols; print('rep',rep,REPS[rep] if False else '', 'solutions (rho, alpha, alpha2) with C(alpha) C(alpha2) = r1 C(rho):',[(a,b,c) for a,b,c,_ in sols])
# full first-order solution for cover side 1 (rep 3) and any side 2 (rep j)
for j in range(5):
    rho,al,al2,c=res[3][0]; Cs=CRR[3]; Es=[{q<<10 for q in x} for x in CRR[j]]
    r1=set(q1[k] for k in range(len(q1)) if c>>k&1)
    # rho3, rho4 := al, al2 ?  need rho2=rho, beta = al^al2 ; choose rho3=rho4=0 : B = s3^s4 + rho^s1 + al^al2
    s1,s3,s4=Es[0],Es[1],Es[2]
    P=pm(lin3(Cs,al),lin3(Cs,al2))^pm(lin3(Cs,rho),s1)^pm(s3,s4)       # P(B), B = al^al2 + rho^e1 + e2^e3 : rank 6
    R1,R2,R3,R4=r1^s1,lin3(Cs,rho),s3,s4
    print('cover x rep',j,': P(B) == R1 R2 + R3 R4 :',P==(pm(R1,R2)^pm(R3,R4)),'| r1 =',sorted(r1))
