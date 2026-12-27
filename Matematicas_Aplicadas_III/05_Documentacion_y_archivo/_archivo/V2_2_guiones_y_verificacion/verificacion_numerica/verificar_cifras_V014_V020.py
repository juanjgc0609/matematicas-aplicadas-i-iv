"""Verificación reproducible de todas las cifras nuevas o corregidas de V014–V020."""
import numpy as np, scipy.linalg as sl, mpmath as mp
from scipy.optimize import least_squares
np.set_printoptions(precision=6, suppress=False)

def h(t): print("\n=====", t)

h("V014")
A = np.array([[0,2,1],[1,1,0],[2,0,1]], float); x = np.array([1,2,-1.]); b = A @ x
P, L, U = sl.lu(A); print("b", b, "\nP", P, "\nL", L, "\nU", U, "\nPLU ok", np.allclose(P@L@U, A))
y = sl.solve_triangular(L, P.T @ b, lower=True); print("P^T b", P.T @ b, "y", y, "x", sl.solve_triangular(U, y))
H = sl.hilbert(12); xt = np.ones(12); bh = H @ xt; xs = np.linalg.solve(H, bh)
print("res rel", np.linalg.norm(H@xs-bh)/np.linalg.norm(bh), "err rel", np.linalg.norm(xs-xt)/np.linalg.norm(xt))
print("np cond (biblioteca local)", np.linalg.cond(H), "matrix_rank", np.linalg.matrix_rank(H))
mp.mp.dps = 50
Hm = mp.matrix(12, 12)
for i in range(12):
    for j in range(12): Hm[i, j] = mp.mpf(1)/(i+j+1)
s = mp.svd_r(Hm, compute_uv=False); print("sigma max/min exactos", mp.nstr(s[0], 9), mp.nstr(s[11], 7), "kappa exacto", mp.nstr(s[0]/s[11], 6))
for eps, d in [(0.1, 0.02), (0.01, 0.02)]:
    As = np.array([[1, 1], [1, 1+eps]]); bs = np.array([2, 2+d]); print("sim eps", eps, "delta", d, "x", np.linalg.solve(As, bs), "x sin delta", np.linalg.solve(As, [2, 2]), "kappa2", np.linalg.cond(As))
A1 = np.array([[1, -2, -2], [3, -6, -6]], float)
print("rango A1", np.linalg.matrix_rank(A1), "A1@(2,0,0)", A1 @ [2, 0, 0], "lstsq (1,0) residuo", np.linalg.norm(A1 @ np.linalg.lstsq(A1, [1, 0], rcond=None)[0] - [1, 0]))

h("V015")
grid = np.array([[a, b_, c] for a in (-1, 0, 1) for b_ in (-1, 0, 1) for c in (-1, 0, 1)], float)
img = grid @ A1.T; print("imagen retícula: s=x1-2x2-2x3 rango", img[:, 0].min(), img[:, 0].max(), "todas en y=3x", np.allclose(img[:, 1], 3*img[:, 0]))
C = np.array([[1, 1], [1, 0], [1, -1]], float); bb = np.array([2, -1, 2.])
Q, R = np.linalg.qr(C); print("Q", Q, "R", R, "QQ^T b", Q @ Q.T @ bb, "Q^T r", Q.T @ (bb - Q @ Q.T @ bb))
for th in (60, 25, 5, 1): print("theta", th, "||u2||", np.sin(np.deg2rad(th)))
def cgs(A):
    m, n = A.shape; Q = np.zeros((m, n))
    for j in range(n):
        v = A[:, j].copy()
        for i in range(j): v -= (Q[:, i] @ A[:, j]) * Q[:, i]
        Q[:, j] = v/np.linalg.norm(v)
    return Q
def mgs(A):
    Q = A.copy(); n = A.shape[1]
    for j in range(n):
        Q[:, j] /= np.linalg.norm(Q[:, j])
        for k in range(j+1, n): Q[:, k] -= (Q[:, j] @ Q[:, k]) * Q[:, j]
    return Q
e = 1e-8; La = np.array([[1, 1, 1], [e, 0, 0], [0, e, 0], [0, 0, e]])
def cgs2(A):
    m, n = A.shape; Q = np.zeros((m, n))
    for j in range(n):
        v = A[:, j].copy()
        for _ in range(2): v = v - Q[:, :j] @ (Q[:, :j].T @ v)
        Q[:, j] = v/np.linalg.norm(v)
    return Q
for nm, Qx in (("CGS", cgs(La)), ("MGS", mgs(La)), ("CGS2 (reortogonalizado)", cgs2(La)), ("Householder", np.linalg.qr(La)[0])):
    print("Lauchli", nm, np.linalg.norm(Qx.T @ Qx - np.eye(3), 2))

