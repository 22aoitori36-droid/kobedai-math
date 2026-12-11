# verification for group geo (第2弾): fig-12..21, vec-10..19, qdr-07..12
import math, random
from fractions import Fraction as F
import sympy as sp

random.seed(2)
x, y, t, a, b, c, k, m, s, p = sp.symbols('x y t a b c k m s p', real=True)
def close(u, v, e=1e-7): return abs(float(u) - float(v)) < e
def mc_area(ind, x0, x1, y0, y1, n=400):
    # midpoint-grid area estimate
    hx, hy = (x1 - x0) / n, (y1 - y0) / n; cnt = 0
    for i in range(n):
        X = x0 + (i + .5) * hx
        for j in range(n):
            if ind(X, y0 + (j + .5) * hy): cnt += 1
    return cnt * hx * hy

# ---------------- fig-12 定点を通る直線群 ----------------
L = (k + 1) * x + y - k - 3
assert sp.expand(L.subs({x: 1, y: 2})) == 0
d2 = (k + 3)**2 / ((k + 1)**2 + 1)
crit = sp.solve(sp.diff(d2, k), k)
assert sp.Rational(-1, 2) in crit and sp.simplify(d2.subs(k, sp.Rational(-1, 2)) - 5) == 0
for kv in [i / 10 for i in range(-100, 101)]:
    assert float(d2.subs(k, kv)) <= 5 + 1e-12
fP, fQ = L.subs({x: 4, y: 0}), L.subs({x: -1, y: 0})
for kv in [F(i, 12) for i in range(-60, 60)]:
    ok = (3 * kv + 1) * (-2 * kv - 4) <= 0
    assert ok == (kv <= -2 or kv >= F(-1, 3))
assert sp.expand(fP - (3 * k + 1)) == 0 and sp.expand(fQ - (-2 * k - 4)) == 0

# ---------------- fig-13 領域の面積（積分なし） ----------------
seg = 4 * sp.pi / 3 - sp.sqrt(3)
A1 = mc_area(lambda X, Y: X * X + Y * Y <= 4 and Y >= 1, -2, 2, 1, 2)
assert abs(A1 - float(seg)) < 2e-3
A2 = mc_area(lambda X, Y: X * X + Y * Y <= 4 and X * X + (Y - 2)**2 <= 4, -2, 2, 0, 2)
assert abs(A2 - float(2 * seg)) < 4e-3
A3 = mc_area(lambda X, Y: (X * X + Y * Y - 4) * (X * X + Y * Y - 4 * Y) <= 0, -2, 2, -2, 4, 600)
assert abs(A3 - float(8 * sp.pi / 3 + 4 * sp.sqrt(3))) < 1e-2
assert sp.simplify(2 * (4 * sp.pi - 2 * seg) - (8 * sp.pi / 3 + 4 * sp.sqrt(3))) == 0

# ---------------- fig-14 円と放物線の共有点の個数 ----------------
def npts14n(av):
    # count via y-roots: y>0 ->2, y=0 ->1
    ys = sp.Poly(y**2 - (2 * av - 1) * y + av**2 - 1, y).all_roots()
    cnt = 0
    for r in set(ys):
        if r.is_real:
            if r > 0: cnt += 2
            elif r == 0: cnt += 1
    return cnt
def expect14(av):
    if av < -1: return 0
    if av == -1: return 1
    if av < 1: return 2
    if av == 1: return 3
    if av < F(5, 4): return 4
    if av == F(5, 4): return 2
    return 0
for av in [F(i, 16) for i in range(-48, 48)]:
    assert npts14n(sp.Rational(av.numerator, av.denominator)) == expect14(av), av
sol = sp.solve([x**2 + (y - 1)**2 - 1, y - x**2], [x, y])
assert set(sol) == {(0, 0), (-1, 1), (1, 1)}

