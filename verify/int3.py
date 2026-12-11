# Verification for group "int" 第3弾 (整数・論証, int-35 .. int-50)
from fractions import Fraction
from math import gcd, isqrt, comb, factorial
from itertools import combinations, product
import sympy as sp

isprime = sp.isprime
primes = list(sp.primerange(2, 2000))


def is_square(m):
    return m >= 0 and isqrt(m) ** 2 == m


def v2(m):
    c = 0
    while m % 2 == 0:
        m //= 2
        c += 1
    return c


# int-35 素数 p>=5 と p^2-1 は24の倍数
for p in primes:
    if p >= 5:
        assert p % 6 in (1, 5)
        assert (p * p - 1) % 24 == 0
sols = [(p, q) for p in primes for q in primes if p > q and p * p - q * q == 72]
assert sols == [(11, 7), (19, 17)]
assert [(s, t) for s in range(1, 19) for t in range(s, 19) if s * t == 18] == [(1, 18), (2, 9), (3, 6)]

# int-36 回文数
pal4 = [n for n in range(1000, 10000) if str(n) == str(n)[::-1]]
assert all(n % 11 == 0 for n in pal4)
assert len(pal4) == 90 and sum(pal4) == 495000
pal5 = [n for n in range(10000, 100000) if str(n) == str(n)[::-1]]
assert len(pal5) == 900
m11 = [n for n in pal5 if n % 11 == 0]
assert len(m11) == 82
assert 10001 % 11 == 2 and 1010 % 11 == 9 and 100 % 11 == 1
cnt = sum(1 for a in range(1, 10) for b in range(10) for c in range(10) if (2 * a - 2 * b + c) % 11 == 0)
assert cnt == 82
# c が偶数の場合 c ≡ 2(b-a)、表で確認
for a in range(1, 10):
    for b in range(10):
        cs = [c for c in range(10) if (2 * a - 2 * b + c) % 11 == 0]
        assert len(cs) <= 1
        c0 = (2 * (b - a)) % 11
        assert cs == ([c0] if c0 <= 9 else [])
assert sum(1 for a in range(1, 10) for b in range(10) if (2 * (b - a)) % 11 == 10) == 8
assert all(n % 11 == 0 for n in range(100000, 1000000) if str(n) == str(n)[::-1])

# int-37 4乗を5で割った余り
for n in range(-200, 200):
    assert n * n % 5 in (0, 1, 4)
    assert n ** 4 % 5 in (0, 1)
assert not any((x * x - 3) % 5 == 0 for x in range(5))
assert not any(x * x - 5 * y * y == 3 for x in range(-200, 201) for y in range(-100, 101))
for x, y, z in product(range(5), repeat=3):
    if (x ** 4 + y ** 4 + z ** 4) % 5 == 0:
        assert x == y == z == 0
assert 2030 % 5 == 0 and 2030 % 625 == 155
B = int(2030 ** 0.25) + 1
assert not any(x ** 4 + y ** 4 + z ** 4 == 2030 for x in range(B + 1) for y in range(B + 1) for z in range(B + 1))

# int-38 gcd(n^2+1, n+1) と n+2 | n^3+2
for n in range(1, 3000):
    g = gcd(n * n + 1, n + 1)
    assert g in (1, 2)
    assert (g == 2) == (n % 2 == 1)
    assert n * n + 1 == (n + 1) * (n - 1) + 2
    assert n ** 3 + 2 == (n + 2) * (n * n - 2 * n + 4) - 6
assert [n for n in range(1, 5000) if (n ** 3 + 2) % (n + 2) == 0] == [1, 4]

# int-39 連続する自然数の和
def reps(N):
    out = []
    for k in range(2, N + 1):
        for a in range(1, N + 1):
            s = k * (2 * a + k - 1) // 2
            if s == N:
                out.append((k, a))
            if s >= N:
                break
    return out


r105 = reps(105)
assert r105 == [(2, 52), (3, 34), (5, 19), (6, 15), (7, 12), (10, 6), (14, 1)]
for N in range(1, 600):
    odd = N
    while odd % 2 == 0:
        odd //= 2
    assert len(reps(N)) == sp.divisor_count(odd) - 1
    if N & (N - 1) == 0:
        assert reps(N) == []
first5 = min(N for N in range(1, 600) if len(reps(N)) == 5)
assert first5 == 45
assert reps(45) == [(2, 22), (3, 14), (5, 7), (6, 5), (9, 1)]

# int-40 二項係数と素数
for p in primes[:60]:
    for k in range(1, p):
        assert comb(p, k) % p == 0
    assert comb(2 * p, p) == sum(comb(p, k) ** 2 for k in range(p + 1))
    assert comb(2 * p, p) % (p * p) == 2
