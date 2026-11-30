from itertools import product, combinations
from pilot import Exterior, mul, cyclic_ap, xor_planes
def rank(rows):
    piv={}
    for row in rows:
        while row:
            j=row.bit_length()-1
            if j in piv: row ^= piv[j]
            else: piv[j]=row; break
    return len(piv)
def flatten_ranks(m,T):
    out=[]
    for (a,b,c,d) in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        rows=[0]*(m*m)
        for v in T: rows[m*v[a]+v[b]] ^= 1<<(m*v[c]+v[d])
        out.append(rank(rows))
    return out
def low_rank(m):
    B=[[0,0,1],[1,0,1],[0,1,0]]
    T=set()
    for i,k in product(range(m),repeat=2): T^={(i,i,k,k)}
    for i,j,l in product(range(m),repeat=3):
        if j//3==l//3 and B[j%3][l%3]:T^={(i,j,i,l)}
    return T
def mds(p):return {(a,b,(a+b)%p,(a+2*b)%p) for a,b in product(range(p),repeat=2)}
def verify_witness(n,Q,cert):
    e=Exterior(n);out=set()
    for a,b in cert:out^=mul(e.decode2(a),e.decode2(b))
    assert out==Q
if __name__=='__main__':
    for m in (6,12,18,24,30,36):
        T=low_rank(m);rs=flatten_ranks(m,T);assert rs==[m*m]*3
        print('two-product family',m,'flatten ranks',rs,'terms',len(T))
    for p in (3,5,7,11,13,17,19,23,29,31):
        T=mds(p);rs=flatten_ranks(p,T);assert len(T)==p*p and rs==[p*p]*3
        for a in range(p):
            sl=[v[1:] for v in T if v[0]==a];assert len(sl)==p
            assert all(len({s[i] for s in sl})==p for i in range(3))
        orbit={(a,b,(a+b)%p,(a+2*b)%p) for a,b in product(range(p),repeat=2)};assert orbit==T
        print('MDS family',p,'flatten ranks',rs,'one-slice lower bound',p,'translation orbit',len(orbit))
    for n,f,cert in [(8,xor_planes,[(194854378,200736540),(167406023,64723380)]),(8,cyclic_ap,[(17143679,268365815),(255831966,67085295)]),(9,cyclic_ap,[(54978324990,2154448524),(1570841905,64820323202),(22337377411,7225336377)]),(10,cyclic_ap,[(16927699409632,17804038074058),(31084403343859,32699133681257),(10674648473551,8101626134381),(24768387392369,16644953474249)])]:
        verify_witness(n,f(n),cert);print('archived witness verified',f.__name__,n,len(cert))
