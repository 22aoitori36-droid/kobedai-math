# Independent check for batch G (三角比・ベクトル)
from sympy import *
P=print
def V(*x): return Matrix(x)
def sol2(u,v,w):  # w = s*u + t*v
    s,t=symbols('s t'); r=solve(list(s*u+t*v-w),[s,t]); return simplify(r[s]),simplify(r[t])
def norm(v): return sqrt(simplify(v.dot(v)))
th=symbols('theta',real=True)
# vec-01
BC=sqrt(25+64-40); S=Rational(1,2)*40*sqrt(3)/2; R=BC/(2*sin(pi/3))
AD=2*5*8*cos(pi/6)/13
P('vec-01',BC,S,nsimplify(R),simplify(AD))
# vec-02
AH=100*sin(pi/4)/sin(pi/3); PH=AH*tan(pi/6); BH=100*sin(5*pi/12)/sin(pi/3)
P('vec-02',radsimp(AH),radsimp(PH),nsimplify(simplify(BH)),radsimp(simplify(PH/BH)), N(BH), N(PH/BH))
# vec-10
x=symbols('x',positive=True)
P('vec-10 obtuse',solve_univariate_inequality(x**2+(x+1)**2<(x+2)**2,x), 'x>1 for existence')
x0=[r for r in solve((x+2)**2-(x**2+(x+1)**2+x*(x+1)),x)][0]; P(' 120deg',x0, Rational(1,2)*x0*(x0+1)*sqrt(3)/2)
# vec-11
A=V(0,0);B=V(1,0);C=V(Rational(3,2),sqrt(3)/2);D=V(1,sqrt(3));E=V(0,sqrt(3));F=V(-Rational(1,2),sqrt(3)/2)
a=B-A;b=F-A
P('vec-11',[sol2(a,b,X) for X in (C,D,E)], a.dot(b), norm(C), simplify(C.dot(E)))
s,t=symbols('s t'); r=solve(list(B+s*(F-B)-t*D),[s,t]); Pp=t*D; P('  AP',sol2(a,b,r[t]*D), 'AP:PD', r[t],':',1-r[t])
# vec-20
P('vec-20 S max',12,'theta=pi/2; BC for 60/120:',sqrt(16+36-24),sqrt(16+36+24))
P('  (3)',25*sqrt(3)/4, sqrt(25+25+25))
# vec-21
R=7*sqrt(3)/3; k=symbols('k'); kk=solve((7*k)/sin(2*pi/3)-2*R,k)[0]
P('vec-21 sides',3*kk,5*kk,7*kk,'S',Rational(1,2)*15*kk**2*sin(2*pi/3),'r',simplify(15*kk**2*sin(2*pi/3)/(15*kk)))
P('  PA+PB max (angle APB=60, AB=7): 2*7*... ', simplify(2*R*(sin(pi/3)+sin(pi/3))))
# p6
cs=Rational(1,3); a=V(2,0); b=V(3*cs,3*sqrt(1-cs**2))
H=symbols('h1 h2'); Hv=V(*H); r=solve([(Hv-a).dot(b),(Hv-b).dot(a)],H); Hv=V(r[H[0]],r[H[1]])
P('p6',cs, Rational(1,2)*abs(a[0]*b[1]-a[1]*b[0]), sol2(a,b,Hv), norm(Hv))
# vec-03
cB=Rational(169+196-225,2*13*14); S=84; R=Rational(13*14*15,4*84); r=Rational(2*84,42)
P('vec-03',cB,S,R,r,sqrt(R**2-2*R*r))
# vec-04
T=symbols('t'); f=T**2+2*T-2
P('vec-04 t in [-1,sqrt2]; f=',f, 'max',f.subs(T,sqrt(2)),'min',f.subs(T,-1))
import math as m
def grid(a,b,n): return [a+(b-a)*i/n for i in range(n+1)]
def argext(fn,xs,mx=True):
    v=[(fn(x),x) for x in xs]; return max(v) if mx else min(v)
