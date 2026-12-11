# verification for group geo (第3弾): fig-22..31, vec-20..29, qdr-13..16
import math, random
from fractions import Fraction as F
import sympy as sp

random.seed(3)
x, y, t, a, b, k, m, q, s, u = sp.symbols('x y t a b k m q s u', real=True)
def close(p, r, e=1e-7): return abs(float(p) - float(r)) < e
def grid_area(ind, x0, x1, y0, y1, n=800):
    hx, hy = (x1 - x0) / n, (y1 - y0) / n; c = 0
    for i in range(n):
        X = x0 + (i + .5) * hx
        for j in range(n):
            if ind(X, y0 + (j + .5) * hy): c += 1
    return c * hx * hy

# ---------------- fig-22 内接円（座標） O(0,0), A(21,0), B(6,8) ----------------
O, A, B = sp.Point(0, 0), sp.Point(21, 0), sp.Point(6, 8)
assert 4*6 - 3*8 == 0 and 8*21 + 15*0 - 168 == 0 and 8*6 + 15*8 - 168 == 0   # OB:4x-3y=0, AB:8x+15y-168=0
assert O.distance(B) == 10 and A.distance(B) == 17 and O.distance(A) == 21
tri = sp.Triangle(O, A, B)
assert tri.incenter == sp.Point(7, sp.Rational(7, 2)) and tri.inradius == sp.Rational(7, 2)
T = sp.Point(sp.Rational(147, 17), sp.Rational(112, 17))
assert sp.Line(A, B).contains(T) and T.distance(tri.incenter) == sp.Rational(7, 2)
assert sp.Line(A, B).projection(tri.incenter) == T and A.distance(T) == 14

# ---------------- fig-23 2円の位置関係と共通接線 ----------------
def ntangent(r1, r2, d):
    if d > r1 + r2: return 4
    if d == r1 + r2: return 3
    if abs(r1 - r2) < d: return 2
    if d == abs(r1 - r2): return 1
    return 0
for r in [F(i, 4) for i in range(1, 50)]:
    exp = 4 if r < 3 else 3 if r == 3 else 2 if r < 7 else 1 if r == 7 else 0
    assert ntangent(2, r, 5) == exp
Tp = sp.Point(sp.Rational(6, 5), sp.Rational(8, 5))
assert Tp.distance(O) == 2 and Tp.distance(sp.Point(3, 4)) == 3 and 3*Tp.x + 4*Tp.y == 10
assert sp.Point(-6, -8).distance(O) * 3 == sp.Point(-6, -8).distance(sp.Point(3, 4)) * 2
ms = sp.solve(sp.Eq((6*m - 8)**2, 4*(m**2 + 1)), m)
assert set(sp.nsimplify(v) for v in ms) == {(6 + sp.sqrt(6))/4, (6 - sp.sqrt(6))/4}
for mv in ms:  # line y+8=m(x+6): mx-y+6m-8=0
    assert sp.simplify(sp.Abs(6*mv - 8)/sp.sqrt(mv**2 + 1) - 2) == 0
    assert sp.simplify(sp.Abs(3*mv - 4 + 6*mv - 8)/sp.sqrt(mv**2 + 1) - 3) == 0

# ---------------- fig-24 放物線上の点と定点の距離 ----------------
P2 = lambda tv, av: tv**2 + (tv**2 - av)**2
assert close(min(P2(i/1000, 2) for i in range(-4000, 4000)), sp.Rational(7, 4), 1e-5)
assert P2(math.sqrt(1.5), 2) == 1.75 or close(P2(math.sqrt(1.5), 2), 1.75)
for av in [i/7 for i in range(-20, 40)]:
    mn = min(P2(i/400, av) for i in range(-1600, 1600))
    th = av**2 if av <= 0.5 else av - 0.25
    assert abs(mn - th) < 1e-4
f3 = (t - 3)**2 + t**4
assert sp.factor(f3 - 5) == (t - 1)**2 * (t**2 + 2*t + 4)

