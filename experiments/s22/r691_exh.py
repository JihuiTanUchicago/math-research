# Round 691: exhaustive check on unrescued supports: enumerate up to N full restrictions; does any degenerate to a
# monomial restriction?  How many full restrictions exist, how many are monomial?
import sys, re, ast
from r690_retry import solutions, degenerates
for line in open('r691_unres.txt'):
    H0 = ast.literal_eval(re.match(r'UNRESCUED (\[.*\])', line).group(1))
    tot = mono = deg = 0
    for H, B, C in solutions(H0, int(sys.argv[1])):
        d = len(B); tot += 1; mono += (B.sum() + C.sum() == 2 * d)
        if degenerates(H, B, C, d): deg += 1
    print('support', H0, 'full restrictions', tot, 'monomial', mono, 'degenerating to monomial', deg, flush=True)