h("V016")
xh = np.linalg.lstsq(C, bb, rcond=None)[0]; p = C @ xh; r = bb - p; print("xhat", xh, "p", p, "r", r, "|r|", np.linalg.norm(r))
for pts in [((1, 2), (0, -1)), ((0, -1), (-1, 2)), ((1, 2), (-1, 2))]:
    (x1, y1), (x2, y2) = pts; m = (y2-y1)/(x2-x1); print("recta por", pts, "pendiente", m, "intercepto", y1-m*x1)
for th in [(1, 0), (2, 0), (1, 1), (0, 0.5)]:
    t0, t1 = th; phi = 0.5*np.sum((C @ np.array(th) - bb)**2); print("phi", th, phi, "formula", 3 + 0.5*(3*(t0-1)**2 + 2*t1**2))
for lev in (3.5, 4, 5, 7):
    print("nivel", lev, "semiejes t0", np.sqrt(2*(lev-3)/3), "t1", np.sqrt(2*(lev-3)/2))
for eps in (0.5, 0.08, 0.01, 0.001):
    Ae = np.array([[1, 1], [1, 1+eps], [1, 1-eps], [1, 1+2*eps]]); c1, c2 = Ae[:, 0], Ae[:, 1]
    ang = np.degrees(np.arccos(c1 @ c2/np.linalg.norm(c1)/np.linalg.norm(c2)))
    print("comparar_qr eps", eps, "angulo", round(ang, 3), "k(A)", np.linalg.cond(Ae), "k(AtA)", np.linalg.cond(Ae.T @ Ae))
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
rng = np.random.default_rng(77); xx = np.linspace(-2, 2, 80).reshape(-1, 1); yy = np.sin(1.4*xx[:, 0]) + .12*rng.normal(size=80)
xtr, xte_, ytr, yte_ = train_test_split(xx, yy, test_size=.4, random_state=12); xva, xte, yva, yte = train_test_split(xte_, yte_, test_size=.5, random_state=12)
print("particion", len(xtr), len(xva), len(xte), "y rango", yy.min(), yy.max())
for d in (1, 3, 8):
    mdl = make_pipeline(PolynomialFeatures(d, include_bias=False), StandardScaler(), LinearRegression()).fit(xtr, ytr)
    print("grado", d, [round(mean_squared_error(yt, mdl.predict(xs_)), 4) for xs_, yt in ((xtr, ytr), (xva, yva), (xte, yte))])

h("V017")
A7 = np.array([[3, 1], [1, 2.]]); w, V = np.linalg.eigh(A7); print("lambda", w, "(5-sqrt5)/2", (5-np.sqrt(5))/2, "V", V)
v1 = np.array([0.5257311, -0.8506508]); v2 = np.array([0.8506508, 0.5257311])
print("A v1 / v1", (A7 @ v1)/v1, "A v2 / v2", (A7 @ v2)/v2)
x0 = np.array([1, 0.]); c1_, c2_ = x0 @ v1, x0 @ v2; print("coef x0", c1_, c2_)
for k in range(4): print("k", k, "comp v1", c1_*w[0]**k, "comp v2", c2_*w[1]**k, "A^k x0", np.linalg.matrix_power(A7, k) @ x0)
print("q en v1", v1 @ A7 @ v1, "q en v2", v2 @ A7 @ v2, "angulo v2", np.degrees(np.arctan2(v2[1], v2[0])))
As_ = np.array([[1.3, .5], [-.2, .8]]); print("simulador SVD defecto sigma", np.linalg.svd(As_, compute_uv=False), "eig", np.linalg.eigvals(As_))
print("C 3x2 sigma", np.linalg.svd(C, compute_uv=False), np.sqrt(3), np.sqrt(2))
rng = np.random.default_rng(21)
M = np.outer(np.sin(np.linspace(0, 2*np.pi, 36)), np.cos(np.linspace(0, 2*np.pi, 28)))
M += .45*np.outer(np.cos(np.linspace(0, 4*np.pi, 36)), np.sin(np.linspace(0, 3*np.pi, 28)))
M += .04*rng.normal(size=M.shape)
Um, sm, Vtm = np.linalg.svd(M, full_matrices=False); print("M sigma", sm[:4])
for k in (1, 2, 3):
    Mk = (Um[:, :k]*sm[:k]) @ Vtm[:k]; print("rango", k, "err rel F", np.linalg.norm(M-Mk)/np.linalg.norm(M), "energia", np.sum(sm[:k]**2)/np.sum(sm**2))
