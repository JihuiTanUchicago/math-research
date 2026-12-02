# Extract the F2 restriction maps realising Q = 3 for the C627 exception.
exec(open('r572_subrank.py').read().split('tests = {')[0].replace("res = s.solve(); s.delete(); return res","res = s.solve(); m=s.get_model() if res else None; s.delete(); return (res,m,A,B,C)"))
H=[(0,1,4),(0,2,3),(0,4,1),(1,3,1),(2,4,0),(3,0,1)]
res,m,A,B,C=subrank_ge([4,5,5],H,3)
S=set(x for x in m if x>0)
for name,X in (('A',A),('B',B),('C',C)):
    for i,row in enumerate(X): print(name,i,[1 if v in S else 0 for v in row])