# ---------------- fig-15 2直線の交点の軌跡 ----------------
Px = (3 - m**2) / (1 + m**2); Py = 4 * m / (1 + m**2)
assert sp.simplify(Py - m * (Px + 1)) == 0 and sp.simplify(Px + m * Py - 3) == 0
assert sp.simplify((Px - 1)**2 + Py**2 - 4) == 0
# (-1,0) never attained; (3,0) at m=0
assert Px.subs(m, 0) == 3 and Py.subs(m, 0) == 0
assert sp.solve(sp.Eq(Px, -1), m) == []
# every other circle point attained: m = y/(x+1)
for _ in range(50):
    th = random.uniform(-math.pi + 1e-3, math.pi - 1e-3)
    X, Y = 1 + 2 * math.cos(th), 2 * math.sin(th); mv = Y / (X + 1)
    assert close(Px.subs(m, mv), X, 1e-9) and close(Py.subs(m, mv), Y, 1e-9)
# m>=1: x from 1 down to -1 (excl), quarter arc length pi
assert Px.subs(m, 1) == 1 and Py.subs(m, 1) == 2
assert sp.limit(Px, m, sp.oo) == -1
assert all(sp.diff(Px, m).subs(m, v) < 0 for v in [1, 2, 5, 50])
assert close(2 * (math.pi / 2), math.pi)

# ---------------- fig-16 円の中心の軌跡 ----------------
r2 = a**2 + (a + 1)**2 - (3 * a**2 - 1)
assert sp.expand(r2 - (-a**2 + 2 * a + 2)) == 0
assert set(sp.solve(r2, a)) == {1 - sp.sqrt(3), 1 + sp.sqrt(3)}
# meets x-axis: (a+1)^2 <= r2  <=> 2a^2<=1
assert sp.expand(r2 - (a + 1)**2 - (1 - 2 * a**2)) == 0
for av in [i / 100 for i in range(-80, 280)]:
    exists = -av**2 + 2 * av + 2 > 0
    if exists:
        disc = (2 * av)**2 - 4 * (3 * av**2 - 1)
        assert (disc >= -1e-12) == (abs(av) <= math.sqrt(2) / 2 + 1e-12)
assert 1 - math.sqrt(3) < -math.sqrt(2) / 2

# ---------------- fig-17 領域と x^2+y^2, y/x ----------------
V = [(sp.Rational(3, 5), sp.Rational(11, 5)), (sp.Integer(5), sp.Integer(0)), (sp.Rational(4, 3), sp.Rational(11, 3))]
assert V[0][0] + 2 * V[0][1] == 5 and V[0][1] == 2 * V[0][0] + 1
assert V[1][0] + 2 * V[1][1] == 5 and V[1][0] + V[1][1] == 5
assert V[2][1] == 2 * V[2][0] + 1 and V[2][0] + V[2][1] == 5
inD = lambda X, Y: X + 2 * Y >= 5 - 1e-12 and Y <= 2 * X + 1 + 1e-12 and X + Y <= 5 + 1e-12
rq, r2s = [], []
for i in range(0, 601):
    for j in range(0, 601):
        X, Y = 5 * i / 600, -0.5 + 5 * j / 600
        if inD(X, Y): rq.append(Y / X); r2s.append(X * X + Y * Y)
assert close(max(rq), 11 / 3, 1e-2) and close(min(rq), 0, 1e-2)
assert close(max(r2s), 25, 1e-2) and close(min(r2s), 5, 2e-2)
assert inD(1, 2)
assert [Y / X for X, Y in V] == [sp.Rational(11, 3), 0, sp.Rational(11, 4)]
assert [X**2 + Y**2 for X, Y in V] == [sp.Rational(26, 5), 25, sp.Rational(137, 9)]