Rr = np.array([[5., 4., 1., np.nan], [5., 5., np.nan, 1.], [np.nan, 1., 5., 4.]]); mr = np.nanmean(Rr, 1, keepdims=True); Rc = np.where(np.isnan(Rr-mr), 0, Rr-mr)
print("R medias", mr.ravel(), "Rc", Rc, "sigma", np.linalg.svd(Rc, compute_uv=False))
T = np.array([[4., 1, 0], [1, 3, 1], [0, 1, 2]]); print("T eig", np.linalg.eigvalsh(T))
xp = np.ones(3)/np.sqrt(3)
for k in range(1, 201):
    yv = T @ xp; xp = yv/np.linalg.norm(yv); rho = xp @ T @ xp
    if k in (1, 2, 5, 10): print("potencia k", k, "rho", rho)
    if np.linalg.norm(T @ xp - rho*xp) <= 1e-10: break
print("potencia final k", k, rho)
xi = np.array([1, .5, 1.]); xi /= np.linalg.norm(xi); Mshift = T - 2.2*np.eye(3)
for k in range(1, 201):
    yv = np.linalg.solve(Mshift, xi); xi = yv/np.linalg.norm(yv); lam = xi @ T @ xi
    if k in (1, 5, 20): print("inversa k", k, "lam", lam)
    if np.linalg.norm(T @ xi - lam*xi) <= 1e-10: break
print("inversa final k", k, lam, "factores 1/|lam-mu|", 1/np.abs(np.linalg.eigvalsh(T)-2.2))
Ak = T.copy()
for _ in range(13):
    Qk, Rk = np.linalg.qr(Ak); Ak = Rk @ Qk
Ak = T.copy()
for _ in range(12 + 1):
    Qk, Rk = np.linalg.qr(Ak); Ak = Rk @ Qk
print("QR 12 pasos (cuaderno, 13 factorizaciones) diag", np.diag(Ak), "dif espectral", np.linalg.norm(np.sort(np.diag(Ak)) - np.linalg.eigvalsh(T)))
sg = np.geomspace(1, .01, 30); print("geomspace", sg[:3], sg[-3:])

h("V018")
A8 = np.diag([1, .01]); b8 = np.array([1, .015])
for lam in (0, .005, .02):
    x8 = np.linalg.solve(A8.T @ A8 + lam**2*np.eye(2), A8.T @ b8); f = np.diag(A8)**2/(np.diag(A8)**2 + lam**2)
    print("lambda", lam, "x", x8, "f", f, "coef f/sigma", f/np.diag(A8), "residuo", np.linalg.norm(A8 @ x8 - b8), "norma", np.linalg.norm(x8))
lams = np.logspace(-4, 0, 9); rr = []; nn = []
for lam in lams:
    x8 = np.linalg.solve(A8.T @ A8 + lam**2*np.eye(2), A8.T @ b8); rr.append(np.linalg.norm(A8 @ x8 - b8)); nn.append(np.linalg.norm(x8))
print("log10 residuo", np.round(np.log10(rr), 3)); print("log10 norma", np.round(np.log10(nn), 3))
import csv
import os
cl = list(csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'curva_l.csv'))))
print("curva_l.csv", cl[0], len(cl)-1, "filas")
Lf = np.logspace(-4, 0, 4001); s8 = np.diag(A8); xf = (s8/(s8**2 + Lf[:, None]**2))*b8
Xl = np.log10(np.linalg.norm(s8*xf - b8, axis=1)); Yl = np.log10(np.linalg.norm(xf, axis=1)); tl = np.log10(Lf)
dX = np.gradient(Xl, tl); dY = np.gradient(Yl, tl); kap = (dX*np.gradient(dY, tl) - dY*np.gradient(dX, tl))/(dX**2 + dY**2)**1.5
print("curva L: lambda de maxima curvatura", Lf[np.argmax(kap)])
Acg = np.array([[2, -1], [-1, 2.]]); bcg = np.array([1, 0.]); xc = np.zeros(2); rc = bcg - Acg @ xc; pc = rc.copy(); traj = [xc.copy()]
for _ in range(2):
    al = rc @ rc/(pc @ Acg @ pc); xc = xc + al*pc; rn = rc - al*Acg @ pc; be = rn @ rn/(rc @ rc); pc = rn + be*pc; rc = rn; traj.append(xc.copy())
print("CG 2x2 trayectoria", traj, "solucion", np.linalg.solve(Acg, bcg))
from scipy.sparse import diags
from scipy.sparse.linalg import cg
n = 100; Asp = diags([-np.ones(n-1), 2*np.ones(n), -np.ones(n-1)], [-1, 0, 1], format='csr'); xsp, info = cg(Asp, np.ones(n), rtol=1e-8, atol=0.0, maxiter=500)
print("CG n=100 info", info, "residuo", np.linalg.norm(Asp @ xsp - np.ones(n)))