assert comb(4, 2) == 6 and comb(6, 3) == 20 and comb(10, 5) == 252
assert 252 % 25 == 2 and 20 % 9 == 2

# int-41 整数値多項式
for n in range(-300, 300):
    assert Fraction(n ** 3, 3) + Fraction(n * n, 2) + Fraction(n, 6) == Fraction(n * (n + 1) * (2 * n + 1), 6)
    assert n * (n + 1) * (2 * n + 1) % 6 == 0
x = sp.symbols('x')
a_, b_, c_ = sp.symbols('a b c')
assert sp.expand(2 * a_ * x * (x - 1) / 2 + (a_ + b_) * x + c_ - (a_ * x ** 2 + b_ * x + c_)) == 0
a, b, c = Fraction(1, 2), Fraction(3, 2), Fraction(1)
f = lambda t: a * t * t + b * t + c
assert f(1) == 3 and f(3) == 10
assert all(f(t).denominator == 1 for t in range(-300, 300))
assert all(f(t) == Fraction((t + 1) * (t + 2), 2) for t in range(-50, 50))
# 一意性: 2a 整数 かつ 0<a<1 → a=1/2, 連立から b,c
sol = sp.solve([sp.Rational(1, 2) + b_ + c_ - 3, sp.Rational(9, 2) + 3 * b_ + c_ - 10], [b_, c_])
assert sol == {b_: sp.Rational(3, 2), c_: 1}

# int-42 単位分数の和が整数
tr = []
for A in range(1, 60):
    for Bb in range(A, 600):
        for t in (1, 2, 3):
            rem = t - Fraction(1, A) - Fraction(1, Bb)
            if rem > 0 and rem.numerator == 1 and rem.denominator >= Bb:
                tr.append((A, Bb, rem.denominator, t))
tr.sort()
assert tr == [(1, 1, 1, 3), (1, 2, 2, 2), (2, 3, 6, 1), (2, 4, 4, 1), (3, 3, 3, 1)]
ordered = sum(len(set(__import__('itertools').permutations(t[:3]))) for t in tr)
assert ordered == 14
# 範囲の正当性: a>=2 なら 1/a+1/b+1/c<=3/2、a=2,b>=7 なら 1/b+1/c<=2/7<1/2
assert Fraction(2, 7) < Fraction(1, 2) and Fraction(2, 3) < 1

# int-43 n! と n^2
assert factorial(10) == 2 ** 8 * 3 ** 4 * 5 ** 2 * 7
assert sp.divisor_count(factorial(10)) == 270
bad = [n for n in range(2, 31) if factorial(n) % (n * n) != 0]
assert bad == [2, 3, 4, 5, 7, 11, 13, 17, 19, 23, 29] and len(bad) == 11
for n in range(2, 400):
    assert (factorial(n) % (n * n) != 0) == (isprime(n) or n == 4)
    assert (factorial(n) % (n * n) == 0) == (factorial(n - 1) % n == 0)

# int-44 並べ替えと9の倍数, 495
from itertools import permutations
for N in range(1, 5000):
    s = str(N)
    for q in set(permutations(s)):
        M = int(''.join(q))
        assert (N - M) % 9 == 0
fixed = []
for N in range(100, 1000):
    d = sorted(str(N))
    L = int(''.join(d[::-1]))
    S = int(''.join(d))
    assert L - S == 99 * (int(d[-1]) - int(d[0]))
    if L - S == N:
        fixed.append(N)
