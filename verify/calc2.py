"""calc 第2弾（dif-14..dif-27, itg-07..itg-14）の答えの検証。使い方: python verify/calc2.py"""
from sympy import *
from fractions import Fraction
x, t, a, b, c, k, m, h, s, p, q, y = symbols('x t a b c k m h s p q y', real=True)


def rroots(expr, var=x):
    return sorted(set(real_roots(Poly(expr, var))), key=lambda r: float(r))


def nreal(expr, var=x):
    return len(rroots(expr, var))


def num_max(expr, lo, hi, var=x, n=4000):
    f = lambdify(var, expr)
    lo, hi = float(lo), float(hi)
    return max(f(lo + (hi - lo) * i / n) for i in range(n + 1))


def num_min(expr, lo, hi, var=x, n=4000):
    f = lambdify(var, expr)
    lo, hi = float(lo), float(hi)
    return min(f(lo + (hi - lo) * i / n) for i in range(n + 1))


# ---------- dif-14 4次関数 ----------
f = x**4 - 4*x**3 + 4*x**2
assert factor(diff(f, x)) == 4*x*(x - 1)*(x - 2)
assert f.subs(x, 0) == 0 and f.subs(x, 2) == 0 and f.subs(x, 1) == 1
for kv, n in [(-1, 0), (0, 2), (Rational(1, 2), 4), (1, 3), (2, 2)]:
    assert nreal(f - kv) == n
assert set(solve(f - 1, x)) == {1, 1 - sqrt(2), 1 + sqrt(2)}
def M14(av):
    if av <= 1: return f.subs(x, av)
    if av <= 1 + sqrt(2): return 1
    return f.subs(x, av)
for av in [Rational(1, 2), 1, Rational(3, 2), 2, Rational(12, 5), 3]:
    assert abs(num_max(f, 0, av) - float(M14(av))) < 1e-6
print("dif-14 ok")

# ---------- dif-15 2曲線が接する ----------
f1 = x**3 - x; f2 = x**2 + a
sol = solve([diff(f1, x).subs(x, t) - 2*t, f1.subs(x, t) - f2.subs(x, t)], [t, a], dict=True)
assert {(d[t], d[a]) for d in sol} == {(1, -1), (Rational(-1, 3), Rational(5, 27))}
assert f1.subs(x, Rational(-1, 3)) == Rational(8, 27)
assert factor(f1 - (x**2 - 1)) == (x - 1)**2*(x + 1)
assert factor(f1 - (x**2 + Rational(5, 27))) == factor((x + Rational(1, 3))**2*(x - Rational(5, 3)))
print("dif-15 ok")

# ---------- dif-16 重解 ----------
f = x**3 - 3*a*x + 2
sol = solve([f.subs(x, t), diff(f, x).subs(x, t)], [t, a], dict=True)
assert [(d[t], d[a]) for d in sol] == [(1, 1)]
assert factor(f.subs(a, 1)) == (x - 1)**2*(x + 2)
for av in [-2, 0, Rational(1, 2), Rational(99, 100), 1, Rational(101, 100), 2, 5]:
    exp_n = 1 if av < 1 else (2 if av == 1 else 3)
    assert nreal(f.subs(a, av)) == exp_n
print("dif-16 ok")

# ---------- dif-17 極値の差 ----------
f = x**3 - 3*a*x**2 + 3*b*x
al, be = symbols('al be', real=True)
g = 3*(x - al)*(x - be)
assert expand(integrate(g, (x, al, be)) + (be - al)**3/2) == 0
# beta-alpha = 2 sqrt(a^2-b), diff = 4 (a^2-b)^{3/2}
for av, bv in [(1, 0), (2, 3), (0, -1), (3, 5)]:
    cps = rroots(diff(f.subs({a: av, b: bv}), x))
    F = f.subs({a: av, b: bv})
    d = F.subs(x, cps[0]) - F.subs(x, cps[1])
    assert simplify(d - 4*(av**2 - bv)**Rational(3, 2)) == 0
