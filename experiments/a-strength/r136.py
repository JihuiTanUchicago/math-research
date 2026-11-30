import itertools,random,collections,time,sys,json
exec(open('r135.py').read().split("mx=0\nfor fam in")[0].replace("for _ in range(120):","for _ in range(0):").replace("print('t=1,","pass #"))
rng=random.Random(136); t0=time.time(); tab=collections.Counter(); top=[]; viol=0; allt=collections.Counter()
while time.time()-t0<150:
    fam=rng.choice(['low','low3']); P,C=fam_point(fam); td=tdim(P); allt[td]+=1
    if td<76: continue
    s=stab(C)
    if s<81-td: viol+=1
    (l1,m1,A1,B1),(l2,m2,A2,B2)=P
    key=(td,s,lam(C),arank(A1),arank(A2),arank(A1^A2),arank(B1),arank(B2))
    tab[key]+=1
    if td>=79: top.append({'key':key,'A1':sorted(A1),'B1':sorted(B1),'A2':sorted(A2),'B2':sorted(B2),'C':sorted(C)})
print('samples',sum(allt.values()),'tangent dim histogram (>=70):',{k:v for k,v in sorted(allt.items()) if k>=70})
print('Lemma O violations:',viol)
print('(tangent, stab, lambda, rkA1, rkA2, rk(A1+A2), rkB1, rkB2): count')
for k in sorted(tab,reverse=True): print(' ',k,tab[k])
json.dump(top,open('r136_top.json','w'))
