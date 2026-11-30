# r331.py: verify the bitmask witnesses of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md by exterior multiplication
from itertools import combinations
def fam_xor(n): return {frozenset(s) for s in combinations(range(n),4) if s[0]^s[1]^s[2]^s[3]==0}
def fam_ap(n):
    Q=set()
    for a in range(n):
        for d in range(1,n):
            s=frozenset((a+i*d)%n for i in range(4))
            if len(s)==4: Q.add(s)
    return Q
def check(name,n,Q,wit):
    pairs=list(combinations(range(n),2)); acc=set()
    for A,B in wit:
        for i,p in enumerate(pairs):
            if A>>i&1:
                for j,q in enumerate(pairs):
                    if B>>j&1 and not set(p)&set(q): acc^={frozenset(p+q)}
    print(name,n,'products',len(wit),'OK' if acc==Q else 'MISMATCH')
check('XOR',8,fam_xor(8),[(194854378,200736540),(167406023,64723380)])
check('AP',8,fam_ap(8),[(17143679,268365815),(255831966,67085295)])
check('AP',9,fam_ap(9),[(54978324990,2154448524),(1570841905,64820323202),(22337377411,7225336377)])
check('AP',10,fam_ap(10),[(16927699409632,17804038074058),(31084403343859,32699133681257),(10674648473551,8101626134381),(24768387392369,16644953474249)])
x10=fam_xor(8)|{frozenset((8,9,a,a+1)) for a in (0,2,4,6)}
print('XOR10 = XOR8 + x8x9(...):', x10==fam_xor(10))
