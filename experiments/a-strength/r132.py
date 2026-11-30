import sys,collections,time,random,itertools,json
exec(open('r128.py').read().split("tab=collections.defaultdict")[0])
def tvecs(C):
    T=[]
    for i in range(9):
        for j in range(9):
            v=0
            for t in C:
                if t>>i&1:
                    u=t^(1<<i)
                    if not u>>j&1: v^=1<<(u|(1<<j))
            T.append(v)
    return T
def stabbasis(C):
    piv={}; out=[]
    for idx,v in enumerate(tvecs(C)):
        c=1<<idx
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=[v,c]; break
        if not v: out.append([[c>>(9*i+j)&1 for j in range(9)] for i in range(9)])
    return out
def mm(A,B): return [[sum(A[i][k]&B[k][j] for k in range(9))&1 for j in range(9)] for i in range(9)]
def mrank(A): return rk([sum(A[i][j]<<j for j in range(9)) for i in range(9)])
def show(A): return ' '.join(''.join(map(str,r)) for r in A)
def describe(C,tag):
    sb=stabbasis(C); print(tag,'stabiliser dim',len(sb))
    for A in sb[:6]:
        A2=mm(A,A)
        K=all(A[i][j]==0 for i in range(4) for j in range(4,9))   # x_i (i in K) maps into K
        Kc=all(A[i][j]==0 for i in range(4,9) for j in range(4))  # complement stays in complement
        zeroK=all(A[i][j]==0 for i in range(4) for j in range(9))
        print('  rows(x_i -> row i):',show(A),'| rank',mrank(A),'| A^2=0' if not any(map(any,A2)) else ('| A^2=A' if A2==A else '| other'),'| preserves K' if K else '','| kills K' if zeroK else '','| image of complement in complement' if Kc else '')
t0=time.time(); found=0
while found<5 and time.time()-t0<150:
    p1,p2=lf(),lf(); q1,q2,r1,r2=lf(),lf(),lf(),lf(); A1=pm(p1,q1)^pm(p2,q2); A2=pm(p1,r1)^pm(p2,r2)
    if not A1 or not A2: continue
    ns=nullspace(A1,A2); v=0
    for b in ns:
        if rng.random()<0.5: v^=b
    B1,B2=dec(v); Cp=pm({1},B1)^pm({2},A1)^pm({4},B2)^pm({8},A2)
    if not Cp or dspan(Cp)<9: continue
    T=tvecs(Cp)
    if 81-rk(T)!=2: continue
    found+=1; fm=lambda s: '+'.join('x%d'%(j+1) for j in range(9) if next(iter(s))>>j&1) if len(s)==1 else str(sorted(s))
    print('example',found,'p1=',[bin(m) for m in p1],'p2=',[bin(m) for m in p2],'|Cp|=',len(Cp),'A1,A2,B1,B2 sizes',len(A1),len(A2),len(B1),len(B2))
    describe(Cp,'  ')
D=json.load(open('r125_control.json')); describe(set(D['Cp']),'control Cp')
