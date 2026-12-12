# Independent verification for batch D (確率・場合の数)
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, factorial, gcd, prod
import sympy as sp

res = []
def chk(name, got, exp):
    ok = (got == exp)
    res.append((name, ok))
    print(("OK  " if ok else "NG  ") + name, got, "" if ok else f"(stated {exp})")

D6 = range(1, 7)

# prb-01
for n in range(2, 6):
    tot = 6**n
    c1 = c2 = c3 = 0
    for t in product(D6, repeat=n):
        if max(t) <= 5: c1 += 1
        if max(t) == 5: c2 += 1
        if max(t) == 5 and min(t) == 2: c3 += 1
    chk(f"prb-01 n={n}", (F(c1, tot), F(c2, tot), F(c3, tot)),
        (F(5, 6)**n, F(5**n-4**n, 6**n), F(4**n-2*3**n+2**n, 6**n)))

# prb-02
c = [0, 0, 0]
for a, b, cc in product(D6, repeat=3):
    p3 = a*b*cc % 3 == 0; s3 = (a+b+cc) % 3 == 0
    c[0] += p3; c[1] += s3; c[2] += p3 and s3
chk("prb-02", tuple(F(x, 216) for x in c), (F(19, 27), F(1, 3), F(7, 27)))

# prb-06
L = [1]*3 + [0]*7
cnt = [0, 0, 0, 0]; tot = 0
for t in permutations(range(10), 3):
    w = [L[i] for i in t]; tot += 1
    cnt[0] += w[1]; cnt[1] += sum(w) == 1; cnt[2] += w[2]; cnt[3] += w[2] and w[0]
chk("prb-06", (F(cnt[0], tot), F(cnt[1], tot), F(cnt[3], cnt[2])), (F(3, 10), F(21, 40), F(2, 9)))

# prb-09
s = [(x, y, 10-x-y) for x in range(11) for y in range(11-x)]
chk("prb-09", (len(s), sum(min(v) >= 1 for v in s), sum(max(v) <= 5 for v in s)), (66, 36, 21))

# prb-18
ws = set(permutations("aaabbcd"))
def adj(w, ch): return any(w[i] == w[i+1] == ch for i in range(len(w)-1))
chk("prb-18", (len(ws), sum(not adj(w, 'a') for w in ws), sum(not adj(w, 'a') and not adj(w, 'b') for w in ws)), (420, 120, 96))

# prb-19
rects = [(x1, x2, y1, y2) for x1, x2 in combinations(range(6), 2) for y1, y2 in combinations(range(5), 2)]
sq = [r for r in rects if r[1]-r[0] == r[3]-r[2]]
contX = lambda r: r[0] <= 1 and r[1] >= 2 and r[2] <= 1 and r[3] >= 2
chk("prb-19", (len(rects), len(sq), sum(map(contX, rects)), sum(map(contX, sq))), (150, 40, 48, 11))

# prb-20
nums = [100*a+10*b+c for a, b, c in permutations(range(6), 3) if a != 0]
chk("prb-20", (len(nums), sum(x % 2 == 0 for x in nums), sum(x % 3 == 0 for x in nums), sum(x % 6 == 0 for x in nums)), (100, 52, 40, 20))

# prb-21
pk = {}
pos = list(combinations(range(1, 11), 3))
for k in range(1, 9): pk[k] = F(sum(min(p) == k for p in pos), len(pos))
chk("prb-21", (pk[1], pk[2], all(pk[k] == F((10-k)*(9-k), 240) for k in pk), sum(k*v for k, v in pk.items())),
    (F(3, 10), F(7, 30), True, F(11, 4)))

# prb-34
kinds = [len(set(t)) for t in product(D6, repeat=4)]
chk("prb-34", (F(kinds.count(4), 1296), F(kinds.count(2), 1296), F(kinds.count(3), 1296)), (F(5, 18), F(35, 216), F(5, 9)))