# ---------------- fig-18 外心・垂心 ----------------
A_, B_, C_ = sp.Matrix([0, 4]), sp.Matrix([-2, 0]), sp.Matrix([6, 0])
O_ = sp.Matrix([2, sp.Rational(1, 2)])
assert (O_ - A_).norm()**2 == (O_ - B_).norm()**2 == (O_ - C_).norm()**2 == sp.Rational(65, 4)
H_ = sp.Matrix([0, 3])
assert (H_ - A_).dot(C_ - B_) == 0 and (H_ - B_).dot(C_ - A_) == 0 and (H_ - C_).dot(B_ - A_) == 0
G_ = (A_ + B_ + C_) / 3
assert G_ == sp.Matrix([sp.Rational(4, 3), sp.Rational(4, 3)])
assert H_ - G_ == 2 * (G_ - O_)
assert (A_ - H_).norm() == 2 * O_[1]  # AH = 2*(dist O to BC)

# ---------------- fig-19 円に接する直線の傾き ----------------
cond = (3 * m - 2)**2 - (m**2 + 1)
assert set(sp.solve(cond, m)) == {(3 - sp.sqrt(3)) / 4, (3 + sp.sqrt(3)) / 4}
m1, m2 = (3 + sp.sqrt(3)) / 4, (3 - sp.sqrt(3)) / 4
assert sp.simplify((m1 - m2) / (1 + m1 * m2) - 4 * sp.sqrt(3) / 11) == 0
assert set(sp.solve(2 * (3 * m - 2)**2 - (m**2 + 1), m)) == {1, sp.Rational(7, 17)}
for mv in [1, sp.Rational(7, 17)]:
    assert m2 < mv < m1
    xs = sp.solve((x - 3)**2 + (mv * x - 2)**2 - 1, x)
    P1, P2 = [sp.Matrix([xx, mv * xx]) - sp.Matrix([3, 2]) for xx in xs]
    assert sp.simplify(P1.dot(P2)) == 0  # 90 deg -> area 1/2
for _ in range(200):
    mv = random.uniform(float(m2), float(m1)); d2v = (3 * mv - 2)**2 / (mv * mv + 1)
    assert 0.5 * math.sqrt(max(0, 1 - d2v)) * math.sqrt(d2v) * 2 <= 0.5 + 1e-12

# ---------------- fig-20 格子点 ----------------
def N20(n): return sum(1 for X in range(-1, n + 2) for Y in range(-1, n * n + 2) if X * X <= Y <= n * X)
for n in range(1, 40):
    assert N20(n) * 6 == (n + 1) * (n * n - n + 6), n
assert N20(4) == 15
nn = sp.symbols('n', positive=True)
assert sp.simplify((nn + 1) * (nn**2 - nn + 6) / 6 - nn**3 / 6 - (5 * nn + 6) / 6) == 0
assert sp.integrate(nn * x - x**2, (x, 0, nn)) == nn**3 / 6
assert [n for n in range(1, 200) if F((n + 1) * (n * n - n + 6), 6) >= 2 * F(n**3, 6)] == [1, 2]

# ---------------- fig-21 距離の2乗和が一定 ----------------
SS = (x**2 + y**2) + ((x - 6)**2 + y**2) + (x**2 + (y - 3)**2)
assert sp.expand(SS - (3 * ((x - 2)**2 + (y - 1)**2) + 30)) == 0
def meets_seg(P, Q, r):
    G = (2, 1); px, py = Q[0] - P[0], Q[1] - P[1]
    tt = max(0, min(1, ((G[0] - P[0]) * px + (G[1] - P[1]) * py) / (px * px + py * py)))
    dmin = math.hypot(P[0] + tt * px - G[0], P[1] + tt * py - G[1])
    dmax = max(math.hypot(P[0] - G[0], P[1] - G[1]), math.hypot(Q[0] - G[0], Q[1] - G[1]))
    return dmin - 1e-12 <= r <= dmax + 1e-12
