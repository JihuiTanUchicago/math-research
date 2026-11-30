from itertools import combinations,product
import numpy as np
from collections import Counter
N=9; FULL=(1<<N)-1
def mul(A,B):
    C=set()
    for a in A:
        for b in B:
            if not a&b:C.symmetric_difference_update((a|b,))
    return C
def bits(v):
    while v:
        b=v&-v; yield b.bit_length()-1; v^=b
def basis(vs):
    d={}
    for v in vs:
        while v:
            p=v.bit_length()-1
            if p not in d:d[p]=v;break
            v^=d[p]
    return d
def project(T,a,b):
    d=basis([a,b]);im=[]
    for i in range(N):
        v=1<<i
        for p,w in sorted(d.items(),reverse=True):
            if v>>p&1:v^=w
        im.append({1<<j for j in bits(v)})
    out=set()
    for t in T:
        z={0}
        for i in bits(t):z=mul(z,im[i])
        out^=z
    return out
def gamma2(T):
    R=set()
    for u,v in combinations(T,2):
        if not u&v:R^={u|v}
    return R
def supp(T):
    return len(basis([sum(1<<(t^(1<<i)) for t in T if t>>i&1) for i in range(N)]))
def classify(T,label):
    G=gamma2(T);dual={FULL^v for v in G}
    tab=[[0]*N for _ in range(N)]
    for t in dual:
        for i,j in combinations(bits(t),2):tab[i][j]^=t^(1<<i)^(1<<j);tab[j][i]=tab[i][j]
    contract=[]
    for a in range(1<<N):
        row=[0]*N
        for i in bits(a):
            for j in range(N):row[j]^=tab[i][j]
        vals=[0]*(1<<N)
        for b in range(1,1<<N):
            bit=b&-b;vals[b]=vals[b^bit]^row[bit.bit_length()-1]
        contract.append(vals)
    hist=Counter();arr=np.zeros(1<<(2*N),dtype=np.int64);count=0
    for a in range(1,1<<N):
        for b in range(a+1,1<<N):
            if a^b<b:continue
            count+=1
            if contract[a][b]:continue
            R=project(T,a,b);assert not gamma2(R)
            s=supp(R);hist[s]+=1
            if s<=6:
                for u,v in ((a,b),(b,a),(a,a^b),(a^b,a),(b,a^b),(a^b,b)):
                    arr[u|(v<<N)]=1
    print(label,'planes',count,'gamma2-zero support histogram',sorted(hist.items()),'admissible ordered bases',int(arr.sum()),flush=True)
    return arr
def fwht(a):
    a=a.copy();h=1
    while h<len(a):
        v=a.reshape(-1,2*h);x=v[:,:h].copy();y=v[:,h:].copy();v[:,:h]=x+y;v[:,h:]=x-y;h*=2
    return a
def main():
    ts=[{(1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3)) for b in range(3)} for a in range(3)]
    ts.append(ts[0]^ts[1]^ts[2]);ts += [ts[i]^ts[j] for i,j in combinations(range(3),2)]
    A=[classify(t,i) for i,t in enumerate(ts)]
    for i,a in enumerate(A):np.savetxt('set%d.txt'%i,np.flatnonzero(a),fmt='%d')
    for i in (4,5,6):
        h=Counter()
        for a in range(1,1<<N):
            R=project(ts[i],a,0)
            if not gamma2(R) and supp(R)<=6:h[supp(R)]+=1
        print('even slice',i,'admissible lines',h,'zero admissible',not gamma2(ts[i]) and supp(ts[i])<=6,flush=True)
    hats=list(map(fwht,A[:4]))
    numerator=sum(int(a)*int(b)*int(c)*int(d) for a,b,c,d in zip(*hats));den=1<<(2*N);assert numerator%den==0
    print('exact ordered radical coefficient-map triples',numerator//den,flush=True)
if __name__=='__main__':main()