# prb-35
arr = [c for c in combinations(range(9), 3)]
def ok2(c): return all(c[i+1]-c[i] > 1 for i in range(2))
def ok3(c):
    s = ['W']*9
    for i in c: s[i] = 'B'
    return 'WWW' not in ''.join(s)
chk("prb-35", (len(arr), sum(map(ok2, arr)), sum(map(ok3, arr))), (84, 35, 10))

# prb-36
adjp = [(1, 2), (2, 3), (4, 5), (5, 6)]; opp = [(1, 4), (2, 5), (3, 6)]
people = ['A', 'm2', 'm3', 'B', 'f2', 'f3']; male = {'A', 'm2', 'm3'}
c = [0, 0, 0]
for p in permutations(people):
    seat = {p[i]: i+1 for i in range(6)}
    if tuple(sorted((seat['A'], seat['B']))) in opp: c[0] += 1
    ms = {seat[x] for x in male}
    a = any(u in ms and v in ms for u, v in adjp); o = any(u in ms and v in ms for u, v in opp)
    c[1] += not a; c[2] += (not a and not o)
chk("prb-36", tuple(c), (144, 216, 72))

# prb-37
c = [0, 0, 0]
for t in product(D6, repeat=3):
    s = sorted(t); tri = s[2] < s[0]+s[1]
    if tri:
        c[2] += 1
        if len(set(t)) == 1: c[0] += 1
        elif len(set(t)) == 2: c[1] += 1
chk("prb-37", tuple(F(x, 216) for x in c), (F(1, 36), F(7, 24), F(37, 72)))

# p3
c = [0, 0, 0]
for a, b, cc in product(D6, repeat=3):
    c[0] += a < b < cc; c[1] += max(a, b, cc) == 4; c[2] += a*b*cc % 4 == 0
chk("p3", tuple(F(x, 216) for x in c), (F(5, 54), F(37, 216), F(5, 8)))

# p7: regular octagon
import cmath
def polypts(n): return [cmath.exp(2j*cmath.pi*k/n) for k in range(n)]
def angles(P, tri):
    out = []
    for i in range(3):
        a, b, c_ = P[tri[i]], P[tri[(i+1) % 3]], P[tri[(i+2) % 3]]
        v1, v2 = b-a, c_-a
        out.append((v1.real*v2.real+v1.imag*v2.imag))
    return out
P8 = polypts(8); T8 = list(combinations(range(8), 3))
right = sum(any(abs(d) < 1e-9 for d in angles(P8, t)) for t in T8)
def shares(t, n): return any((t[j]-t[i]) % n in (1, n-1) for i, j in [(0, 1), (0, 2), (1, 2)])
chk("p7", (len(T8), right, sum(not shares(t, 8) for t in T8)), (56, 24, 16))

# prb-03
def walk(n):
    tot = F(0); tot_first = F(0)
    for t in product([0, 1], repeat=n):
        pr = prod(F(1, 3) if x else F(2, 3) for x in t)
        posn = 0; hits = []
        for x in t:
            posn += 2 if x else -1; hits.append(posn == 0)
        if hits[-1]:
            tot += pr
            if not any(hits[:-1]): tot_first += pr
    return tot, tot_first
chk("prb-03", (walk(3)[0], walk(6)[0], walk(6)[1]), (F(4, 9), F(80, 243), F(32, 243)))

# prb-04
def pn(n): return sum(F(comb(n, k))*F(1, 6)**k*F(5, 6)**(n-k) for k in range(0, n+1, 2))
nmin = next(n for n in range(1, 100) if pn(n)-F(1, 2) < F(1, 100))
chk("prb-04", (pn(1), pn(2), all(pn(n) == F(1, 2)+F(1, 2)*F(2, 3)**n for n in range(1, 12)), nmin), (F(5, 6), F(13, 18), True, 10))