# ---------------- fig-25 対称移動と円 ----------------
def refl(p, k):  # reflect p over y=kx
    v = sp.Matrix([1, k]) / sp.sqrt(1 + k**2); P = sp.Matrix(p)
    return 2*(P.dot(v))*v - P
r = refl([5, 0], sp.Rational(1, 2))
assert list(r) == [3, 4]
assert sp.sqrt(4 + 16) - 2 == 2*sp.sqrt(5) - 2
assert sp.solve(sp.Eq(10*k/(1 + k**2), 5), k) == [1]
assert sorted(sp.solve(sp.Eq(10*k/(1 + k**2), 3), k)) == [sp.Rational(1, 3), 3]
for kv in [sp.Rational(1, 3), 1, 3]:
    c = refl([5, 0], kv); assert abs(c[1] - 4) == 1
for kv in [i/10 for i in range(-80, 81)]:   # brute force: tangency to y=4 only at those k
    c = refl([5, 0], kv); Y = float(c[1])
    if abs(abs(Y - 4) - 1) < 1e-9: assert kv in (1/3, 1.0, 3.0) or abs(kv - 1/3) < 1e-9

# ---------------- fig-26 角の二等分線 ----------------
for (px, py) in [(3, 1), (6, 2), (1, -3), (-2, 6)]:
    assert close(abs(py), abs(3*px - 4*py)/5)
centers = [(6, 2), (-6, -2), (sp.Rational(2, 3), -2), (sp.Rational(-2, 3), 2)]
for (px, py) in centers:
    assert abs(py) == 2 and abs(3*px - 4*py)/5 == 2
# brute: all centers with r=2: |y|=2 and |3x-4y|=10
sol = set()
for sy in (2, -2):
    for sg in (10, -10): sol.add((sp.Rational(sg + 4*sy, 3), sy))
assert sol == set(centers)
# ratio 1:2 locus: 10|y| = |3x-4y| -> 3x=14y, x=-2y
for (px, py) in [(14, 3), (-2, 1), (28, 6), (4, -2)]:
    assert 2*abs(py) == sp.Rational(abs(3*px - 4*py), 5)

# ---------------- fig-27 円と直線の領域の面積 ----------------
assert sp.solve([x + y - 2, x**2 + y**2 - 8], [x, y]) and \
    set(sp.solve(sp.Eq(x**2 + (2 - x)**2, 8), x)) == {1 + sp.sqrt(3), 1 - sp.sqrt(3)}
seg = 8*sp.pi/3 - 2*sp.sqrt(3)
ga = grid_area(lambda X, Y: X*X + Y*Y <= 8 and X + Y >= 2, -3, 3, -3, 3)
assert abs(ga - float(seg)) < 0.02
ga3 = grid_area(lambda X, Y: X*X + Y*Y <= 8 and (X + Y - 2)*(Y - X) >= 0, -3, 3, -3, 3)
assert abs(ga3 - 4*math.pi) < 0.02

# ---------------- fig-28 中点の存在範囲 ----------------
# (1) A(4,0), P on x^2+y^2=4 -> (x-2)^2+y^2=1
for th in range(0, 360, 7):
    Px, Py = 2*math.cos(math.radians(th)), 2*math.sin(math.radians(th))
    Mx, My = (Px + 4)/2, Py/2; assert close((Mx - 2)**2 + My**2, 1)
# (2) center (2,a/2), dist to y=x <= 1  <=>  4-2sqrt2 <= a <= 4+2sqrt2
for av in [i/50 for i in range(-100, 500)]:
    ok = abs(2 - av/2)/math.sqrt(2) <= 1
    assert ok == (4 - 2*math.sqrt(2) - 1e-12 <= av <= 4 + 2*math.sqrt(2) + 1e-12)
# (3) A=(4,s), 0<=s<=4: union of circles centre (2,s/2) r=1 ; area 4+pi
def inreg(X, Y):
    dmin = math.hypot(X - 2, Y - min(max(Y, 0), 2))
    dmax = max(math.hypot(X - 2, Y), math.hypot(X - 2, Y - 2))
    return dmin <= 1 <= dmax
