# Verification for group "int" 第2弾 (整数・論証, int-19 .. int-34)
from fractions import Fraction
from math import gcd, isqrt, comb, factorial
from itertools import product
import sympy as sp

isprime = sp.isprime
dcount = sp.divisor_count


def digitsum(n):
    return sum(map(int, str(n)))


# int-19 3・9の倍数判定法
for k in range(0, 30):
    assert (10**k - 1) % 9 == 0
for N in range(1, 20000):
    assert (N - digitsum(N)) % 9 == 0
    assert (N % 9 == 0) == (digitsum(N) % 9 == 0)
    assert (N % 3 == 0) == (digitsum(N) % 3 == 0)
    assert (N % 4 == 0) == ((N % 100) % 4 == 0)
sols = [(a, b) for a in range(1, 10) for b in range(10) if int(f"{a}67{b}") % 36 == 0]
assert sols == [(3, 2), (8, 6)]
assert 3672 == 36 * 102 and 8676 == 36 * 241

# int-20 7と11の硬貨
s1 = [(x, y) for x in range(0, 20) for y in range(0, 20) if 7*x + 11*y == 100]
assert s1 == [(8, 4)]
s2 = [(x, y) for x in range(0, 100) for y in range(0, 100) if 7*x + 11*y == 500]
assert s2 == [(7 + 11*t, 41 - 7*t) for t in range(6)]
assert 7*(-300) + 11*(200) == 100  # 特殊解の一例 7*(-3)+11*2=1 を100倍
assert 7*(-3) + 11*2 == 1