# prb-05
PE = F(1, 3)*F(3, 5)+F(2, 3)*F(2, 5)
PG = F(1, 3)*F(3, 5)*F(2, 4)+F(2, 3)*F(2, 5)*F(1, 4)
chk("prb-05", (PE, F(1, 3)*F(3, 5)/PE, PG/PE), (F(7, 15), F(3, 7), F(5, 14)))

# prb-07
balls = 'RRRRWWWBB'
tr = list(combinations(range(9), 3))
c1 = sum(len({balls[i] for i in t}) == 3 for t in tr); c2 = sum(sum(balls[i] == 'R' for i in t) == 1 for t in tr)
bp = list(combinations(range(1, 10), 2))
pk = {k: F(sum(max(p) == k for p in bp), 36) for k in range(2, 10)}
chk("prb-07", (F(c1, 84), F(c2, 84), all(pk[k] == F(k-1, 36) for k in pk), sum(pk[k] for k in range(2, 6))), (F(2, 7), F(10, 21), True, F(5, 18)))

# prb-08
def canon_rot(s):
    return min(tuple(s[i:]+s[:i]) for i in range(len(s)))
P7 = ['M1', 'M2', 'M3', 'M4', 'F1', 'F2', 'F3']
circ = {canon_rot(list(p)) for p in permutations(P7)}
noadj = sum(all(not (s[i][0] == 'F' and s[(i+1) % 7][0] == 'F') for i in range(7)) for s in circ)
def canon_dih(s):
    s = list(s); c = []
    for t in (s, s[::-1]):
        c += [tuple(t[i:]+t[:i]) for i in range(len(t))]
    return min(c)
neck = {canon_dih(p) for p in set(permutations('RBBWWWW'))}
chk("prb-08", (len(circ), noadj, len(neck)), (720, 144, 9))

# prb-11
from functools import lru_cache
def paths(forb):
    @lru_cache(None)
    def N(x, y):
        if (x, y) in forb: return 0
        if x == 0 and y == 0: return 1
        r = 0
        if x > 0: r += N(x-1, y)
        if y > 0: r += N(x, y-1)
        return r
    return N(6, 4)
allp = paths(frozenset()); viaP = allp - paths(frozenset({(2, 2)}))
chk("prb-11", (allp, viaP, paths(frozenset({(2, 2), (4, 3)}))), (210, 90, 69))

# prb-13
Dv = [d for d in range(1, 1801) if 1800 % d == 0]
issq = lambda x: int(x**0.5+0.5)**2 == x
chk("prb-13", (len(Dv), sum(Dv), F(sum(map(issq, Dv)), len(Dv)), F(sum(issq(a*b) for a in Dv for b in Dv), len(Dv)**2)),
    (36, 6045, F(2, 9), F(25, 162)))

# prb-14
E1 = F(7, 2)
E2 = sum(max(F(k), E1) for k in D6)/6
E3 = sum(max(F(k), E2) for k in D6)/6
chk("prb-14", (E1, E2, [k for k in D6 if k < E1], E3), (F(7, 2), F(17, 4), [1, 2, 3], F(14, 3)))

# prb-16
def der(n): return sum(all(p[i] != i for i in range(n)) for p in permutations(range(n)))
fix5 = [sum(1 for i in range(5) if p[i] == i) for p in permutations(range(5))]
chk("prb-16", (der(2), der(3), der(4), F(fix5.count(0), 120), F(fix5.count(0)+fix5.count(1), 120)), (1, 2, 9, F(11, 30), F(89, 120)))

# prb-22
surj = [f for f in product(range(3), repeat=6) if len(set(f)) == 3]
c2 = len({tuple(f.count(b) for b in range(3)) for f in surj})
c3 = len({frozenset(frozenset(i for i in range(6) if f[i] == b) for b in range(3)) for f in surj})
c4 = len({tuple(sorted(f.count(b) for b in range(3))) for f in surj})
chk("prb-22", (len(surj), c2, c3, c4), (540, 10, 90, 3))