g=lambda q: m.sin(2*q)+2*(m.sin(q)+m.cos(q))-1; qq=grid(0,m.pi,200000); P('  numeric',argext(g,qq),argext(g,qq,False))
# vec-05
P('vec-05 tan=6x/(x^2+16); max x=4 tan 3/4;', solve_univariate_inequality(6*x/(x**2+16)>=Rational(3,5),x))
# vec-06
a=V(1,0);b=V(0,1);Cc=2*a/3;Dd=b/3
r=solve(list(a+s*(Dd-a)-(b+t*(Cc-b))),[s,t]); Pp=a+r[s]*(Dd-a)
P('vec-06 OP',Pp.T,'AP:PD',r[s],':',1-r[s],'BP:PC',r[t],'(CP:PB=',1-r[t],':',r[t],')')
q=Pp/(Pp[0]+Pp[1]); P('  AQ:QB',q[1],':',q[0],' PAB/OAB=',1-(Pp[0]+Pp[1]))
# vec-07
P('vec-07 ab=3 theta=60, OH=a/3, BH',2*sin(pi/3),' min t',solve(diff(9+6*T+4*T**2,T),T),sqrt((9+6*T+4*T**2).subs(T,-Rational(3,4))))
# vec-12
c=symbols('c'); cB=solve(34-30*c-(73+48*c),c)[0]; AC=sqrt(34-30*cB)
cA=solve(73-48*c-(34+30*c),c)[0]; BD=sqrt(73-48*cA)
Sq=Rational(1,2)*15*sqrt(1-cB**2)+Rational(1,2)*24*sqrt(1-cB**2)
P('vec-12',cB,AC,Sq,radsimp(AC/(2*sqrt(1-cB**2))),BD,'AP',AC*Rational(24,39))
# coordinate check of vec-12
# vec-13
sols=[q for q in solveset(cos(3*th)-cos(2*th),th,Interval.Ropen(0,2*pi))]
P('vec-13',sols, radsimp(cos(2*pi/5).rewrite(sqrt)), cos(pi/5).rewrite(sqrt))
# vec-14
def cnt14(av):
    # roots in s=sin: count theta in [0,2pi)
    S_=symbols('S_'); n=0
    for sv in solveset(-2*S_**2-2*S_+1-nsimplify(av),S_,Interval(-1,1)):
        n+= 1 if sv in (1,-1) else 2
    return n
P('vec-14 a=1 sols',solveset(cos(2*th)-2*sin(th)-1,th,Interval.Ropen(0,2*pi)))
for av in [-4,-3,-2,0,0.99,1,1.2,1.5,1.6]: P('  a=',av,'count~',cnt14(av))
# vec-15
cc=symbols('c'); aa=symbols('a',real=True)
P('vec-15 a=1/2: f=1-c^2+c on c in[-1/2,1]', [(cv,1-cv**2+cv) for cv in (-Rational(1,2),Rational(1,2),1)])
def M(av):
    return max(1-c_**2+2*av*c_ for c_ in grid(-0.5,1,30000))
