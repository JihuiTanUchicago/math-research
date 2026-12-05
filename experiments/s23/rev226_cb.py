# Referee check of the char-2 Cauchy-Binet identity for P (R226).
# Fields: F2, F4 (elements 0..3, x^2=x+1), and control F3 (identity should FAIL).
import itertools, random, sys
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

# F4 tables: elements a0 + a1*w encoded as a0 | a1<<1, w^2 = w + 1
def f4mul(a, b):
    a0, a1 = a & 1, a >> 1; b0, b1 = b & 1, b >> 1
    c0 = (a0 & b0) ^ (a1 & b1)
    c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1)
    return c0 | (c1 << 1)
F4M = [[f4mul(a, b) for b in range(4)] for a in range(4)]

class Field:
    def __init__(self, name):
        self.name = name
        if name == 'F2': self.n = 2; self.add = lambda a, b: a ^ b; self.mul = lambda a, b: a & b; self.neg = lambda a: a
        elif name == 'F4': self.n = 4; self.add = lambda a, b: a ^ b; self.mul = lambda a, b: F4M[a][b]; self.neg = lambda a: a
        elif name == 'F3': self.n = 3; self.add = lambda a, b: (a + b) % 3; self.mul = lambda a, b: (a * b) % 3; self.neg = lambda a: (-a) % 3
    def rnd(self): return random.randrange(self.n)

def sgn(p):
    s = 1; p = list(p)
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]: s = -s
    return s

def P(F, S, q):
    tot = 0
    perms = list(itertools.permutations(range(q)))
    for s in perms:
        for t in perms:
            pr = 1
            for i in range(q):
                pr = F.mul(pr, S[i][s[i]][t[i]])
                if pr == 0: break
            tot = F.add(tot, pr)
    return tot

def det(F, M):
    q = len(M); tot = 0
    for p in itertools.permutations(range(q)):
        pr = 1
        for i in range(q): pr = F.mul(pr, M[i][p[i]])
        if sgn(p) < 0: pr = F.neg(pr)
        tot = F.add(tot, pr)
    return tot

def apply(F, A, B, C, T, n1, n2, n3, q):
    # (A x B x C) T
    R = [[[0] * q for _ in range(q)] for _ in range(q)]
    # contract stepwise
    X = [[[0] * n3 for _ in range(n2)] for _ in range(q)]
    for a in range(q):
        for i in range(n1):
            if A[a][i]:
                for j in range(n2):
                    for k in range(n3):
                        X[a][j][k] = F.add(X[a][j][k], F.mul(A[a][i], T[i][j][k]))
    Y = [[[0] * n3 for _ in range(q)] for _ in range(q)]
    for a in range(q):
        for b in range(q):
            for j in range(n2):
                if B[b][j]:
                    for k in range(n3):
                        Y[a][b][k] = F.add(Y[a][b][k], F.mul(B[b][j], X[a][j][k]))
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for k in range(n3):
                    R[a][b][c] = F.add(R[a][b][c], F.mul(C[c][k], Y[a][b][k]))
    return R

def cols(M, J): return [[row[j] for j in J] for row in M]

def check(F, n1, n2, n3, q, trials, sparse=False):
    bad = 0
    for _ in range(trials):
        T = [[[F.rnd() if not sparse or random.random() < 0.4 else 0 for _ in range(n3)] for _ in range(n2)] for _ in range(n1)]
        # random matrices, sometimes with repeated columns to stress the non-injective case
        def rm(n):
            M = [[F.rnd() for _ in range(n)] for _ in range(q)]
            if random.random() < 0.3 and n >= 2:
                a, b = random.sample(range(n), 2)
                for r in range(q): M[r][b] = M[r][a]
            return M
        A, B, C = rm(n1), rm(n2), rm(n3)
        lhs = P(F, apply(F, A, B, C, T, n1, n2, n3, q), q)
        rhs = 0
        for J1 in itertools.combinations(range(n1), q):
            d1 = det(F, cols(A, J1))
            if d1 == 0: continue
            for J2 in itertools.combinations(range(n2), q):
                d2 = det(F, cols(B, J2))
                if d2 == 0: continue
                for J3 in itertools.combinations(range(n3), q):
                    d3 = det(F, cols(C, J3))
                    if d3 == 0: continue
                    sub = [[[T[a][b][c] for c in J3] for b in J2] for a in J1]
                    rhs = F.add(rhs, F.mul(F.mul(d1, d2), F.mul(d3, P(F, sub, q))))
        if lhs != rhs: bad += 1
    return bad

if __name__ == "__main__":
  for F in [Field('F2'), Field('F4'), Field('F3')]:
      for (n1, n2, n3, q, tr) in [(3, 3, 3, 2, 300), (4, 3, 4, 2, 200), (4, 4, 4, 3, 100), (5, 4, 3, 3, 60), (4, 4, 4, 4, 15)]:
        b = check(F, n1, n2, n3, q, tr)
        b2 = check(F, n1, n2, n3, q, max(tr // 3, 5), sparse=True)
        print(F.name, (n1, n2, n3, q), 'trials', tr + max(tr // 3, 5), 'mismatches', b + b2, flush=True)