for kv in [i / 4 for i in range(120, 280)]:
    r = math.sqrt((kv - 30) / 3)
    allm = all(meets_seg(P, Q, r) for P, Q in [((0, 0), (6, 0)), ((0, 0), (0, 3)), ((6, 0), (0, 3))])
    assert allm == (42 <= kv <= 54), kv

# ---------------- vec-10 三角形の成立・鈍角 ----------------
for xv in [F(i, 20) for i in range(1, 120)]:
    tri = xv + (xv + 1) > xv + 2
    assert tri == (xv > 1)
    if tri:
        obt = xv**2 + (xv + 1)**2 < (xv + 2)**2
        assert obt == (xv < 3)
xv = sp.Rational(3, 2)
assert sp.Rational(xv**2 + (xv + 1)**2 - (xv + 2)**2) / (2 * xv * (xv + 1)) == sp.Rational(-1, 2)
assert sp.Rational(1, 2) * xv * (xv + 1) * sp.sqrt(3) / 2 == 15 * sp.sqrt(3) / 16

# ---------------- vec-11 正六角形 ----------------
w = sp.Rational(1, 2) + sp.I * sp.sqrt(3) / 2
pts = [sp.expand(sum(w**j for j in range(i))) for i in range(6)]  # A,B,C,D,E,F with side 1
A6, B6, C6, D6, E6, F6 = pts
av, bv = B6 - A6, F6 - A6
def eqc(u, v): return sp.simplify(sp.expand_complex(u - v)) == 0
assert eqc(C6 - A6, 2 * av + bv) and eqc(D6 - A6, 2 * av + 2 * bv) and eqc(E6 - A6, av + 2 * bv)
dot = lambda u, v: sp.simplify(sp.re(u) * sp.re(v) + sp.im(u) * sp.im(v))
assert dot(av, bv) == sp.Rational(-1, 2)
assert sp.simplify(sp.Abs(C6 - A6) - sp.sqrt(3)) == 0
assert dot(C6 - A6, E6 - A6) == sp.Rational(3, 2)
P6 = (av + bv) / 2  # BF ∩ AD
assert eqc(P6, sp.Rational(1, 4) * (D6 - A6)) and eqc(P6, av + sp.Rational(1, 2) * (bv - av))

# ---------------- vec-12 円に内接する四角形 ----------------
AB, BC, CD, DA = 3, 5, 3, 8
cB = sp.Rational(AB**2 + BC**2 - CD**2 - DA**2, 2 * (AB * BC + CD * DA))
assert cB == sp.Rational(-1, 2)
AC2 = AB**2 + BC**2 - 2 * AB * BC * cB; assert AC2 == 49 and CD**2 + DA**2 + 2 * CD * DA * cB == 49
cA = sp.Rational(AB**2 + DA**2 - BC**2 - CD**2, 2 * (AB * DA + BC * CD)); assert cA == sp.Rational(1, 2)
assert AB**2 + DA**2 - 2 * AB * DA * cA == 49
area = sp.Rational(1, 2) * (AB * BC + CD * DA) * sp.sqrt(3) / 2; assert area == 39 * sp.sqrt(3) / 4
assert sp.simplify(area - (sp.Rational(1, 2) * 15 * sp.sqrt(3) / 2 + sp.Rational(1, 2) * 24 * sp.sqrt(3) / 2)) == 0
assert sp.simplify(7 / (2 * sp.sqrt(3) / 2) - 7 * sp.sqrt(3) / 3) == 0
# coordinates on circle for AP:PC
R = 7 / sp.sqrt(3)
def chord_angle(L): return 2 * sp.asin(sp.Rational(L) / (2 * R))
angs = [0]
for L in [AB, BC, CD]: angs.append(angs[-1] + chord_angle(L))
assert close(2 * math.pi - angs[-1], 2 * math.pi - float(chord_angle(DA)), 1e-9)
Pt = [sp.Matrix([R * sp.cos(th), R * sp.sin(th)]) for th in angs]
Aq, Bq, Cq, Dq = [sp.Matrix([float(v) for v in P_]) for P_ in Pt]
uu, vv = sp.symbols('uu vv')
so = sp.solve(list(Aq + uu * (Cq - Aq) - (Bq + vv * (Dq - Bq))), [uu, vv])
assert close(so[uu], 8 / 13, 1e-9) and close((Dq - Bq).norm(), 7, 1e-9) and close((Dq - Aq).norm(), 8, 1e-9)

