# 確率・場合の数 第2弾 (prb-18 .. prb-33) の検証
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, factorial, gcd

D = range(1, 7)

# prb-18 文字の並べ替え a,a,a,b,b,c,d
arr = set(permutations("aaabbcd"))
assert len(arr) == 420
def adj(s, ch):
    return any(s[i] == s[i+1] == ch for i in range(len(s)-1))
assert sum(not adj(s, "a") for s in arr) == 120
assert sum(not adj(s, "a") and not adj(s, "b") for s in arr) == 96

# prb-19 碁盤目 横5マス×縦4マス (縦線6本 x=0..5, 横線5本 y=0..4)
rects = [(x1, x2, y1, y2) for x1, x2 in combinations(range(6), 2) for y1, y2 in combinations(range(5), 2)]
assert len(rects) == 150
assert sum(x2-x1 == y2-y1 for x1, x2, y1, y2 in rects) == 40
# 左から2列目・下から2行目のマス = [1,2]x[1,2]
assert sum(x1 <= 1 and x2 >= 2 and y1 <= 1 and y2 >= 2 for x1, x2, y1, y2 in rects) == 48
assert sum(x1 <= 1 and x2 >= 2 and y1 <= 1 and y2 >= 2 and x2-x1 == y2-y1 for x1, x2, y1, y2 in rects) == 11

# prb-20 カード 0..5 から3桁
nums = [100*a+10*b+c for a, b, c in permutations(range(6), 3) if a != 0]
assert len(nums) == 100
assert sum(n % 2 == 0 for n in nums) == 52
assert sum(n % 3 == 0 for n in nums) == 40
assert sum(n % 6 == 0 for n in nums) == 20

# prb-21 当たり3本/10本, 非復元, 初めて当たるのが k 回目
first = {}
for pos in combinations(range(10), 3):   # 当たりの位置（10本を一列に並べたとみなす）
    k = min(pos) + 1
    first[k] = first.get(k, 0) + 1
p = {k: F(v, comb(10, 3)) for k, v in first.items()}
assert p[1] == F(3, 10) and p[2] == F(7, 30)
for k in range(1, 9):
    assert p[k] == F(comb(10-k, 2), 120) == F((10-k)*(9-k), 240)
assert sum(k*v for k, v in p.items()) == F(11, 4)
assert [k*(10-k)*(9-k) for k in range(1, 9)] == [72, 112, 126, 120, 100, 72, 42, 16]

# prb-22 6個の玉を3つの箱へ（空箱なし）
surj = [f for f in product(range(3), repeat=6) if len(set(f)) == 3]
assert len(surj) == 540 == 3**6 - 3*2**6 + 3
assert sum(1 for t in product(range(1, 7), repeat=3) if sum(t) == 6) == 10
def canon_part(f):  # 箱の区別をなくす -> 玉集合の分割
    return frozenset(frozenset(i for i in range(6) if f[i] == b) for b in range(3))
assert len({canon_part(f) for f in surj}) == 90
assert len({tuple(sorted(t)) for t in product(range(1, 7), repeat=3) if sum(t) == 6}) == 3

# prb-23 立方体の塗り分け（隣接面は異なる色）
# 面: 0=上,1=下,2=前,3=後,4=左,5=右 ; 対面 (0,1),(2,3),(4,5)
def rot_x(c):  # 前->上->後->下->前
    u, d, f, b, l, r = c
    return (f, b, d, u, l, r)
def rot_z(c):  # 前->右->後->左->前
    u, d, f, b, l, r = c
    return (u, d, l, r, b, f)
def orbit(c):
    seen = {c}; st = [c]
    while st:
        x = st.pop()
        for y in (rot_x(x), rot_z(x)):
            if y not in seen:
                seen.add(y); st.append(y)
    return frozenset(seen)
assert len(orbit(tuple(range(6)))) == 24
opp = {(0, 1), (2, 3), (4, 5)}
def ok(c):
    return all(c[i] != c[j] for i, j in combinations(range(6), 2) if (i, j) not in opp)
def count(ncol, must_all):
    s = set()
    for c in product(range(ncol), repeat=6):
        if ok(c) and len(set(c)) == must_all:
            s.add(orbit(c))
    return len(s)