# prb-23: cube rotations
faces = ['U', 'D', 'F', 'B', 'L', 'R']
# generate rotation group as permutations of face indices
def rotx(c):  # about L-R axis: U->F->D->B->U
    U, D, Fr, B, L, R = c; return (B, Fr, U, D, L, R)
def roty(c):  # about U-D axis: F->R->B->L->F
    U, D, Fr, B, L, R = c; return (U, D, L, R, B, Fr)
G = {tuple(range(6))}; frontier = [tuple(range(6))]
while frontier:
    g = frontier.pop()
    for h in (rotx(g), roty(g)):
        if h not in G: G.add(h); frontier.append(h)
assert len(G) == 24
adjF = [(i, j) for i in range(6) for j in range(i+1, 6) if {i, j} not in ({0, 1}, {2, 3}, {4, 5})]
def count_cube(ncol_total, k_used):
    seen = set(); cnt = 0
    for col in product(range(ncol_total), repeat=6):
        if len(set(col)) != k_used: continue
        if any(col[i] == col[j] for i, j in adjF): continue
        key = min(tuple(col[g[i]] for i in range(6)) for g in G)
        if key not in seen: seen.add(key); cnt += 1
    return cnt
chk("prb-23", (count_cube(6, 6), count_cube(5, 5), count_cube(6, 4)), (30, 15, 90))

# prb-24
def champ(nmax):
    pA = {}
    from collections import defaultdict
    st = {(0, 0): F(1)}
    for g in range(1, nmax+1):
        ns = defaultdict(F); won = F(0)
        for (a, b), p in st.items():
            for da, db, q in ((1, 0, F(1, 2)), (0, 1, F(1, 3)), (0, 0, F(1, 6))):
                na, nb = a+da, b+db
                if na == 3: won += p*q
                elif nb == 3: pass
                else: ns[(na, nb)] += p*q
        pA[g] = won; st = ns
    return pA
pA = champ(5)
chk("prb-24", (pA[4], pA[5], sum(pA.values())), (F(3, 16), F(3, 16), F(1, 2)))

# prb-25
def bags(n):
    from collections import defaultdict
    st = {('R', 'R', 'W', 'W'): F(1)}  # A=(a1,a2), B=(b1,b2)
    dist = []
    for _ in range(n):
        ns = defaultdict(F)
        for s, p in st.items():
            A, B = list(s[:2]), list(s[2:])
            for i in range(2):
                for j in range(2):
                    A2 = A[:]; B2 = B[:]; A2[i], B2[j] = B[j], A[i]
                    ns[tuple(sorted(A2))+tuple(sorted(B2))] += p/4
        st = ns
        r = defaultdict(F)
        for s, p in st.items(): r[s[:2].count('R')] += p
        dist.append(r)
    return dist
d = bags(8)
okq = all(d[n-1][1] == F(2, 3)*(1-F(-1, 2)**n) for n in range(1, 9))
okp = all(d[n-1][2] == F(1, 6)*(1-F(-1, 2)**(n-1)) for n in range(1, 9))
chk("prb-25", (d[0][2], d[1][2], okq, okp), (0, F(1, 4), True, True))

# prb-26
def p26(n):
    lt = le = 0
    for a, b, c_ in product(range(1, n+1), repeat=3):
        lt += a < b < c_; le += a <= b <= c_
    return F(lt, n**3), F(le, n**3)
ok = all(p26(n) == (F((n-1)*(n-2), 6*n*n), F((n+1)*(n+2), 6*n*n)) for n in range(3, 9))
nm = next(n for n in range(3, 100) if F((n+1)*(n+2), 6*n*n) < F(1, 5))
chk("prb-26", (ok, nm), (True, 16))

# prb-27
P6 = ['a1', 'a2', 'b1', 'b2', 'c1', 'c2']
def adjc(s, i, j, circ):
    n = len(s)
    return any((s[k][0] == s[(k+1) % n][0]) and (circ or k+1 < n) for k in range(n))