# ---------------- vec-13 cos3θ=cos2θ ----------------
cc = sp.symbols('cc')
assert sp.simplify(sp.cos(3 * t) - (4 * sp.cos(t)**3 - 3 * sp.cos(t))) == 0
assert sp.factor(4 * cc**3 - 2 * cc**2 - 3 * cc + 1) == (cc - 1) * (4 * cc**2 + 2 * cc - 1)
sols = sorted(float(v) for v in sp.solveset(sp.cos(3 * t) - sp.cos(2 * t), t, sp.Interval.Ropen(0, 2 * sp.pi)))
assert all(close(u, v, 1e-9) for u, v in zip(sols, [2 * j * math.pi / 5 for j in range(5)])) and len(sols) == 5
assert sp.simplify(sp.cos(2 * sp.pi / 5) - (sp.sqrt(5) - 1) / 4) == 0
assert sp.simplify(sp.cos(sp.pi / 5) - (1 + sp.sqrt(5)) / 4) == 0

# ---------------- vec-14 三角方程式の解の個数 ----------------
def cnt14(av):
    ss = sp.Poly(-2 * s**2 - 2 * s + 1 - av, s).all_roots(); n = 0
    for r in set(ss):
        if r.is_real and -1 <= r <= 1: n += 1 if abs(r) == 1 else 2
    return n
def exp14(av):
    if av > F(3, 2) or av < -3: return 0
    if av == F(3, 2): return 2
    if av > 1: return 4
    if av == 1: return 3
    if av > -3: return 2
    return 1
for av in [F(i, 16) for i in range(-64, 40)]:
    assert cnt14(sp.Rational(av.numerator, av.denominator)) == exp14(av), av
sol14 = sorted(float(v) for v in sp.solveset(sp.cos(2 * t) - 2 * sp.sin(t) - 1, t, sp.Interval.Ropen(0, 2 * sp.pi)))
assert all(close(u, v) for u, v in zip(sol14, [0, math.pi, 3 * math.pi / 2])) and len(sol14) == 3
for _ in range(200):  # numerical count check
    av = random.uniform(-3.5, 2)
    if min(abs(av - q) for q in [1.5, 1, -3]) < 1e-3: continue
    N = 20000; vals = [math.cos(2 * (2 * math.pi * i / N)) - 2 * math.sin(2 * math.pi * i / N) - av for i in range(N + 1)]
    ch = sum(1 for i in range(N) if vals[i] == 0 or vals[i] * vals[i + 1] < 0)
    assert ch == exp14(F(av)), av

# ---------------- vec-15 sin^2+2a cos の最大 ----------------
def M15(av):
    return max(1 - cv**2 + 2 * av * cv for cv in [-.5 + 1.5 * i / 3000 for i in range(3001)])
def M15f(av):
    if av <= -.5: return .75 - av
    if av < 1: return av * av + 1
    return 2 * av
for av in [i / 20 for i in range(-60, 60)]:
    assert abs(M15(av) - M15f(av)) < 1e-6
f15 = lambda cv: 1 - cv**2 + cv
assert close(max(f15(cv) for cv in [-.5 + 1.5 * i / 3000 for i in range(3001)]), 1.25)
assert close(min(f15(cv) for cv in [-.5 + 1.5 * i / 3000 for i in range(3001)]), .25)
assert close(M15f(-1.25), 2) and close(M15f(1), 2)
for av in [i / 100 for i in range(-300, 300)]:
    if abs(M15f(av) - 2) < 1e-12: assert av in (-1.25, 1.0)

