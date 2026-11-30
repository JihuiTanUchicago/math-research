import re
src=open('r147.py').read()
src=src.replace("total=0; first=None","total=0; first=None; DEC=set()").replace("    total+=cnt\n","    total+=cnt\n    if cnt: DEC.add(frozenset(s)|{0})\n")
src=src.split("print('total solutions")[0].replace("    if cnt: print(' killer'","    if 0: print(' killer'")
exec(src)
xm=7
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
K_all={frozenset(s)|{0} for s in kill}
res={'split':0,'nonsplit, K\' decomposable':0,'nonsplit, K\' barren':0}
for K in DEC:
    Kp=span([x for x in K if x and not x&xm]+[x&xm for x in K if x&xm])
    assert Kp in K_all
    if Kp==K: res['split']+=1
    elif Kp in DEC: res["nonsplit, K' decomposable"]+=1
    else: res["nonsplit, K' barren"]+=1; ex=(K,Kp)
print('K3: decomposable killers',len(DEC),res)
if res["nonsplit, K' barren"]:
    K,Kp=ex; print(' example: K =',[fmt(lin(x)) for x in sorted(K) if x][:2],'-> split K\' =',[fmt(lin(x)) for x in sorted(Kp) if x][:2])
barren=K_all-DEC; print('barren killers:',[[fmt(lin(x)) for x in sorted(K) if x][:2] for K in barren])