lin = list(permutations(P6))
e1 = sum(abs(s.index('a1')-s.index('a2')) == 1 for s in lin)
anyadj = sum(any(s[k][0] == s[k+1][0] for k in range(5)) for s in lin)
circ6 = {canon_rot(list(p)) for p in permutations(P6)}
noadjc = sum(not any(s[k][0] == s[(k+1) % 6][0] for k in range(6)) for s in circ6)
chk("prb-27", (e1, anyadj, 720-anyadj, noadjc), (240, 480, 240, 32))

# prb-28
g2 = [gcd(a, b) for a, b in product(D6, repeat=2)]
g3 = [gcd(gcd(a, b), c_) for a, b, c_ in product(D6, repeat=3)]
chk("prb-28", (F(g2.count(1), 36), F(sum(g2), 36), F(g3.count(1), 216)), (F(23, 36), F(61, 36), F(181, 216)))

# prb-29
pT = F(2, 100)*F(95, 100)+F(98, 100)*F(10, 100)
chk("prb-29", (pT, F(2, 100)*F(95, 100)/pT,
               F(2, 100)*F(95, 100)**2/(F(2, 100)*F(95, 100)**2+F(98, 100)*F(10, 100)**2)), (F(117, 1000), F(19, 117), F(361, 557)))

# prb-38: enumerate tournament structures
pl = list(range(8))  # A=0, B=1
def pairings(s):
    if not s: yield []; return
    a = s[0]
    for i in range(1, len(s)):
        for r in pairings(s[1:i]+s[i+1:]): yield [(a, s[i])]+r
structs = []
for pr in pairings(pl):
    for blk in pairings(list(range(4))):
        structs.append((pr, blk))
# canonical: set of two blocks, each a set of two pairs
canon = {frozenset(frozenset(frozenset(pr[i]) for i in b) for b in blk) for pr, blk in structs}
n1 = len(canon)
n2 = sum(any(frozenset({0, 1}) in blk for blk in c) for c in canon)
def pmeet(c):
    blks = [list(b) for b in c]
    for b in blks:
        for m in b:
            if m == frozenset({0, 1}): return F(1)
    bA = next(b for b in blks if any(0 in m for m in b)); bB = next(b for b in blks if any(1 in m for m in b))
    return F(1, 4) if bA is bB else F(1, 16)
chk("prb-38", (n1, n2, sum(pmeet(c) for c in canon)/n1), (315, 45, F(1, 4)))

# prb-39
pR2 = F(2, 3)*F(1, 2)+F(1, 3)*F(1, 4)
pR3 = pR2*F(2, 3)+(1-pR2)*F(1, 3)
pR1R3 = F(2, 3)*(F(1, 2)*F(2, 3)+F(1, 2)*F(1, 3))
chk("prb-39", (pR2, pR3, pR1R3/pR3), (F(5, 12), F(17, 36), F(12, 17)))

# prb-40
def p40(n, k):
    return F(prod(range(n-k+2, n+1)), n**(k-1))*F(k-1, n)
def p40f(n, k): return F(factorial(n)*(k-1), factorial(n-k+1)*n**k)
def p40brute(n, k):
    c = 0
    for t in product(range(n), repeat=k):
        if len(set(t[:k-1])) == k-1 and t[k-1] in t[:k-1]: c += 1
    return F(c, n**k)
ok = all(p40brute(n, k) == p40f(n, k) for n in range(2, 6) for k in range(2, n+2))
def q(k): return F(prod(range(11-k, 11)), 10**k)
km = next(k for k in range(1, 12) if 1-q(k) > F(1, 2))
chk("prb-40", (p40brute(5, 3), ok, km), (F(8, 25), True, 5))