# ---------------- vec-16 終点の存在範囲 ----------------
aa, bb, ab = sp.Integer(4), sp.Integer(9), sp.Integer(3)  # |a|^2,|b|^2,a.b
sin60 = sp.sqrt(3) / 2
assert sp.Rational(1, 2) * 2 * 3 * sin60 == 3 * sp.sqrt(3) / 2
S_par = 2 * 3 * sin60  # |a x b|
# area via (s,t) jacobian: area = |a x b| * area in st-plane
st_area = F(1, 2) * 2 * 1 - F(1, 2) * 1 * F(1, 2)  # s+2t<=2 tri minus s+2t<=1 tri
assert sp.simplify(S_par * sp.Rational(st_area.numerator, st_area.denominator) - 9 * sp.sqrt(3) / 4) == 0
lam = sp.symbols('lam')
fq = aa + 2 * lam * (ab / 2 - aa) + lam**2 * (bb / 4 - ab + aa)
assert sp.solve(sp.diff(fq, lam), lam) == [sp.Rational(10, 13)]
assert sp.nsimplify(fq.subs(lam, sp.Rational(10, 13))) == sp.Rational(27, 13)
# brute: min |OP|^2 over region numerically
best = 1e9
for i in range(301):
    for j in range(301):
        sv_, tv_ = 2 * i / 300, 1 * j / 300
        if 1 <= sv_ + 2 * tv_ <= 2:
            best = min(best, sv_ * sv_ * aa + 2 * sv_ * tv_ * ab + tv_ * tv_ * bb)
assert abs(best - 27 / 13) < 1e-2
assert sp.simplify(sp.sqrt(sp.Rational(27, 13)) - 3 * sp.sqrt(39) / 13) == 0

# ---------------- vec-17 円周上の点と内積 ----------------
# |a|=3,|b|=5, a.b=-9
assert 9 + 25 + 2 * (-9) == 16  # |a+b|^2
assert 9 + 25 - 2 * (-9) == 52  # |AB|^2
cosab = -9 / 15
A7 = (3.0, 0.0); B7 = (5 * cosab, 5 * math.sqrt(1 - cosab**2))
vals = []
for i in range(20000):
    th = 2 * math.pi * i / 20000; P7 = (math.cos(th), math.sin(th))
    v = (A7[0] - P7[0]) * (B7[0] - P7[0]) + (A7[1] - P7[1]) * (B7[1] - P7[1])
    Mx, My = (A7[0] + B7[0]) / 2, (A7[1] + B7[1]) / 2
    assert close(v, (Mx - P7[0])**2 + (My - P7[1])**2 - 13, 1e-9)
    vals.append(v)
assert close(max(vals), -4, 1e-6) and close(min(vals), -12, 1e-6)

# ---------------- vec-18 平行四辺形 ----------------
k1, t1 = sp.symbols('k1 t1')
so = sp.solve([k1 / 2 - (1 - t1), k1 - t1], [k1, t1]); assert so == {k1: sp.Rational(2, 3), t1: sp.Rational(2, 3)}
so = sp.solve([k1 - (1 - t1), k1 / 3 - t1], [k1, t1]); assert so == {k1: sp.Rational(3, 4), t1: sp.Rational(1, 4)}
assert sp.Rational(2, 3) - sp.Rational(1, 4) == sp.Rational(5, 12)
assert sp.Rational(5, 12) / 2 == sp.Rational(5, 24)
# |b|=4,|d|=3, AE ⊥ BD
bd = sp.symbols('bd')
assert sp.solve((9 - bd / 2 - 16 / sp.Integer(2)), bd) == [2]
cosA = sp.Rational(2, 12); assert cosA == sp.Rational(1, 6)
Spar = 12 * sp.sqrt(1 - cosA**2); assert sp.simplify(Spar - 2 * sp.sqrt(35)) == 0
assert sp.simplify(Spar * sp.Rational(5, 24) - 5 * sp.sqrt(35) / 12) == 0
# coordinate check
Bv = sp.Matrix([4, 0]); Dv = sp.Matrix([3 * cosA, 3 * sp.sqrt(1 - cosA**2)])
Ev = Dv + Bv / 2; assert sp.simplify(Ev.dot(Dv - Bv)) == 0
Pp = sp.Rational(1, 3) * Bv + sp.Rational(2, 3) * Dv; Qp = sp.Rational(3, 4) * Bv + sp.Rational(1, 4) * Dv
assert sp.simplify(Pp[0] * Ev[1] - Pp[1] * Ev[0]) == 0
Fv = Bv + Dv / 3; assert sp.simplify(Qp[0] * Fv[1] - Qp[1] * Fv[0]) == 0
assert sp.simplify(abs(Pp[0] * Qp[1] - Pp[1] * Qp[0]) / 2 - 5 * sp.sqrt(35) / 12) == 0

