from sympy import *
from fractions import Fraction as Fr
from math import isqrt
x,y,z,t,a,b,c,k,m,p,q,s,r,u=symbols('x y z t a b c k m p q s r u',real=True)
I_=I
res=[]
def ck(name,got,exp):
    ok = simplify(got-exp)==0 if not isinstance(got,(list,tuple,set)) else set(map(nsimplify,got))==set(map(nsimplify,exp))
    res.append((name,ok,got,exp))
def area(f,g,lo,hi):  # numeric |f-g| area
    import mpmath
    F=lambdify(x,abs(f-g),'mpmath'); return mpmath.quad(F,[lo,hi])

# itg-01
ck('itg01-2',integrate((x+4)-(x**2-2*x),(x,-1,4)),Rational(125,6))
sol=[mm for mm in [1,-5] if abs(integrate(mm*x-(x**2-2*x),(x,0,mm+2)))==Rational(9,2)]
ck('itg01-3',sol,[1,-5])
# itg-07
ts=solve(Eq(-3,2*t-t**2),t); ck('itg07-1',ts,[-1,3])
ck('itg07-2',integrate((x+1)**2,(x,-1,1))+integrate((x-3)**2,(x,1,3)),Rational(16,3))
al,be=symbols('al be')
qq=2*p-5; rts=solve(t**2-2*p*t+qq,t)
A7=integrate((x-rts[0])**2,(x,rts[0],p))+integrate((x-rts[1])**2,(x,p,rts[1]))
A7=simplify(A7); ck('itg07-3',simplify(A7**2-(Rational(2,3)*((p-1)**2+4)**Rational(3,2))**2),0)
ck('itg07-3min',A7.subs(p,1),Rational(16,3))
# itg-09
C=Piecewise((x**2-2*x,(x<=0)|(x>=2)),(2*x-x**2,True))
ck('itg09-2',integrate(2*x-x**2-x,(x,0,1)),Rational(1,6))
ck('itg09-3',integrate(x-(2*x-x**2),(x,1,2))+integrate(x-(x**2-2*x),(x,2,3)),2)
# itg-15
ck('itg15-1',integrate((x-al)**2*(x-be),(x,al,be))+(be-al)**4/12,0)
f=x**3-3*x**2+4
ck('itg15-2',integrate(4-f,(x,0,3)),Rational(27,4))
ck('itg15-3',integrate(f,(x,-1,2)),Rational(27,4)); ck('itg15-f',factor(f)-(x-2)**2*(x+1),0)
# itg-16
f=t**2-4*t+3; F=integrate(f,(t,0,x))
ck('itg16-1',[F.subs(x,1),F.subs(x,3)],[Rational(4,3),0])
G=integrate(f,(t,a,a+1)); amin=solve(diff(G,a),a)[0]
ck('itg16-3',[amin,G.subs(a,amin)],[Rational(3,2),Rational(-11,12)])
# itg-02
ck('itg02-1',integrate(-x**2+2*x+4-x**2,(x,-1,2)),9)
ck('itg02-2',[integrate(x+2-x**2,(x,-1,2)),integrate(-x**2+2*x+4-(x+2),(x,-1,2))],[Rational(9,2),Rational(9,2)])
r3=solve(2*x**2-2*x-(4+k),x); A=integrate(-x**2+2*x+4+k-x**2,(x,r3[0],r3[1]))
ks=[kk for kk in solve(Eq(A**2,72**2),k)]; ck('itg02-3',[kk for kk in ks if (9+2*kk)>0],[Rational(27,2)])
# itg-03
ck('itg03-2',integrate((x**3-3*x)-(-2),(x,-2,1)),Rational(27,4))
St=integrate((x-t)**2*(x+2*t),(x,-2*t,t)); ck('itg03-3',simplify(St-Rational(27,4)*t**4),0)
ck('itg03-3b',solve(Eq(Rational(27,4)*t**4,108),t),[-2,2])
# itg-04
rr=solve(x**2-m*x+m-2,x); S=integrate(m*(x-1)+2-x**2,(x,rr[0],rr[1]))
ck('itg04-2',simplify(S**2-(((m-2)**2+4)**3/36)),0)
ck('itg04-3',S.subs(m,2),Rational(4,3))
import numpy as np
Sl=lambdify(m,((m-2)**2+4)**1.5/6); print('itg04 numeric min',min(Sl(v) for v in np.linspace(-5,9,10001)))
# itg-05
def absint(e,lo,hi):
    pts=sorted({lo,hi}|{rv for rv in solve(e,x) if rv.is_real and lo<rv<hi})
    return nsimplify(sum(abs(integrate(e,(x,pts[i],pts[i+1]))) for i in range(len(pts)-1)))
