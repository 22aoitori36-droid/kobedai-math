# 確率・場合の数 第3弾 (prb-34 .. prb-49) の検証
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, factorial, log10, atan2, cos, sin, pi
from collections import Counter
import random

D = range(1, 7)

# prb-34 4個のさいころの目の種類数
c = Counter(len(set(t)) for t in product(D, repeat=4))
assert c == {1: 6, 2: 210, 3: 720, 4: 360}
assert F(c[4], 1296) == F(5, 18)
assert F(c[2], 1296) == F(35, 216)
assert F(c[3], 1296) == F(5, 9)

# prb-35 白石6個・黒石3個を1列
arr = set(permutations("WWWWWWBBB"))
assert len(arr) == 84
assert sum("BB" not in "".join(s) for s in arr) == 35
assert sum("WWW" not in "".join(s) for s in arr) == 10
# (1+x+x^2)^4 の x^6 の係数
assert sum(1 for t in product(range(3), repeat=4) if sum(t) == 6) == 10

# prb-36 長方形の机 片側 (0,1,2) 向かい側 (3,4,5)、席 i と i+3 が向かい合う
adjs = [(0, 1), (1, 2), (3, 4), (4, 5)]
face = [(0, 3), (1, 4), (2, 5)]
people = "AB" + "cdef"  # A,B は特定の2人
seats = list(permutations(range(6)))   # seats[p] = 人 p の席
assert len(seats) == 720
assert sum(any({s[0], s[1]} == set(f) for f in face) for s in seats) == 144
men = (0, 1, 2)  # 男子3人 = 人0,1,2
def pairs_men(s, rel):
    ms = {s[m] for m in men}
    return any(a in ms and b in ms for a, b in rel)
assert sum(not pairs_men(s, adjs) for s in seats) == 216
assert sum(not pairs_men(s, adjs) and not pairs_men(s, face) for s in seats) == 72

# prb-37 3個のさいころの目を3辺とする三角形
tri = [t for t in product(D, repeat=3) if 2 * max(t) < sum(t)]
assert F(sum(len(set(t)) == 1 for t in tri), 216) == F(1, 36)
assert F(len(tri), 216) == F(37, 72)
assert F(sum(len(set(t)) == 2 for t in tri), 216) == F(7, 24)
# 多重集合での個数 (解答の数え方)
ms = {tuple(sorted(t)) for t in tri}
assert len(ms) == 34 and sum(len(set(t)) == 3 for t in ms) == 7 and sum(len(set(t)) == 2 for t in ms) == 21

# prb-38 8人のトーナメント (位置 0-7, 1回戦 (0,1)(2,3)(4,5)(6,7))
def canon(p):
    pr = [frozenset(p[2*i:2*i+2]) for i in range(4)]
    half = [frozenset([pr[0], pr[1]]), frozenset([pr[2], pr[3]])]
    return frozenset(half)
brs = {}
for p in permutations(range(8)):
    brs.setdefault(canon(p), p)
assert len(brs) == 315 == factorial(8) // 2**7
A, B = 0, 1
assert sum(frozenset([A, B]) in {x for h in k for x in h} for k in brs) == 45
def same_block_diff_pair(k):
    return any(A in x and B not in x for h in k for x in h if any(B in y for y in h))
assert sum(same_block_diff_pair(k) for k in brs) == 90
def meet_prob(p):
    # 各試合 1/2 で A,B が対戦する確率
    tot = F(0)
    for res in product([0, 1], repeat=7):
        r1 = [p[2*i + res[i]] for i in range(4)]
        met = any({p[2*i], p[2*i+1]} == {A, B} for i in range(4))
        r2 = [r1[2*i + res[4+i]] for i in range(2)]
        met |= any({r1[2*i], r1[2*i+1]} == {A, B} for i in range(2))
        met |= set(r2) == {A, B}
        tot += F(met, 128)
    return tot
assert sum(meet_prob(p) for p in brs.values()) / 315 == F(1, 4)

# prb-39 3つの袋 A:赤2白1, B:赤1白2, C:赤1白1。A→B→C と1個ずつ移し、C から1個取り出す
pB = pC = pCA = F(0)
for a in "rw":
    pa = F({"r": 2, "w": 1}[a], 3)
    Bb = {"r": 1, "w": 2}; Bb[a] += 1
    for b in "rw":
        pb = F(Bb[b], 4)
        if b == "r": pB += pa * pb
        Cc = {"r": 1, "w": 1}; Cc[b] += 1
        pc = F(Cc["r"], 3)
        pC += pa * pb * pc
        if a == "r": pCA += pa * pb * pc