# ---------------- vec-19 ベクトル方程式と円 ----------------
a19 = sp.Matrix([2, 0]); b19 = sp.Matrix([sp.Rational(3, 2), 3 * sp.sqrt(3) / 2])
assert a19.dot(b19) == 3 and b19.norm() == 3
cen = a19 / 4 + b19 / 2
rad2 = ((b19 - a19 / 2).norm() / 2)**2
assert sp.simplify(rad2 - sp.Rational(7, 4)) == 0 and sp.simplify(cen.norm()**2 - sp.Rational(13, 4)) == 0
for _ in range(50):
    th = random.uniform(0, 2 * math.pi)
    P19 = cen + sp.sqrt(rad2) * sp.Matrix([math.cos(th), math.sin(th)])
    assert abs(float((2 * P19 - a19).dot(P19 - b19))) < 1e-9
assert set(sp.solve((2 * k - 1) * (4 * k - 3), k)) == {sp.Rational(1, 2), sp.Rational(3, 4)}
assert set(sp.solve(((2 * k * b19 - a19).dot(k * b19 - b19)), k)) == {1, sp.Rational(1, 6)}
assert set(sp.solve(((2 * k * a19 - a19).dot(k * a19 - b19)), k)) == {sp.Rational(1, 2), sp.Rational(3, 4)}
OQ, OR = sp.Rational(3, 4) * 2, sp.Rational(1, 6) * 3
assert sp.Rational(1, 2) * OQ * OR * sp.sqrt(3) / 2 == 3 * sp.sqrt(3) / 16
assert 1 * OQ == 3 * OR == sp.Rational(3, 2) == cen.norm()**2 - rad2

# ---------------- qdr-07 2次関数の決定 ----------------
assert sp.expand(2 * (x - 2)**2 - 3).subs(x, 0) == 5
so = sp.solve([a - b + c - 6, a + b + c, 4 * a + 2 * b + c - 3], [a, b, c]); assert so == {a: 2, b: -3, c: 1}
so = sp.solve([b**2 - 4 * c - 16, c - b**2 / 4 - (2 * (-b / 2) - 3)], [b, c], dict=True)
assert so == [{b: 1, c: sp.Rational(-15, 4)}]
r = sp.solve(x**2 + x - sp.Rational(15, 4), x); assert abs(r[0] - r[1]) == 4

# ---------------- qdr-08 共通解 ----------------
so = sp.solve([x**2 + a * x + 2, x**2 + 2 * x + a], [x, a], dict=True)
real = [d for d in so if d[x].is_real and d[a].is_real]
assert real == [{x: 1, a: -3}]
def distinct_roots(av):
    rs = set()
    for poly in [x**2 + av * x + 2, x**2 + 2 * x + av]:
        for r in sp.solve(poly, x):
            if r.is_real: rs.add(sp.simplify(r))
    return len(set(sp.N(r_, 40) for r_ in rs))