assert count(6, 6) == 30
assert count(5, 5) == 15
assert count(4, 4) == 6
assert comb(6, 4) * count(4, 4) == 90

# prb-24 先に3勝, A勝1/2, B勝1/3, 引分1/6
pr = {"A": F(1, 2), "B": F(1, 3), "D": F(1, 6)}
def winA_at(n):
    tot = F(0)
    for s in product("ABD", repeat=n):
        a = b = 0; when = None
        for i, x in enumerate(s):
            a += x == "A"; b += x == "B"
            if a == 3 or b == 3:
                when = (i+1, "A" if a == 3 else "B"); break
        if when == (n, "A"):
            q = F(1)
            for x in s: q *= pr[x]
            tot += q
    return tot
assert winA_at(3) == F(1, 8)
assert winA_at(4) == F(3, 16)
assert winA_at(5) == F(3, 16)
assert winA_at(3) + winA_at(4) + winA_at(5) == F(1, 2)

# prb-25 袋A,Bに2個ずつ。A:赤2, B:白2 から1個ずつ交換
def swap_dist(n):
    dist = {2: F(1)}  # Aの赤玉の個数
    for _ in range(n):
        nd = {}
        for r, pr_ in dist.items():
            ra, wa = r, 2-r; rb, wb = 2-r, r
            for ga, pa in (("r", F(ra, 2)), ("w", F(wa, 2))):
                for gb, pb in (("r", F(rb, 2)), ("w", F(wb, 2))):
                    if pa*pb == 0: continue
                    nr = r - (ga == "r") + (gb == "r")
                    nd[nr] = nd.get(nr, 0) + pr_*pa*pb
        dist = nd
    return dist
assert swap_dist(1).get(2, 0) == 0 and swap_dist(2)[2] == F(1, 4)
for n in range(1, 15):
    d = swap_dist(n)
    assert d.get(1, 0) == F(2, 3)*(1 - F(-1, 2)**n)
    assert d.get(2, 0) == F(1, 6)*(1 - F(-1, 2)**(n-1))
    assert d.get(0, 0) == d.get(2, 0)

# prb-26 1..n のカードを復元で3回, a<b<c, a<=b<=c
for n in range(3, 25):
    tr = list(product(range(1, n+1), repeat=3))
    assert F(sum(a < b < c for a, b, c in tr), n**3) == F(comb(n, 3), n**3) == F((n-1)*(n-2), 6*n*n)
    assert F(sum(a <= b <= c for a, b, c in tr), n**3) == F(comb(n+2, 3), n**3) == F((n+1)*(n+2), 6*n*n)
small = [n for n in range(3, 200) if F((n+1)*(n+2), 6*n*n) < F(1, 5)]
assert min(small) == 16 and all(n in small for n in range(16, 200))
n = 6
tr = list(product(range(1, n+1), repeat=3))
assert sum(a <= b <= c for a, b, c in tr) == 56
assert F(sum(a == b == c for a, b, c in tr), sum(a <= b <= c for a, b, c in tr)) == F(6, 56) == F(3, 28)

# prb-27 3組の夫婦 (0,1),(2,3),(4,5) を一列に
perms = list(permutations(range(6)))
def together(s, i):
    a, b = 2*i, 2*i+1
    return abs(s.index(a) - s.index(b)) == 1
assert sum(together(s, 0) for s in perms) == 240
assert sum(any(together(s, i) for i in range(3)) for s in perms) == 480
assert F(sum(not any(together(s, i) for i in range(3)) for s in perms), 720) == F(1, 3)
# 円形（回転同一視）: 0 を固定して数える
circ = [(0,) + p for p in permutations(range(1, 6))]
def tog_c(s, i):
    a, b = 2*i, 2*i+1
    return (s.index(a) - s.index(b)) % 6 in (1, 5)
assert len(circ) == 120
assert sum(not any(tog_c(s, i) for i in range(3)) for s in circ) == 32