for av in [-2,-1.25,-0.5,0,1,1.5]: P('  M(',av,')=',M(av), 'formula', (0.75-av) if av<-0.5 else (1+av**2 if av<=1 else 2*av))
# vec-16
a=V(2,0); b=V(Rational(3,2),3*sqrt(3)/2); Sab=Rational(1,2)*(a[0]*b[1]-a[1]*b[0])
P('vec-16',a.dot(b),Sab,'region area',Rational(3,2)*Sab)
u=symbols('u'); pt=a+u*(b/2-a); d2=expand(pt.dot(pt)); um=solve(diff(d2,u),u)[0]; P('  min |OP|',um,sqrt(d2.subs(u,um)))
# vec-17
P('vec-17 |AB|',sqrt(9+25+18),'|OM|',sqrt(Rational(9+25-18,4)),' max',9-13,'at OP=-(a+b)/4; min',1-13,'at (a+b)/4')
# vec-22
P('vec-22',solveset(2*cos(th)**2+sin(th)-1>=0,th,Interval.Ropen(0,2*pi)))
P('  ',solveset(sqrt(3)*sin(th)+cos(th)>1,th,Interval.Ropen(0,2*pi)))
P('  (3)',solveset(sin(th)+sin(2*th)+sin(3*th)>0,th,Interval(0,pi)))
# vec-23
sv=(1+sqrt(17))/6; cv=(1-sqrt(17))/6
P('vec-23 check',simplify(sv**2+cv**2),simplify(sv+cv),simplify(sv*cv),simplify(sv**3+cv**3),simplify(sv-cv),simplify(cv**2-sv**2),radsimp(sv/cv))
# vec-24
f24=lambda q:(m.sin(q)+1)/(m.cos(q)+2); mx=argext(f24,grid(-m.pi,m.pi,400000)); P('vec-24',mx,m.sin(mx[1]),m.cos(mx[1]),argext(f24,grid(-m.pi,m.pi,400000),False))
P('  [0,pi]',argext(f24,grid(0,m.pi,400000),False),argext(f24,grid(0,m.pi,400000)))
# vec-25 (generic b,d)
b=V(1,0); d=V(Rational(3,10),Rational(7,10)); Cc=b+Rational(3,2)*d
r=solve(list(s*Cc-(b+t*(d-b))),[s,t]); P('vec-25 AP',sol2(b,d,r[s]*Cc))
Mm=(Cc+d)/2; r=solve(list(s*Mm-(b+t*(d-b))),[s,t]); P('  AQ',sol2(b,d,r[s]*Mm),'BQ:QD',r[t],':',1-r[t])
# vec-26
A2,B2,C2=symbols('A2 B2 C2')
r=solve([ (B2+C2-A2)/2-2,(A2+C2-B2)/2-3,(A2+B2-C2)/2-6],[A2,B2,C2]); a_,b_,c_=sqrt(r[A2]),sqrt(r[B2]),sqrt(r[C2])
cC=6/(a_*b_); P('vec-26',a_,b_,c_,acos(cC),Rational(1,2)*a_*b_*sqrt(1-cC**2))
# vec-27
a=V(3,0); b=5*V(cos(2*pi/3),sin(2*pi/3))
P('vec-27',a.dot(b),norm(b-a),'OD=(5a+3b)/8 |OD|',simplify(norm((5*a+3*b)/8)))
cx,cy=symbols('cx cy'); cen=solve([cx**2+cy**2-(cx-3)**2-cy**2, cx**2+cy**2-(cx-b[0])**2-(cy-b[1])**2],[cx,cy]); O_=V(cen[cx],cen[cy])
dirv=5*a+3*b; k_=solve((k*dirv-O_).dot(k*dirv-O_)-O_.dot(O_),k); k_=[z for z in k_ if z!=0][0]
P('  OP',sol2(a,b,k_*dirv),simplify(norm(k_*dirv)))
# vec-08
A=V(0,0);B=V(1,0);C=V(0,1)
Pp=(3*A+4*B+5*C)/12; P('vec-08 AP=(4AB+5AC)/12', 'D=',(4*B+5*C)/9,'AP:PD 3:1')
Dd=(4*B+5*C)/9; Ee=(3*A+5*C)/8; Ff=(3*A+4*B)/7
ar=lambda X,Y,Z: Rational(1,2)*abs((Y-X)[0]*(Z-X)[1]-(Y-X)[1]*(Z-X)[0])
P('  areas PBC:PCA:PAB',[ar(Pp,B,C)*24,ar(Pp,C,A)*24,ar(Pp,A,B)*24],'DEF/ABC',ar(Dd,Ee,Ff)/ar(A,B,C))
# vec-09
a=V(5,0); b=8*V(Rational(1,2),sqrt(3)/2)
I=(8*a+5*b)/20; cen=solve([cx**2+cy**2-(cx-a[0])**2-(cy-a[1])**2, cx**2+cy**2-(cx-b[0])**2-(cy-b[1])**2],[cx,cy]); K=V(cen[cx],cen[cy])
P('vec-09 AB',norm(b-a),'OI',sol2(a,b,I),norm(I),'OK',sol2(a,b,K),'IK',simplify(norm(I-K)))
# vec-18 (generic)
b=V(1,0); d=V(Rational(2,5),Rational(9,10)); E=b/2+d; F=b+d/3
r=solve(list(s*E-(b+t*(d-b))),[s,t]); Pv=r[s]*E; tp=r[t]
r=solve(list(s*F-(b+t*(d-b))),[s,t]); Qv=r[s]*F; tq=r[t]
P('vec-18 AP',sol2(b,d,Pv),'BP:PD',tp,':',1-tp,'AQ',sol2(b,d,Qv),'PQ/BD',abs(tp-tq),'APQ/para',ar(V(0,0),Pv,Qv)/(2*ar(V(0,0),b,d)))
bd=symbols('bd'); bdv=solve(-Rational(16,2)+9-bd/2,bd)[0]; cosA=bdv/12; para=12*sqrt(1-cosA**2)
P('  (3) cos',cosA,'APQ',simplify(para*Rational(5,24)))
# vec-19
a=V(2,0); b=V(Rational(3,2),3*sqrt(3)/2); cen=(a/2+b)/2; rad=norm(b-a/2)/2
P('vec-19 center=a/4+b/2',cen.T,'r',rad,'max',simplify(norm(cen)+rad),'min',simplify(norm(cen)-rad))
px,py=symbols('px py'); pv=V(px,py); eq=(2*pv-a).dot(pv-b)
P('  on OA',solve(eq.subs(py,0),px),' on OB',[simplify(norm(z*b)) for z in solve(eq.subs({px:k*b[0],py:k*b[1]}),k)])
P('  area OQR',Rational(1,2)*Rational(3,2)*Rational(1,2)*sqrt(3)/2)
# vec-28
a=V(1,0); b=2*V(Rational(1,2),sqrt(3)/2); xv=a+b
P('vec-28 (1) t',xv.dot(a),'min',sqrt(xv.dot(xv)-xv.dot(a)**2))
p_,q_=symbols('p q'); xv=p_*a+q_*b; r=solve([xv.dot(a)-1, xv.dot(2*b)-16],[p_,q_]); P('  (3)',r, simplify(norm(xv.subs(r))))
# vec-29
P('vec-29 BC=2sin(th), CA=2sin(120-th); max sum',2*sqrt(3),'area max',3*sqrt(3)/4,'(3) max',sqrt(28),'tan',Rational(4,1)/(2*sqrt(3)))
mx=argext(lambda q:2*m.sin(q)+4*m.sin(2*m.pi/3-q),grid(1e-6,2*m.pi/3-1e-6,400000)); P('  numeric',mx,m.tan(mx[1]),2*m.sqrt(7))
