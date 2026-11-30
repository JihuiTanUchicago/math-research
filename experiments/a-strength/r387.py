# r387.py (round 373): check of the line picture (section 26): the yzw-type part of sum_t alpha_t Tr(t P) equals the XOR
# over monomials m of P of the set alpha^{third group} placed on the line L(m) in the invariant plane (d1, d2) = (j-i, k-lam i).
import random
p,lam=11,3; rnd=random.Random(5); bad=0
for trial in range(3000):
    P=set()
    for _ in range(rnd.randint(1,6)):
        G=rnd.choice(['yz','yw','zw']); P^={(G,rnd.randrange(p),rnd.randrange(p))}
    al={g:{i for i in range(p) if rnd.random()<0.3} for g in 'yzw'}
    # direct: for t and m of complementary groups, class invariants of the cubic y_i z_j w_k
    direct={}
    for G,u,v in P:
        third=[g for g in 'yzw' if g not in G][0]
        for t in al[third]:
            idx={G[0]:u,G[1]:v,third:t}; i,j,k=idx['y'],idx['z'],idx['w']
            key=((j-i)%p,(k-lam*i)%p); direct[key]=direct.get(key,0)^1
    D={k for k,v in direct.items() if v}
    # line picture
    line={}
    for G,u,v in P:
        if G=='yz':
            pts=[((v-u)%p,(k-lam*u)%p) for k in al['w']]          # horizontal d1 = s
        elif G=='yw':
            pts=[((j-u)%p,(v-lam*u)%p) for j in al['z']]          # vertical d2 = s'
        else:
            pts=[((u-i)%p,(v-lam*i)%p) for i in al['y']]          # slope lam line d2 - lam d1 = v - lam u
        for q in pts: line[q]=line.get(q,0)^1
    L={k for k,v in line.items() if v}
    if D!=L: bad+=1
print('random checks 3000, mismatches',bad)
