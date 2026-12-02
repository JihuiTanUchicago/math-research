# Q(W (+) W) and odd-cycle tensors over F3 (one-hot SAT, r608_sat3.Qge_sat) and F2 (r572 subrank_ge).
import sys
exec(open('r608_sat3.py').read().split('\nif __name__')[0].split('\n# ---')[0].split('\nfor ')[0])
W=[(0,0,1),(0,1,0),(1,0,0)]
def dsum(*Ts):
    cells=[]; off=[0,0,0]
    for T,d in Ts:
        cells+= [tuple(c[f]+off[f] for f in range(3)) for c in T]; off=[off[f]+d[f] for f in range(3)]
    return cells, off
which=sys.argv[1]; P=int(sys.argv[2]) if len(sys.argv)>2 else 3
if which=='ww':
    H,d=dsum((W,[2,2,2]),(W,[2,2,2]))
    print(f"F{P}: Q(W+W)>=3 ?", Qge_sat(d,H,3,P), flush=True)
elif which=='www':
    H,d=dsum((W,[2,2,2]),(W,[2,2,2]),(W,[2,2,2]))
    print("F3: Q(W+W+W)>=4 ?", Qge_sat(d,H,4,3), flush=True)
if which=='c5':
    sys.argv=['x']; exec(open('r645_cyc.py').read().split('for comps in')[0].split("exec(open('r572_subrank.py')")[0]+"\n"+'def cycle_cells'+open('r645_cyc.py').read().split('def cycle_cells')[1].split('for comps in')[0])
    H,d=tensor([5]); print("F3: Q(C5)>=3 ?", Qge_sat(d,H,3,3), flush=True)
