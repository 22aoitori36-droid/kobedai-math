# Verification for group "seq" 第2弾 (seq-14..25, alg-04..07, exp-05..08)
from fractions import Fraction as F
from math import comb, log10, log, isqrt
import sympy as sp

N = 60
x = sp.symbols('x', real=True)

# ---------- seq-14 等差数列と等比数列の共通項 ----------
A = {3*n - 1 for n in range(1, 10**6)}
common = [2**n for n in range(1, 40) if 2**n in A][:8]
assert common[:3] == [2, 8, 32]
for n in range(1, 200): assert (pow(2, n, 3) == 2) == (n % 2 == 1)
for k in range(1, 9): assert common[k-1] == 2**(2*k-1) == 2*4**(k-1)
for k in range(1, 9): assert sum(common[:k]) == F(2*(4**k - 1), 3)
assert max(k for k in range(1, 20) if 2**(2*k-1) <= 10**4) == 7
assert sum(2**(2*k-1) for k in range(1, 8)) == 10922
print("seq-14 ok")

# ---------- seq-15 部分分数分解と望遠鏡和 ----------
for n in range(1, N):
    assert sum(F(1, (2*k-1)*(2*k+1)) for k in range(1, n+1)) == F(n, 2*n+1)
    assert sum(F(1, k*(k+1)*(k+2)) for k in range(1, n+1)) == F(n*(n+3), 4*(n+1)*(n+2))
for n in range(1, 300):
    s = sum(1/(k**0.5 + (k+1)**0.5) for k in range(1, n+1))
    assert abs(s - ((n+1)**0.5 - 1)) < 1e-9
assert min(n for n in range(1, 1000) if (n+1) >= 121) == 120  # sqrt(n+1)-1>=10
print("seq-15 ok")

# ---------- seq-16 Σk(k+1) ----------
k = sp.symbols('k')
assert sp.expand((k*(k+1)*(k+2) - (k-1)*k*(k+1))/3 - k*(k+1)) == 0
for n in range(1, N):
    assert sum(j*(j+1) for j in range(1, n+1)) == F(n*(n+1)*(n+2), 3)
    assert sum(j*j for j in range(1, n+1)) == F(n*(n+1)*(2*n+1), 6)
    assert sum(j*(n+1-j) for j in range(1, n+1)) == F(n*(n+1)*(n+2), 6)
assert sum(j*(j+1) for j in range(1, 21)) == 3080
print("seq-16 ok")

# ---------- seq-17 格子点 ----------
def cnt(n):
    return sum(1 for X in range(0, n+1) for Y in range(0, n*n) if 0 <= Y <= n*X - X*X)
def inner(n):
    return sum(1 for X in range(0, n+1) for Y in range(1, n*n) if Y < n*X - X*X)
assert cnt(4) == 15
for n in range(1, 30):
    assert cnt(n) == F((n+1)*(n*n - n + 6), 6)
    assert inner(n) == F((n-1)*(n-2)*(n+3), 6)
print("seq-17 ok")

# ---------- seq-18 直線・円による平面の分割 ----------
# regions by lines in general position: Euler-type count R = 1 + n + C(n,2)
a = {1: 2}
for n in range(1, N): a[n+1] = a[n] + n + 1
for n in range(1, N): assert a[n] == F(n*n + n + 2, 2) == 1 + n + comb(n, 2)
assert [a[i] for i in range(1, 5)] == [2, 4, 7, 11]
b = {1: 2}
for n in range(1, N): b[n+1] = b[n] + 2*n
for n in range(1, N): assert b[n] == n*n - n + 2
assert a[10] == 56 and b[10] == 92
# bounded regions for lines: (n-1)(n-2)/2 ; check via a_n - 2n
for n in range(1, N): assert a[n] - 2*n == F((n-1)*(n-2), 2)
print("seq-18 ok")

# ---------- seq-19 a_{n+1}=4a_n^2 ----------
a = {1: 2}
for n in range(1, 12): a[n+1] = 4*a[n]**2
for n in range(1, 12):
    assert a[n] == 2**(3*2**(n-1) - 2)
bb = [3*2**(n-1) - 2 for n in range(1, 12)]
assert bb[:8] == [1, 4, 10, 22, 46, 94, 190, 382]
assert len(str(a[5])) == 14
assert min(n for n in range(1, 12) if a[n] > 10**100) == 8
assert min(n for n in range(1, 12) if bb[n-1]*0.3010 > 100) == 8
print("seq-19 ok")

# ---------- seq-20 a_{n+1}=2S_n+1 ----------
a = [None, 2]; S = [0, 2]
for n in range(1, N):
    a.append(2*S[n] + 1); S.append(S[n] + a[n+1])