assert pB == F(5, 12) and pC == F(17, 36) and pCA / pC == F(12, 17)

# prb-40 番号札を戻しながら引き、同じ番号が出たら終了
def end_prob(n, k):  # k 回目に終了
    p = F(1)
    for i in range(k - 1): p *= F(n - i, n)
    return p * F(k - 1, n)
n = 5
cnt = Counter()
for seq in product(range(n), repeat=3):
    k = next((i + 1 for i in range(3) if seq[i] in seq[:i]), None)
    if k: cnt[k] += 1
assert F(cnt[3], 125) == F(8, 25) == end_prob(5, 3)
for n in range(2, 8):
    assert sum(end_prob(n, k) for k in range(2, n + 2)) == 1
    for k in range(2, n + 2):
        assert end_prob(n, k) == F(factorial(n) * (k - 1), factorial(n - k + 1) * n**k)
within = lambda n, k: 1 - F(factorial(n), factorial(n - k) * n**k)
assert within(10, 4) == F(1 - F(63, 125)) and within(10, 4) < F(1, 2) < within(10, 5)
assert within(10, 5) == F(436, 625)

# prb-41 A は6で勝ち、B は5か6で勝ち、A 先攻、各人 n 回まで
pa, pb = F(1, 6), F(5, 6) * F(1, 3)
r = F(5, 6) * F(2, 3)
assert r == F(5, 9) and pa + pb == F(4, 9)
assert r * pa == F(5, 54)
for n in range(1, 10):
    # 全列挙 (n が小さい範囲)
    if n <= 3:
        P = Q = F(0)
        for t in product(D, repeat=2 * n):
            for i, x in enumerate(t):
                if i % 2 == 0 and x == 6: P += F(1, 6**(2*n)); break
                if i % 2 == 1 and x >= 5: Q += F(1, 6**(2*n)); break
        assert P == F(3, 8) * (1 - r**n) and Q == F(5, 8) * (1 - r**n)
    assert sum(r**k * pa for k in range(n)) == F(3, 8) * (1 - r**n)
assert r**8 <= F(1, 100) < r**7
L2, L3 = 0.3010, 0.4771
assert abs((2 * L3 - (1 - L2)) - 0.2552) < 1e-9 and 2 / 0.2552 > 7 and 2 / 0.2552 < 8