assert distinct_roots(-3) == 3 and distinct_roots(-2 * sp.sqrt(2)) == 3
for av in [F(i, 8) for i in range(-60, 40)]:
    av_ = sp.Rational(av.numerator, av.denominator)
    if av != -3: assert distinct_roots(av_) != 3, av
# at least one real
for av in [F(i, 8) for i in range(-40, 40)]:
    one = av**2 >= 8 or 4 - 4 * av >= 0
    assert one == (av <= 1 or av >= 2 * math.sqrt(2))

# ---------------- qdr-09 整数解の個数 ----------------
def ints9(av, extra=False):
    lo, hi = sorted([2, av]); res = []
    for X in range(-50, 50):
        if (X - 2) * (X - av) < 0 and (not extra or X * X - 2 * X - 8 > 0): res.append(X)
    return res
for av in [F(i, 8) for i in range(-80, 80)]:
    assert (len(ints9(av)) == 3) == ((-2 <= av < -1) or (5 < av <= 6)), av
    assert (len(ints9(av, True)) == 2) == ((-5 <= av < -4) or (6 < av <= 7)), av

# ---------------- qdr-10 区間で常に正 ----------------
def m10(av):
    f = lambda X: X * X - 2 * av * X + 2 * av + 3
    if av < 0: return f(0)
    if av <= 3: return f(av)
    return f(3)
for av in [F(i, 8) for i in range(-40, 50)]:
    brute = min(av * 0 + (F(j, 40))**2 - 2 * av * F(j, 40) + 2 * av + 3 for j in range(0, 121))
    exact = m10(av)
    assert exact <= brute and (brute - exact) < F(1, 100)
    assert (exact > 0) == (F(-3, 2) < av < 3)
assert m10(F(1)) == 4 and max(m10(F(i, 100)) for i in range(-300, 500)) == 4

# ---------------- qdr-11 最大値と最小値の差 ----------------
def d11(av):
    vs = [X * X - 2 * av * X for X in [F(j, 400) * 2 for j in range(401)] + [av if 0 <= av <= 2 else F(0)]]
    return max(vs) - min(vs)
def d11f(av):
    if av <= 0: return 4 - 4 * av
    if av <= 1: return (av - 2)**2
    if av < 2: return av * av
    return 4 * av - 4
for av in [F(i, 40) for i in range(-80, 160)]:
    assert d11(av) == d11f(av), av
assert d11f(F(1, 2)) == F(9, 4) and min(d11f(F(i, 100)) for i in range(-200, 400)) == 1
assert [F(i, 100) for i in range(-200, 400) if d11f(F(i, 100)) == 4] == [0, 2]

# ---------------- qdr-12 売上・利益 ----------------
Rv = p * (600 - 2 * p)
assert sp.solve(sp.diff(Rv, p), p) == [150] and Rv.subs(p, 150) == 45000
Pr = (p - 60) * (600 - 2 * p) - 21600
assert sp.expand(Pr - (-2 * (p - 180)**2 + 7200)) == 0
assert set(sp.solve(Pr, p)) == {120, 240}
def prof_cap(pv): return (pv - 60) * min(600 - 2 * pv, 150) - 21600
vals = [(prof_cap(F(i, 4)), F(i, 4)) for i in range(0, 1201)]
best = max(vals); assert best == (3150, 225)


# extra spot checks quoted in the solutions
assert prof_cap(F(180)) == -3600 and Pr.subs(p, 180) == 7200
assert close(M15f(-1), 1.75)
assert d11f(F(1)) == 1 and m10(F(-1)) == 1
assert sp.Rational(5, 2) / (sp.sqrt(5) / 2) == sp.sqrt(5)  # fig-12 distance at k=-1/2
assert [N20(4) for _ in [0]] == [15] and [4 * j - j * j + 1 for j in range(5)] == [1, 4, 5, 4, 1]

print("geo2: all asserts passed")