h("V019")
tA = np.array([0, 1, 2, 3, 4.]); yA = np.array([5, 3.1, 2, 1.3, .9]); fm = lambda p, t=tA: p[0]*np.exp(-p[1]*t)+p[2]
fA = least_squares(lambda p: fm(p)-yA, [4, .4, .1]); th = fA.x; s = np.linalg.svd(fA.jac, compute_uv=False)
print("residuos modelo-dato en theta*", fA.fun)
print("theta*", th, "|r|", np.linalg.norm(fA.fun), "sigma J", s, "cond", s[0]/s[-1])
_, _, Vt = np.linalg.svd(fA.jac); v1j, v3j = Vt[0], Vt[2]; print("v1", v1j, "v3", v3j)
tt = np.linspace(0, 4, 401)
print("desv max v3 0.1", np.max(np.abs(fm(th+.1*v3j, tt)-fm(th, tt))), "v1 0.1", np.max(np.abs(fm(th+.1*v1j, tt)-fm(th, tt))), "theta+0.1v3", th+.1*v3j)
print("extrapolacion t=12", fm(th, np.array([8., 12.])), fm(th+.2*v3j, np.array([8., 12.])))
sig2 = np.sum(fA.fun**2)/2; Cv = sig2*np.linalg.inv(fA.jac.T @ fA.jac); sd = np.sqrt(np.diag(Cv)); print("corr k-c", (Cv/np.outer(sd, sd))[1, 2])
rng = np.random.default_rng(13); t35 = np.linspace(0, 4, 35); y35 = 2.4*np.exp(-.75*t35)+.35+.04*rng.normal(size=35)
res = lambda p: p[0]*np.exp(-p[1]*t35)+p[2]-y35; cost = lambda p: .5*np.sum(res(p)**2); p0 = np.array([1.2, .25, .1]); r0 = res(p0)
J = np.column_stack([np.exp(-p0[1]*t35), -p0[0]*t35*np.exp(-p0[1]*t35), np.ones(35)])
pg = np.linalg.lstsq(J, -r0, rcond=None)[0]; print("costo inicial", cost(p0), "GN", cost(p0+pg), p0+pg)
for mu in (.1, 1, 3, 10):
    pl = np.linalg.solve(J.T @ J + mu*np.eye(3), -J.T @ r0); print("LM mu", mu, "costo", cost(p0+pl), p0+pl)
fB = least_squares(res, p0, method='lm'); print("ajuste final B", fB.x, fB.cost)

h("V020")
rng = np.random.default_rng(14); X = rng.multivariate_normal([1., -1.], [[2.5, 1.6], [1.6, 1.4]], size=180); m = X.mean(0); S = np.cov(X.T)
print("media", m, "S", S, "rho", S[0, 1]/np.sqrt(S[0, 0]*S[1, 1]))
w2, V2 = np.linalg.eigh(S); print("lambda", w2[::-1], "PVE", w2[::-1]/w2.sum(), "PC1", V2[:, 1], "angulo PC1", np.degrees(np.arctan2(abs(V2[1, 1]), abs(V2[0, 1]))))
for ang in (0, 90, np.degrees(np.arctan2(abs(V2[1, 1]), abs(V2[0, 1])))):
    u = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))]); print("var proyectada", round(ang, 2), u @ S @ u)
D = np.diag([1000, 1]); S2 = D @ S @ D; print("S tras x*1000", S2, "rho", S2[0, 1]/np.sqrt(S2[0, 0]*S2[1, 1]))
Xc = X - m; sv = np.linalg.svd(Xc, compute_uv=False); print("sigma Xc", sv, "sqrt(179 lambda)", np.sqrt(179*w2[::-1]))
Zk = np.outer(np.linalg.svd(Xc)[0][:, 0]*sv[0], np.linalg.svd(Xc)[2][0]); print("err rel rango1", np.linalg.norm(Xc-Zk)/np.linalg.norm(Xc), "sqrt(1-PVE1)", np.sqrt(1-w2[1]/w2.sum()))
rho = S[0, 1]/np.sqrt(S[0, 0]*S[1, 1]); Rm = np.corrcoef(X.T); wr, Vr = np.linalg.eigh(Rm); print("corr PVE", wr[::-1]/wr.sum(), "(1+rho)/2", (1+rho)/2, "PC1 estandarizada", Vr[:, 1])
print("cond S", np.linalg.cond(S), "cond Xc", np.linalg.cond(Xc), "cond Xc^2", np.linalg.cond(Xc)**2)
from scipy.stats import chi2
rng = np.random.default_rng(11); X3 = rng.multivariate_normal([0, 0], [[4, 1.6], [1.6, 1]], size=300); S3 = np.cov(X3.T); D2 = np.einsum('ij,jk,ik->i', X3-X3.mean(0), np.linalg.pinv(S3), X3-X3.mean(0))
w3 = np.linalg.eigvalsh(S3)[::-1]; print("conjunto 3 S", S3, "PVE", w3/w3.sum(), "umbral", chi2.ppf(.99, 2), "superan", int(np.sum(D2 > chi2.ppf(.99, 2))), "D2 max", D2.max())
