"""A decomposable dual on a row pencil, with a binary certificate for the coupled map."""
from functools import lru_cache
from itertools import combinations
from mixed_joint import slots

# Integers encode the constant and alpha bits in F2[alpha]/(alpha^2+alpha+1).
M=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
tri=list(combinations(range(21),3))

def nullspace(rows):
    rows=[r[:] for r in rows]
    piv=[]
    for j in range(21):
        k=len(piv)
        i=next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if i is None: continue
        rows[k],rows[i]=rows[i],rows[k]
        u=(0,1,3,2)[rows[k][j]]
        rows[k]=[M[u][a] for a in rows[k]]
        for i,row in enumerate(rows):
            if i!=k and row[j]:
                mul=M[row[j]]
                rows[i]=[a^mul[b] for a,b in zip(row,rows[k])]
        piv.append(j)
    out=[]
    for j in range(21):
        if j in piv: continue
        b=[0]*21
        b[j]=1
        for i,k in enumerate(piv): b[k]=rows[i][j]
        out.append(b)
    return sorted(out,key=lambda x:sum(bool(v) for v in x))

def det(a,b,c,i,j,k):
    return (M[a[i]][M[b[j]][c[k]]^M[b[k]][c[j]]] ^
            M[a[j]][M[b[i]][c[k]]^M[b[k]][c[i]]] ^
            M[a[k]][M[b[i]][c[j]]^M[b[j]][c[i]]])

@lru_cache(None)
def coords(row):
    return [tuple(i for i in range(21) if q>>(2+i)&1) for q in row]

def probe(linears,targets,weights=(1,2),certificate=True):
    u,v=weights
    matrix=[[(u if x>>(2+i)&1 else 0)^(v if y>>(2+i)&1 else 0)
             for i in range(21)] for x,y in linears]
    k=nullspace(matrix)
    target=[(w,q) for w,row in zip(weights,targets) if w for q in coords(tuple(sorted(row)))]
    for a,b,c in combinations(k,3):
        value=0
        for w,q in target: value^=M[w][det(a,b,c,*q)]
        if not value: continue
        if not certificate: return True
        bit=value&-value
        coeff=[det(a,b,c,*q) for q in tri]
        return [r*len(tri)+i for r,w in enumerate(weights) for i,h in enumerate(coeff) if M[w][h]&bit]
    return None
