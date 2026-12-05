import itertools, random, sys
random.seed(int(sys.argv[1]))
n=3
vecs=list(itertools.product(range(2),repeat=n))
def P2(S):  # S[(a,b,c)] 2x2x2 over F2
    s=0
    for sg in itertools.permutations(range(2)):
        for tu in itertools.permutations(range(2)):
            s^= S[(0,sg[0],tu[0])]&S[(1,sg[1],tu[1])]
    return s
def pq_ge2(T):
    for J1 in itertools.combinations(range(n),2):
        for J2 in itertools.combinations(range(n),2):
            for J3 in itertools.combinations(range(n),2):
                if P2({(a,b,c):T[J1[a]][J2[b]][J3[c]] for a in range(2) for b in range(2) for c in range(2)}): return True
    return False
def Q_ge2(T):
    for A in itertools.product(vecs,repeat=2):
        for B in itertools.product(vecs,repeat=2):
            M=[[[sum(A[a][i]*B[b][j]*T[i][j][k] for i in range(n) for j in range(n))%2 for k in range(n)] for b in range(2)] for a in range(2)]
            ok=True
            for r in range(2):
                if not any(all(sum(M[a][b][k]*c[k] for k in range(n))%2==(1 if a==b==r else 0) for a in range(2) for b in range(2)) for c in vecs): ok=False;break
            if ok: return True
    return False
cnt={}
for t in range(int(sys.argv[2])):
    p=random.choice([0.15,0.25,0.35,0.5])
    T=[[[1 if random.random()<p else 0 for _ in range(n)] for _ in range(n)] for _ in range(n)]
    q=Q_ge2(T); pp=pq_ge2(T)
    cnt[(q,pp)]=cnt.get((q,pp),0)+1
print("(Q>=2, pq>=2) counts:",cnt)