assert abs(grid_area(inreg, 0.5, 3.5, -1.5, 3.5) - (4 + math.pi)) < 0.02
# sampling check: generated midpoints satisfy inreg, and random region points are hit
for _ in range(3000):
    th = random.uniform(0, 2*math.pi); sv = random.uniform(0, 4)
    Mx, My = (2*math.cos(th) + 4)/2, (2*math.sin(th) + sv)/2
    assert math.hypot(Mx - 2, My - sv/2) - 1 < 1e-12
for _ in range(300):  # region point -> exists s with dist exactly 1
    X, Y = random.uniform(0.5, 3.5), random.uniform(-1.5, 3.5)
    if inreg(X, Y):
        ds = [math.hypot(X - 2, Y - j/2000) - 1 for j in range(0, 4001)]
        assert min(ds) <= 1e-3 and max(ds) >= -1e-3

# ---------------- fig-29 接線の長さ ----------------
pw1 = lambda X, Y: X**2 + Y**2 - 1
pw2 = lambda X, Y: (X - 6)**2 + Y**2 - 13
assert pw1(0, 3) == 8 and pw2(0, 3) == 32
assert sp.solve(sp.Eq(pw1(x, y), pw2(x, y)), x) == [2]
assert 6 - 2 > math.sqrt(13)
for qv in [sp.Rational(i, 3) for i in range(-12, 13)]:
    R2 = pw1(2, qv)
    for xv in (2 + sp.sqrt(3), 2 - sp.sqrt(3)):
        assert sp.simplify((xv - 2)**2 + qv**2 - R2) == 0

# ---------------- fig-30 領域と整数点 ----------------
assert sp.solve([2*x + 3*y - 21, 5*x + 2*y - 30], [x, y]) == {x: sp.Rational(48, 11), y: sp.Rational(45, 11)}
vals = [3*0 + 4*7, 3*6, 3*sp.Rational(48, 11) + 4*sp.Rational(45, 11), 0]
assert max(vals) == sp.Rational(324, 11)
pts = [(i, j) for i in range(0, 20) for j in range(0, 20) if 2*i + 3*j <= 21 and 5*i + 2*j <= 30]
best = max(3*i + 4*j for i, j in pts)
assert best == 29 and [p for p in pts if 3*p[0] + 4*p[1] == 29] == [(3, 5)]
bxy = max(i + j for i, j in pts); assert bxy == 8
assert sorted(p for p in pts if sum(p) == 8) == [(3, 5), (4, 4)]

# ---------------- fig-31 2つの放物線と4交点 ----------------
S = sp.solve([y - x**2 + 4, x - y**2 + 4], [x, y])
assert len(S) == 4 and all(v[0].is_real and v[1].is_real for v in S)
for (xv, yv) in S:
    assert sp.simplify(xv**2 + yv**2 - xv - yv - 8) == 0
    assert sp.simplify((xv - yv)*(xv + yv + 1)) == 0
assert sp.expand((x**2 - 4 - y) - (y**2 - 4 - x) - (x - y)*(x + y + 1)) == 0
AC = sp.sqrt(2)*sp.sqrt(17); BD = sp.sqrt(2)*sp.sqrt(13)
quad = sp.Polygon(*[sp.Point(*v) for v in sorted(S, key=lambda v: sp.atan2(v[1] - sp.Rational(1, 2), v[0] - sp.Rational(1, 2)).evalf())])
assert sp.simplify(abs(quad.area) - sp.sqrt(221)) == 0 and sp.simplify(AC*BD/2 - sp.sqrt(221)) == 0

# ---------------- vec-20 2辺固定の面積 ----------------
assert max(12*math.sin(math.radians(d/10)) for d in range(1, 1800)) <= 12
assert 16 + 36 - 48*sp.cos(sp.pi/3) == 28 and 16 + 36 - 48*sp.cos(2*sp.pi/3) == 76
best = max((math.sqrt(3)/4*bv*(10 - bv), bv) for bv in [i/1000 for i in range(1, 10000)])
assert close(best[0], 25*math.sqrt(3)/4, 1e-5) and close(best[1], 5, 1e-9)
assert 25 + 25 - 2*25*sp.cos(2*sp.pi/3) == 75

