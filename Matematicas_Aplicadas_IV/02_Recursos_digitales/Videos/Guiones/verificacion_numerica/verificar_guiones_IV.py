"""Verificación reproducible de las cifras de los guiones V021-V027 (Matemáticas Aplicadas IV).
Ejecuta las celdas relevantes de los cuadernos (código tal cual) y cálculos independientes."""
import pathlib
import json, sys, io, contextlib
import numpy as np, sympy as sp, scipy
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares, brentq
R=str(pathlib.Path(__file__).resolve().parents[4]/'03_Experimentos_de_aprendizaje'/'Notebooks')+'/'
def cell(nbpath, marca):
    """Código de la primera celda de código del cuaderno que contiene el texto marca."""
    nb=json.load(open(R+nbpath,encoding='utf-8'))
    for c in nb['cells']:
        src=''.join(c['source'])
        if c['cell_type']=='code' and marca in src: return src
    raise KeyError(marca)
C04='Unidad_1/Cuaderno_04_metodos_de_un_paso_euler_heun_runge_kutta.ipynb'
C08='Unidad_2/Cuaderno_08_metodos_numericos_sistemas_estabilidad_rigidez.ipynb'
C11='Unidad_3/Cuaderno_11_energia_lyapunov_y_bifurcaciones.ipynb'
C12='Unidad_3/Cuaderno_12_calibracion_y_validacion_de_modelos_dinamicos.ipynb'

def run(code, ns=None):
    ns={} if ns is None else ns
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt; plt.show=lambda *a,**k: None
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf): exec(code, ns)
    return ns, buf.getvalue()
print("SciPy", scipy.__version__, "NumPy", np.__version__, "SymPy", sp.__version__)
t=sp.symbols('t')
print("\n== V021")
k,Ta,T0=sp.symbols('k T_a T_0',positive=True); T=Ta+(T0-Ta)*sp.exp(-k*t)
print("Newton residuo:", sp.simplify(sp.diff(T,t)+k*(T-Ta)), "T(0)=",T.subs(t,0))
Te=22+63*sp.exp(-sp.Rational(2,25)*t)
print("Entrega 1: T(t)=22+63e^(-0.08t); t35 =", float(sp.log(sp.Rational(63,13))/0.08), "T(30)=",float(Te.subs(t,30)), "1/k=",1/0.08)
y=1/(1-t); print("y'=y^2 residuo:", sp.simplify(sp.diff(y,t)-y**2), "y(0)=",y.subs(t,0))
print("\n== V022 (Cuaderno 4, secciones 2 a 4)")
ns,_=run(cell(C04,'import numpy'))
ns,_=run(cell(C04,'def euler('),ns)
f=lambda tt,yy:-10*yy
ex=np.exp(-5); print("exacta e^-5 =",repr(ex))
def heun(n):
    h=.5/n;yy=1.0
    for i in range(n): k1=f(0,yy);k2=f(0,yy+h*k1);yy+=h*(k1+k2)/2
    return yy
def rk4(n):
    h=.5/n;yy=1.0
    for i in range(n):
        k1=f(0,yy);k2=f(0,yy+h/2*k1);k3=f(0,yy+h/2*k2);k4=f(0,yy+h*k3);yy+=h*(k1+2*k2+2*k3+k4)/6
    return yy
ns_=[5,10,20,40,80]; eh=[abs(heun(n)-ex) for n in ns_]; er=[abs(rk4(n)-ex) for n in ns_]
for n,a,b in zip(ns_,eh,er): print(n,"Heun",heun(n),"err %.7g"%a,"RK4",rk4(n),"err %.4e"%b)
print("cocientes Heun",[round(eh[i]/eh[i+1],2) for i in range(4)],"órdenes",[round(np.log2(eh[i]/eh[i+1]),2) for i in range(4)])
print("cocientes RK4",[round(er[i]/er[i+1],2) for i in range(4)],"órdenes",[round(np.log2(er[i]/er[i+1]),2) for i in range(4)])
z=-1.0; print("factor Heun R(-1)=",1+z+z*z/2,"factor RK4 R(-1)=",1+z+z**2/2+z**3/6+z**4/24, "0.5^5=",0.5**5,"0.375^5=",0.375**5)
print("Heun/exacta=",heun(5)/ex,"err rel RK4=",(rk4(5)-ex)/ex)
print("evaluaciones de f con n=5: Heun",2*5,"RK4",4*5)
_,out=run(cell(C04,'def cruce('),dict(ns)); print("Cuaderno 4, sección 4 (eventos):",out.strip().replace('\n',' | '))
print("\n== V023")
for beta in [0,0.5,4,5]:
    A=np.array([[0,1],[-4,-beta]]); ev=np.linalg.eigvals(A)
    print("beta",beta,"traza",np.trace(A),"det",np.linalg.det(A),"disc",np.trace(A)**2-4*np.linalg.det(A),"lambda",np.round(ev,5))
