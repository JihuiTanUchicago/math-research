import itertools
E=[tuple(map(int,s)) for s in "01 03 05 07 14 15 16 19 25 26 27 28 34 37 38 46 48 58 67 69".split()]
n=10; adj={i:set() for i in range(n)}
for u,v in E: adj[u].add(v); adj[v].add(u)
deg={v:len(adj[v]) for v in adj}; print("degrees",deg)
Nb=0
for W in itertools.combinations(range(n),2):
    if W[1] in adj[W[0]]: continue
    for u,v in E:
        if u in W or v in W: continue
        a=adj[u]&set(W); b=adj[v]&set(W)
        if a and b and a!=b: Nb+=1
P1=sum(d*(d-1) for d in deg.values())
print("j=1 m=2: Nbad",Nb,"P1",P1)
def rank(S):
    S=list(S); rows=[sum(1<<i for i,y in enumerate(S) if y in adj[x]) for x in S]; r=0
    for bit in range(len(S)):
        p=next((i for i in range(r,len(rows)) if rows[i]>>bit&1),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>bit&1: rows[i]^=rows[r]
        r+=1
    return r
R={}
for mask in range(1<<n):
    R[mask]=rank([i for i in range(n) if mask>>i&1])
Em=[(1<<u)|(1<<v) for u,v in E]; nE=len(E)
def e(mask): return sum(1 for x in Em if mask&x==x)
pc=[bin(i).count('1') for i in range(1<<n)]
bad=[]
for j in range(1,6):
    for m in range(0,n+1):
        c=0;P1=0;P2=0;Nb=0
        for mask in range(1<<n):
            s=pc[mask]
            if s==m and R[mask]>=2*j: c+=nE-e(mask)
            if s==m+1 and R[mask]>=2*j+2: c-=2*e(mask)
            if s==m+2 and R[mask]>=2*j+2: c-=e(mask)
            if s==m+2:
                for x in Em:
                    if mask&x==x:
                        rr=R[mask&~x]
                        if rr==2*j and R[mask]==2*j: P2+=1
                        if R[mask]==2*j+2 and rr==2*j-2: Nb+=1
            if s==m and R[mask]==2*j:
                for u,v in E:
                    iu,iv=mask>>u&1,mask>>v&1
                    if iu and not iv and R[mask|1<<v]==2*j: P1+=1
                    if iv and not iu and R[mask|1<<u]==2*j: P1+=1
        if Nb>P1 or c<0: bad.append((j,m,c,P1,P2,Nb))
        if c!=P1+P2-Nb: print("identity mismatch",j,m)
print("cases with Nbad>P1 or c<0:",bad)