# ---------------- vec-21 円に内接する三角形 ----------------
aa, bb, cc = 3, 5, 7
assert sp.Rational(aa**2 + bb**2 - cc**2, 2*aa*bb) == sp.Rational(-1, 2)
R = sp.Rational(7, 1)/(2*sp.sin(2*sp.pi/3)); assert sp.simplify(R - 7*sp.sqrt(3)/3) == 0
Sarea = sp.Rational(1, 2)*3*5*sp.sin(2*sp.pi/3); assert Sarea == 15*sp.sqrt(3)/4
assert sp.simplify(2*Sarea/15 - sp.sqrt(3)/2) == 0
# PA+PB max with angle APB=60, AB=7
bestv = 0
for d in range(1, 1200):
    al = math.radians(d/10)  # angle PAB, angle PBA = 120 - al
    if d/10 >= 120: break
    pa = 7/math.sin(math.radians(60))*math.sin(math.radians(120) - al)
    pb = 7/math.sin(math.radians(60))*math.sin(al)
    bestv = max(bestv, pa + pb)
assert close(bestv, 14, 1e-4)

# ---------------- vec-22 三角不等式 ----------------
def sol22a(th): return 2*math.cos(th)**2 + math.sin(th) - 1 >= -1e-12
def sol22b(th): return math.sqrt(3)*math.sin(th) + math.cos(th) > 1
def sol22c(th): return math.sin(th) + math.sin(2*th) + math.sin(3*th) > 0
for i in range(1, 20000):
    th = 2*math.pi*i/20000 + 1e-7
    assert sol22a(th) == (th <= 7*math.pi/6 or th >= 11*math.pi/6) or min(abs(th - 7*math.pi/6), abs(th - 11*math.pi/6)) < 1e-5
    assert sol22b(th) == (0 < th < 2*math.pi/3) or abs(th - 2*math.pi/3) < 1e-5
    if th < math.pi:
        assert sol22c(th) == (th < math.pi/2 or th > 2*math.pi/3) or min(abs(th - math.pi/2), abs(th - 2*math.pi/3)) < 1e-5
assert sp.simplify(sp.sin(t) + sp.sin(2*t) + sp.sin(3*t) - sp.sin(2*t)*(2*sp.cos(t) + 1)) == 0

# ---------------- vec-23 sin,cos の対称式 ----------------
th0 = sp.nsolve(sp.sin(t) + sp.cos(t) - sp.Rational(1, 3), t, 2.0)
assert 0 < th0 < math.pi
sv, cv = sp.sin(th0), sp.cos(th0)
assert close(sv*cv, -4/9) and close(sv**3 + cv**3, 13/27) and close(sv - cv, math.sqrt(17)/3)
assert close(sp.cos(2*th0), -math.sqrt(17)/9) and close(sp.tan(th0), -(9 + math.sqrt(17))/8)
assert close(sv, (1 + math.sqrt(17))/6) and close(cv, (1 - math.sqrt(17))/6)
assert close(sv**4 + cv**4, 1 - 2*(16/81))

# ---------------- vec-24 分数型の値域 ----------------
g = lambda th: (math.sin(th) + 1)/(math.cos(th) + 2)
vs = [g(2*math.pi*i/200000) for i in range(200000)]
assert close(min(vs), 0, 1e-9) and close(max(vs), 4/3, 1e-8)
vs2 = [g(math.pi*i/100000) for i in range(100001)]
assert close(min(vs2), 1/3, 1e-9) and close(max(vs2), 4/3, 1e-8)
assert close(g(math.atan2(3/5, -4/5)), 4/3, 1e-12)
assert sp.solve(3*k**2 - 4*k, k) == [0, sp.Rational(4, 3)]