fb = f.subs(b, a**2 - 1)
assert factor(fb.subs(x, a + 1)) == (a - 2)*(a + 1)**2
for av, bv, mx in [(-1, 0, 4), (2, 3, 4)]:
    F = f.subs({a: av, b: bv})
    cps = rroots(diff(F, x))
    assert F.subs(x, cps[1]) == 0 and F.subs(x, cps[0]) == mx
print("dif-17 ok")

# ---------- dif-18 最大最小から定数決定 ----------
f = a*x**3 - 3*a*x**2 + b
assert [f.subs(x, v) for v in [-1, 0, 2, 4]] == [b - 4*a, b, b - 4*a, 16*a + b]
sols = []
for av, bv in [(1, -6), (-1, 6)]:
    F = f.subs({a: av, b: bv})
    assert abs(num_max(F, -1, 4) - 10) < 1e-6 and abs(num_min(F, -1, 4) + 10) < 1e-6
s1 = solve([16*a + b - 10, b - 4*a + 10], [a, b]); assert s1 == {a: 1, b: -6}
s2 = solve([b - 4*a - 10, 16*a + b + 10], [a, b]); assert s2 == {a: -1, b: 6}
print("dif-18 ok")

# ---------- dif-19 点対称 ----------
f = x**3 - 6*x**2 + 9*x + 1
assert expand(f.subs(x, 2 + h) + f.subs(x, 2 - h) - 6) == 0
assert expand(f.subs(x, 2 + h) - (3 - 3*h + h**3)) == 0
assert f.subs(x, 1) + f.subs(x, 3) == 6 and f.subs(x, 1) == 5 and f.subs(x, 3) == 1
assert diff(f, x).subs(x, 2) == -3
# AB^2 = 4(m+3)(1+m^2) = 32
assert solve(4*(m + 3)*(1 + m**2) - 32, m) == [1] or set(solve(4*(m + 3)*(1 + m**2) - 32, m)) & {1}
assert [r for r in solve(4*(m + 3)*(1 + m**2) - 32, m) if r.is_real] == [1]
pts = rroots(f - (3 + 1*(x - 2)))
assert pts == [2 - sqrt(4), 2, 2 + sqrt(4)] or len(pts) == 3
A = (pts[0], 3 + pts[0] - 2); B = (pts[2], 3 + pts[2] - 2)
assert (A[0] - B[0])**2 + (A[1] - B[1])**2 == 32
print("dif-19 ok")

# ---------- dif-20 2変数の不等式 ----------
assert factor(x**3 - 3*a**2*x + 2*a**3) == (x - a)**2*(x + 2*a)
import random
random.seed(1)
for _ in range(2000):
    X = random.uniform(0, 5); Y = random.uniform(0, 5)
    assert X**3 + 2*Y**3 >= 3*X*Y**2 - 1e-9
    # constraint x^3+2y^3=24 -> xy^2 <= 8
    sc = (24/(X**3 + 2*Y**3))**(1/3) if X + Y > 0 else 0
    assert (sc*X)*(sc*Y)**2 <= 8 + 1e-9
assert 2**3 + 2*2**3 == 24 and 2*2**2 == 8
print("dif-20 ok")

# ---------- dif-21 箱の容積 ----------
V = x*(8 - 2*x)*(5 - 2*x)
assert factor(diff(V, x)) == factor(4*(3*x - 10)*(x - 1))
assert V.subs(x, 1) == 18
assert abs(num_max(V, 0, Rational(5, 2)) - 18) < 1e-6
r = [v for v in solve(V - 14, x) if 0 < v < Rational(5, 2)]
assert set(r) == {Rational(1, 2), 3 - sqrt(2)}
assert expand((2*x - 1)*(x**2 - 6*x + 7) - (2*x**3 - 13*x**2 + 20*x - 7)) == 0
print("dif-21 ok")

