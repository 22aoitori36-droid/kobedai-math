# Verification for group "seq" 第3弾 (seq-26..37, alg-08..11, exp-09..14)
from fractions import Fraction as F
from math import comb, log10, log2, isqrt, sqrt
import sympy as sp

x, y, z, t, n_, k_ = sp.symbols('x y z t n k')

# ---------- seq-26 等比数列の和・逆数和・積 ----------
r = sp.symbols('r', positive=True)
sol = sp.solve(2/r + 2 + 2*r - 7, r)
assert set(sol) == {sp.Rational(1, 2), 2}
a = lambda n: F(2)**(n-1)
assert a(1) + a(2) + a(3) == 7 and a(1)*a(2)*a(3) == 8
for n in range(1, 40):
    S = sum(a(k) for k in range(1, n+1)); T = sum(1/a(k) for k in range(1, n+1))
    P = 1
    for k in range(1, n+1): P *= a(k)
    assert S == 2**n - 1 and T == 2 - F(2)**(1-n) and S/T == 2**(n-1) == a(1)*a(n)
    assert P == F(2)**(n*(n-1)//2) and P**2 == (S/T)**n
    for k in range(1, n+1): assert a(k)*a(n+1-k) == 2**(n-1)
assert min(n for n in range(1, 50) if 2**(n*(n-1)//2) > 10**10) == 9
assert 2**28 < 10**10 < 2**36
print("seq-26 ok")

# ---------- seq-27 等差数列の和の最大 ----------
a = lambda n: 50 - 3*n
assert a(3) == 41 and a(10) == 20 and a(1) == 47
S = lambda n: sum(a(k) for k in range(1, n+1))
for n in range(1, 60): assert 2*S(n) == n*(97 - 3*n)
assert max(range(1, 60), key=S) == 16 and S(16) == 392
assert a(16) == 2 and a(17) == -1
assert min(n for n in range(1, 100) if S(n) < 0) == 33
assert sum(abs(a(k)) for k in range(1, 31)) == 679
print("seq-27 ok")

# ---------- seq-28 a_{n+1}=a_n+(-1)^n n ----------
a = {1: 1}
for n in range(1, 400): a[n+1] = a[n] + (-1)**n * n
assert [a[i] for i in range(2, 7)] == [0, 2, -1, 3, -2]
for n in range(1, 400):
    assert a[n] == (F(n+1, 2) if n % 2 else 1 - F(n, 2))
    S = sum(a[k] for k in range(1, n+1))
    assert S == (F(n, 2) if n % 2 == 0 else n)
assert sum(a[k] for k in range(1, 101)) == 50 and sum(a[k] for k in range(1, 102)) == 101
print("seq-28 ok")

# ---------- seq-29 分数型漸化式（特性方程式2解） ----------
a = {1: F(2)}
for n in range(1, 60): a[n+1] = (4*a[n] - 3) / a[n]
assert a[2] == F(5, 2) and a[3] == F(14, 5)
for n in range(1, 60):
    assert a[n] > 1
    b = (a[n] - 3) / (a[n] - 1)
    assert b == -F(1, 3)**(n-1)
    assert (a[n+1] - 3)/(a[n+1] - 1) == b/3
    assert a[n] == F(3**n + 1, 3**(n-1) + 1)
    assert 3 - a[n] == F(2, 3**(n-1) + 1)
assert min(n for n in range(1, 60) if 3 - a[n] < F(1, 10**5)) == 13
print("seq-29 ok")

# ---------- seq-30 正方形の入れ子 ----------
side2 = F(1, 9) + F(4, 9)   # (1/3)^2+(2/3)^2
assert side2 == F(5, 9)
area = lambda n: F(5, 9)**(n-1)
assert min(n for n in range(1, 50) if area(n) < F(1, 100)) == 9   # side < 1/10
assert 9**7 < 100*5**7 and 9**8 > 100*5**8
for n in range(1, 30): assert area(n) - area(n+1) == F(4, 9)*area(n)
for m in range(1, 30):
    T = sum(area(2*j-1) - area(2*j) for j in range(1, m+1))
    assert T == F(9, 14)*(1 - F(25, 81)**m)
assert min(m for m in range(1, 30) if F(9, 14)*(1 - F(25, 81)**m) > F(5, 8)) == 4
assert 81**3 < 36*25**3 and 81**4 > 36*25**4
print("seq-30 ok")

# ---------- seq-31 等差数列の中の平方数 ----------
for k in range(0, 1000): assert (k*k % 5 == 4) == (k % 5 in (2, 3))
terms = {5*n + 4 for n in range(1, 101)}
sq = [k*k for k in range(1, 100) if k*k in terms]
assert len(sq) == 8 and sq == [9, 49, 64, 144, 169, 289, 324, 484]
ks = [k for k in range(1, 1000) if k*k % 5 == 4 and k*k >= 9]
assert ks[99] == 252 and ks[100] == 253
assert (252**2 - 4) // 5 == 12700 and (253**2 - 4) // 5 == 12801
def cnt(N):
    T = {5*n + 4 for n in range(1, N+1)}
    return sum(1 for k in range(1, isqrt(5*N + 4) + 1) if k*k in T)
assert cnt(12699) == 99 and cnt(12700) == 100 and cnt(12800) == 100 and cnt(12801) == 101
print("seq-31 ok")

# ---------- seq-32 ピラミッド（三角錐・四角錐） ----------
A = lambda n: sum(k*(k+1)//2 for k in range(1, n+1))
B = lambda n: sum(k*k for k in range(1, n+1))
for n in range(1, 60):
    assert A(n) == n*(n+1)*(n+2)//6 and B(n) == n*(n+1)*(2*n+1)//6
    if n >= 2: assert B(n) == A(n) + A(n-1)
assert [A(n) for n in range(1, 12)][-1] == 286 and B(9) == 285 and B(10) == 385
sols = [(p, q) for p in range(1, 30) for q in range(1, 30) if B(p) + A(q) == 300]
assert sols == [(3, 11)]
print("seq-32 ok")

# ---------- seq-33 積型漸化式 ----------
a = {1: F(1)}
for n in range(1, 60): a[n+1] = F(n+2, n) * a[n]
for n in range(1, 60): assert a[n] == F(n*(n+1), 2)
for n in range(1, 60): assert sum(1/a[k] for k in range(1, n+1)) == F(2*n, n+1)
b = {1: F(1)}
for n in range(1, 60): b[n+1] = (F(n+2)*b[n] + n*(n+1)*(n+2)) / n
assert b[2] == 9 and b[3] == 30
for n in range(1, 60):
    assert b[n] / (n*(n+1)) == n - F(1, 2)
    assert b[n] == F(n*(n+1)*(2*n-1), 2)
    assert sum(b[k] for k in range(1, n+1)) == F(n*(n+1)*(n+2)*(3*n-1), 12)
print("seq-33 ok")

# ---------- seq-34 部分和の偶奇 ----------
a = {1: 1}
for n in range(1, 500): a[n+1] = a[n] + 2*n
for n in range(1, 500):
    assert a[n] == n*n - n + 1
    S = sum(a[k] for k in range(1, n+1))
    assert 3*S == n*(n*n + 2)
    assert (S % 2 == 1) == (n % 2 == 1)
    assert (S % 8 == 0) == (n % 4 == 0)
    if n % 4 == 2: assert S % 8 == 4
assert sum(1 for n in range(1, 101) if sum(a[k] for k in range(1, n+1)) % 8 == 0) == 25
for m in range(0, 50): assert m*(2*m*m + 1) % 3 == 0
print("seq-34 ok")

# ---------- seq-35 Σ1/k^2 の評価 ----------
for k in range(2, 500):
    assert F(1, k*k) < F(2, 2*k-1) - F(2, 2*k+1) == F(1, k*k) / (1 - F(1, 4*k*k))
    assert F(1, k*k) > F(1, k) - F(1, k+1)
for n in range(1, 300):
    S = sum(F(1, k*k) for k in range(1, n+1))
    assert S < F(5, 3) - F(2, 2*n+1) + (0 if n >= 2 else 1)  # n=1: S=1 < 5/3
    if n >= 2: assert S <= F(5, 3) - F(2, 2*n+1)
    assert S > F(3, 2) - F(1, n+1) or n == 1
    if n >= 4:
        lo = F(49, 36) + F(1, 4) - F(1, n+1)
        hi = F(49, 36) + F(2, 7) - F(2, 2*n+1)
        assert lo < S < hi
S100 = sum(F(1, k*k) for k in range(1, 101))
lo = F(49, 36) + F(1, 4) - F(1, 101); hi = F(49, 36) + F(2, 7) - F(2, 201)
assert F(16, 10) < lo < S100 < hi < F(17, 10)
assert int(S100*10) % 10 == 6
# crude bounds (no exact first terms) do not determine the digit
assert F(3, 2) - F(1, 101) < F(16, 10) and F(5, 3) - F(2, 201) > F(16, 10)
print("seq-35 ok")

# ---------- seq-36 相加平均と調和平均 ----------
a = {1: F(3)}; b = {1: F(1)}
for n in range(1, 8):
    a[n+1] = (a[n] + b[n]) / 2
    b[n+1] = 2*a[n]*b[n] / (a[n] + b[n])
assert a[2] == 2 and b[2] == F(3, 2) and a[3] == F(7, 4) and b[3] == F(12, 7)
for n in range(1, 8):
    assert a[n]*b[n] == 3 and b[n] < a[n]
    assert a[n+1] < a[n] and b[n+1] > b[n]
    d = a[n] - b[n]
    assert a[n+1] - b[n+1] == d*d / (2*(a[n] + b[n]))
    assert a[n] + b[n] > 3
    assert a[n+1] - b[n+1] < d*d / 6
    assert a[n]**2 > 3 > b[n]**2
bound = {2: F(1, 2)}
for n in range(2, 6): bound[n+1] = bound[n]**2 / 6
assert bound[3] == F(1, 24) and bound[4] == F(1, 3456)
assert bound[6] < F(1, 10**16)
for n in range(2, 7): assert a[n] - b[n] <= bound[n]
assert a[6] - b[6] < F(1, 10**16)
print("seq-36 ok")

# ---------- seq-37 Sylvester 型と逆数和 ----------
a = {1: 2}
for n in range(1, 10): a[n+1] = a[n]**2 - a[n] + 1
assert [a[i] for i in range(1, 7)] == [2, 3, 7, 43, 1807, 3263443]
for n in range(1, 9):
    assert a[n+1] - 1 == a[n]*(a[n] - 1)
    assert F(1, a[n]) == F(1, a[n] - 1) - F(1, a[n+1] - 1)
    S = sum(F(1, a[k]) for k in range(1, n+1))
    assert S == 1 - F(1, a[n+1] - 1)
    P = 1
    for k in range(1, n+1): P *= a[k]
    assert a[n+1] - 1 == P
assert min(n for n in range(1, 9) if F(1, a[n+1] - 1) < F(1, 10**20)) == 7
assert a[7] - 1 < 10**20 < a[8] - 1
assert a[7] - 1 > 10**13 and 3263443 * 3263442 > 10**13
assert a[7] - 1 < (33*10**5)**2 < 10**20
print("seq-37 ok")

# ---------- alg-08 関数方程式を満たす整式 ----------
c = sp.symbols('c')
P = c*x*(x - 1)*(x - 2)
assert sp.expand(x*P.subs(x, x - 1) - (x - 3)*P) == 0
P = 2*x*(x - 1)*(x - 2)
assert P.subs(x, 3) == 12
q, rem = sp.div(sp.expand(P), x**2 + 1, x)
assert sp.expand(rem - (2*x + 6)) == 0
# degree check: if P has degree d with leading coefficient p, x^(d+1) coefficient matches; x^d coefficient forces d=3
for d in range(0, 7):
    cs = sp.symbols(f'p0:{d+1}')
    Pg = sum(cs[i]*x**i for i in range(d+1))
    eqs = sp.Poly(sp.expand(x*Pg.subs(x, x - 1) - (x - 3)*Pg), x).all_coeffs()
    s = sp.solve(eqs, cs, dict=True)
    sols_ = [sp.expand(Pg.subs(so)) for so in s]
    if d < 3: assert all(e == 0 for e in sols_)
    else:  # general solution is c*x(x-1)(x-2)
        for e in sols_: assert sp.simplify(e / (x*(x-1)*(x-2))).free_symbols <= set(cs)
print("alg-08 ok")

# ---------- alg-09 解と係数の関係 ----------
al, be = sp.solve(x**2 + x - 3, x)
assert sp.simplify(al + be) == -1 and sp.simplify(al*be) == -3
assert sp.simplify(al**2 + be**2) == 7 and sp.simplify(al**3 + be**3) == -10
assert sp.simplify((al**2 + 1)*(be**2 + 1)) == 17
assert sp.simplify(al**2 - be - 4) == 0 and sp.simplify(be**2 - al - 4) == 0
pp = -sp.simplify((al**2 - be) + (be**2 - al)); qq = sp.simplify((al**2 - be)*(be**2 - al))
assert pp == -8 and qq == 16
assert sp.simplify(al**2*be**2) == 9
print("alg-09 ok")

# ---------- alg-10 コーシー・シュワルツ ----------
a1, a2, a3, b1, b2, b3 = sp.symbols('a1 a2 a3 b1 b2 b3', real=True)
lhs = (a1**2 + a2**2 + a3**2)*(b1**2 + b2**2 + b3**2) - (a1*b1 + a2*b2 + a3*b3)**2
rhs = (a1*b2 - a2*b1)**2 + (a2*b3 - a3*b2)**2 + (a3*b1 - a1*b3)**2
assert sp.expand(lhs - rhs) == 0
X, Y, Z = F(2, 3), F(4, 3), F(4, 3)
assert X + 2*Y + 2*Z == 6 and X*X + Y*Y + Z*Z == 4
import random
random.seed(1)
for _ in range(20000):
    u, v = random.uniform(-10, 10), random.uniform(-10, 10)
    w = (6 - u - 2*v) / 2
    assert u*u + v*v + w*w >= 4 - 1e-9
    p, q2 = random.random(), random.random()
    if p + q2 < 1:
        r3 = 1 - p - q2
        if min(p, q2, r3) > 1e-6: assert 1/p + 4/q2 + 9/r3 >= 36 - 1e-9
p, q2, r3 = F(1, 6), F(1, 3), F(1, 2)
assert p + q2 + r3 == 1 and 1/p + 4/q2 + 9/r3 == 36
print("alg-10 ok")

# ---------- alg-11 複素数の相等 ----------
I = sp.I
assert sp.expand((3 + I)*1 + (1 - 2*I)*4 - (7 - 7*I)) == 0
s = sp.solve([3*x + y - 7, x - 2*y + 7], [x, y]); assert s == {x: 1, y: 4}
w = sp.symbols('w')
roots = sp.solve(w**2 - (5 - 12*I), w)
assert set(sp.expand(r_) for r_ in roots) == {3 - 2*I, -3 + 2*I}
av = sp.symbols('av', real=True)
xr = sp.symbols('xr', real=True)
expr = sp.expand(xr**2 - (1 + 2*I)*xr + av + 4*I)
s = sp.solve([sp.re(expr), sp.im(expr)], [xr, av], dict=True)
assert s == [{xr: 2, av: -2}]
zz = sp.solve(w**2 - (1 + 2*I)*w - 2 + 4*I, w)
assert set(sp.expand(r_) for r_ in zz) == {2, -1 + 2*I}
assert sp.expand((1 + 2*I)**2 - 4*(-2 + 4*I)) == 5 - 12*I
print("alg-11 ok")

# ---------- exp-09 指数関数を含む3次方程式の解の個数 ----------
f = lambda T: T**3 - 6*T**2 + 9*T
def count(aa):
    rr = set(sp.real_roots(sp.Poly(t**3 - 6*t**2 + 9*t - aa, t)))
    return sum(1 for r_ in rr if r_ > 0)
assert f(1) == 4 and f(3) == 0 and f(4) == 4
for aa, c_ in [(-1, 0), (0, 1), (F(1, 2), 3), (2, 3), (F(39, 10), 3), (4, 2), (5, 1), (100, 1)]:
    assert count(sp.nsimplify(aa)) == c_, aa
# sum of the three solutions x = log2 a
for aa in [F(1, 2), 1, 2, 3]:
    rr = [sp.re(r_) for r_ in sp.Poly(t**3 - 6*t**2 + 9*t - aa, t).nroots()]
    assert abs(sum(sp.log(r_, 2) for r_ in rr) - sp.log(aa, 2)) < 1e-9
print("exp-09 ok")

# ---------- exp-10 対数方程式と真数条件 ----------
assert sp.solve((x - 1)*(x + 2) - 4, x) == [-3, 2]
assert sp.solve((x + 3)**2 - (x + 9), x) == [-5, 0]
import math
assert abs(math.log2(1) + math.log2(4) - 2) < 1e-12
assert abs(math.log(3, 3) - math.log(9, 9)) < 1e-12
def nsol(aa):
    s_ = sp.solve((x - 1)*(3 - x) - aa, x)
    return sum(1 for v in s_ if v.is_real and 1 < v < 3)
for aa, c_ in [(-1, 0), (0, 0), (F(1, 2), 2), (F(99, 100), 2), (1, 1), (2, 0)]:
    assert nsol(sp.nsimplify(aa)) == c_
print("exp-10 ok")

# ---------- exp-11 連立の指数・対数方程式 ----------
for (X_, Y_) in [(2, 3), (3, 2)]: assert 2**X_ + 2**Y_ == 12 and 2**(X_ + Y_) == 32
for (X_, Y_) in [(2, 4), (4, 2)]: assert log2(X_) + log2(Y_) == 3 and log2(X_)*log2(Y_) == 2
xs = sqrt(3); ys = 3*sqrt(3)
assert abs(xs**ys - ys**xs) < 1e-9
s = sp.solve(3*sp.log(t) - sp.log(3*t), t); assert s == [sp.sqrt(3)]
print("exp-11 ok")

# ---------- exp-12 半減期・複利・積立 ----------
L2, L3 = 0.3010, 0.4771
need = 30*2/L2
assert 199 < need < 200 and 0.5**(199/30) > 0.01 > 0.5**(200/30)
l108 = 2*L2 + 3*L3 - 2
assert abs(l108 - 0.0333) < 1e-9
assert 9*l108 < L2 < 10*l108 and 1.08**9 < 2 < 1.08**10
assert 14*l108 < L3 < 15*l108 and 1.08**14 < 3 < 1.08**15
Sn = lambda n: 10*sum(1.08**k for k in range(1, n+1))
for n in range(1, 30): assert abs(Sn(n) - 135*(1.08**n - 1)) < 1e-9
assert min(n for n in range(1, 40) if Sn(n) >= 270) == 15
print("exp-12 ok")

# ---------- exp-13 2^m と 3^n ----------
assert 1.58 < log2(3) < 1.59
assert 2**33 < 3**21 < 2**34
cnts = [sum(1 for m in range(0, 80) if 3**nn < 2**m < 3**(nn + 1)) for nn in range(1, 21)]
assert set(cnts) <= {1, 2}
for nn in range(1, 200):
    c_ = sum(1 for m in range(0, 400) if 3**nn < 2**m < 3**(nn + 1)); assert c_ in (1, 2)
assert sum(1 for m in range(0, 80) if 3 < 2**m < 3**21) == 32
assert sum(1 for c_ in cnts if c_ == 2) == 12
print("exp-13 ok")

# ---------- exp-14 2変数の対数関数の最大最小（底3, xy^3=729） ----------
assert 3**6 == 729
Ys = sp.symbols('Y', real=True)
g = (6 - 3*Ys)*Ys
assert sp.expand(g - (-3*(Ys - 1)**2 + 3)) == 0
assert g.subs(Ys, 1) == 3 and g.subs(Ys, 0) == 0 and g.subs(Ys, 2) == 0
h = (6 - 3*Ys - 1)*(Ys + 1)
assert sp.expand(h - (-3*(Ys - sp.Rational(1, 3))**2 + sp.Rational(16, 3))) == 0
assert h.subs(Ys, 0) == 5 and h.subs(Ys, 2) == -3
best, worst = -1e9, 1e9
for i_ in range(6001):
    Y_ = 2*i_/6000
    yy = 3**Y_; xx = 729/yy**3
    assert xx >= 1 - 1e-9 and yy >= 1
    v1 = math.log(xx, 3)*math.log(yy, 3); assert -1e-9 <= v1 <= 3 + 1e-9
    v2 = math.log(xx/3, 3)*math.log(3*yy, 3); best = max(best, v2); worst = min(worst, v2)
assert abs(best - 16/3) < 1e-6 and abs(worst + 3) < 1e-9
assert 27*3**3 == 729 and 243*(3**(1/3))**3 - 729 < 1e-9 and 1*9**3 == 729
assert abs(math.log(243/3, 3)*math.log(3*3**(1/3), 3) - 16/3) < 1e-9
assert abs(math.log(1/3, 3)*math.log(27, 3) + 3) < 1e-9
print("exp-14 ok")

print("seq3: all asserts passed")