assert a[2] == 5
for n in range(2, N): assert a[n] == 5*3**(n-2)
for n in range(1, N): assert S[n] == F(5*3**(n-1) - 1, 2)
assert S[6] == 607 and S[7] == 1822
assert min(n for n in range(1, N) if S[n] > 1000) == 7
print("seq-20 ok")

# ---------- seq-21 奇数番目・偶数番目 ----------
a = {1: 1}
for n in range(1, 2*N):
    a[n+1] = a[n] + 3 if n % 2 == 1 else 2*a[n]
assert [a[i] for i in range(1, 7)] == [1, 4, 8, 11, 22, 25]
for m in range(1, N):
    assert a[2*m-1] == 7*2**(m-1) - 6
    assert a[2*m] == 7*2**(m-1) - 3
    assert sum(a[i] for i in range(1, 2*m+1)) == 14*(2**m - 1) - 9*m
    assert sum(a[i] for i in range(1, 2*m)) == 14*(2**m - 1) - 9*m - (7*2**(m-1) - 3)
assert sum(a[i] for i in range(1, 21)) == 14*1023 - 90 == 14232
print("seq-21 ok")

# ---------- seq-22 二項係数の和 ----------
for n in range(1, 40):
    assert sum(comb(n, j) for j in range(0, n+1, 2)) == 2**(n-1)
    assert sum(j*comb(n, j) for j in range(n+1)) == n*2**(n-1)
    assert sum(F(comb(n, j), j+1) for j in range(n+1)) == F(2**(n+1) - 1, n+1)
    assert sum(F((-1)**j*comb(n, j), j+1) for j in range(n+1)) == F(1, n+1)
    for j in range(1, n+1): assert j*comb(n, j) == n*comb(n-1, j-1)
    for j in range(0, n+1): assert F(comb(n, j), j+1) == F(comb(n+1, j+1), n+1)
assert sum(comb(10, j) for j in range(0, 11, 2)) == 512
print("seq-22 ok")

# ---------- seq-23 2^n > n^2, n^3 ----------
for n in range(5, 500): assert 2**n > n*n
for n in range(3, 500): assert n*n > 2*n + 1
for n in range(10, 500): assert 2**n > n**3
assert [n for n in range(1, 500) if 2**n > n*n] == [1] + list(range(5, 500))
assert [n for n in range(1, 500) if 2**n > n**3] == [1] + list(range(10, 500))
for n in range(10, 500): assert F(n+1, n)**3 < 2
assert F(11, 10)**3 == F(1331, 1000)
print("seq-23 ok")

# ---------- seq-24 数列の最大項 ----------
an = lambda n: F(n*n*2**n, 3**n)
for n in range(1, 100):
    assert (an(n+1) > an(n)) == (n <= 4)
    assert (n*n - 4*n - 2 < 0) == (n <= 4)
assert max(range(1, 100), key=an) == 5 and an(5) == F(800, 243)
assert an(12) > 1 and an(13) < 1
assert min(Nn for Nn in range(1, 100) if all(an(m) < 1 for m in range(Nn, 200))) == 13
assert an(12) == F(144*4096, 531441)
print("seq-24 ok")

# ---------- seq-25 タイルの敷き詰め ----------
from functools import lru_cache
@lru_cache(None)
def tiles(n):  # 2 x n board, 1x2 dominoes and 2x2 squares, brute-force by profile
    # column-by-column DP over occupancy mask of current column
    @lru_cache(None)
    def go(col, mask):
        if col == n: return 1 if mask == 0 else 0
        return fill(col, mask, 0, 0)
    @lru_cache(None)
    def fill(col, mask, row, nxt):
        if row == 2: return go(col+1, nxt)
        if mask >> row & 1: return fill(col, mask, row+1, nxt)
        res = 0
        if col + 1 < n: res += fill(col, mask | 1 << row, row+1, nxt | 1 << row)  # horizontal domino
        if row == 0 and not (mask >> 1 & 1):
            res += fill(col, mask | 3, 2, nxt)  # vertical domino
            if col + 1 < n and nxt == 0: res += fill(col, mask | 3, 2, 3)  # 2x2 square
        return res
    return go(0, 0)
assert tiles(1) == 1 and tiles(2) == 3 and tiles(3) == 5 and tiles(4) == 11
for n in range(3, 25): assert tiles(n) == tiles(n-1) + 2*tiles(n-2)
for n in range(1, 25): assert tiles(n) == F(2**(n+1) + (-1)**n, 3)
assert tiles(10) == 683
# without 2x2 squares: Fibonacci, n=10 -> 89
def fib_t(n):
    f = [1, 1]
    for _ in range(n-1): f.append(f[-1] + f[-2])
    return f[n]
