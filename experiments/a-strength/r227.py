import itertools,subprocess,collections,sys
exec(open('r217.py').read().split("C5=[(i")[0])
# variables: v1..v3 = 0..2, x1..x3 = 3..5, u1..u3 = 6..8
n=9; T=[]
for s in itertools.permutations(range(3)): T.append((1<<s[0])|(1<<(3+s[1]))|(1<<(6+s[2])))
nm=['v1','v2','v3','x1','x2','x3','u1','u2','u3']
sat=[]; st=collections.Counter(); tried=0
for k in (3,4):
    for S in itertools.combinations(range(9),k):
        Sm=sum(1<<i for i in S)
        if not all(t&Sm for t in T): continue
        arr=list(arrangements(list(S),2)); tried+=1
        res=batchN([(n,a+[-2,-2],T) for a in arr],'r227',20,6); st.update(res)
        for a,r in zip(arr,res):
            if r=='s SATISFIABLE': sat.append([nm[i] if i>=0 else '-' for i in a])
print('det_3 (9 variables), 2 pairs, variable forms: covering sets tried',tried,dict(st)); print('SAT arrangements:',sat[:8])
