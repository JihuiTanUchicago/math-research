"""Round 1663 (R704 / F354): the linear quartic phase e(lt/16), lt = integer lift of a classical linear form l (values 0, 1).
Claim: T of e(lt/16) is the full rank-1 tensor l (x) l (x) l (x) l (all entries, repeated indices included), so its L-part has support |supp l|
while its partition rank is 1 and it is a function of one degree-1 polynomial. Hence the coordinate-support version of C1493b fails (F354).
Also: the coordinate phase e(|x|/16) (integer sum, not mod 2) has T = diagonal with N ones (partition rank N by Naslund 2020)."""
import itertools, random
import r1661_pairint as P

def check(N, trials, seed):
    P.N = N; rng = random.Random(seed); bad = 0; tot = 0; diagbad = 0
    for _ in range(trials):
        l = [rng.randrange(2) for _ in range(N)]
        if not any(l): l[0] = 1
        val = lambda y: (sum(l[i] for i in range(N) if y >> i & 1) % 2) / 16
        T = P.form_of(val)
        for idx in itertools.product(range(N), repeat=4):
            tot += 1; bad += T[idx] != (l[idx[0]] & l[idx[1]] & l[idx[2]] & l[idx[3]])
    T = P.form_of(lambda y: bin(y).count('1') / 16)
    for idx in itertools.product(range(N), repeat=4):
        diagbad += T[idx] != (1 if len(set(idx)) == 1 else 0)
    return bad, tot, diagbad

if __name__ == '__main__':
    for N, tr in ((4, 15), (5, 10), (6, 6)):
        b, t, d = check(N, tr, 1663 + N)
        print('N =', N, 'e(lt/16) versus l^4: mismatches', b, 'of', t, '; e(|x|/16) versus diagonal: mismatches', d)