# prb-41
def ab(n):
    pAw = F(0); pBw = F(0); cont = F(1)
    for k in range(n):
        pAw += cont*F(1, 6); cont *= F(5, 6)
        pBw += cont*F(1, 3); cont *= F(2, 3)
    return pAw, pBw, cont
ok = all(ab(n)[:2] == (F(3, 8)*(1-F(5, 9)**n), F(5, 8)*(1-F(5, 9)**n)) for n in range(1, 10))
nm = next(n for n in range(1, 50) if ab(n)[2] <= F(1, 100))
chk("prb-41", (F(5, 9)*F(1, 6), ok, nm), (F(5, 54), True, 8))

# prb-42 (formula check via Euler: V=8+70, E=28+2*70+8 (arcs), F=E-V+1 inside)
V = 8+70; E = 28+2*70+8; Fin = E-V+2-1
chk("prb-42", (comb(8, 2), comb(8, 4), Fin), (28, 70, 99))

# prb-43
q1 = sum(1 for t in permutations(range(1, 10), 4) if t[0] < t[1] < t[2] < t[3])
q2 = sum(1 for t in permutations(range(1, 10), 4) if t[0] < t[1] < t[2] and t[2] > t[3])
def mount(n):
    c = 0
    for p in permutations(range(1, n+1)):
        k = p.index(n)
        if 1 <= k <= n-2 and all(p[i] < p[i+1] for i in range(k)) and all(p[i] > p[i+1] for i in range(k, n-1)): c += 1
    return c
chk("prb-43", (q1, q2, all(mount(n) == 2**(n-1)-2 for n in range(3, 8))), (126, 378, True))

# prb-44
def p44(n): return F(3*comb(n, 3), comb(n+3, 4))
vals = {n: p44(n) for n in range(3, 60)}
mx = max(vals.values())
chk("prb-44", (p44(3), all(p44(n+1)/p44(n) == F(n*(n+1), (n-2)*(n+4)) for n in range(3, 40)), sorted(n for n in vals if vals[n] == mx), mx),
    (F(1, 5), True, [8, 9], F(28, 55)))

# prb-45
def lot(n, m, k):
    c = t = 0
    L = [1]*m+[0]*(n-m)
    for p in permutations(range(n)):
        t += 1; c += L[p[k-1]]
    return F(c, t)
ok1 = all(lot(n, m, k) == F(m, n) for n in range(2, 6) for m in range(1, n) for k in range(1, n+1))
def cond(n, m, k):
    L = [1]*m+[0]*(n-m); num = den = 0
    for p in permutations(range(n)):
        if L[p[k-1]]:
            den += 1; num += L[p[0]]
    return F(num, den)
ok2 = all(cond(n, m, k) == F(m-1, n-1) for n in range(2, 6) for m in range(1, n) for k in range(2, n+1))
def rule3():
    from collections import defaultdict
    st = {2: F(1)}; out = []
    for _ in range(3):
        ns = defaultdict(F); w = F(0)
        for h, p in st.items():
            tot = h+3
            if h: w += p*F(h, tot); ns[h-1] += p*F(h, tot)
            ns[h] += p*F(3, tot)
        out.append(w); st = ns
    return out
chk("prb-45", (ok1, ok2, rule3()), (True, True, [F(2, 5), F(17, 50), F(279, 1000)]))

# prb-10: regular 12-gon
P12 = polypts(12); T12 = list(combinations(range(12), 3))
def d2(a, b): return round(abs(P12[a]-P12[b])**2, 9)
iso = sum(len({d2(t[0], t[1]), d2(t[0], t[2]), d2(t[1], t[2])}) < 3 for t in T12)
obt = sum(any(d < -1e-9 for d in angles(P12, t)) for t in T12)
chk("prb-10", (len(T12), iso, obt), (220, 52, 120))