A4=sp.Matrix([[0,1],[-4,-4]]); P,J=A4.jordan_form(); print("beta=4 Jordan",J.tolist(),"P",P.tolist(), "ker(A+2I)",(A4+2*sp.eye(2)).nullspace())
v=sp.Matrix([1,-2]); w=sp.symbols('w1 w2'); sol=sp.solve(list((A4+2*sp.eye(2))*sp.Matrix(w)-v),w); print("vector generalizado (A+2I)w=v:",sol)
A5=sp.Matrix([[0,1],[-4,-5]]); print("beta=5 autovectores",[(ev,[list(x) for x in vs]) for ev,m,vs in A5.eigenvects()])
As=np.array([[1,0],[0,-2]]); print("silla ejemplo diag(1,-2): lambda",np.linalg.eigvals(As),"det",np.linalg.det(As))
Ac=np.array([[2,8],[-1,-2]]); print("Cuaderno 6: lambda",np.linalg.eigvals(Ac),"traza",np.trace(Ac),"det",np.linalg.det(Ac))
m_,k_,b_,F0,Om=1,4,.5,1.0,1.5
amp=F0/np.sqrt((k_-m_*Om**2)**2+(b_*Om)**2); print("amplitud estacionaria (m=1,k=4,beta=.5,F0=1,Omega=1.5):",amp)
sol=solve_ivp(lambda tt,zz:[zz[1],(-k_*zz[0]-b_*zz[1]+F0*np.cos(Om*tt))/m_],(0,80),[1,0],rtol=1e-10,atol=1e-12,dense_output=True)
tt=np.linspace(60,80,4001); print("amplitud numérica en [60,80]:",np.max(np.abs(sol.sol(tt)[0])))
print("\n== V024 (Cuaderno 8, secciones 3 y 4)")
yex=lambda tt: np.cos(tt)-np.exp(-1000*tt)
print("residuo:", sp.simplify(sp.diff(sp.cos(t)-sp.exp(-1000*t),t)-(-1000*((sp.cos(t)-sp.exp(-1000*t))-sp.cos(t))-sp.sin(t))))
ns8,_=run(cell(C08,'import numpy'))
_,out=run(cell(C08,'def rigido('),dict(ns8)); print("sección 3:",out.strip().replace('\n',' | '))
for m in ['RK45','Radau','BDF']:
    s=solve_ivp(lambda tt,yy:-1000*(yy-np.cos(tt))-np.sin(tt),(0,1),[0.0],method=m,rtol=1e-6,atol=1e-8)
    print(m,"pasos",len(s.t)-1,"nfev",s.nfev,"njev",s.njev,"nlu",s.nlu)
zz=sp.symbols('z')
for name,Rz in [("Euler explícito",1+zz),("Euler implícito",1/(1-zz)),("trapecio",(1+zz/2)/(1-zz/2))]:
    print(name,"R(z)=",Rz,"lim z->-oo:",sp.limit(Rz,zz,-sp.oo))
print("Euler explícito: R(-2)=",1-2,"R(-2.1)=",1-2.1,"h=0.01->R=",1-1000*0.01,"h=0.001->R=",1-1000*0.001)
p=lambda x: abs(1+x+x**2/2+x**3/6+x**4/24+x**5/120+x**6/600)-1
zr=brentq(p,-3.5,-2.5); print("RK45 (Dormand-Prince, R de orden 5): frontera real z=",zr,"=> h_max=",-zr/1000,"; pasos mínimos en [0,1]:",1000/(-zr))
_,out=run(cell(C08,'for N in [10, 80]'),dict(ns8)); print("sección 4:",out.strip().replace('\n',' | '))
for N in [10,20,30,40,80]:
    dx=1/(N+1); j=np.arange(1,N+1); lam=-4/dx**2*np.sin(j*np.pi*dx/2)**2
    print("N",N,"dx",round(dx,5),"lam_min",round(lam.min(),2),"lam_min*dx^2",round(lam.min()*dx**2,4),"lam_max",round(lam.max(),4),"h_max Euler=dx^2/2",dx**2/2)
print("\n== V025 (Cuaderno 10, sección 2)")
Rr,Ff=sp.symbols('R F')
fR=sp.Rational(1,10)*Rr-sp.Rational(2,100000)*Rr*Ff; fF=sp.Rational(1,10000)*Rr*Ff-sp.Rational(4,100)*Ff
print("equilibrios",sp.solve([fR,fF],[Rr,Ff]))
Jm=sp.Matrix([fR,fF]).jacobian([Rr,Ff]); J0=Jm.subs({Rr:400,Ff:5000}); print("J(400,5000)",J0.tolist(),"autovalores",J0.eigenvals(),"sqrt(0.004)=",np.sqrt(.004),"periodo lineal 2pi/sqrt(.004)=",2*np.pi/np.sqrt(.004))
print("J(0,0)",Jm.subs({Rr:0,Ff:0}).tolist())
for (r_,f_) in [(200,2500),(600,2500),(600,7500),(200,7500)]:
    print("región R=%d F=%d: signo R'=%s, F'=%s"%(r_,f_,np.sign(float(fR.subs({Rr:r_,Ff:f_}))),np.sign(float(fF.subs({Rr:r_,Ff:f_})))))