# ---------------- vec-25 台形 ----------------
bv_, dv_ = sp.Matrix(sp.symbols('b1 b2')), sp.Matrix(sp.symbols('d1 d2'))
for bx_, dx_ in [((3, 1), (1, 2)), ((2, -1), (5, 3)), ((1, 4), (2, 0))]:
    Bm, Dm = sp.Matrix(bx_), sp.Matrix(dx_); Cm = Bm + sp.Rational(3, 2)*Dm
    s1, s2 = sp.symbols('s1 s2')
    sl = sp.solve(list(s1*Cm - (Bm + s2*(Dm - Bm))), [s1, s2])
    assert sl[s1] == sp.Rational(2, 5) and sl[s2] == sp.Rational(3, 5)
    Mm = (Cm + Dm)/2
    sl = sp.solve(list(s1*Mm - (Bm + s2*(Dm - Bm))), [s1, s2])
    assert sl[s1] == sp.Rational(4, 7) and sl[s2] == sp.Rational(5, 7)
    Pm = sp.Rational(2, 5)*Cm; Em = sp.Rational(2, 5)*Bm
    sl = sp.solve(list(Pm + s1*Dm - (Cm + s2*(Dm - Cm))), [s1, s2])
    Fm = Pm + sl[s1]*Dm
    assert Fm - Em == sp.Rational(6, 5)*Dm and Pm == (Em + Fm)/2

# ---------------- vec-26 内積と形状 ----------------
for _ in range(20):
    Pa = sp.Matrix([random.randint(-9, 9), random.randint(-9, 9)])
    Pb = sp.Matrix([random.randint(-9, 9), random.randint(-9, 9)])
    Pc = sp.Matrix([random.randint(-9, 9), random.randint(-9, 9)])
    A2 = (Pb - Pc).dot(Pb - Pc); B2 = (Pc - Pa).dot(Pc - Pa); C2 = (Pa - Pb).dot(Pa - Pb)
    assert 2*(Pb - Pa).dot(Pc - Pa) == B2 + C2 - A2
a2, b2, c2 = 9, 8, 5   # from x=2,y=3,z=6: c^2=x+y, a^2=y+z, b^2=z+x
assert (c2, a2, b2) == (2 + 3, 3 + 6, 6 + 2)
assert sp.Rational(a2 + b2 - c2, 2) == 6 and sp.Rational(b2 + c2 - a2, 2) == 2 and sp.Rational(a2 + c2 - b2, 2) == 3
assert sp.simplify(6/(sp.sqrt(a2)*sp.sqrt(b2)) - 1/sp.sqrt(2)) == 0
assert sp.sqrt(c2*b2 - 2**2)/2 == 3
# equilateral claim: random triangles with equal pairwise dot products are equilateral (check converse numerically)
for _ in range(2000):
    P_ = [complex(random.uniform(-5, 5), random.uniform(-5, 5)) for _ in range(3)]
    AB_, BC_, CA_ = P_[1] - P_[0], P_[2] - P_[1], P_[0] - P_[2]
    dot = lambda u, v: u.real*v.real + u.imag*v.imag
    d1, d2, d3 = dot(AB_, BC_), dot(BC_, CA_), dot(CA_, AB_)
    if abs(d1 - d2) < 1e-3 and abs(d2 - d3) < 1e-3:
        assert abs(abs(AB_) - abs(BC_)) < 0.1
th = 2*math.pi/3; Pe = [complex(1, 0), complex(math.cos(th), math.sin(th)), complex(math.cos(2*th), math.sin(2*th))]
AB_, BC_, CA_ = Pe[1] - Pe[0], Pe[2] - Pe[1], Pe[0] - Pe[2]
dt = lambda u, v: u.real*v.real + u.imag*v.imag
assert close(dt(AB_, BC_), dt(BC_, CA_)) and close(dt(BC_, CA_), dt(CA_, AB_))