# prb-12
def nocons(n): return [s for r in range(n+1) for s in combinations(range(1, n+1), r) if all(s[i+1]-s[i] > 1 for i in range(len(s)-1))]
a = [len(nocons(n)) for n in range(1, 11)]
chk("prb-12", (a[:4], all(a[i+2] == a[i+1]+a[i] for i in range(8)), a[9], sum(len(s) == 3 for s in nocons(10))), ([2, 3, 5, 8], True, 144, 56))

# prb-15: janken
def jk(k):  # returns dict outcome -> prob for k players: number of winners (0 = aiko)
    from collections import Counter
    c = Counter()
    for hands in product(range(3), repeat=k):
        s = set(hands)
        if len(s) != 2: c[k] += 1  # aiko: same count remains
        else:
            a, b = sorted(s)
            win = a if (a, b) in ((0, 1),) else (b if (a, b) == (0, 2) else a)
            # 0=rock,1=scissors,2=paper: rock beats scissors, scissors beats paper, paper beats rock
            # pairs: (0,1)->0 wins; (1,2)->1 wins; (0,2)->2 wins
            win = {(0, 1): 0, (1, 2): 1, (0, 2): 2}[(a, b)]
            c[sum(h == win for h in hands)] += 1
    return {kk: F(v, 3**k) for kk, v in c.items()}
J3 = jk(3); J2 = jk(2)
def endp(N):
    from collections import defaultdict
    st = {3: F(1)}; out = []
    for _ in range(N):
        ns = defaultdict(F); e = F(0)
        for s, p in st.items():
            for t, q_ in (J3 if s == 3 else J2).items():
                if t == 1: e += p*q_
                else: ns[t] += p*q_
        out.append(e); st = ns
    return out
ep = endp(10)
chk("prb-15", ((J3[1], J3[2], J3[3]), ep[1], all(ep[n-1] == F(2*n-1, 3**n) for n in range(1, 11))), ((F(1, 3), F(1, 3), F(1, 3)), F(1, 3), True))

# prb-17
def p17(n):
    c10 = c30 = 0
    for t in product(D6, repeat=n):
        X = prod(t); c10 += X % 10 == 0; c30 += X % 30 == 0
    return F(c10, 6**n), F(c30, 6**n)
ok = all(p17(n) == (1-F(1, 2)**n-F(5, 6)**n+F(1, 3)**n, F(6**n-5**n-4**n+2**(n+1)-1, 6**n)) for n in range(1, 6))
def P30(n): return F(6**n-5**n-4**n+2**(n+1)-1, 6**n)
nm = next(n for n in range(1, 30) if P30(n) > F(1, 2))
chk("prb-17", (ok, nm, P30(3)), (True, 6, F(7, 36)))

# prb-30
qq = [F(1)]
for n in range(1, 8): qq.append(sum(qq[n-k] for k in range(1, 7) if n-k >= 0)/6)
# brute for small n
def q30b(n):
    tot = F(0)
    def rec(s, p):
        nonlocal tot
        if s == n: tot += p; return
        if s > n: return
        for d in D6: rec(s+d, p/6)
    rec(0, F(1)); return tot
chk("prb-30", ([qq[i] for i in (1, 2, 3)], all(qq[n] == F(7**(n-1), 6**n) for n in range(1, 7)), qq[7], q30b(7)),
    ([F(1, 6), F(7, 36), F(49, 216)], True, F(7**6-6**6, 6**7), F(7**6-6**6, 6**7)))

# prb-31
def sq(n):
    v = [F(1), F(0), F(0), F(0)]  # A B C D
    for _ in range(n):
        nv = [F(0)]*4
        for i in range(4):
            nv[(i+1) % 4] += v[i]/3; nv[(i-1) % 4] += v[i]/3; nv[(i+2) % 4] += v[i]/3
        v = nv
    return v
ok = all(sq(n) == [F(1, 4)+F(3, 4)*F(-1, 3)**n] + [F(1, 4)-F(1, 4)*F(-1, 3)**n]*3 for n in range(0, 10))
chk("prb-31", (sq(2)[0], ok), (F(1, 3), True))