def payable(m):
    return any((m - 11*y) >= 0 and (m - 11*y) % 7 == 0 for y in range(m // 11 + 1))


assert not payable(59)
assert all(payable(m) for m in range(60, 3000))
reps = {60: (7, 1), 61: (4, 3), 62: (1, 5), 63: (9, 0), 64: (6, 2), 65: (3, 4), 66: (0, 6)}
for m, (x, y) in reps.items():
    assert 7*x + 11*y == m
assert [m for m in range(1, 60) if not payable(m)][-1] == 59

# int-21 最大公約数と最小公倍数
for a in range(1, 300):
    for b in range(1, 300):
        g = gcd(a, b)
        l = a*b // g
        assert a*b == g*l
        assert gcd(a + b, l) == g
pairs = [(a, b) for a in range(1, 400) for b in range(a, 400) if gcd(a, b) == 12 and a*b//gcd(a, b) == 360]
assert pairs == [(12, 360), (24, 180), (36, 120), (60, 72)]
p3 = [(a, b) for a in range(1, 228) for b in range(a, 228) if a + b == 228 and a*b//gcd(a, b) == 720]
assert p3 == [(48, 180)]
assert gcd(228, 720) == 12

# int-22 素数 p, p+2, p+4 など
assert [p for p in range(2, 100000) if isprime(p) and isprime(p+2) and isprime(p+4)] == [3]
assert [p for p in range(2, 100000) if isprime(p) and isprime(p*p+2)] == [3]
assert [p for p in range(2, 100000) if isprime(p) and isprime(2*p+1) and isprime(4*p+1)] == [3]

# int-23 互いに素
for a in range(1, 300):
    for b in range(1, 300):
        if gcd(a, b) == 1:
            assert gcd(a + b, a*b) == 1
            assert gcd(a + b, a*a - a*b + b*b) in (1, 3)
            assert (gcd(a + b, a*a - a*b + b*b) == 3) == ((a + b) % 3 == 0)
res = [(a, b) for a in range(1, 300) for b in range(a + 1, 300)
       if gcd(a, b) == 1 and (a*a - a*b + b*b) % (a + b) == 0]
assert res == [(1, 2)]

# int-24 約数の個数がちょうど k
assert [n for n in range(1, 201) if dcount(n) == 3] == [4, 9, 25, 49, 121, 169]
assert min(n for n in range(1, 10000) if dcount(n) == 12) == 60
six = [n for n in range(1, 101) if dcount(n) == 6]
assert len(six) == 16
assert 1 + 8 + 4 + 2 + 1 == 16

# int-25 完全数
sigma = sp.divisor_sigma
for k in range(1, 20):
    assert sigma(2**k) == 2**(k+1) - 1
for k in range(1, 12):
    for p in sp.primerange(3, 600):
        N = 2**k * p
        assert (sigma(N) == 2*N) == (p == 2**(k+1) - 1)
perf = [n for n in range(2, 10000) if sigma(n) == 2*n]
assert perf == [6, 28, 496, 8128]
assert [k for k in range(1, 13) if isprime(2**(k+1) - 1) and 2**k*(2**(k+1)-1) < 10000] == [1, 2, 4, 6]
assert not isprime(2**4 - 1) and not isprime(2**6 - 1) and not isprime(2**8 - 1)
assert 2**12 * (2**13 - 1) > 10000

# int-26 a^7 - a
for a in range(-2000, 2001):
    f = a**7 - a
    assert f == (a-1)*a*(a+1)*(a*a+a+1)*(a*a-a+1)
    assert f % 42 == 0
    if a % 2:
        assert f % 168 == 0
    assert (f % 84 == 0) == (a % 4 != 2)
for r in range(7):
    v = ((r-1)*r*(r+1)) % 7 == 0 or (r*r+r+1) % 7 == 0 or (r*r-r+1) % 7 == 0
    assert v
assert sum(1 for a in range(1, 101) if (a**7 - a) % 84 == 0) == 75
g = 0
for a in range(3, 200, 2):
    g = gcd(g, a**7 - a)
assert g == 168

# int-27 平方・立方の余り
assert sorted({x**3 % 9 for x in range(9)}) == [0, 1, 8]
assert sorted({(a + b + c) % 9 for a, b, c in product([0, 1, 8], repeat=3)}) == [0, 1, 2, 3, 6, 7, 8]
assert 2030 % 9 == 5
assert sorted({x*x % 7 for x in range(7)}) == [0, 1, 2, 4]
for x in range(-300, 301):
    for y in range(-300, 301):
        if (x*x + y*y) % 7 == 0:
            assert x % 7 == 0 and y % 7 == 0
# 3つの立方数の和で 2030 にならないこと（小範囲で確認）
cubes = {c**3 for c in range(-60, 61)}
assert not any((2030 - a**3 - b**3) in cubes for a in range(-60, 61) for b in range(-60, 61))

# int-28 x^2 - y^2 = n
def rep_int(n):  # 整数 x, y で表せるか
    return any(isqrt(x*x - n)**2 == x*x - n for x in range(isqrt(n), n + 2) if x*x >= n)


def rep_pos(n):  # 正の整数 x, y
    return any(x*x - n > 0 and isqrt(x*x - n)**2 == x*x - n for x in range(1, n + 2))


for n in range(1, 400):
    assert rep_int(n) == (n % 4 != 2)
assert sum(1 for n in range(1, 101) if rep_pos(n)) == 73
assert not rep_pos(1) and not rep_pos(4)
assert 49 + 24 == 73

# int-29 1/x + 1/y = 1/n
def cnt(n):
    # 1/x + 1/y = 1/n の自然数解 (x, y) を直接数える（x は n+1 .. n^2+n）
    c = 0
    for x in range(n + 1, n*n + n + 1):
        if (n*x) % (x - n) == 0:
            y = n*x // (x - n)
            assert Fraction(1, x) + Fraction(1, y) == Fraction(1, n)
            c += 1
    return c


for n in range(1, 25):
    assert cnt(n) == dcount(n*n)
sol6 = [(x, 6*x // (x - 6)) for x in range(7, 43) if (6*x) % (x - 6) == 0]
assert sol6 == [(7, 42), (8, 24), (9, 18), (10, 15), (12, 12), (15, 10), (18, 9), (24, 8), (42, 7)]
for x, y in sol6:
    assert Fraction(1, x) + Fraction(1, y) == Fraction(1, 6)
assert min(n for n in range(1, 200) if dcount(n*n) == 15) == 12
assert cnt(12) == 15 and all(cnt(n) != 15 for n in range(1, 12))
assert dcount(144) == 15

# int-30 2進法
assert bin(2026)[2:] == "11111101010"
three = [n for n in range(1, 1024) if bin(n).count("1") == 3]
assert len(three) == comb(10, 3) == 120
assert sum(three) == comb(9, 2) * 1023 == 36828
assert sum(bin(n).count("1") for n in range(1, 1024)) == 10 * 2**9 == 5120

# int-31 [√n] の和
for k in range(1, 100):
    assert sum(1 for n in range(1, 20000) if isqrt(n) == k) == 2*k + 1
assert sum(isqrt(n) for n in range(1, 100)) == 615
for m in range(1, 80):
    assert sum(isqrt(n) for n in range(1, m*m)) * 6 == (m-1)*m*(4*m+1)
assert sum(isqrt(n) for n in range(1, 2027)) == 59820
assert 44*45*181 // 6 == 59730

# int-32 有理数解
x = sp.symbols('x')
assert sp.expand((2*x - 1)*(x - 3)*(x + 2)) == 2*x**3 - 3*x**2 - 11*x + 6
ks = set()
for r in [Fraction(s*p, q) for s in (1, -1) for p in (1, 2) for q in (1, 3)]:
    kv = -(3*r**3 + r - 2) / (r*r)
    if kv.denominator == 1:
        ks.add(int(kv))
assert ks == {-6, -2, 1, 6, 7, 8, 14, 22}
for k in range(-40, 41):
    roots = sp.Poly(3*x**3 + k*x**2 + x - 2, x).ground_roots()
    has_rat = any(r.is_rational for r in roots)
    assert has_rat == (k in ks)

# int-33 素数の無限性の応用
for n in range(1, 3000, 2):
    fs = sp.factorint(n)
    if all(p % 4 == 1 for p in fs):
        assert n % 4 == 1
for ps in ([3], [3, 7], [3, 7, 11], [3, 7, 11, 19], [3, 7, 11, 19, 23]):
    N = 4 * sp.prod(ps) - 1
    fs = sp.factorint(N)
    assert any(p % 4 == 3 and p not in ps for p in fs)
for n in range(2, 12):
    for j in range(2, n + 1):
        v = factorial(n) + j
        assert v % j == 0 and v > j and not isprime(v)

# int-34 格子点
def L1(n):
    return sum(1 for X in range(0, 2*n + 1) for Y in range(0, n + 1) if X + 2*Y <= 2*n)


def L2(n):
    return sum(1 for X in range(0, n + 1) for Y in range(0, n*n + 1) if Y <= n*X - X*X)


def L3(n):
    return sum(1 for X in range(1, 2**n + 1) for Y in range(0, n + 1) if 2**Y <= X)


assert L1(5) == 36
for n in range(1, 30):
    assert L1(n) == (n + 1)**2
    assert 6 * L2(n) == (n + 1)*(n*n - n + 6)
for n in range(1, 14):
    assert L3(n) == (n - 1)*2**n + n + 2
assert L2(6) == 7 * 36 // 6 == 42
assert L3(10) == 9*1024 + 12 == 9228

print("int2: all asserts passed")