def S5(av):
    return absint(x**2-av*x,0,2)
ck('itg05-1',S5(1),1)
S5f=a**3/3-2*a+Rational(8,3)
for av in [Rational(1,3),1,Rational(3,2)]: ck('itg05-2 a=%s'%av,S5(av),S5f.subs(a,av))
vals=[(float(S5(Rational(i,40)*1)),i/40) for i in range(-40,160)]
print('itg05 grid min',min(vals),'claimed',float((8-4*sqrt(2))/3))
# itg-08
ck('itg08-1',integrate((x-a)**2,(x,0,2)),2*a**2-4*a+Rational(8,3))
J=integrate((x**2-a*x)**2,(x,0,1)); aj=solve(diff(J,a),a)[0]; ck('itg08-2',[aj,J.subs(a,aj)],[Rational(3,4),Rational(1,80)])
K=integrate((x**2-a*x-b)**2,(x,0,1)); sk=solve([diff(K,a),diff(K,b)],[a,b]); ck('itg08-3',[sk[a],sk[b],K.subs(sk)],[1,Rational(-1,6),Rational(1,180)])
# itg-10
ck('itg10-1',integrate(-x**2+4*x,(x,0,4)),Rational(32,3))
mv=4-2*cbrt(4); ck('itg10-2',integrate(-x**2+4*x-mv*x,(x,0,4-mv)),Rational(16,3))
kv=4-2*cbrt(2); rk=solve(x**2-4*x+kv,x); ck('itg10-3',simplify(integrate(-x**2+4*x-kv,(x,rk[0],rk[1]))),Rational(16,3))
# itg-11
def S11(cv):
    rv=1+sqrt(1+cv); return 2*integrate(2*x+cv-x**2,(x,0,rv))