# prb-32
def p32(n):
    tr = list(combinations(range(1, n+1), 3))
    return F(sum(max(t) for t in tr), len(tr)), F(sum(max(t)-min(t) for t in tr), len(tr))
tr10 = list(combinations(range(1, 11), 3))
chk("prb-32", (F(sum(max(t) == 7 for t in tr10), 120), all(p32(n) == (F(3*(n+1), 4), F(n+1, 2)) for n in range(3, 12))), (F(1, 8), True))

# prb-33
def p33(n):
    subs = [frozenset(s) for r in range(n+1) for s in combinations(range(n), r)]
    pairs = [(A, B) for A in subs for B in subs if not (A & B)]
    trip = sum(1 for A in subs for B in subs if A <= B for C in subs if B <= C)
    return len(pairs), trip, sum(len(A)+len(B) for A, B in pairs)
chk("prb-33", all(p33(n) == (3**n, 4**n, 2*n*3**(n-1)) for n in range(1, 6)), True)

# prb-46: cube walk
verts = list(product([0, 1], repeat=3))  # A=(0,0,0), G=(1,1,1)
def cube(n):
    v = {x: F(0) for x in verts}; v[(0, 0, 0)] = F(1)
    for _ in range(n):
        nv = {x: F(0) for x in verts}
        for x, p in v.items():
            for i in range(3):
                y = list(x); y[i] ^= 1; nv[tuple(y)] += p/3
        v = nv
    return v
chk("prb-46", (cube(2)[(0, 0, 0)], cube(3)[(1, 1, 1)], all(cube(2*n)[(0, 0, 0)] == F(1, 4)+F(3, 4)*F(1, 9)**n for n in range(1, 7))),
    (F(1, 3), F(2, 9), True))

# prb-47
def p47(N, target_diff):
    c1 = c2 = 0
    for t in product([1, -1], repeat=N):
        if sum(t) == target_diff:
            c1 += 1
            s = 0; ok = True
            for x in t:
                s += x
                if s < 0: ok = False
            c2 += ok
    return F(c1, 2**N), F(c2, 2**N)
chk("prb-47", (p47(6, 0)[0], p47(6, 0)[1], p47(8, 2)[1]), (F(5, 16), F(5, 64), F(7, 64)))

# prb-48
def p48(n, m, r):
    c = 0
    for b in product([0, 1], repeat=n):
        X = sum(b[k] << k for k in range(n)); c += X % m == r
    return F(c, 2**n)
ok = True
for n in range(1, 12):
    N = 2**n
    if n % 2 == 0: e = (F(N+2, 3*N), F(N-1, 3*N))
    else: e = (F(N+1, 3*N), F(N-2, 3*N))
    ok &= (p48(n, 3, 0), p48(n, 3, 2)) == e
# (2) claim equivalence check
ok2 = all((sum(b[k] << k for k in range(n)) % 3 == 0) == ((sum(b[k] for k in range(0, n, 2))-sum(b[k] for k in range(1, n, 2))) % 3 == 0)
          for n in range(1, 10) for b in product([0, 1], repeat=n))
chk("prb-48", (p48(4, 5, 0), p48(4, 3, 0), ok, ok2), (F(1, 4), F(3, 8), True, True))

# prb-49
def splits(n):
    tot = eq = sumeq = 0
    for r in range(1, n+1):
        for s in combinations(range(1, n+1), r):
            if n not in s or len(s) == n: continue  # pile containing n, other pile non-empty
            tot += 1; eq += (2*len(s) == n); sumeq += (2*sum(s) == n*(n+1)//2)
    return tot, eq, sumeq
s8 = splits(8)
ok = all((splits(n)[2] > 0) == (n % 4 in (0, 3)) for n in range(2, 16))
chk("prb-49", (s8, ok), ((127, 35, 7), True))

print()
print("TOTAL", len(res), "NG:", [n for n, o in res if not o])