assert fib_t(10) == 89
print("seq-25 ok")

# ---------- alg-04 恒等式 ----------
a_, b_, c_ = sp.symbols('a b c')
sol = sp.solve(sp.Poly(2*x**2 - 3*x + 4 - (a_*(x-1)*(x-2) + b_*(x-1) + c_), x).all_coeffs(), [a_, b_, c_])
assert sol == {a_: 2, b_: 3, c_: 3}
assert sp.simplify((3*x+5)/((x+1)*(x+3)) - (1/(x+1) + 2/(x+3))) == 0
kk, X, Y = sp.symbols('k X Y')
expr = (2*kk+1)*X + (kk-3)*Y - 4*kk - 9
assert sp.solve([sp.diff(expr, kk), expr.subs(kk, 0)], [X, Y]) == {X: 3, Y: -2}
assert sp.expand(expr.subs({X: 3, Y: -2})) == 0
# (2) also: 1/((x+1)(x+3)) partial sums application
for n in range(1, 40):
    assert sum(F(3*j+5, (j+1)*(j+3)) - F(1, j+1) - F(2, j+3) for j in range(1, n+1)) == 0
print("alg-04 ok")

# ---------- alg-05 分数式・比例式 ----------
t = F(5)
xx, yy, zz = 2*t, 3*t, 4*t
assert F(xx*yy + yy*zz + zz*xx, xx*xx + yy*yy + zz*zz) == F(26, 29)
assert F((xx+yy)*(yy+zz)*(zz+xx), xx*yy*zz) == F(5*7*6, 24)
# (a+b)/c=(b+c)/a=(c+a)/b=k
import itertools
ks = set()
for a1, b1, c1 in itertools.product(range(-6, 7), repeat=3):
    if a1*b1*c1 == 0: continue
    v = {F(a1+b1, c1), F(b1+c1, a1), F(c1+a1, b1)}
    if len(v) == 1: ks.add(v.pop())
assert ks == {2, -1}
# x+1/x=3
r = (3 + sp.sqrt(5))/2
assert sp.simplify(r**2 + 1/r**2) == 7 and sp.simplify(r**3 + 1/r**3) == 18 and sp.simplify(r**5 + 1/r**5) == 123
print("alg-05 ok")

# ---------- alg-06 α^n+β^n ----------
al, be = 1 + sp.sqrt(3)*sp.I, 1 - sp.sqrt(3)*sp.I
assert sp.expand(al**2 - 2*al + 4) == 0
assert sp.expand(al**2 + be**2) == -4 and sp.expand(al**3 + be**3) == -16
assert sp.expand(al**3) == -8 and sp.expand(be**3) == -8
assert sp.expand(al**20 + be**20) == -2**20 == -1048576
s = {1: 2, 2: -4}
for n in range(1, 40): s[n+2] = 2*s[n+1] - 4*s[n]
for n in range(1, 41): assert sp.expand(al**n + be**n) == s[n]
assert s[3] == -16 and s[20] == -1048576
assert [n for n in range(1, 41) if s[n] > 0] == [n for n in range(1, 41) if n % 6 in (0, 1, 5)]
assert sp.expand(al**10 + be**10) == s[10] == -1024
print("alg-06 ok")

# ---------- alg-07 3次方程式の虚数解 ----------
A_, B_ = sp.symbols('A B', real=True)
z = 1 + 2*sp.I
e = sp.expand(z**3 + A_*z**2 + B_*z + 10)
assert sp.solve([sp.re(e), sp.im(e)], [A_, B_]) == {A_: 0, B_: 1}
P = x**3 + x + 10
assert sp.expand((x**2 - 2*x + 5)*(x + 2) - P) == 0
rts = sp.roots(sp.Poly(P, x))
assert set(rts) == {-2, 1 + 2*sp.I, 1 - 2*sp.I}
R = list(rts)
assert sp.expand(sum(r**2 for r in R)) == -2
assert sp.expand(sum(r**3 for r in R)) == -30
assert sp.nsimplify(sp.expand(sum(1/r for r in R))) == sp.Rational(-1, 10)
print("alg-07 ok")

# ---------- exp-05 対数不等式 ----------
def ok1(v): return v > 3 and log(v-1, 2) + log(v-3, 2) <= 3 + 1e-12
for i in range(-2000, 20000):
    v = i/1000
    if v in (3.0, 5.0) or abs(v-5) < 1e-9: continue
    if v > 1 and v > 3: assert ok1(v) == (3 < v <= 5)
