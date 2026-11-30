# check: the pi's realised by adapted bases (g, s) for f=u2 cover all order-one survivors with f=4
import json, itertools
exec(open('r78.py').read().split("\nif __name__=='__main__':")[0])
E=[1,4,10,11,12,2]   # e-basis order used in r76: u1,u4,p,q,r,u2
pos={v:i for i,v in enumerate(E)}
def inv6(rows):
    return inv_T(rows)
cands=set(c for f,c in json.load(open('r76_pass1.json')) if f==4)
ok=[tuple(g) for g in json.load(open('r78_ok.json'))]
syms=[]
for bits in range(64):
    s=[[0]*3 for _ in range(3)]; n=0
    for i in range(3):
        for j in range(i,3):
            s[i][j]=s[j][i]=(bits>>n)&1; n+=1
    syms.append(s)
real={}
for g in gl3():
    m=[sum(1<<pos[NV[j]] for j in range(3) if (g[i]>>j)&1) for i in range(3)]
    for s in syms:
        l=[(1<<pos[LV[i]]) for i in range(3)]
        for i in range(3):
            for j in range(3):
                if s[i][j]: l[i]^=m[j]
        M=[l[0],m[0],l[1],m[1],l[2],m[2]]
        Mi=inv6(M)   # rows of M^{-1}
        # N' = M^{-T}: N'_{a j} = (M^{-1})_{j a};  pi_jk = sum_i N'_{2i,j}N'_{2i+1,k}+N'_{2i,k}N'_{2i+1,j}
        Np=[[ (Mi[j]>>a)&1 for j in range(6)] for a in range(6)]
        comb=0
        for n,(j,k) in enumerate(itertools.combinations(range(6),2)):
            v=0
            for i in range(3): v^=(Np[2*i][j]&Np[2*i+1][k])^(Np[2*i][k]&Np[2*i+1][j])
            if v: comb|=1<<n
        real.setdefault(comb,set()).add(g)
hit=cands&set(real)
print('order-one survivors with f=u2:',len(cands),' realised by adapted bases:',len(hit))
bad=[c for c in hit if not (real[c]&set(ok))]
print('survivor pi whose adapted pairings are all outside the 24 tested:',len(bad))
print('distinct pi from the 24 tested pairings (any s):',len([c for c in real if real[c]&set(ok)]),' of which survivors:',len([c for c in hit if real[c]&set(ok)]))