# ---------- dif-22 接線と両軸の三角形 ----------
f = (x - 3)**2
tl = diff(f, x).subs(x, t)*(x - t) + f.subs(x, t)
xi = solve(tl, x)[0]; yi = tl.subs(x, 0)
assert simplify(xi - (t + 3)/2) == 0 and expand(yi - (9 - t**2)) == 0
S = (t + 3)**2*(3 - t)/4
assert simplify(xi*yi/2 - S) == 0
assert solve(diff(S, t), t) == [-3, 1] and S.subs(t, 1) == 8 and S.subs(t, 0) == Rational(27, 4)
assert abs(num_max(S, 0, 3, t) - 8) < 1e-6
r = [v for v in solve(S - Rational(27, 4), t) if 0 < v < 3]
assert r == [(-3 + 3*sqrt(5))/2] or simplify(r[0] - (-3 + 3*sqrt(5))/2) == 0
assert len(r) == 1
print("dif-22 ok")

# ---------- dif-23 絶対値の最大値 ----------
g = x**3 - 3*a**2*x
assert factor(2*a**3 + 3*a**2 - 1) == (a + 1)**2*(2*a - 1)
def M23(av):
    if av < Rational(1, 2): return 1 - 3*av**2
    if av < 1: return 2*av**3
    return 3*av**2 - 1
for av in [Rational(1, 10), Rational(1, 3), Rational(1, 2), Rational(2, 3), Rational(9, 10), 1, 2]:
    G = Abs(g.subs(a, av))
    assert abs(num_max(G, 0, 1) - float(M23(av))) < 1e-5
assert M23(Rational(1, 2)) == Rational(1, 4)
vals = [float(M23(Rational(i, 1000))) for i in range(1, 3000)]
assert abs(min(vals) - 0.25) < 1e-12
print("dif-23 ok")

# ---------- dif-24 極値をとる x が区間に入る ----------
f = x**3 - a*x**2 + a*x
def cps_in(av):
    rs = rroots(diff(f.subs(a, av), x))
    if len(rs) < 2: return None
    return sum(1 for r in rs if 0 < r < 2)
for av in [Rational(31, 10), Rational(7, 2), Rational(39, 10)]:
    assert cps_in(av) == 2
for av in [-5, -1, Rational(-1, 10), 0, 1, 3, 4, Rational(41, 10), 10, Rational(7, 2)]:
    r = cps_in(av)
    both = (r == 2); one = (r == 1)
    assert both == (3 < av < 4)
    assert one == (av < 0 or av >= 4)
print("dif-24 ok")

# ---------- dif-25 解の存在範囲（回転する直線） ----------
f = x**3 - 3*a*x + a
assert factor(f.subs(a, Rational(1, 4))) == factor((x - Rational(1, 2))**2*(x + 1))
def cnt01(av):
    return sum(1 for r in rroots(f.subs(a, av)) if 0 < r < 1)
for av in [-3, -1, Rational(-1, 100), 0, Rational(1, 10), Rational(1, 4), Rational(3, 10), Rational(2, 5),
           Rational(1, 2), Rational(6, 10), 1, 5]:
    n = cnt01(av)
    assert (n >= 1) == (av < 0 or av >= Rational(1, 4))
    assert (n == 2) == (Rational(1, 4) < av < Rational(1, 2))
print("dif-25 ok")

# ---------- dif-26 交点の x 座標の和 ----------
f = x**3 - 6*x**2 + 9*x
assert f.subs(x, 1) == 4
assert factor(f - 4 - m*(x - 1)) == factor((x - 1)*(x**2 - 5*x + 4 - m))
for mv in [Rational(-9, 4), -2, -1, 0, 1, 3]:
    n = nreal(f - 4 - mv*(x - 1))
    assert (n == 3) == (mv > Rational(-9, 4) and mv != 0)
rs = rroots(f - 4 + 2*(x - 1))
assert rs == [1, 2, 3]
assert Rational(1 + 3, 2) == 2
print("dif-26 ok")

# ---------- dif-27 合成関数 ----------
f = x**3 - 3*x
def comp_count(kv):
    return nreal(expand(f.subs(x, f)) - kv)
# 数値でも確認
def comp_count_num(kv):
    us = [complex(u).real for u in Poly(f - kv, x).nroots() if abs(complex(u).imag) < 1e-9]
    xs = []
    for u in us:
        for r in Poly(f - Float(u, 30), x).nroots(n=30):
            r = complex(r)
            if abs(r.imag) < 1e-7 and all(abs(r.real - z) > 1e-6 for z in xs):
                xs.append(r.real)
    return len(xs)