# prb-42 円周上の8点、弦の交点と領域
n = 8
assert comb(n, 2) == 28 and comb(n, 4) == 70 and 1 + comb(n, 2) + comb(n, 4) == 99
random.seed(1)
ang = sorted(random.uniform(0, 2 * pi) for _ in range(n))
P = [(cos(a), sin(a)) for a in ang]
def cross(p, q, r, s):
    def o(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    return o(p, q, r) * o(p, q, s) < 0 and o(r, s, p) * o(r, s, q) < 0
ch = list(combinations(range(n), 2))
I = 0; on = Counter()
for (a, b), (c_, d) in combinations(ch, 2):
    if len({a, b, c_, d}) == 4 and cross(P[a], P[b], P[c_], P[d]):
        I += 1; on[(a, b)] += 1; on[(c_, d)] += 1
assert I == 70
V = n + I; E = n + sum(1 + on[c] for c in ch)
assert E - V + 1 == 99   # 円の内部の領域数 (オイラーの公式)

# prb-43 山型の数列
nums = list(permutations(range(1, 10), 4))
assert sum(a < b < c < d for a, b, c, d in nums) == 126
assert sum(a < b < c and c > d for a, b, c, d in nums) == 378
def mount(s):
    k = s.index(max(s))
    return 0 < k < len(s) - 1 and all(s[i] < s[i+1] for i in range(k)) and all(s[i] > s[i+1] for i in range(k, len(s)-1))
for n in range(3, 9):
    assert sum(mount(s) for s in permutations(range(1, n + 1))) == 2**(n - 1) - 2

# prb-44 赤3白n から4個、赤ちょうど1個の確率 p_n の最大
p = lambda n: F(3 * comb(n, 3), comb(n + 3, 4))
assert p(3) == F(1, 5)
for n in range(3, 40):
    assert p(n + 1) / p(n) == F(n * (n + 1), (n - 2) * (n + 4))
best = max(p(n) for n in range(3, 200))
assert [n for n in range(3, 200) if p(n) == best] == [8, 9] and best == F(28, 55)

# prb-45 くじの公平性 (n 本中当たり m 本)
for n in range(2, 8):
    for m in range(1, n):
        arrs = set(permutations([1]*m + [0]*(n-m)))
        for k in range(n):
            assert F(sum(s[k] for s in arrs), len(arrs)) == F(m, n)
            if k > 0 and m >= 1:
                assert F(sum(s[k] and s[0] for s in arrs), sum(s[k] for s in arrs)) == F(m - 1, n - 1)
from functools import lru_cache
def lot(w, l, k):
    @lru_cache(None)
    def f(w, l, i):
        if i == k: return F(w, w + l)
        return F(w, w + l) * f(w - 1, l, i + 1) + F(l, w + l) * f(w, l, i + 1)
    return f(w, l, 1)
assert [lot(2, 3, k) for k in (1, 2, 3)] == [F(2, 5), F(17, 50), F(279, 1000)]

# prb-46 立方体の頂点を動く点
V8 = list(product([0, 1], repeat=3))
nb = {v: [tuple(v[j] ^ (j == i) for j in range(3)) for i in range(3)] for v in V8}
dist = {(0, 0, 0): F(1)}
hist = [dist]
for t in range(12):
    nd = Counter()
    for v, pv in dist.items():
        for w in nb[v]: nd[w] += pv / 3
    dist = dict(nd); hist.append(dist)
assert hist[2].get((0, 0, 0), 0) == F(1, 3)
assert hist[3].get((1, 1, 1), 0) == F(2, 9)
for m in range(0, 6):
    assert hist[2*m].get((0, 0, 0), 0) == F(1, 4) + F(3, 4) * F(1, 9)**m
    assert hist[2*m+1].get((0, 0, 0), 0) == 0

# prb-47 得点差のランダムウォーク
def walks(N):
    for t in product([1, -1], repeat=N):
        s, mn = 0, 0
        for x in t: s += x; mn = min(mn, s)
        yield s, mn
w6 = list(walks(6)); w8 = list(walks(8))
assert F(sum(s == 0 for s, m in w6), 64) == F(5, 16)
assert F(sum(s == 0 and m >= 0 for s, m in w6), 64) == F(5, 64)
assert F(sum(s == 2 and m >= 0 for s, m in w8), 256) == F(7, 64)
assert sum(s == 2 and m >= 0 for s, m in w8) == 28 == comb(8, 3) - comb(8, 2)

# prb-48 2進法の各桁を硬貨で決める
def dist_mod(n, mod):
    c = Counter(sum(b << i for i, b in enumerate(t)) % mod for t in product([0, 1], repeat=n))
    return {r: F(c[r], 2**n) for r in range(mod)}
assert dist_mod(4, 5)[0] == F(1, 4)
assert dist_mod(4, 3)[0] == F(3, 8)
for n in range(1, 15):
    d = dist_mod(n, 3)
    N = 2**n
    if n % 2 == 0:
        assert d[0] == F(N + 2, 3 * N) and d[2] == F(N - 1, 3 * N)
    else:
        assert d[0] == F(N + 1, 3 * N) and d[2] == F(N - 2, 3 * N)
    # (2) の判定法: X ≡ s - t (mod 3)
    for t in product([0, 1], repeat=n):
        X = sum(b << i for i, b in enumerate(t))
        s = sum(t[0::2]); u = sum(t[1::2])
        assert (X - (s - u)) % 3 == 0

# prb-49 カードの山を2つに分ける
n = 8
assert 2**(n - 1) - 1 == 127 and comb(8, 4) // 2 == 35
eq = [S for r in range(1, 8) for S in combinations(range(1, 9), r) if 8 in S and sum(S) == 18]
assert len(eq) == 7
assert sum(len(S) == 4 for S in eq) == 4
def can_split(n):
    tot = n * (n + 1) // 2
    if tot % 2: return False
    reach = {0}
    for k in range(1, n + 1): reach |= {x + k for x in reach}
    return tot // 2 in reach
for n in range(3, 60):
    assert can_split(n) == (n % 4 in (0, 3))

print("prob3: all asserts passed")
