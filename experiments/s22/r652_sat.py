# Is Q(C_L) >= k+1 for balanced colourings (where Q~ >= k+1)? F2 SAT.
import itertools, sys
exec(open('r572_subrank.py').read().split('tests = {')[0])
exec('def cells_from_cols'+open('r652_bal.py').read().split('def cells_from_cols')[1].split('def proper')[0])
def tens(cols):
    cells=cells_from_cols(cols)
    maps=[{v:i for i,v in enumerate(sorted({c[f] for c in cells},key=str))} for f in range(3)]
    return [tuple(maps[f][c[f]] for f in range(3)) for c in cells],[len(m) for m in maps]
cases={'C7_223':(0,1,0,1,2,0,2),'C9_333':(0,1,2,0,1,2,0,1,2),'C9_234':(0,1,0,1,2,1,2,1,2)}
name=sys.argv[1]; cols=cases[name]
assert all(cols[i]!=cols[(i+1)%len(cols)] for i in range(len(cols)))
H,d=tens(cols); k=len(cols)//2
print(name,"counts",[cols.count(f) for f in range(3)],"Q>=k",subrank_ge(d,H,k),"Q>=k+1",subrank_ge(d,H,k+1),flush=True)