for i in range(1, 20000):
    v = i/1000
    if abs(v-3) < 1e-9: continue
    for base in (2, 10, 0.5, 0.2):
        if v > 0.5:
            holds = log(2*v-1, base) > log(v+2, base)
            assert holds == ((v > 3) if base > 1 else (v < 3))
for i in range(1, 20000):
    v = i/1000
    if abs(v-1) < 1e-9 or abs(v-2) < 1e-9: continue
    assert (log(4, v) < 2) == (v < 1 or v > 2)
print("exp-05 ok")

# ---------- exp-06 4^x+4^{-x}-2a(2^x+2^{-x}) ----------
def m_exact(aa):
    return 2 - 4*aa if aa <= 2 else -aa*aa - 2
import random
random.seed(1)
for _ in range(400):
    aa = random.uniform(-5, 8)
    vals = [4**xv + 4**(-xv) - 2*aa*(2**xv + 2**(-xv)) for xv in [i/400 for i in range(-2400, 2401)]]
    assert abs(min(vals) - m_exact(aa)) < 1e-3
f3 = lambda xv: 4**xv + 4**(-xv) - 6*(2**xv + 2**(-xv))
x1 = log((3 + 5**0.5)/2, 2); x2 = log((3 - 5**0.5)/2, 2)
assert abs(f3(x1) + 11) < 1e-9 and abs(f3(x2) + 11) < 1e-9 and abs(x1 + x2) < 1e-12
assert sp.expand(((1+sp.sqrt(5))/2)**2 - (3+sp.sqrt(5))/2) == 0
print("exp-06 ok")

# ---------- exp-07 常用対数と小数首位 ----------
L2, L3 = 0.3010, 0.4771
assert abs((1 - L2) - 0.6990) < 1e-12 and abs((L2 + L3) - 0.7781) < 1e-12
v = F(2, 3)**30
s = str(sp.Float(sp.Rational(2**30, 3**30), 30))
# first nonzero decimal digit position & digit
d = sp.Rational(2**30, 3**30)
pos = 0
while d < 1:
    d *= 10; pos += 1
assert pos == 6 and int(d) == 5
assert abs(30*(L2 - L3) - (-5.283)) < 1e-9
nmin = min(n for n in range(1, 100) if F(3, 5)**n < F(1, 1000))
assert nmin == 14
assert min(n for n in range(1, 100) if n*(L2 + L3 - 1) < -3) == 14
# (3) 0.6^n has how many zeros: 0.6^14 first nonzero digit position
d = F(3, 5)**14; pos = 0
while d < 1: d *= 10; pos += 1
assert pos == 4
print("exp-07 ok")

# ---------- exp-08 対数の大小比較 ----------
assert 3**2 > 2**3 and 4**2 < 3**3          # log2 3 > 3/2 > log3 4
assert log(3, 2) > 1.5 > log(4, 3)
assert log(4, 3) > log(5, 4)
for n in range(2, 2000): assert log(n+1, n) > log(n+2, n+1)
for n in range(2, 2000): assert n*(n+2) < (n+1)**2
vals = [log(3, 2), log(4, 3), log(5, 4), log(10, 9), log(11, 10)]
assert vals == sorted(vals, reverse=True)
# (3) compare log_9 10 with log_10 11 ... and the product chain log2 3 * log3 4 * ... * log9 10 = log2 10
prod = 1.0
for n in range(2, 10): prod *= log(n+1, n)
assert abs(prod - log(10, 2)) < 1e-12
# then log_9 10 < (log_2 10)^(1/8) < log_2 3 (smallest/largest factor)
assert log(10, 9) ** 8 < log(10, 2) < log(3, 2) ** 8
print("exp-08 ok")

# ---------- extra checks of values quoted in explanations ----------
assert len(str(2**382)) == 115                       # seq-19 a_8 digits
assert sp.expand((1+2*sp.I)**2) == -3+4*sp.I and sp.expand((1+2*sp.I)**3) == -11-2*sp.I  # alg-07
assert sp.expand(5 + (1+2*sp.I)*(-2) + (1-2*sp.I)*(-2)) == 1
s4 = [2, 3]
for _ in range(4): s4.append(3*s4[-1] - s4[-2])
assert s4[4] == 47 and s4[5] == 123                  # alg-05 recurrence
assert abs(0.6**13 - 0.0013) < 0.00005 and abs(0.6**14 - 0.00078) < 0.000005  # exp-07
assert abs(3/0.2219 - 13.51) < 0.01
assert F(338, 432)*F(589824, 531441) == F(1384448, 1594323)  # seq-24

print("seq2: all asserts passed")
