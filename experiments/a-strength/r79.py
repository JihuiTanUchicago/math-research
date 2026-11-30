# Round 79: positive controls for run2 (joint order-two test).
import json, time, random
exec(open('r78f.py').read().split("\nif __name__=='__main__':")[0])
random.seed(79)
Lc=[0,1,2,3,4,5]; Lmc=63
def rl(): 
    while True:
        v=random.getrandbits(13)
        if v: return lin(v)
def build(D):
    Tn=set()
    for a in range(6):
        for m in mul({1<<Lc[a]},D[a]): xor(Tn,m)
    z=set()
    for i in range(3):
        for m in mul(D[2*i],D[2*i+1]): xor(z,m)
    assert not z
    if any(not m&Lmc for m in Tn): return None
    D0=[set() for _ in range(6)]; T2=set(); T3=set()
    for m in Tn:
        c=bin(m&Lmc).count('1')
        if c==1: xor(D0[Lc.index((m&Lmc).bit_length()-1)],m&~Lmc)
        elif c==2: T2.add(m)
        else: T3.add(m)
    return dict(L=Lc,Lm=Lmc,Wv=list(range(6,13)),D0=D0,T2=T2,T3=T3,Tn=Tn)
res={}
t0=time.time()
for trial in range(12):
    kind=trial%3
    if kind==0:      # each pair shares a linear factor
        D=[]
        for i in range(3):
            lam=rl(); D+=[mul(lam,rl()),mul(lam,rl())]
    elif kind==1:    # C4 identity across pairs 1,2 ; pair 3 shares a factor
        p,q,r,s=rl(),rl(),rl(),rl(); lam=rl()
        D=[mul(p,q),mul(r,s),mul(p,r),mul(q,s),mul(lam,rl()),mul(lam,rl())]
    else:            # one side zero in two pairs (slices), third generic sharing factor
        lam=rl()
        D=[mul(rl(),rl())|mul(rl(),rl()) ,set(),set(),mul(rl(),rl()),mul(lam,rl()),mul(lam,rl())]
    S=build(D)
    r=run2(S)
    print(trial,kind,r,'%.0fs'%(time.time()-t0),flush=True)
    if time.time()-t0>200: break
# negative control: perturb a planted T by a monomial of Lsp-degree 3 only reachable... (m1 m2 m3 = vars 1,3,5)
