from phase_c_check import mds
from collections import Counter
def gamma(p):
    states={0}
    for a in range(p):
        new=set(states)
        for b in range(p):
            e=(1<<a)|(1<<(p+b))|(1<<(2*p+(a+b)%p))|(1<<(3*p+(a+2*b)%p))
            new^={s|e for s in states if not s&e}
        states=new
    sizes=Counter(s.bit_count()//4 for s in states)
    return max(sizes),sorted(sizes.items())
if __name__=='__main__':
    for p in (3,5,7):print('MDS',p,'gamma height and nonzero coefficients per degree',gamma(p),flush=True)