assert fixed == [495]
cand = [99 * d for d in range(1, 10) if 100 <= 99 * d <= 999]
assert cand == [198, 297, 396, 495, 594, 693, 792, 891]
assert [m for m in cand if (lambda t: int(max(t)) - int(min(t)))(str(m)) == m // 99] == [495]

# int-45 √2+√3 の無理数性
assert sp.expand((sp.sqrt(2) + sp.sqrt(3)) ** 2) == 5 + 2 * sp.sqrt(6)
mp = sp.minimal_polynomial(sp.sqrt(2) + sp.sqrt(3), x)
assert sp.expand(mp - (x ** 4 - 10 * x ** 2 + 1)) == 0
assert sp.minimal_polynomial(sp.sqrt(6), x) == x ** 2 - 6
p_, q_, r_ = sp.symbols('p q r')
assert sp.expand((p_ * sp.sqrt(2) + q_ * sp.sqrt(3)) ** 2) == 2 * p_ ** 2 + 3 * q_ ** 2 + 2 * sp.sqrt(6) * p_ * q_
# 6 = m^2/n^2 となる既約分数がない（小さい範囲の全数確認）
assert not any(m * m == 6 * n * n for n in range(1, 2000) for m in [isqrt(6 * n * n)])

# int-46 互いに素と既約分数
assert sum(1 for k in range(1, 61) if gcd(k, 60) == 1) == 16 == sp.totient(60)
assert 60 - (30 + 20 + 12) + (10 + 6 + 4) - 2 == 16
assert sum(Fraction(k, 60) for k in range(1, 60) if gcd(k, 60) == 1) == 8
fr = {Fraction(k, d) for d in range(2, 13) for k in range(1, d)}
assert len(fr) == 45 == sum(sp.totient(d) for d in range(2, 13))
assert [sp.totient(d) for d in range(2, 13)] == [1, 2, 2, 4, 2, 6, 4, 6, 4, 10, 4]

# int-47 平方数になる条件
nat = [n for n in range(1, 100000) if is_square(n * n + 7 * n + 2)]
assert nat == [7]
ints = [n for n in range(-100000, 100000) if is_square(n * n + 7 * n + 2)]
assert ints == [-14, 7]
for n in range(8, 1000):
    assert (n + 3) ** 2 < n * n + 7 * n + 2 < (n + 4) ** 2
assert [n * n + 7 * n + 2 for n in range(1, 8)] == [10, 20, 32, 46, 62, 80, 100]
assert [n for n in range(1, 300) if is_square(2 ** n + 9)] == [4]

# int-48 鳩の巣原理
import random
random.seed(1)
for _ in range(2000):
    xs = [random.randint(-1000, 1000) for _ in range(8)]
    assert any((xs[i] - xs[j]) % 7 == 0 for i in range(8) for j in range(i))
for n in range(1, 7):
    for xs in product(range(n), repeat=n):
        pre = [0]
        for t in xs:
            pre.append(pre[-1] + t)
        assert any((pre[j] - pre[i]) % n == 0 for i in range(n + 1) for j in range(i + 1, n + 1))
for n in range(1, 9):
    for S in combinations(range(1, 2 * n + 1), n + 1):
        assert any(b % a == 0 for a, b in combinations(S, 2))
    T = range(n + 1, 2 * n + 1)
    assert not any(b % a == 0 for a, b in combinations(T, 2))

# int-49 3^n-1 を割り切る2の最高べき
for n in range(1, 600):
    m = n
    k = v2(n)
    if k == 0:
        assert v2(3 ** n - 1) == 1
        assert (3 ** n) % 8 == 3
    else:
        assert v2(3 ** n - 1) == k + 2
for k in range(1, 13):
    assert (3 ** (2 ** k) + 1) % 4 == 2
    assert v2(3 ** (2 ** k) - 1) == k + 2
assert min(n for n in range(1, 2000) if (3 ** n - 1) % 2 ** 10 == 0) == 256

# int-50 循環小数の周期
def period(n):
    k, r = 1, 10 % n
    while r != 1:
        r = r * 10 % n
        k += 1
    return k


assert Fraction(1, 37) == Fraction(27, 999)
assert Fraction(1, 41) == Fraction(2439, 99999)
assert period(37) == 3 and period(41) == 5 and period(7) == 6 and period(13) == 6
assert 999999 == 3 ** 3 * 7 * 11 * 13 * 37
assert 99 == 3 ** 2 * 11 and 999 == 3 ** 3 * 37 and 9 == 3 ** 2
P6 = [p for p in sp.primerange(3, 200000) if p != 5 and sp.n_order(10, p) == 6]
assert P6 == [7, 13]
# 1/7 = 0.142857..., 1/13 = 0.076923...
assert 142857 * 7 == 999999 and 76923 * 13 == 999999

# 解説中の数値の確認
assert [ (10**k-1) % 7 for k in range(1,6)] == [2, 1, 5, 3, 4]
assert [ (10**k-1) % 13 for k in range(1,6)] == [9, 8, 11, 2, 3]
assert 3**6-1 == 728 == 2**3*91 and 3**4-1 == 80 == 2**4*5
chain = [352]
while chain[-1] != 495:
    d = sorted(str(chain[-1]))
    chain.append(int(''.join(d[::-1])) - int(''.join(d)))
assert chain == [352, 297, 693, 594, 495]
assert 954 - 459 == 495
assert sum(1 for a in range(1, 10) for b in range(10) if b - a in (5, -6)) == 8
assert all(-9 <= b - a <= 8 for a in range(1, 10) for b in range(10))
assert 1001*10*45 + 110*9*45 == 495000 and 1001*10*45 == 450450
assert 2*0 + 2 == 2 and (-1)**2+1 == 2 and (-2)**3+2 == -6

print("int3: all asserts passed")