ck('itg11-1',S11(3),18)
for sv in [Rational(3,2),2,3,5]: ck('itg11-2 s=%s'%sv,S11(sv**2-1),Rational(2,3)*(sv+1)**2*(2*sv-1))
ck('itg11-3',S11(8),Rational(160,3))
ck('itg11-c0',S11(0),Rational(8,3))
# itg-13
A_,B_=symbols('A B')
kk=Rational(1,2); fx=x**2+kk/(3*(1-kk)); ck('itg13-1',fx-(x**2+kk*integrate(fx,(x,0,1))),0)
g=x**2-5*x-Rational(17,6); ck('itg13-2',g-(x**2+integrate((x+t)*g.subs(x,t),(t,0,1))),0)
for av in [1,-2]: ck('itg13-3 a=%s'%av,integrate(3*t**2-3,(t,av,x))-(x**3-3*x+2),0)
ck('itg13-3roots',solve(a**3-3*a+2,a),[1,-2])
# itg-17
L=2*t*x-t**2; ts=solve(discriminant(expand(L-(-x**2+8*x-40)),x),t); ck('itg17-1',ts,[-2,6])
ck('itg17-3a',integrate((x+2)**2,(x,-2,2))+integrate((x-6)**2,(x,2,6)),Rational(128,3))
l1=-4*x-4; l2=12*x-36; C2=-x**2+8*x-40
ck('itg17-3b',integrate(l2-C2,(x,-2,2))+integrate(l1-C2,(x,2,6)),Rational(128,3))
ck('itg17-tan',[expand(l1-C2-(x-6)**2),expand(l2-C2-(x+2)**2)],[0,0])
# itg-18
def S18(av): return absint(x**2-av,0,1)
ck('itg18-1',[S18(-1),S18(2)],[Rational(4,3),Rational(5,3)])
for sv in [Rational(1,3),Rational(1,2),Rational(3,4)]: ck('itg18-2 s=%s'%sv,S18(sv**2),Rational(4,3)*sv**3-sv**2+Rational(1,3))
print('itg18 grid min',min((float(S18(Rational(i,100))),i/100) for i in range(-20,120)))
# itg-19
sq=[d for d in range(1,2000) if Fr(d**3,6).denominator==1 and int(isqrt(d**3//6))**2==d**3//6]
print('itg19 d with square S:',sq[:10]); ck('itg19-3',sq[:5],[6*j*j for j in range(1,6)])
ck('itg19-2',[d for d in range(1,200) if d**3%6==0],[d for d in range(1,200) if d%6==0])
# itg-20
ck('itg20-1',integrate(-x**2+4*x,(x,0,3))-Rational(9,2),Rational(9,2))
T=Rational(1,2)*abs(3*(-r**2+4*r)-3*r)  # shoelace O,B(3,3),R
ck('itg20-2',simplify(Rational(1,2)*(3*(-r**2+4*r)-3*r)-Rational(3,2)*(-r**2+3*r)),0)
ck('itg20-2max',Rational(3,2)*(-Rational(9,4)+Rational(9,2)),Rational(27,8))
# itg-06
Av=symbols('Av'); sA=solve(Eq(Av,integrate(3*t**2+2*Av*t+Av,(t,0,1))),Av)[0]; f6=3*x**2+2*sA*x+sA
ck('itg06-1',f6,3*x**2-2*x-1)
F6=integrate(f6,(x,0,x)); ck('itg06-2',[F6.subs(x,Rational(-1,3)),F6.subs(x,1)],[Rational(5,27),-1])
H=integrate(f6.subs(x,t),(t,a,a+1)); ah=solve(diff(H,a),a)[0]; ck('itg06-3',[ah,H.subs(a,ah)],[Rational(-1,6),Rational(-13,12)])
# itg-12
ck('itg12-2',simplify(integrate((x-al)*(x-be)*(x-c),(x,al,c))-(c-al)**3*(2*be-al-c)/12),0)
d12=expand(x**3-3*x-(m*(x-2)+2))
print('itg12 m=0 roots',solve(d12.subs(m,0),x),' m=9',solve(d12.subs(m,9),x))
ck('itg12-3',[integrate(x**3-4*x,(x,-2,0)),integrate(4*x-x**3,(x,0,2))],[4,4])
# itg-14
Sk=lambda kk:Fr((2*kk+1)**3,6)
for n in range(1,10): ck('itg14-2 n=%d'%n,sum(Sk(kk) for kk in range(n)),Fr(n*n*(2*n*n-1),6))
ck('itg14-3',min(n for n in range(1,50) if Fr(n*n*(2*n*n-1),6)>1000),8)
# itg-21
yv=x*(x-a)*(x-2); S1=integrate(yv,(x,0,a)); S2=-integrate(yv,(x,a,2))
ck('itg21-1',S1,a**3*(4-a)/12); ck('itg21-1b',integrate(yv,(x,0,2)),4*(a-1)/3); ck('itg21-2',S2,(2-a)**3*(2+a)/12)
Tt=S1+S2; crit=[v for v in solve(diff(Tt,a),a) if v.is_real and 0<v<2]; ck('itg21-3crit',crit,[1]); ck('itg21-3',Tt.subs(a,1),Rational(1,2))
# itg-22
tt=symbols('tt',positive=True); nl=-1/(2*tt)*(x-tt)+tt**2; Q=solve(x**2-nl,x)
ck('itg22-1',set(Q),{tt,-tt-1/(2*tt)})
S22=integrate(nl-x**2,(x,-tt-1/(2*tt),tt)); ck('itg22-2',simplify(S22-(2*tt+1/(2*tt))**3/6),0)
ck('itg22-3',S22.subs(tt,Rational(1,2)),Rational(4,3))
# qdr-02
def allpos(expr,xs): return all(expr.subs(x,v)>0 for v in xs)
grid=[Rational(i,10) for i in range(-200,201)]
A1=[av for av in [Rational(i,4) for i in range(-40,41)] if (av**2-av-6)<0]; print('qdr02-1 approx',min(A1),max(A1))
def q2_3(av): return all((v**2-2*av*v+av+6)>0 for v in [Rational(i,100) for i in range(0,201)])
print('qdr02-3 boundaries:',q2_3(Rational(-599,100)),q2_3(-6),q2_3(Rational(333,100)),q2_3(Rational(10,3)))
def q2_2(av): return all(((av-1)*v**2+2*(av-1)*v+2)>0 for v in grid)
print('qdr02-2:',q2_2(1),q2_2(Rational(299,100)),q2_2(3),q2_2(Rational(99,100)))
# qdr-04
F4=x**2-2*x*y+2*y**2-4*x+2*y+10
s4=solve([diff(F4,x),diff(F4,y)],[x,y]); ck('qdr04-1',[s4[x],s4[y],F4.subs(s4)],[3,1,5])
ck('qdr04-2',F4.subs({x:4,y:2}),6)
g4=F4.subs(x,1-y); yy=solve(diff(g4,y),y)[0]; ck('qdr04-3',[yy,g4.subs(y,yy)],[Rational(-1,5),Rational(34,5)])
# qdr-07
for P_ in [(0,5)]: ck('qdr07-1',(2*(x-2)**2-3).subs(x,0),5)
ck('qdr07-2',[(2*x**2-3*x+1).subs(x,v) for v in (-1,1,2)],[6,0,3])
e=x**2+x-Rational(15,4); rr=solve(e,x); ck('qdr07-3',[abs(rr[1]-rr[0]),-Rational(1,2)*2-3],[4,-4])
# qdr-13
ck('qdr13-2',[expand(-(((-x)**2-4*(-x)+5))),expand((2-x)**2-4*(2-x)+5)],[-x**2-4*x-5,x**2+1])
ck('qdr13-3',expand(2*3-(((2*Rational(5,2)-x)**2-4*(2*Rational(5,2)-x)+5)))-(-x**2+6*x-4),0)
# qdr-01
f1=lambda v:v**2-4*v+5
def Mm(av):
    xs=[av+Rational(i,1000)*2 for i in range(1001)]; vals=[f1(v) for v in xs]; return max(vals)-min(vals)
print('qdr01-3 sols',[Rational(i,20) for i in range(-60,100) if Mm(Rational(i,20))==4])
# qdr-03
def nroots(av,lo=None,hi=None,pos=False,gt=None):
    rs=solve(x**2-2*av*x+av+2,x); rs=[rv for rv in rs if rv.is_real]; return rs
def q3_1(av): rs=nroots(av); return len(set(rs))==2 and all(rv>0 for rv in rs)
def q3_2(av): rs=nroots(av); return len(set(rs))==2 and all(rv>1 for rv in rs)
def q3_3(av): rs=set(nroots(av)); return len([rv for rv in rs if 0<rv<3])==1
tests=[Rational(i,20) for i in range(-100,101)]
def ranges(pred):
    out=[];prev=None
    for tv in tests:
        v=pred(tv)
        if v!=prev: out.append((tv,v)); prev=v
    return out
print('qdr03-1',ranges(q3_1)); print('qdr03-2',ranges(q3_2)); print('qdr03-3',ranges(q3_3)); print('qdr03 a=11/5',q3_3(Rational(11,5)),'a=2',q3_3(2))
# qdr-05
f5=lambda v: v*abs(v-2)
print('qdr05-1',solve(Eq(x*(x-2),1),x),solve(Eq(-x*(x-2),1),x))
def n5(mv):
    sols={0}
    for cand in solve(x*(x-2)-mv*x,x)+solve(-x*(x-2)-mv*x,x):
        if cand.is_real and ((cand>=2 and (cand*(cand-2)-mv*cand)==0) or (cand<2 and (-cand*(cand-2)-mv*cand)==0)): sols.add(cand)
    return len(sols)
print('qdr05-3',[(mv,n5(mv)) for mv in [-1,0,Rational(1,2),1,2,3,5]])
for av in [Rational(1,2),2,1+sqrt(2),3]:
    xs=[av*i/400 for i in range(401)]; print('qdr05-2 a=',av,max(float(f5(v)) for v in xs))
# qdr-08
def cnt(av):
    S_=set()
    for e in [x**2+av*x+2,x**2+2*x+av]:
        for rv in solve(e,x):
            if rv.is_real: S_.add(nsimplify(rv))
    return len(S_)
print('qdr08-3 count at -3,-2sqrt2:',cnt(-3),cnt(-2*sqrt(2)),' others',[ (av,cnt(av)) for av in [-4,-2,0,1,2*sqrt(2),3]])
print('qdr08-3 grid with 3:',[Rational(i,10) for i in range(-60,60) if cnt(Rational(i,10))==3])
# qdr-09
def nint(av,second=False):
    return len([n for n in range(-50,50) if (n-2)*(n-av)<0 and (not second or n*n-2*n-8>0)])
print('qdr09-2', [(av,nint(av)) for av in [-2,Rational(-3,2),-1,5,Rational(11,2),6,Rational(61,10)]])
print('qdr09-3', [(av,nint(av,True)) for av in [Rational(-51,10),-5,Rational(-9,2),-4,6,Rational(13,2),7,Rational(71,10)]])
# qdr-10
def m10(av):
    xs=[Rational(3*i,600) for i in range(601)]; return min(v**2-2*av*v+2*av+3 for v in xs)
for av in [-1,1,2,4]: print('qdr10 m(',av,')=',m10(av))
print('qdr10-3 bnd',m10(Rational(-3,2)),m10(Rational(-149,100)),m10(3),m10(Rational(299,100)))
# qdr-11
def d11(av):
    xs=[Rational(2*i,400) for i in range(401)]; v=[w**2-2*av*w for w in xs]; return max(v)-min(v)
print('qdr11',d11(Rational(1,2)),[ (av,d11(av)) for av in [-1,0,Rational(1,2),1,Rational(3,2),2,3]])
# qdr-14
def n14(av):
    sols=set()
    for tv in solve(t**2-2*(av-1)*t+av+5,t):
        if tv.is_real and tv>=0: sols|={sqrt(tv),-sqrt(tv)}
    return len(sols)
print('qdr14-3',[(av,n14(av)) for av in [-6,-5,-3,-1,0,4,5]])
# qdr-15
print('qdr15-1 check pts',[(v,abs(v**2-4)<3*v) for v in [Rational(1,1),Rational(101,100),Rational(399,100),4,-5]])
pts=[-1-sqrt(10),1+sqrt(6)]; print('qdr15-2 boundary vals',[simplify(v**2-2*abs(v-1)-7) for v in pts])
for av in [1,sqrt(2),3]:
    al_=(-av+sqrt(av**2+16))/2; be_=(av+sqrt(av**2+16))/2; print('qdr15-3 a=',av,simplify(be_-al_),simplify(al_*be_),simplify(be_-2*al_))
# qdr-06
ck('qdr06-1',(-2*t**2+4*t+8).subs(t,1),10); ck('qdr06-2',sqrt((2*sqrt(2))**2+(4-2)**2),2*sqrt(3))
# qdr-12
P12=(p-60)*(600-2*p)-21600; ck('qdr12-2',[solve(diff(P12,p),p)[0],P12.subs(p,180)],[180,7200]); print('qdr12 roots',solve(P12,p))
Qf=lambda pv: (pv-60)*min(600-2*pv,150)-21600
print('qdr12-3',max((Qf(Fr(i,10)),Fr(i,10)) for i in range(1,3000)))
# qdr-16
print('qdr16 M for x^2-1/2:',max(abs(Fr(i,1000)**2-Fr(1,2)) for i in range(-1000,1001)))
best=min((max(abs((i/100)**2+aa*(i/100)+bb) for i in range(-100,101)),aa,bb) for aa in np.linspace(-.5,.5,21) for bb in np.linspace(-1,0,41)); print('qdr16 grid best',best)
# alg-04
ck('alg04-1',expand(2*(x-1)*(x-2)+3*(x-1)+3),2*x**2-3*x+4)
ck('alg04-2',simplify(1/(x+1)+2/(x+3)-(3*x+5)/((x+1)*(x+3))),0)
ck('alg04-3',[(2*kk+1)*3+(kk-3)*(-2)-4*kk-9 for kk in [0,1,5]],[0,0,0])
# alg-09
rt=solve(x**2+x-3,x); a9,b9=rt
ck('alg09',[simplify(a9**2+b9**2),simplify(a9**3+b9**3),simplify((a9**2+1)*(b9**2+1)),simplify(a9**2-b9),simplify(b9**2-a9)],[7,-10,17,4,4])
ck('alg09-eq',expand((x-a9**2)*(x-b9**2)),x**2-7*x+9)
# alg-01
Pg=(x-1)**2*(x+2)*(x**3+5)+2*x**2+1
ck('alg01',[Pg.subs(x,1),Pg.subs(x,-2),rem(Pg,(x-1)**2,x),rem(Pg,expand((x-1)*(x+2)),x)],[3,9,4*x-1,-2*x+5])
for n in range(1,9):
    ck('alg01-3 n=%d'%n,rem(x**n,expand((x-1)**2*(x+2)),x),expand(Rational((-2)**n+3*n-1,9)*(x-1)**2+n*x-n+1))
# alg-02
print('alg02-2 grid min',min(((xx+1/yy)*(yy+4/xx),xx,yy) for xx in np.linspace(.1,4,80) for yy in np.linspace(.1,4,80)))
# alg-03
w=(-1+sqrt(3)*I)/2
ck('alg03-1',expand(w**100+w**50+1),0)
ck('alg03-2',rem(x**2026+x+1,x**2+x+1,x),2*x+1)
print('alg03-3 divisible n:',[n for n in range(1,13) if rem(x**(2*n)+x**n+1,x**2+x+1,x)==0])
# alg-05
ck('alg05-1',[Rational(6+12+8,29),Rational(5*7*6,24)],[Rational(26,29),Rational(35,4)])
xx=(3+sqrt(5))/2; ck('alg05-3',[simplify(xx**2+1/xx**2),simplify(xx**3+1/xx**3),simplify(xx**5+1/xx**5)],[7,18,123])
# alg-06
X=Symbol('X'); r6=solve(X**2-2*X+4,X); a6,b6=r6
ck('alg06',[expand(a6**2+b6**2),expand(a6**3+b6**3),expand(a6**3),expand(a6**10+b6**10),expand(a6**20+b6**20)],[-4,-16,-8,-1024,-1048576])
# alg-07
eq=expand((1+2*I)**3+a*(1+2*I)**2+b*(1+2*I)+10); s7=solve([re(eq),im(eq)],[a,b]); ck('alg07-1',[s7[a],s7[b]],[0,1])
r7=solve(X**3+X+10,X); print('alg07 roots',r7)
ck('alg07-3',[expand(sum(v**2 for v in r7)),expand(sum(v**3 for v in r7)),simplify(sum(1/v for v in r7))],[-2,-30,Rational(-1,10)])
# alg-08
P8=2*x*(x-1)*(x-2); ck('alg08',[expand(x*P8.subs(x,x-1)-(x-3)*P8),P8.subs(x,3),rem(P8,x**2+1,x)],[0,12,2*x+6])
# alg-10
ck('alg10-2',[Rational(2,3)+2*Rational(4,3)+2*Rational(4,3),Rational(4,9)+2*Rational(16,9)],[6,4])
x_,y_,z_=symbols('x_ y_ z_',positive=True); lag=solve([-1/x_**2+4/y_**2*0+0- (-1/x_**2) ,],[])
print('alg10-3 grid min',min((1/xx+4/yy+9/(1-xx-yy),xx,yy) for xx in np.linspace(.01,.98,200) for yy in np.linspace(.01,.98,200) if xx+yy<.99))
# alg-11
s11=solve([3*x+y-7,x-2*y+7],[x,y]); ck('alg11-1',[s11[x],s11[y]],[1,4])
zz=symbols('zz'); ck('alg11-2',solve(zz**2-(5-12*I),zz),[3-2*I,-3+2*I])
ck('alg11-3',solve(zz**2-(1+2*I)*zz-2+4*I,zz),[2,-1+2*I])

bad=[r_ for r_ in res if not r_[1]]
print('\nchecks:',len(res),'failed:',len(bad))
for r_ in bad: print('FAIL',r_)
