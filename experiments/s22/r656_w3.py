# F2 check: Q(W+W+W) >= 4 ?
exec(open('r572_subrank.py').read().split('tests = {')[0])
W=[(0,0,1),(0,1,0),(1,0,0)]
H=[tuple(c[f]+2*k for f in range(3)) for k in range(3) for c in W]
print("F2: Q(W^3)>=4 ?", subrank_ge([6,6,6],H,4), flush=True)
