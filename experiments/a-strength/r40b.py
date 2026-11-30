from r40 import *
rng=random.Random(47)
for N in (4,5,6,7,8):
    cnt={}; ex=None
    for t in range(150):
        d=rng.choice([1,2,3,4])
        forms=[]
        for _ in range(d):
            kind=rng.random()
            if kind<0.3: forms.append(form_from_pairs([tuple(rng.sample(range(N),2))]))
            elif kind<0.6: forms.append({(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<0.25})
            else: forms.append({(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<0.5})
        forms=[F for F in forms if F]
        if not forms: continue
        dPh,dP=dim_Phat(forms,N); e=dPh-dP; cnt[e]=cnt.get(e,0)+1
        if e>0 and ex is None: ex=(dP,dPh,[sorted((m&-m).bit_length()-1 for m in [x])+[x.bit_length()-1] for F in forms for x in sorted(F)][:8])
    print("N",N,"excess distribution",dict(sorted(cnt.items())),"" if ex is None else "first example with excess: dimP %d dimPhat %d"%(ex[0],ex[1]))