# prb-28 gcd
pairs = list(product(D, repeat=2))
assert F(sum(gcd(a, b) == 1 for a, b in pairs), 36) == F(23, 36)
assert F(sum(gcd(a, b) for a, b in pairs), 36) == F(61, 36)
assert [sum(gcd(a, b) == g for a, b in pairs) for g in range(1, 7)] == [23, 7, 3, 1, 1, 1]
assert F(sum(gcd(gcd(a, b), c) == 1 for a, b, c in product(D, repeat=3)), 216) == F(181, 216)

# prb-29 検査: 有病率2%, 感度95%, 偽陽性10%
pd, se, fp = F(2, 100), F(95, 100), F(10, 100)
pos = pd*se + (1-pd)*fp
assert pos == F(117, 1000)
assert pd*se/pos == F(19, 117)
assert pd*se**2 / (pd*se**2 + (1-pd)*fp**2) == F(361, 557)
assert (1-pd)*(1-fp) / ((1-pd)*(1-fp) + pd*(1-se)) == F(882, 883)

# prb-30 さいころの目の和がちょうど n になる確率
q = {0: F(1)}
for m in range(1, 30):
    q[m] = sum(q[m-k] for k in range(1, 7) if m-k >= 0) / 6
# 直接列挙で確認
def direct(m):
    tot = F(0)
    for L in range(1, m+1):
        for t in product(D, repeat=L):
            if sum(t) == m: tot += F(1, 6**L)
    return tot
for m in range(1, 8):
    assert direct(m) == q[m]
for m in range(1, 7):
    assert q[m] == F(7**(m-1), 6**m)
assert q[7] == F(7**6 - 6**6, 6**7)
assert q[3] == F(1, 6) + F(2, 36) + F(1, 216) == F(49, 216)
assert q[2] == F(7, 36)
assert q[8] == F(1, 6)*sum(q[k] for k in range(2, 8))

# prb-31 正方形 ABCD 上の移動: 1,2 時計回り隣, 3,4 反時計回り隣, 5,6 対角
def sq(n):
    d = {0: F(1)}
    for _ in range(n):
        nd = {}
        for v, pv in d.items():
            for w in ((v+1) % 4, (v-1) % 4, (v+2) % 4):
                nd[w] = nd.get(w, 0) + pv/3
        d = nd
    return d
assert sq(2)[0] == F(1, 3)
for n in range(0, 15):
    d = sq(n)
    assert d.get(0, 0) + d.get(2, 0) == F(1, 2) + F(1, 2)*F(-1, 3)**n
    assert d.get(0, 0) == F(1, 4) + F(3, 4)*F(-1, 3)**n
    assert d.get(1, 0) == d.get(3, 0)
    assert d.get(1, 0) == F(1, 4) - F(1, 4)*F(-1, 3)**n
    assert d.get(2, 0) == F(1, 4) - F(1, 4)*F(-1, 3)**n

# prb-32 1..n から3枚, 最大 X, 最小 Y
for n in range(3, 16):
    tri = list(combinations(range(1, n+1), 3))
    N = len(tri)
    for k in range(3, n+1):
        assert F(sum(max(t) == k for t in tri), N) == F(comb(k-1, 2), comb(n, 3))
    EX = F(sum(max(t) for t in tri), N)
    EY = F(sum(min(t) for t in tri), N)
    assert EX == F(3*(n+1), 4)
    assert EY == F(n+1, 4)
    assert F(sum(max(t)-min(t) for t in tri), N) == F(n+1, 2)
    assert sum(k*comb(k-1, 2) for k in range(3, n+1)) == 3*comb(n+1, 4)
assert F(sum(max(t) == 7 for t in combinations(range(1, 11), 3)), 120) == F(1, 8)

# prb-33 U={1..n} の部分集合の組
for n in range(1, 7):
    subs = list(range(2**n))
    pc = lambda x: bin(x).count("1")
    dis = [(A, B) for A in subs for B in subs if A & B == 0]
    assert len(dis) == 3**n
    assert sum(1 for A in subs for B in subs for C in subs if A & ~B == 0 and B & ~C == 0) == 4**n
    assert sum(pc(A) + pc(B) for A, B in dis) == 2*n*3**(n-1)
    assert sum(1 for A, B in dis if A != 0 and B != 0) == 3**n - 2*2**n + 1
assert 2*4*3**3 == 216

print("prob2: all asserts passed")
