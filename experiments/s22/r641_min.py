# Minimise the C627 exception: delete cells while Q_F2 >= 3 and nu_ind <= 2 persist.
import itertools
exec(open('r627_tight.py').read().split('rng=random.Random')[0])
H=[(0,1,4),(0,2,3),(0,4,1),(1,3,1),(2,4,0),(3,0,1)]; dims=[4,5,5]
changed=True
while changed:
    changed=False
    for e in list(H):
        H2=[x for x in H if x!=e]
        if nuind(H2)<=2 and subrank_ge(dims,H2,3):
            H=H2; changed=True; break
print("minimal:",H,"nu_ind",nuind(H),"nu",nu3(H))