# ---------------- vec-27 角の二等分線ベクトル OA=3,OB=5,120° ----------------
av_ = sp.Matrix([3, 0]); bv2 = 5*sp.Matrix([sp.cos(2*sp.pi/3), sp.sin(2*sp.pi/3)])
assert av_.dot(bv2) == sp.Rational(-15, 2) and sp.sqrt((av_ - bv2).dot(av_ - bv2)) == 7
ODv = (5*av_ + 3*bv2)/8
assert sp.simplify(sp.sqrt(ODv.dot(ODv)) - sp.Rational(15, 8)) == 0
assert sp.Line(sp.Point(*av_), sp.Point(*bv2)).contains(sp.Point(*ODv))
OEv = (5*av_ - 3*bv2)/2
assert sp.simplify(sp.sqrt(OEv.dot(OEv)) - 15*sp.sqrt(3)/2) == 0 and sp.simplify(OEv.dot(ODv)) == 0
assert sp.Line(sp.Point(*av_), sp.Point(*bv2)).contains(sp.Point(*OEv))
Pv = 8*(av_/3 + bv2/5)
assert sp.simplify((Pv - av_).dot(Pv - av_) - (Pv - bv2).dot(Pv - bv2)) == 0
assert sp.simplify(sp.sqrt(Pv.dot(Pv)) - 8) == 0 and sp.simplify(sp.sqrt((Pv - av_).dot(Pv - av_)) - 7) == 0
circ = sp.Circle(sp.Point(0, 0), sp.Point(*av_), sp.Point(*bv2))
assert circ.encloses_point(sp.Point(*Pv)) is False and sp.simplify(circ.center.distance(sp.Point(*Pv)) - circ.radius) == 0

# ---------------- vec-28 大きさの最小と垂直 |a|=1,|b|=2,a.b=1 ----------------
av3 = sp.Matrix([1, 0]); bv3 = 2*sp.Matrix([sp.cos(sp.pi/3), sp.sin(sp.pi/3)])
assert av3.dot(bv3) == 1
xv3 = av3 + bv3
ft = sp.expand((xv3 - t*av3).dot(xv3 - t*av3))
tc = sp.solve(sp.diff(ft, t), t)[0]; assert tc == 2 and sp.simplify(ft.subs(t, 2) - 3) == 0
# (2) condition for all t |x - t a| >= |x - a| <=> x.a = |a|^2 (random check)
for _ in range(300):
    X = sp.Matrix([random.randint(-6, 6), random.randint(-6, 6)]); Av = sp.Matrix([random.randint(-4, 4), random.randint(1, 4)])
    g2 = sp.expand((X - t*Av).dot(X - t*Av))
    tmin = X.dot(Av)/Av.dot(Av)
    holds = sp.simplify(g2.subs(t, tmin) - g2.subs(t, 1)) == 0
    assert holds == (X.dot(Av) == Av.dot(Av))
pp, qq = sp.symbols('pp qq')
sl = sp.solve([pp + qq - 1, pp + 4*qq - 8], [pp, qq]); assert sl == {pp: sp.Rational(-4, 3), qq: sp.Rational(7, 3)}
X3 = sl[pp]*av3 + sl[qq]*bv3
assert sp.simplify(sp.sqrt(X3.dot(X3)) - 2*sp.sqrt(39)/3) == 0
assert sp.simplify(X3.dot(av3) - 1) == 0 and sp.simplify(X3.dot(bv3) - 8) == 0

# ---------------- vec-29 C=60°, AB=√3 ----------------
bestS = max((math.sqrt(3)*math.sin(math.radians(d/100))*math.sin(math.radians(120 - d/100)), d) for d in range(1, 12000))
assert close(bestS[0], 3*math.sqrt(3)/4, 1e-6) and bestS[1] == 6000
sums = [2*math.sin(math.radians(d/100)) + 2*math.sin(math.radians(120 - d/100)) for d in range(1, 12000)]
assert close(max(sums), 2*math.sqrt(3), 1e-6) and min(sums) > math.sqrt(3) - 1e-9
lin = [(2*math.sin(math.radians(d/1000)) + 4*math.sin(math.radians(120 - d/1000)), d/1000) for d in range(1, 120000)]
mx = max(lin); assert close(mx[0], 2*math.sqrt(7), 1e-7) and close(math.tan(math.radians(mx[1])), 2/math.sqrt(3), 1e-3)
assert sp.simplify(2*sp.sin(t) + 4*sp.sin(2*sp.pi/3 - t) - (4*sp.sin(t) + 2*sp.sqrt(3)*sp.cos(t))) == 0