assert comp_count(0) == 9
for kv, n in [(-3, 1), (-2, 5), (Rational(-3, 2), 9), (0, 9), (1, 9), (2, 5), (3, 1), (10, 1)]:
    assert comp_count(kv) == n, (kv, comp_count(kv))
for kv in [Rational(1, 2), Rational(19, 10)]:
    assert comp_count_num(float(kv)) == 9
print("dif-27 ok")

# ---------- itg-07 放物線と2接線 ----------
ts = solve(-3 - (2*t*1 - t**2), t)
assert sorted(ts) == [-1, 3]
assert integrate(x**2 - (-2*x - 1), (x, -1, 1)) + integrate(x**2 - (6*x - 9), (x, 1, 3)) == Rational(16, 3)
# 一般: P(p,q) -> (2/3)(p^2-q)^{3/2}
for pv, qv in [(1, -3), (0, -1), (2, 1)]:
    tt = sorted(solve(qv - (2*t*pv - t**2), t))
    al_, be_ = tt
    A = integrate(x**2 - (2*al_*x - al_**2), (x, al_, pv)) + integrate(x**2 - (2*be_*x - be_**2), (x, pv, be_))
    assert simplify(A - Rational(2, 3)*(pv**2 - qv)**Rational(3, 2)) == 0
assert expand(p**2 - (2*p - 5) - ((p - 1)**2 + 4)) == 0
print("itg-07 ok")

# ---------- itg-08 定積分の最小 ----------
I = integrate((x - a)**2, (x, 0, 2))
assert expand(I - (2*a**2 - 4*a + Rational(8, 3))) == 0 and I.subs(a, 1) == Rational(2, 3)
J = integrate((x**2 - a*x)**2, (x, 0, 1))
assert expand(J - (a**2/3 - a/2 + Rational(1, 5))) == 0
assert J.subs(a, Rational(3, 4)) == Rational(1, 80) and solve(diff(J, a), a) == [Rational(3, 4)]
K = integrate((x**2 - a*x - b)**2, (x, 0, 1))
assert expand(K - (a**2/3 + a*b + b**2 - a/2 - 2*b/3 + Rational(1, 5))) == 0
sol = solve([diff(K, a), diff(K, b)], [a, b])
assert sol == {a: 1, b: Rational(-1, 6)} and K.subs(sol) == Rational(1, 180)
# K = (b + a/2 - 1/3)^2 + (1/12)(a-1)^2 + 1/180
assert expand(K - ((b + a/2 - Rational(1, 3))**2 + (a - 1)**2/12 + Rational(1, 180))) == 0
print("itg-08 ok")

# ---------- itg-09 絶対値つき関数と直線 ----------
S1 = integrate((2*x - x**2) - x, (x, 0, 1))
S2 = integrate(x - (2*x - x**2), (x, 1, 2)) + integrate(x - (x**2 - 2*x), (x, 2, 3))
assert S1 == Rational(1, 6) and S2 == 2
assert integrate(x - (2*x - x**2), (x, 1, 2)) == Rational(5, 6) and integrate(x - (x**2 - 2*x), (x, 2, 3)) == Rational(7, 6)
# 数値チェック
F = lambda X: abs(X*X - 2*X) - X
N = 200000
num = sum(abs(F(3*(i + 0.5)/N)) for i in range(N))*3/N
assert abs(num - (Rational(1, 6) + 2)) < 1e-6
print("itg-09 ok")

# ---------- itg-10 面積の2等分 ----------
f = -x**2 + 4*x
assert integrate(f, (x, 0, 4)) == Rational(32, 3)
mv = 4 - 2*cbrt(4)
assert simplify(integrate(f - mv*x, (x, 0, 4 - mv)) - Rational(16, 3)) == 0
kv = 4 - 2*cbrt(2)
r1 = 2 - sqrt(4 - kv); r2 = 2 + sqrt(4 - kv)
assert abs(float(integrate(f - kv, (x, r1, r2))) - 16/3) < 1e-9
assert simplify((2*cbrt(2))**Rational(3, 2) - 4) == 0
print("itg-10 ok")

