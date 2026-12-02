import itertools, math
exec(open('r580_asym.py').read().split('# sanity')[0])
def run(name,parts,E):
    h=hstar(support(parts,E)); print(f"{name}: |E| {len(E)} nu {nu(E)} VC {vc(sum(len(p) for p in parts),E)} Q~ {2**h:.4f}")
# path P_k with vertices cycling through parts 0,1,2
for k in range(2,8):
    vs=list(range(k+1)); parts=[[v for v in vs if v%3==i] for i in range(3)]
    run(f"path {k} edges",parts,[(i,i+1) for i in range(k)])
for k in [3,6,9]:
    vs=list(range(k)); parts=[[v for v in vs if v%3==i] for i in range(3)]
    run(f"cycle C{k}",parts,[(min(i,(i+1)%k),max(i,(i+1)%k)) for i in range(k)])
# single edge, star K_{1,3}
run("edge",[[0],[1],[]],[(0,1)])
run("star K13",[[0],[1,2,3],[]],[(0,1),(0,2),(0,3)])
run("K_{2,2}",[[0,1],[2,3],[]],[(0,2),(0,3),(1,2),(1,3)])
run("K_{3,3}",[[0,1,2],[3,4,5],[]],[(a,b) for a in range(3) for b in range(3,6)])
run("triangle",[[0],[1],[2]],[(0,1),(1,2),(0,2)])
