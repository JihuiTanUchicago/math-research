# Minimal order-3 tight 0/1 support with nu = 3 but Q = 2 (every field, proof in notes round 627):
# T = e000 + e111 + e222 + e102. F2 SAT check plus tightness labels.
exec(open('r572_subrank.py').read().split('tests = {')[0])
H=[(0,0,0),(1,1,1),(2,2,2),(1,0,2)]
print("F2: Q>=2", subrank_ge([3,3,3],H,2), " Q>=3", subrank_ge([3,3,3],H,3))
al=[0,1,5]; be=[10,3,6]; ga=[-10,-4,-11]
print("tight labels sum zero:", all(al[a]+be[b]+ga[c]==0 for a,b,c in H), "injective:", len(set(al))==len(set(be))==len(set(ga))==3)
