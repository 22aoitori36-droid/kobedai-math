from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import comb, prod, gcd, isqrt

D = range(1, 7)
def P(n, cond):
    c = sum(1 for t in product(D, repeat=n) if cond(t))
    return F(c, 6**n)

# p3
assert P(3, lambda t: t[0] < t[1] < t[2]) == F(5, 54)
assert P(3, lambda t: max(t) == 4) == F(37, 216)
assert P(3, lambda t: prod(t) % 4 == 0) == F(5, 8)
assert 6**3 - sum(1 for t in product(D, repeat=3) if prod(t) % 4 == 0) == 81

# p7 octagon
tri = list(combinations(range(8), 3))
assert len(tri) == 56
def isright(t, n):
    return any((b - a) % n == n // 2 for a, b in combinations(t, 2))
assert sum(isright(t, 8) for t in tri) == 24
def sides(t, n):
    return sum(1 for a, b in combinations(t, 2) if (b - a) % n in (1, n - 1))
assert sum(sides(t, 8) == 0 for t in tri) == 16
assert sum(sides(t, 8) == 2 for t in tri) == 8
assert sum(sides(t, 8) == 1 for t in tri) == 32

# prb-01 max/min, n rolls
for n in range(1, 7):
    assert P(n, lambda t: max(t) <= 5) == F(5**n, 6**n)
    assert P(n, lambda t: max(t) == 5) == F(5**n - 4**n, 6**n)
    assert P(n, lambda t: max(t) == 5 and min(t) == 2) == F(4**n - 2*3**n + 2**n, 6**n)
assert P(3, lambda t: max(t) == 5 and min(t) == 2) == F(1, 12)  # 18/216

# prb-02
assert P(3, lambda t: prod(t) % 3 == 0) == F(19, 27)
assert P(3, lambda t: sum(t) % 3 == 0) == F(1, 3)
assert P(3, lambda t: sum(t) % 3 == 0 and prod(t) % 3 == 0) == F(7, 27)

# prb-03  1,2 -> +2, else -1
def walk(n):
    res = {}
    for t in product(D, repeat=n):
        pos = 0; path = []
        for x in t:
            pos += 2 if x <= 2 else -1
            path.append(pos)
        res[t] = path
    return res
w3 = walk(3)
assert F(sum(1 for p in w3.values() if p[-1] == 0), 6**3) == F(4, 9)
w6 = walk(6)
assert F(sum(1 for p in w6.values() if p[-1] == 0), 6**6) == F(80, 243)
assert F(sum(1 for p in w6.values() if p[-1] == 0 and 0 not in p[:-1]), 6**6) == F(32, 243)
assert all(p[k] != 0 for p in w6.values() for k in (0, 1, 3, 4))  # only at multiples of 3

# prb-04 number of 6s even
def p4(n):
    return P(n, lambda t: t.count(6) % 2 == 0)
for n in range(1, 7):
    assert p4(n) == F(1, 2) + F(1, 2) * F(2, 3)**n
assert p4(1) == F(5, 6) and p4(2) == F(13, 18)
pf = lambda n: F(1, 2) + F(1, 2) * F(2, 3)**n
assert [n for n in range(1, 50) if pf(n) - F(1, 2) < F(1, 100)][0] == 10

# prb-05 conditional: die 1,2 -> A (R3 W2) else B (R2 W3); draw 2 without replacement
tot = F(0); r1 = F(0); r1A = F(0); rr = F(0); rrA = F(0)
for d in D:
    box = ['R']*3 + ['W']*2 if d <= 2 else ['R']*2 + ['W']*3
    for i, j in permutations(range(5), 2):
        pr = F(1, 6) * F(1, 20)
        tot += pr
        if box[i] == 'R':
            r1 += pr
            if d <= 2: r1A += pr
            if box[j] == 'R':
                rr += pr
                if d <= 2: rrA += pr
assert tot == 1
assert r1 == F(7, 15)
assert r1A / r1 == F(3, 7)
assert rr / r1 == F(5, 14)
assert rrA / rr == F(3, 5)

# prb-06 lottery 10 with 3 wins, A,B,C draw in order
ws = list(permutations(range(10), 3))
win = lambda x: x < 3
n6 = len(ws)
assert F(sum(win(t[1]) for t in ws), n6) == F(3, 10)
assert F(sum(sum(map(win, t)) == 1 for t in ws), n6) == F(21, 40)
pc = F(sum(win(t[2]) for t in ws), n6)
pac = F(sum(win(t[2]) and win(t[0]) for t in ws), n6)
assert pac / pc == F(2, 9)

# prb-07 balls R4 W3 B2
balls = ['R']*4 + ['W']*3 + ['B']*2
c3 = list(combinations(range(9), 3))
assert F(sum(len({balls[i] for i in c}) == 3 for c in c3), len(c3)) == F(2, 7)
assert F(sum([balls[i] for i in c].count('R') == 1 for c in c3), len(c3)) == F(10, 21)
perms = list(permutations(range(9)))
from collections import Counter
cnt = Counter()
for p in perms:
    seen = 0
    for k, i in enumerate(p, 1):
        if balls[i] == 'B':
            seen += 1
            if seen == 2:
                cnt[k] += 1; break
for k in range(2, 10):
    assert F(cnt[k], len(perms)) == F(k - 1, 36)
assert sum(F(cnt[k], len(perms)) for k in range(2, 6)) == F(5, 18)

# prb-08 circular
def canon_rot(seq):
    n = len(seq)
    return min(tuple(seq[i:] + seq[:i]) for i in range(n))
people = 'ABCDxyz'  # A-D boys, x,y,z girls
circ = {canon_rot(list(p)) for p in permutations(people)}
assert len(circ) == 720
def ok(c):
    n = len(c)
    return all(not (c[i] in 'xyz' and c[(i+1) % n] in 'xyz') for i in range(n))
assert sum(ok(c) for c in circ) == 144
def canon_neck(seq):
    s = list(seq); r = s[::-1]
    return min(canon_rot(s), canon_rot(r))
neck = {canon_neck(p) for p in set(permutations('RBBWWWW'))}
assert len(neck) == 9
# also: girls-not-adjacent, A and x adjacent? (not used)

# prb-09
sols = [(x, y, 10 - x - y) for x in range(11) for y in range(11 - x)]
assert len(sols) == 66
assert sum(all(v >= 1 for v in s) for s in sols) == 36
assert sum(all(v <= 5 for v in s) for s in sols) == 21

# prb-10 dodecagon
import math
pts = [(math.cos(2*math.pi*k/12), math.sin(2*math.pi*k/12)) for k in range(12)]
t12 = list(combinations(range(12), 3))
assert len(t12) == 220
def d2(a, b): return round((pts[a][0]-pts[b][0])**2 + (pts[a][1]-pts[b][1])**2, 9)
assert sum(len({d2(a, b), d2(b, c), d2(a, c)}) <= 2 for a, b, c in t12) == 52
def kind(t):
    a, b, c = t
    s = sorted([d2(a, b), d2(b, c), d2(a, c)])
    v = s[0] + s[1] - s[2]
    return 'R' if abs(v) < 1e-7 else ('O' if v < 0 else 'A')
ks = Counter(kind(t) for t in t12)
assert ks['O'] == 120 and ks['R'] == 60 and ks['A'] == 40
assert sum(len({d2(a, b), d2(b, c), d2(a, c)}) == 1 for a, b, c in t12) == 4

# prb-11 lattice paths (0,0)->(6,4)
def paths(avoid):
    from functools import lru_cache
    @lru_cache(None)
    def f(x, y):
        if (x, y) in avoid: return 0
        if (x, y) == (0, 0): return 1
        s = 0
        if x > 0: s += f(x-1, y)
        if y > 0: s += f(x, y-1)
        return s
    return f(6, 4)
assert paths(()) == 210
assert 210 - paths(((2, 2),)) == 90
assert 210 - paths(((4, 3),)) == 105
assert paths(((2, 2), (4, 3))) == 69

# prb-12 subsets without consecutive
def a(n):
    return sum(1 for m in range(2**n) if m & (m >> 1) == 0)
assert a(4) == 8
for n in range(1, 15):
    assert a(n+2) == a(n+1) + a(n)
assert a(1) == 2 and a(2) == 3 and a(10) == 144
assert sum(1 for m in range(2**10) if m & (m >> 1) == 0 and bin(m).count('1') == 3) == 56
assert comb(8, 3) == 56

# prb-13 divisors of 1800
divs = [d for d in range(1, 1801) if 1800 % d == 0]
assert 1800 == 2**3 * 3**2 * 5**2
assert len(divs) == 36 and sum(divs) == 6045 == 15 * 13 * 31
issq = lambda m: isqrt(m)**2 == m
assert F(sum(issq(d) for d in divs), 36) == F(2, 9)
assert F(sum(issq(x*y) for x in divs for y in divs), 1296) == F(25, 162)
assert 2 in divs and 8 in divs and issq(16)

# prb-14 expected score
E1 = F(7, 2)
E2 = sum(max(F(k), E1) for k in D) / 6
assert E2 == F(17, 4)
E3 = sum(max(F(k), E2) for k in D) / 6
assert E3 == F(14, 3)
# brute: check thresholds optimal among all policies for 2 rolls
best = max(sum((F(k) if k in keep else E1) for k in D) / 6
           for r in range(7) for keep in combinations(D, r))
assert best == E2

# prb-15 janken 3 players until single winner
def rps_step(m):
    # returns dict remaining count -> prob, for m players
    out = Counter()
    for hands in product(range(3), repeat=m):
        s = set(hands)
        if len(s) != 2:
            out[m] += F(1, 3**m)
        else:
            a, b = s
            winner = a if (a - b) % 3 == 2 else b  # a beats b if a == b-1 mod 3
            out[hands.count(winner)] += F(1, 3**m)
    return out
st3 = rps_step(3)
assert st3[1] == F(1, 3) and st3[2] == F(1, 3) and st3[3] == F(1, 3)
st2 = rps_step(2)
assert st2[1] == F(2, 3)
dist = {3: F(1)}
for n in range(1, 12):
    new = Counter(); done = F(0)
    for m, pr in dist.items():
        for k, q in rps_step(m).items():
            if k == 1: done += pr * q
            else: new[k] += pr * q
    assert done == F(2*n - 1, 3**n), n
    if n == 2: assert done == F(1, 3)
    assert new.get(2, 0) == F(n, 3**n)
    dist = new

# prb-16 derangements
def der(n):
    return sum(1 for p in permutations(range(n)) if all(p[i] != i for i in range(n)))
assert der(4) == 9 and der(5) == 44
fix = Counter(sum(p[i] == i for i in range(5)) for p in permutations(range(5)))
assert F(fix[0], 120) == F(11, 30)
assert fix[1] == 45
assert F(fix[0] + fix[1], 120) == F(89, 120)

# prb-17 product multiple of 10 / 30
for n in range(1, 7):
    assert P(n, lambda t: prod(t) % 10 == 0) == 1 - F(1, 2)**n - F(5, 6)**n + F(1, 3)**n
    assert P(n, lambda t: prod(t) % 30 == 0) == F(6**n - 5**n - 4**n + 2**(n+1) - 1, 6**n)
assert P(3, lambda t: prod(t) % 30 == 0) == F(7, 36)
q = lambda n: F(6**n - 5**n - 4**n + 2**(n+1) - 1, 6**n)
assert q(5) < F(1, 2) < q(6)
assert [n for n in range(1, 40) if q(n) > F(1, 2)][0] == 6
assert all(q(n+1) > q(n) for n in range(1, 40))
print("all asserts passed")

# extra checks used in solutions
assert sum(1 for t in product(D, repeat=3) if prod(t) % 30 == 0) == 42
assert sum(1 for t in product(D, repeat=3) if prod(t) % 30 == 0 and t.count(5) == 1) == 39
assert sum(1 for t in product(D, repeat=2) if prod(t) % 30 == 0) == 2
assert sum(1 for t in product(D, repeat=3) if sum(t) % 3 == 0 and prod(t) % 3 == 0) == 56
assert sum(issq(x*y) for x in divs for y in divs) == 200
assert [fix[k] for k in range(6)] == [44, 45, 20, 10, 0, 1]
assert 120 - 120 + 60 - 20 + 5 - 1 == 44
assert sum(1 for t in product(D, repeat=2) if max(t) == 5 and min(t) == 2) == 2
# octagon direct: x+y+z=5 positive -> 6, *8/3 = 16
assert comb(4, 2) * 8 // 3 == 16
# x fixed count for prb-09
assert sum(1 for s in sols if all(v <= 5 for v in s) and s[0] == 0) == 1
for n in range(4, 13):
    for k in range(0, 5):
        assert sum(1 for m in range(2**n) if m & (m >> 1) == 0 and bin(m).count('1') == k) == comb(n - k + 1, k)
# prb-05 alt
assert F(3, 7) * F(2, 4) + F(4, 7) * F(1, 4) == F(5, 14)
print("extra asserts passed")
print("prob: all asserts passed")