# ---------------- qdr-13 平行移動・対称移動 ----------------
C0 = x**2 - 4*x + 5
assert sp.expand(C0.subs(x, x + 3) + 2) == x**2 + 2*x + 4          # p=-3, q=2
assert sp.expand(-C0.subs(x, -x)) == -x**2 - 4*x - 5
assert sp.expand(C0.subs(x, 2 - x)) == x**2 + 1
aP, bP = sp.Rational(5, 2), 3
assert sp.expand(2*bP - C0.subs(x, 2*aP - x)) == -x**2 + 6*x - 4

# ---------------- qdr-14 解の符号と4次方程式 ----------------
def nroots_quartic(av):
    ts = sp.Poly(t**2 - 2*(av - 1)*t + av + 5, t).nroots()
    xs = set()
    for tv in ts:
        if abs(sp.im(tv)) < 1e-9:
            tr = float(sp.re(tv))
            if tr > 1e-12: xs |= {round(math.sqrt(tr), 9), round(-math.sqrt(tr), 9)}
            elif abs(tr) <= 1e-12: xs.add(0.0)
    return len(xs)
def pos2(av):
    D = (av - 1)**2 - (av + 5); return D > 0 and av - 1 > 0 and av + 5 > 0
for av in [F(i, 4) for i in range(-40, 40)]:
    assert pos2(av) == (av > 4)
    assert ((av + 5) < 0) == (av < -5)
    expn = 2 if av < -5 else 1 if av == -5 else 0 if av < 4 else 2 if av == 4 else 4
    assert nroots_quartic(av) == expn, (av, nroots_quartic(av))

# ---------------- qdr-15 絶対値を含む2次不等式 ----------------
for i in range(-3000, 3000):
    xv = i/500 + 1e-6
    assert (abs(xv**2 - 4) < 3*xv) == (1 < xv < 4)
    assert (xv**2 - 2*abs(xv - 1) - 7 >= 0) == (xv >= 1 + math.sqrt(6) or xv <= -1 - math.sqrt(10))
for av in [0.3, 1, 2.5, 5]:
    al, be = (-av + math.sqrt(av*av + 16))/2, (av + math.sqrt(av*av + 16))/2
    assert close(be - al, av) and close(al*be, 4)
    for i in range(-4000, 4000):
        xv = i/400 + 1e-7
        assert (abs(xv*xv - 4) <= av*xv) == (al <= xv <= be) or min(abs(xv - al), abs(xv - be)) < 1e-4
al, be = math.sqrt(2), 2*math.sqrt(2); assert close(be - al, math.sqrt(2)) and close(al*be, 4)
assert close(al*al + math.sqrt(2)*al - 4, 0) and close(be*be - 4, math.sqrt(2)*be)

# ---------------- qdr-16 max|f| >= 1/2 (f=x^2+ax+b on [-1,1]) ----------------
fq = x**2 + a*x + b
assert sp.expand(fq.subs(x, 1) + fq.subs(x, -1) - 2*fq.subs(x, 0)) == 2
xs_ = [i/200 - 1 for i in range(401)]
def Mab(av, bv): return max(abs(xx*xx + av*xx + bv) for xx in xs_)
assert close(Mab(0, -0.5), 0.5)
best = min((Mab(i/20, j/20), i, j) for i in range(-20, 21) for j in range(-30, 11))
assert close(best[0], 0.5) and (best[1], best[2]) == (0, -10)
for _ in range(3000):
    av, bv = random.uniform(-3, 3), random.uniform(-3, 3)
    assert Mab(av, bv) >= 0.5 - 1e-12

print("geo3: all asserts passed")
