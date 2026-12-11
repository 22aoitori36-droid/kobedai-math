# Verification for group "int" (整数・論証)
from fractions import Fraction
from math import gcd, isqrt, log2
import sympy as sp

R = range(-1000, 1001)

# p2
for n in R:
    assert (n**3 - n) % 6 == 0
    assert (n**5 - n) % 30 == 0
    if n % 2:
        assert (n**5 - n) % 240 == 0
assert 3**5 - 3 == 240
assert all((4*m*m+4*m+2) % 4 == 2 for m in R)

# int-01
assert [pow(2, n, 7) for n in range(1, 7)] == [2, 4, 1, 2, 4, 1]
assert all((2**(n+3) - 2**n) % 7 == 0 for n in range(1, 300))
assert pow(2, 100, 7) == 2
for n in range(1, 500):
    assert ((2**n + 4**n + 1) % 7 == 0) == (n % 3 != 0)

# int-02
N = 720
assert sp.factorint(N) == {2: 4, 3: 2, 5: 1}
divs = sp.divisors(N)
assert len(divs) == 30 and sum(divs) == 2418
sq = [d for d in divs if isqrt(d)**2 == d]
assert len(sq) == 6 and sum(sq) == 210

# int-03
assert gcd(1517, 1189) == 41
assert 41*(-12) + 29*17 == 1
sols = {(x, y) for x in range(-200, 201) for y in range(-300, 301) if 41*x + 29*y == 1}
assert sols == {(29*k - 12, -41*k + 17) for k in range(-20, 21) if -200 <= 29*k-12 <= 200 and -300 <= -41*k+17 <= 300}
assert -12*2026 == -24312 == 19 - 29*839 and 17*2026 == 34442 == 43 + 41*839
pos = [(x, (2026-41*x)//29) for x in range(1, 2026) if 2026-41*x > 0 and (2026-41*x) % 29 == 0]
assert pos == [(19, 43), (48, 2)]
assert (12*19) % 29 == 25 and 2026 % 29 == 25 and 41 % 29 == 12

# int-04
assert int('101101', 2) == 45
assert sp.ntheory.digits(100, 3)[1:] == [1, 0, 2, 0, 1]
assert sum(1 for n in range(1, 1000) if len(sp.ntheory.digits(n, 5)) - 1 == 3) == 100
res = []
for n in range(1, 2000):
    d7 = sp.ntheory.digits(n, 7)[1:]
    d5 = sp.ntheory.digits(n, 5)[1:]
    if len(d7) == 3 and len(d5) == 3 and d5 == d7[::-1]:
        res.append(n)
assert res == [51, 102]

# int-05
for n in range(1, 3000):
    P = n*(n+1)*(n+2)*(n+3)
    assert P % 24 == 0
    m = n*n + 3*n + 1
    assert P + 1 == m*m
    assert (m % 5 == 0) == (n % 5 == 1)

# int-06
s1 = {(x, y) for x in range(1, 500) for y in range(1, 500) if x*y - 3*x - 2*y == 4}
assert s1 == {(3, 13), (4, 8), (7, 5), (12, 4)}
s2 = {(x, y) for x in range(1, 500) for y in range(1, 500) if x*x - y*y == 60}
assert s2 == {(8, 2), (16, 14)}
s3 = {(x, y) for x in range(1, 500) for y in range(1, 500) if Fraction(1, x) + Fraction(2, y) == Fraction(1, 3)}
assert s3 == {(4, 24), (5, 15), (6, 12), (9, 9), (12, 8), (21, 7)}

# int-07
for n in R:
    if (n*n) % 3 == 0:
        assert n % 3 == 0
assert all(p*p != 3*q*q for p in range(1, 2000) for q in range(1, 200))  # no small rational sqrt3
a, b = sp.symbols('a b')
sol = sp.solve([a**2 + 3*b**2 - 7, 2*a*b - 4], [a, b])
rat = {(s[0], s[1]) for s in sol if s[0].is_rational and s[1].is_rational}
assert rat == {(2, 1), (-2, -1)}
assert sp.expand((2 + sp.sqrt(3))**2) == 7 + 4*sp.sqrt(3)

# int-08
al, be = 2 + sp.sqrt(3), 2 - sp.sqrt(3)
an = [None, 4, 14]
for n in range(3, 30):
    an.append(4*an[-1] - an[-2])
for n in range(1, 30):
    assert sp.expand(al**n + be**n) == an[n]
assert an[3:6] == [52, 194, 724]
assert sp.floor(al**5) == 723
assert sp.expand(al**5) == 362 + 209*sp.sqrt(3)
for n in range(1, 15):
    r = al**n - sp.floor(al**n)
    assert sp.simplify(sp.expand(al**n * (1 - r))) == 1

# int-09
def vp(m, p):
    return sp.multiplicity(p, sp.factorial(m))
assert vp(30, 2) == 26 == 15 + 7 + 3 + 1
s30 = str(sp.factorial(30))
assert len(s30) - len(s30.rstrip('0')) == 7
assert min(m for m in range(1, 100) if vp(m, 3) >= 10) == 24
assert vp(23, 3) == 9 and vp(24, 3) == 10

# int-10
x = sp.symbols('x')
for p_ in range(-4, 5):
    for q_ in range(-4, 5):
        for r_ in range(-8, 9):
            for root in sp.roots(sp.Poly(x**3 + p_*x**2 + q_*x + r_, x)):
                if root.is_rational:
                    assert root.is_integer and (r_ == 0 or r_ % int(root) == 0 if root != 0 else r_ == 0)
A = set()
for aa in range(-500, 501):
    f = x**3 - 2*x**2 + aa*x + 6
    if any(f.subs(x, k) == 0 for k in range(-50, 51)):
        A.add(aa)
assert A == {-47, -25, -13, -5, -3, 3}
kmap = {1: -5, -1: 3, 2: -3, -2: -5, 3: -5, -3: -13, 6: -25, -6: -47}
for k, aa in kmap.items():
    assert -k*k + 2*k - Fraction(6, k) == aa
allint = [aa for aa in A if all(r.is_integer for r in sp.roots(x**3 - 2*x**2 + aa*x + 6, x, multiple=True)) and len(sp.roots(x**3 - 2*x**2 + aa*x + 6, x, multiple=True)) == 3]
assert allint == [-5]
assert sorted(sp.roots(x**3 - 2*x**2 - 5*x + 6, x, multiple=True)) == [-2, 1, 3]
fac = {3: (x+1)*(x**2-3*x+6), -3: (x-2)*(x**2-3), -13: (x+3)*(x**2-5*x+2), -25: (x-6)*(x**2+4*x-1), -47: (x+6)*(x**2-8*x+1), -5: (x-1)*(x+2)*(x-3)}
for aa, g in fac.items():
    assert sp.expand(g - (x**3 - 2*x**2 + aa*x + 6)) == 0
assert [9-24, 12, 25-8, 16+4, 64-4] == [-15, 12, 17, 20, 60]

# int-11
L = 120
t1 = [(a_, b_, c_) for a_ in range(1, L) for b_ in range(a_, L) for c_ in range(b_, L) if a_+b_+c_ == a_*b_*c_]
assert t1 == [(1, 2, 3)]
t2 = [(a_, b_, c_) for a_ in range(1, 20) for b_ in range(a_, 50) for c_ in range(b_, 200) if Fraction(1, a_)+Fraction(1, b_)+Fraction(1, c_) == 1]
assert t2 == [(2, 3, 6), (2, 4, 4), (3, 3, 3)]
t3 = [(a_, b_, c_) for a_ in range(1, L) for b_ in range(a_, L) for c_ in range(b_, L) if a_*b_*c_ == 2*(a_+b_+c_)]
assert t3 == [(1, 3, 8), (1, 4, 5), (2, 2, 4)]

# int-12
assert all((n*n) % 4 in (0, 1) for n in R)
sums = {(i*i + j*j) for i in range(0, 60) for j in range(0, 60)}
assert all(v % 4 != 3 for v in sums)
for m in range(2, 60):
    rep = int('1'*m)
    assert rep % 4 == 3 and isqrt(rep)**2 != rep

# int-13
cnt = 0
for a_ in range(1, 600):
    for b_ in range(1, 600):
        c2 = a_*a_ + b_*b_
        c_ = isqrt(c2)
        if c_*c_ == c2:
            cnt += 1
            assert a_ % 3 == 0 or b_ % 3 == 0
            assert a_ % 4 == 0 or b_ % 4 == 0
            assert (a_*b_*c_) % 60 == 0
assert cnt > 100
assert all(((4*k+2)**2) % 8 == 4 for k in range(200)) and all(((2*k+1)**2) % 8 == 1 for k in range(200))
assert {(n*n) % 5 for n in range(5)} == {0, 1, 4}

# int-14
for n in range(1, 300):
    assert (3**(2*n+1) + 2**(n+2)) % 7 == 0
    assert (4**n + 15*n - 1) % 9 == 0
    assert (5**n + 2*3**(n-1) + 1) % 8 == 0
    c_n = 5**n + 2*3**(n-1) + 1
    c_n1 = 5**(n+1) + 2*3**n + 1
    assert c_n1 == 5*c_n - 4*(3**(n-1) + 1)
    b_n = 4**n + 15*n - 1
    assert 4**(n+1) + 15*(n+1) - 1 == 4*b_n - 9*(5*n - 2)

# int-15
for a_ in range(-60, 61):
    for b_ in range(-60, 61):
        if a_ == 0 and b_ == 0:
            continue
        for k in range(-5, 6):
            assert gcd(a_, b_) == gcd(a_ - k*b_, b_)
vals = set()
for n in range(1, 2000):
    d = gcd(n*n + n + 5, n + 3)
    vals.add(d)
    assert (d == 11) == ((n + 3) % 11 == 0)
    assert n*n + n + 5 == (n+3)*(n-2) + 11
assert vals == {1, 11}
assert sum(1 for n in range(1, 101) if gcd(n*n+n+5, n+3) != 1) == 9

# int-16
seq = [None, 1, 3]
for n in range(3, 400):
    seq.append(seq[-1] + seq[-2])
assert seq[1:11] == [1, 3, 4, 7, 11, 18, 29, 47, 76, 123]
assert [seq[n] % 3 for n in range(1, 11)] == [1, 0, 1, 1, 2, 0, 2, 2, 1, 0]
for n in range(1, 380):
    assert (seq[n+8] - seq[n]) % 3 == 0
    assert (seq[n] % 3 == 0) == (n % 4 == 2)
S = 0
cnt16 = 0
for n in range(1, 101):
    S += seq[n]
    assert S == seq[n+2] - 3
    if S % 3 == 0:
        cnt16 += 1
        assert n % 4 == 0
assert cnt16 == 25

# int-17
assert [n for n in range(1, 10000) if isqrt(n*n+33)**2 == n*n+33] == [4, 16]
s17 = {(x_, y_) for x_ in range(-50, 51) for y_ in range(-50, 51) if x_*x_ - 2*x_*y_ + 3*y_*y_ == 9}
assert s17 == {(3, 0), (-3, 0), (3, 2), (1, 2), (-1, -2), (-3, -2)}
ms = set()
for al_ in range(-200, 201):
    for be_ in range(al_+1, 201):
        m1 = al_ + be_ - 2
        if al_*be_ == 3*m1:
            ms.add(m1)
assert ms == {0, 8}
for m_ in (0, 8):
    rr = sp.roots(x**2 - (m_+2)*x + 3*m_, x, multiple=True)
    assert len(set(rr)) == 2 and all(r.is_integer for r in rr)

# int-18
assert all(2**p != 3**q for p in range(1, 200) for q in range(1, 200))
assert 3**12 == 531441 and 2**19 == 524288 and 2**19 < 3**12
assert 3**5 == 243 < 256 == 2**8
assert Fraction(19, 12) < log2(3) < Fraction(8, 5)
assert 30*Fraction(19, 12) == Fraction(95, 2) and 30*Fraction(8, 5) == 48
assert (3**30).bit_length() == 48
assert 2**47 < 3**30 < 2**48

print("int: all asserts passed")