al,be,de,ga=sp.Rational(1,10),sp.Rational(2,100000),sp.Rational(1,10000),sp.Rational(4,100)
H=de*Rr-ga*sp.log(Rr)+be*Ff-al*sp.log(Ff)
print("dH/dt =",sp.simplify(sp.diff(H,Rr)*fR+sp.diff(H,Ff)*fF),"Hessiano",sp.hessian(H,(Rr,Ff)).tolist(),"grad=0 en",sp.solve([sp.diff(H,Rr),sp.diff(H,Ff)],[Rr,Ff]))
s=solve_ivp(lambda tt,X:[0.1*X[0]-2e-5*X[0]*X[1],1e-4*X[0]*X[1]-.04*X[1]],(0,400),[420,5000],rtol=1e-11,atol=1e-9,dense_output=True,events=lambda tt,X:X[1]-5000)
ev=s.t_events[0]; print("periodo numérico órbita pequeña (420,5000):",np.diff(ev[::2])[:3] if len(ev)>2 else ev)
print("\n== V026 (Cuaderno 11, sección 3)")
th,w,c=sp.symbols('theta omega c'); Hp=w**2/2+1-sp.cos(th)
print("Hdot péndulo",sp.simplify(sp.diff(Hp,th)*w+sp.diff(Hp,w)*(-sp.sin(th)-c*w)))
x,v,r,mu=sp.symbols('x v r mu'); print("Vdot oscilador",sp.expand(x*v+v*(-x-c*v)))
print("Vdot transcrítica",sp.factor(sp.diff((x-r)**2/2,x)*(r*x-x**2)),"f'(0)",sp.diff(r*x-x**2,x).subs(x,0),"f'(r)",sp.diff(r*x-x**2,x).subs(x,r))
W=x**4/4-mu*x**2/2; print("-W'(x)=",sp.expand(-sp.diff(W,x)),"Wdot",sp.factor(sp.diff(W,x)*(mu*x-x**3)),"W''(0)=",sp.diff(W,x,2).subs(x,0),"W''(sqrt mu)=",sp.simplify(sp.diff(W,x,2).subs(x,sp.sqrt(mu))), "W(sqrt mu)=",sp.simplify(W.subs(x,sp.sqrt(mu))))
ns,_=run(cell(C11,'import numpy'))
ns,out=run(cell(C11,'def rk4_osc('),ns); print("sección 3:",out.strip().replace('\n',' | '))
Er=0.5*(ns['rk4_osc'](0.5,1000.0)**2).sum(axis=1); Ev=0.5*(ns['verlet_osc'](0.5,1000.0)**2).sum(axis=1); print("RK4 E(T)-E0=",Er[-1]-.5,"fracción perdida",(.5-Er[-1])/.5,"monótona:",bool(np.all(np.diff(Er)<=0)),"; Verlet min/max E-E0:",(Ev-.5).min(),(Ev-.5).max(),"h^2/8=",.5**2/8)
s=solve_ivp(lambda tt,yy:-1000*(yy-np.cos(tt))-np.sin(tt),(0,10),[0.0],method='Radau',rtol=1e-7,atol=1e-9,dense_output=True)
tt=np.linspace(0,10,2001); print("Radau [0,10] rtol=1e-7 error máx:",np.max(np.abs(s.sol(tt)[0]-yex(tt))))
print("\n== V027 (Cuaderno 12, secciones 2 y 3)")
ns,_=run(cell(C12,'import numpy'))
ns,out=run(cell(C12,'def simular('),ns); print(out.strip())
fit=ns['ajuste']; Jr=fit.jac; m_=fit.fun.size
U,S,Vt=np.linalg.svd(Jr,full_matrices=False); print("vectores singulares derechos (filas):",Vt)
cov_s=0.008**2*np.linalg.inv(Jr.T@Jr); se_s=np.sqrt(np.diag(cov_s))
s2=np.sum(fit.fun**2)/(m_-2); se_h=np.sqrt(np.diag(s2*np.linalg.inv(Jr.T@Jr)))
th_=fit.x; tr=ns['theta_true']
print("n residuos",m_,"sigma_hat",np.sqrt(s2))
print("EE con sigma=0.008:",se_s,"distancia en EE:",(th_-tr)/se_s)
print("EE con sigma estimada:",se_h,"distancia en EE:",(th_-tr)/se_h)
Xt=ns['simular'](ns['theta_true'],ns['t']);Xo=ns['X_obs'];tm=ns['entren'];vm=ns['valid']
print("RMSE del ruido puro: train",np.sqrt(np.mean((Xt[tm]-Xo[tm])**2)),"valid",np.sqrt(np.mean((Xt[vm]-Xo[vm])**2)))
print("primer tiempo de entrenamiento:",ns['t'][tm][0],"; integra desde t=0 para cualquier subconjunto:", np.allclose(ns['simular'](th_,ns['t'][tm]),ns['simular'](th_,ns['t'])[tm],atol=1e-8))
