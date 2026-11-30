import sys,json,random
exec(open('r271.py').read().split("\nif __name__=='__main__'")[0])
side=json.load(open('r271_side.json')); sh=lambda m: (m&1)|((m>>1)<<7)
R5=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
random.seed(9); same=0; N=8
for _ in range(N):
    i,j=random.randrange(5),random.randrange(5); xa,ca=random.choice(side[i]); xb,cb=random.choice(side[j])
    g=list(R5[i])+[z<<10 for z in R5[j]]+[xa|(xb<<10)]
    a=fo7([g])[0]
    qs=[list(c) for c in ca]+[[sh(m) for m in c] for c in cb]+[[]]
    line=' '.join('%d '%len(c)+' '.join(map(str,c)) for c in qs)
    b=tuple(map(int,subprocess.run(['sat/fo7'],input=line+'\n',capture_output=True,text=True).stdout.split()))
    same+=(a==b)
print('side-construction vs generic conversion, (maxdim, admissible) equal in',same,'of',N)
