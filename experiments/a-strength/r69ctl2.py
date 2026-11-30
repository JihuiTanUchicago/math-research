# Positive control for r69 (dependent case): T'' = e0*A1 + e1*B2 + e2*A2 with A1 B1 = A2 B2.
import json
def lin(*idx): return {1<<i for i in idx}
def pm_(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
p=lin(4,1); q=lin(5); r=lin(6,0); s=lin(7,8)
A1=pm_(p,q); B1=pm_(r,s); A2=pm_(p,r); B2=pm_(q,s)
assert pm_(A1,B1)==pm_(A2,B2) and pm_(A1,B1)
Tpp=pm_(lin(0),A1)^pm_(lin(1),B2)^pm_(lin(2),A2)
src=open('r69.py').read()
src=src.replace("exec(open('r65.py').read().split(\"bad=json.load\")[0])","exec(open('r65.py').read().split(\"bad=json.load\")[0]); T0=TPP")
src=src.replace("kill=[tuple(sorted(rref(k).values())) for k in json.load(open('r62_killers.json'))['killers']]","kill=[(1,2,4)]")
src=src.replace("for alpha in range(1,8):","for alpha in [1]:").replace("print('classes (L3, alpha):',30*7,stats","print('control classes: 1',stats").replace("r69_out.json","ctl69_out.json")
exec(compile(src,'ctl69','exec'),{'TPP':Tpp})