# ---------- itg-11 放物線と折れ線 ----------
def area11(cv):
    r = 1 + sqrt(1 + cv)
    return 2*integrate(2*x + cv - x**2, (x, 0, r))
assert area11(3) == 18 and area11(0) == Rational(8, 3)
Sform = 2*(1 + s)**2*(2*s - 1)/3
for sv in [1, 2, 3, Rational(3, 2)]:
    assert simplify(area11(sv**2 - 1) - Sform.subs(s, sv)) == 0
assert solve(Sform - Rational(160, 3), s) == [3] or [v for v in solve(Sform - Rational(160, 3), s) if v.is_real] == [3]
assert 3**2 - 1 == 8
assert all(diff(Sform, s).subs(s, sv) > 0 for sv in [1, 2, 5])
print("itg-11 ok")

# ---------- itg-12 3次関数と直線の面積が等しい ----------
f = x**3 - 3*x
assert f.subs(x, 2) == 2
assert factor(f - (m*(x - 2) + 2)) == factor((x - 2)*(x**2 + 2*x + 1 - m))
al, be, ga = symbols('al be ga', real=True)
lhs = integrate((x - al)*(x - be)*(x - ga), (x, al, ga))
assert factor(lhs - (ga - al)**3*(2*be - al - ga)/12) == 0
assert integrate(f - x, (x, -2, 0)) == 4 and integrate(x - f, (x, 0, 2)) == 4
for mv in [Rational(1, 2), 1, 4, 16]:
    rs = rroots(f - (mv*(x - 2) + 2))
    A1 = abs(integrate(f - (mv*(x - 2) + 2), (x, rs[0], rs[1])))
    A2 = abs(integrate(f - (mv*(x - 2) + 2), (x, rs[1], rs[2])))
    assert (simplify(A1 - A2) == 0) == (mv == 1)
print("itg-12 ok")

# ---------- itg-13 関数方程式 ----------
A = symbols('A')
assert solve(A - (Rational(1, 3) + k*A), A) == [1/(3*(1 - k))] or simplify(solve(A - (Rational(1, 3) + k*A), A)[0] - 1/(3 - 3*k)) == 0
fk = x**2 + Rational(1, 6)  # k=1/3 の例: A=1/2, f=x^2+1/6
assert simplify(fk - (x**2 + Rational(1, 3)*integrate(fk, (x, 0, 1)))) == 0
g = x**2 - 5*x - Rational(17, 6)
assert expand(g - (x**2 + integrate((x + t)*g.subs(x, t), (t, 0, 1)))) == 0
assert factor(x**3 - 3*x + 2) == (x - 1)**2*(x + 2)
hh = 3*x**2 - 3
for av in [1, -2]:
    assert expand(integrate(hh.subs(x, t), (t, av, x)) - (x**3 - 3*x + 2)) == 0
print("itg-13 ok")

# ---------- itg-14 面積と数列 ----------
def piece(kk):
    return integrate((kk**2 + (kk + 1)**2)*x - kk**2*(kk + 1)**2 - x**2, (x, kk**2, (kk + 1)**2))
for kk in range(0, 8):
    assert piece(kk) == Rational((2*kk + 1)**3, 6)
# 弦 P_kP_{k+1}: y = (k^2+(k+1)^2) x - k^2 (k+1)^2 を確認
kk = symbols('kk')
line = ((kk + 1)**4 - kk**4)/((kk + 1)**2 - kk**2)
assert cancel(line - (kk**2 + (kk + 1)**2)) == 0
n = symbols('n', integer=True, positive=True)
assert expand(summation((2*kk + 1)**3, (kk, 0, n - 1)) - n**2*(2*n**2 - 1)) == 0
U = lambda nn: Fraction(nn**2*(2*nn**2 - 1), 6)
assert U(7) < 1000 < U(8)
assert U(7) == Fraction(4753, 6) and U(8) == Fraction(8128, 6)
print("itg-14 ok")

print("calc2: all asserts passed")
