"""V020 — Encontrar la dirección que organiza los datos. Nueve escenas.

Guion canónico: ``Guiones/V020_PCA_ANALISIS_DE_DATOS`` (Matemáticas Aplicadas III).
Conjunto 1 y proceso de seis sensores del Cuaderno 11; los valores se recalculan aquí.
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada


# ---------------------------------------------------------------- datos verificados
_rng = np.random.default_rng(14)
X = _rng.multivariate_normal([1.0, -1.0], [[2.5, 1.6], [1.6, 1.4]], size=180)
M = len(X)
MU = X.mean(axis=0)
XC = X - MU
S = XC.T @ XC / (M - 1)
assert np.allclose(MU, [0.8895, -1.0262], atol=1e-4) and np.allclose(S, [[2.2321, 1.4687], [1.4687, 1.3357]], atol=1e-4)
RHO = S[0, 1] / np.sqrt(S[0, 0] * S[1, 1])
assert abs(RHO - 0.8506) < 1e-4
LAM, VEC = np.linalg.eigh(S)
LAM, VEC = LAM[::-1], VEC[:, ::-1]
W1 = VEC[:, 0] * np.sign(VEC[0, 0])
W2 = np.array([-W1[1], W1[0]])
ANG1 = np.degrees(np.arctan2(W1[1], W1[0]))
assert np.allclose(LAM, [3.3194, 0.2483], atol=1e-4) and np.allclose(W1, [0.8037, 0.5950], atol=1e-4) and abs(ANG1 - 36.5) < 0.05
PVE = LAM / LAM.sum()
assert np.allclose(PVE, [0.9304, 0.0696], atol=1e-4)
SIG = np.linalg.svd(XC, compute_uv=False)
assert np.allclose(SIG, np.sqrt((M - 1) * LAM)) and np.allclose(SIG, [24.376, 6.667], atol=1e-3)
EREL = np.linalg.norm(XC - np.outer(XC @ W1, W1)) / np.linalg.norm(XC)
assert abs(EREL - 0.2638) < 1e-4 and abs(EREL ** 2 - (1 - PVE[0])) < 1e-12
assert abs(SIG[0] / SIG[1] - 3.656) < 1e-3 and abs(np.linalg.cond(S) - 13.37) < 0.01


def var_dir(ang):
    w = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
    return float(w @ S @ w)


assert [round(var_dir(a), 3) for a in (0, 90, 36.5)] == [2.232, 1.336, 3.319]
SINV = np.linalg.inv(S)
_D2 = np.einsum("ij,jk,ik->i", XC, SINV, XC)
UMBRAL = float(np.percentile(_D2, 99))
PA, PB = np.array([3.5, 1.0]), np.array([-0.1, 0.3])
D2A, D2B = (PA - MU) @ SINV @ (PA - MU), (PB - MU) @ SINV @ (PB - MU)
assert abs(UMBRAL - 8.23) < 0.01 and abs(D2A - 3.31) < 0.01 and abs(D2B - 11.02) < 0.01
assert abs(np.linalg.norm(PA - MU) - 3.30) < 0.01 and abs(np.linalg.norm(PB - MU) - 1.65) < 0.01

# proceso de seis sensores (Cuaderno 11)
_r = np.random.default_rng(31)
_a, _b = _r.normal(size=300), _r.normal(size=300)
_C = np.array([[3.0, 0.2], [2.5, -0.1], [0.4, 1.8], [-0.2, 2.2], [1.5, 1.5], [0.8, -0.6]])
_XP = (np.c_[_a, _b] @ _C.T + 0.3 * _r.normal(size=(300, 6))) * np.array([1, 1, 0.5, 0.5, 10, 1.0]) + 50
_mu, _sd = _XP[:200].mean(0), _XP[:200].std(0, ddof=1)
_, _se, _Vt = np.linalg.svd((_XP[:200] - _mu) / _sd, full_matrices=False)
_P, _lk = _Vt[:2].T, _se[:2] ** 2 / 199


def _tq(x):
    z = (x - _mu) / _sd
    t = z @ _P
    return np.sum(t ** 2 / _lk, -1), np.sum((z - t @ _P.T) ** 2, -1)


_T0, _Q0 = _tq(_XP[:200])
LT2, LQ = np.percentile(_T0, 99), np.percentile(_Q0, 99)
_pr = _XP[200:].copy()
_pr[50:, 1] += 2.5
T2P, QP = _tq(_pr)
assert [np.mean(T2P[:50] > LT2), np.mean(QP[:50] > LQ), np.mean(T2P[50:] > LT2), np.mean(QP[50:] > LQ)] == [0.0, 0.02, 0.04, 0.94]


# ---------------------------------------------------------------- utilidades
def plano(x_range=(-4, 6), y_range=(-5, 3), unidad=0.55, nums=True):
    return Axes(x_range=[*x_range, 1], y_range=[*y_range, 1], x_length=(x_range[1] - x_range[0]) * unidad,
                y_length=(y_range[1] - y_range[0]) * unidad,
                axis_config={"color": GRID, "include_numbers": nums, "font_size": 14, "stroke_width": 1.5})


def nube(ax, P, color=CYAN, r=0.032, op=0.85):
    return VGroup(*[Dot(ax.c2p(*p), radius=r, color=color, fill_opacity=op) for p in P])


def elipse(ax, centro, c, color=AMBER, ancho=2.5):
    L = np.linalg.cholesky(S)
    t = np.linspace(0, 2 * np.pi, 160)
    pts = [ax.c2p(*(centro + np.sqrt(c) * L @ [np.cos(a), np.sin(a)])) for a in t]
    return VMobject(color=color, stroke_width=ancho).set_points_smoothly(pts)


def matriz(filas, escala=0.6, color=None):
    cuerpo = r"\\".join("&".join(f) for f in filas)
    return tex(r"\begin{bmatrix}" + cuerpo + r"\end{bmatrix}", escala, color)


# ---------------------------------------------------------------- escenas
class E01Nube(Narrada):
    episodio, numero = "V020", 1

    def construct(self):
        self.add(titulo("La nube tiene una dirección favorita"))
        ax = plano().move_to(LEFT * 2.4 + DOWN * 0.5)
        et = VGroup(tex("x_1", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("x_2", 0.5, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        self.cue("Imagina que cada punto")
        self.play(Create(ax), FadeIn(et), run_time=0.9)
        pts = nube(ax, X)
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.01), run_time=1.6)
        self.cue("Los puntos no llenan")
        self.play(Create(elipse(ax, MU, 2.0, FAINT, 2)), run_time=0.9)
        self.cue("Podríamos escoger el eje horizontal")
        ang = ValueTracker(0.0)

        def recta():
            w = np.array([np.cos(np.radians(ang.get_value())), np.sin(np.radians(ang.get_value()))])
            return Line(ax.c2p(*(MU - 4.2 * w)), ax.c2p(*(MU + 4.2 * w)), color=AMBER, stroke_width=3)

        lin = always_redraw(recta)
        lect = always_redraw(lambda: VGroup(
            tex(rf"\text{{ángulo}}={ang.get_value():5.1f}^\circ", 0.6),
            tex(rf"u^{{\mathsf T}}Su={var_dir(ang.get_value()):.3f}", 0.7, AMBER)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(RIGHT * 4.3 + UP * 1.6))
        self.play(Create(lin), FadeIn(lect), run_time=0.8)
        self.wait(0.4)
        self.play(ang.animate.set_value(90), run_time=1.4)
        self.wait(0.3)
        self.cue("Buscamos una dirección que conserve")
        self.play(ang.animate.set_value(36.5), run_time=1.4)
        marca = VGroup(tex(r"0^\circ:\ 2.232", 0.5, MUTED), tex(r"90^\circ:\ 1.336", 0.5, MUTED), tex(r"36.5^\circ:\ 3.319", 0.55, AMBER)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(RIGHT * 4.3 + DOWN * 0.3)
        self.play(FadeIn(marca), run_time=0.6)
        self.cue("Esa pregunta es el punto de partida")
        pca = txt("análisis de componentes principales (PCA)", 17, CYAN).move_to(RIGHT * 3.9 + DOWN * 1.8)
        self.play(FadeIn(pca), run_time=0.7)
        self.cierre()


class E02Centrar(Narrada):
    episodio, numero = "V020", 2

    def construct(self):
        self.add(titulo("Primero, el centro; después, la variación conjunta"))
        ax = plano(x_range=(-5, 6), y_range=(-5, 4), unidad=0.5).move_to(LEFT * 3.0 + DOWN * 0.5)
        pts = nube(ax, X)
        self.add(ax, pts)
        self.cue("Antes de buscar direcciones")
        cen = Dot(ax.c2p(*MU), color=RED, radius=0.08)
        lm = tex(r"\bar x=(0.8895,\,-1.0262)", 0.55, RED).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.play(FadeIn(cen, scale=1.8), FadeIn(lm), run_time=0.8)
        self.cue("Centrar significa restar")
        dv = ax.c2p(0, 0) - ax.c2p(*MU)
        self.play(pts.animate.shift(dv), cen.animate.move_to(ax.c2p(0, 0)), run_time=1.6)
        xc = tex(r"X_c=X-\mathbf 1\bar x^{\mathsf T}", 0.65).move_to(RIGHT * 3.6 + UP * 2.2)
        self.play(FadeIn(xc), run_time=0.6)
        self.cue("La matriz de covarianza reúne")
        sf = tex(r"S=\frac{X_c^{\mathsf T}X_c}{m-1},\quad m=180", 0.65).next_to(xc, DOWN, buff=0.35)
        sm = matriz([["2.2321", "1.4687"], ["1.4687", "1.3357"]], 0.7).next_to(sf, DOWN, buff=0.35)
        self.play(FadeIn(sf), run_time=0.7)
        self.play(FadeIn(sm), run_time=0.7)
        d1 = SurroundingRectangle(sm[0][1:7], color=MINT, buff=0.05)
        d2 = SurroundingRectangle(sm[0][-7:-1], color=MINT, buff=0.05)
        ld = txt("varianzas", 15, MINT).next_to(sm, DOWN, buff=0.25).align_to(sm, LEFT)
        self.play(Create(d1), Create(d2), FadeIn(ld), run_time=0.8)
        self.cue("Una covarianza positiva")
        o1 = SurroundingRectangle(sm[0][7:13], color=AMBER, buff=0.05)
        o2 = SurroundingRectangle(sm[0][-14:-7], color=AMBER, buff=0.05)
        lo = txt("covarianzas > 0: se desvían en el mismo sentido", 15, AMBER).next_to(ld, DOWN, buff=0.15).align_to(ld, LEFT)
        self.play(Create(o1), Create(o2), FadeIn(lo), run_time=0.8)
        self.cue("Su magnitud, sin embargo")
        un = txt("su tamaño depende de las unidades", 15, RED).next_to(lo, DOWN, buff=0.15).align_to(lo, LEFT)
        self.play(FadeIn(un), run_time=0.6)
        self.cierre()


class E03Correlacion(Narrada):
    episodio, numero = "V020", 3

    def construct(self):
        self.add(titulo("Correlación: la asociación en una escala común"))
        self.cue("Si cambiamos una variable de metros")
        izq = VGroup(txt("datos originales", 16, MUTED), matriz([["2.2321", "1.4687"], ["1.4687", "1.3357"]], 0.65)).arrange(DOWN, buff=0.25)
        der = VGroup(tex(r"x_1\times1000", 0.6, AMBER), matriz([[r"2.232\times10^{6}", "1468.7"], ["1468.7", "1.336"]], 0.65, AMBER)).arrange(DOWN, buff=0.25)
        fila = VGroup(izq, der).arrange(RIGHT, buff=1.6).move_to(UP * 1.2)
        fl = Arrow(izq.get_right(), der.get_left(), color=MUTED, buff=0.2)
        self.play(FadeIn(izq), run_time=0.6)
        self.play(GrowArrow(fl), FadeIn(der), run_time=1.0)
        self.cue("La correlación normaliza")
        rho = tex(r"\rho=\frac{s_{12}}{s_1\,s_2}\in[-1,1]", 0.8).move_to(DOWN * 1.0)
        self.play(Write(rho), run_time=1.0)
        r1 = tex(r"\rho\approx0.8506", 0.7, CYAN).next_to(izq, DOWN, buff=0.35)
        r2 = tex(r"\rho\approx0.8506", 0.7, CYAN).next_to(der, DOWN, buff=0.35)
        self.cue("En el experimento del cuaderno")
        self.play(FadeIn(r1), run_time=0.5)
        self.play(TransformFromCopy(r1, r2), run_time=0.8)
        self.cue("Tampoco significa")
        avisos = VGroup(txt("asociación lineal positiva marcada", 16, MINT), txt("no prueba causalidad", 16, RED),
                        txt("no significa puntos sobre una recta", 16, RED)).arrange(DOWN, buff=0.15).move_to(DOWN * 2.6)
        self.play(LaggedStart(*[FadeIn(a) for a in avisos], lag_ratio=0.3), run_time=1.2)
        self.cierre()


class E04Maximo(Narrada):
    episodio, numero = "V020", 4

    def construct(self):
        self.add(titulo("De la pregunta geométrica a un problema de máximo"))
        ax = plano(x_range=(-4, 4), y_range=(-3, 3), unidad=0.55, nums=False).move_to(LEFT * 3.6 + DOWN * 0.2)
        pts = nube(ax, XC, CYAN, 0.028, 0.6)
        self.add(ax, pts)
        ang = ValueTracker(0.0)
        w = lambda: np.array([np.cos(np.radians(ang.get_value())), np.sin(np.radians(ang.get_value()))])
        self.cue("Tomemos una dirección unitaria")
        flecha = always_redraw(lambda: Arrow(ax.c2p(0, 0), ax.c2p(*(1.8 * w())), buff=0, color=AMBER, stroke_width=5))
        proy = always_redraw(lambda: VGroup(*[Dot(ax.c2p(*((p @ w()) * w())), radius=0.025, color=AMBER) for p in XC[::3]]))
        self.play(GrowArrow(flecha), run_time=0.6)
        self.add(proy)
        fq = tex(r"\operatorname{Var}(X_cu)=u^{\mathsf T}Su", 0.65).move_to(RIGHT * 3.4 + UP * 2.3)
        self.play(FadeIn(fq), run_time=0.6)
        g = Axes(x_range=[0, 180, 45], y_range=[0, 3.6, 1], x_length=5.0, y_length=2.4,
                 axis_config={"color": GRID, "include_numbers": True, "font_size": 13}).move_to(RIGHT * 3.4 + DOWN * 0.1)
        gl = tex(r"\theta\ (^\circ)", 0.45, MUTED).next_to(g.x_axis.get_end(), DOWN, buff=0.08)
        curva_v = g.plot(var_dir, x_range=[0, 180], color=CYAN)
        mov = always_redraw(lambda: Dot(g.c2p(ang.get_value(), var_dir(ang.get_value())), color=AMBER, radius=0.07))
        self.play(Create(g), FadeIn(gl), Create(curva_v), run_time=1.0)
        self.add(mov)
        self.play(ang.animate.set_value(140), run_time=2.0)
        self.cue("Queremos maximizar esa cantidad")
        prob = tex(r"\max_u\ u^{\mathsf T}Su\quad\text{s.a.}\ u^{\mathsf T}u=1", 0.6).next_to(g, DOWN, buff=0.35)
        self.play(FadeIn(prob), run_time=0.7)
        self.cue("La condición de máximo")
        lag = tex(r"\nabla\big(u^{\mathsf T}Su-\lambda(u^{\mathsf T}u-1)\big)=0\ \Rightarrow\ Su=\lambda u", 0.55, MINT).next_to(prob, DOWN, buff=0.25)
        self.play(Write(lag), run_time=1.2)
        self.play(ang.animate.set_value(ANG1), run_time=1.5)
        vals = tex(r"\lambda_1\approx3.3194,\ \lambda_2\approx0.2483,\ u_1\approx(0.8037,\,0.5950)", 0.5, AMBER).next_to(ax, DOWN, buff=0.2)
        self.play(FadeIn(vals), run_time=0.6)
        self.cue("Ahora la diagonal inclinada")
        self.play(Circumscribe(mov, color=AMBER, shape=Circle), run_time=1.0)
        self.cierre()


class E05Conserva(Narrada):
    episodio, numero = "V020", 5

    def construct(self):
        self.add(titulo("La dirección principal y lo que conserva"))
        ax = plano(x_range=(-4, 4), y_range=(-3, 3), unidad=0.62, nums=False).move_to(LEFT * 3.4 + DOWN * 0.4)
        pts = nube(ax, XC, CYAN, 0.03)
        eje = Line(ax.c2p(*(-4.2 * W1)), ax.c2p(*(4.2 * W1)), color=AMBER, stroke_width=3)
        self.add(ax, pts, eje)
        self.cue("En la muestra sintética reproducible")
        b = Axes(x_range=[0, 3, 1], y_range=[0, 100, 25], x_length=2.6, y_length=2.6,
                 axis_config={"color": GRID, "font_size": 13}, y_axis_config={"include_numbers": True}).move_to(RIGHT * 2.6 + UP * 0.5)
        r1 = Rectangle(width=0.6, height=PVE[0] * 100 * b.y_axis.get_unit_size(), color=AMBER, fill_opacity=0.8).move_to(b.c2p(1, PVE[0] * 50))
        r2 = Rectangle(width=0.6, height=PVE[1] * 100 * b.y_axis.get_unit_size(), color=VIOLET, fill_opacity=0.8).move_to(b.c2p(2, PVE[1] * 50))
        lb = VGroup(tex(r"93.04\%", 0.45, AMBER).next_to(r1, UP, buff=0.08), tex(r"6.96\%", 0.45, VIOLET).next_to(r2, UP, buff=0.08),
                    tex("PC_1", 0.45).next_to(b.c2p(1, 0), DOWN, buff=0.12), tex("PC_2", 0.45).next_to(b.c2p(2, 0), DOWN, buff=0.12))
        self.play(Create(b), GrowFromEdge(r1, DOWN), GrowFromEdge(r2, DOWN), FadeIn(lb), run_time=1.4)
        self.cue("Pero reducir dos coordenadas")
        sub = XC[::2]
        segs = VGroup(*[Line(ax.c2p(*p), ax.c2p(*((p @ W1) * W1)), color=RED, stroke_width=1.2) for p in sub])
        self.play(Create(segs), run_time=1.2)
        sel = VGroup(*[pts[i] for i in range(0, M, 2)])
        self.play(*[d.animate.move_to(ax.c2p(*((p @ W1) * W1))) for d, p in zip(sel, sub)], run_time=1.6)
        perd = txt("se pierde la componente perpendicular", 15, RED).next_to(ax, DOWN, buff=0.2)
        self.play(FadeIn(perd), run_time=0.5)
        self.cue("La proporción de varianza explicada")
        f1 = tex(r"\mathrm{PVE}_1=\frac{\lambda_1}{\lambda_1+\lambda_2}", 0.6).move_to(RIGHT * 4.9 + UP * 1.3)
        f2 = tex(r"e_{\mathrm{rel}}=\frac{\|X_c-X_cu_1u_1^{\mathsf T}\|_F}{\|X_c\|_F}\approx0.2638", 0.55).move_to(RIGHT * 3.6 + DOWN * 1.9)
        self.play(FadeIn(f1), run_time=0.6)
        self.play(FadeIn(f2), run_time=0.7)
        self.cue("Con datos centrados")
        f3 = tex(r"e_{\mathrm{rel}}^2=1-\mathrm{PVE}_1=0.0696", 0.6, MINT).next_to(f2, DOWN, buff=0.25)
        self.play(Write(f3), run_time=0.9)
        self.cierre()


class E06SVD(Narrada):
    episodio, numero = "V020", 6

    def construct(self):
        self.add(titulo("La SVD llega a la misma dirección desde los datos"))
        self.cue("Hay otra ruta")
        r1 = VGroup(tex(r"S=\frac{X_c^{\mathsf T}X_c}{m-1}", 0.7), tex(r"\longrightarrow", 0.7, MUTED), tex(r"Su=\lambda u", 0.7, CYAN)).arrange(RIGHT, buff=0.35)
        r2 = VGroup(tex(r"X_c", 0.7), tex(r"\longrightarrow", 0.7, MUTED), tex(r"X_c=U\Sigma V^{\mathsf T}", 0.7, AMBER)).arrange(RIGHT, buff=0.35)
        rutas = VGroup(VGroup(txt("ruta 1: covarianza", 15, CYAN), r1).arrange(DOWN, buff=0.2),
                       VGroup(txt("ruta 2: datos centrados", 15, AMBER), r2).arrange(DOWN, buff=0.2)).arrange(DOWN, buff=0.6).move_to(LEFT * 2.6 + UP * 0.9)
        self.play(FadeIn(rutas[0]), run_time=0.8)
        self.play(FadeIn(rutas[1]), run_time=0.8)
        self.cue("Los vectores singulares derechos")
        rel = VGroup(tex(r"\text{columnas de }V=\text{direcciones principales}", 0.55),
                     tex(r"\sigma_i=\sqrt{(m-1)\lambda_i}", 0.65, MINT),
                     tex(r"\sigma\approx(24.38,\ 6.67),\quad m-1=179", 0.55)).arrange(DOWN, buff=0.25).move_to(RIGHT * 3.6 + UP * 1.0)
        self.play(LaggedStart(*[FadeIn(r) for r in rel], lag_ratio=0.35), run_time=1.6)
        self.cue("Calcular la SVD directamente")
        kap = VGroup(tex(r"\kappa(X_c)\approx3.656", 0.65, AMBER), tex(r"\kappa(S)\approx13.37=\kappa(X_c)^2", 0.65, RED)).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.6)
        self.play(FadeIn(kap[0]), run_time=0.6)
        self.play(FadeIn(kap[1]), run_time=0.6)
        adv = txt("relacionadas, pero no la misma operación sobre cualquier matriz", 16, MUTED).next_to(kap, DOWN, buff=0.35)
        self.play(FadeIn(adv), run_time=0.6)
        self.cierre()


class E07Estandarizar(Narrada):
    episodio, numero = "V020", 7

    def construct(self):
        self.add(titulo("Centrar no es lo mismo que estandarizar"))
        Z = XC / np.sqrt(np.diag(S))
        lz, vz = np.linalg.eigh(np.corrcoef(X, rowvar=False))
        wz = vz[:, -1] * np.sign(vz[0, -1])
        assert np.allclose(wz, [np.sqrt(0.5)] * 2) and np.allclose(lz[::-1] / 2, [(1 + RHO) / 2, (1 - RHO) / 2])
        a1 = plano(x_range=(-4, 4), y_range=(-3, 3), unidad=0.5, nums=False).move_to(LEFT * 3.4 + UP * 0.1)
        a2 = plano(x_range=(-4, 4), y_range=(-3, 3), unidad=0.5, nums=False).move_to(RIGHT * 3.4 + UP * 0.1)
        t1 = txt("centrado", 16, CYAN).next_to(a1, UP, buff=0.1)
        t2 = txt("estandarizado", 16, MINT).next_to(a2, UP, buff=0.1)
        self.cue("ocurre si las variables")
        self.play(Create(a1), FadeIn(t1), FadeIn(nube(a1, XC, CYAN, 0.025)), run_time=1.0)
        self.cue("Esto puede ser apropiado")
        self.play(Create(a2), FadeIn(t2), FadeIn(nube(a2, Z, MINT, 0.025)), run_time=1.0)
        fz = tex(r"z_{ij}=\frac{x_{ij}-\bar x_j}{s_j}", 0.55).move_to(DOWN * 0.1)
        self.play(FadeIn(fz), run_time=0.5)
        self.cue("En el mismo experimento")
        e1 = Line(a1.c2p(*(-3.8 * W1)), a1.c2p(*(3.8 * W1)), color=AMBER, stroke_width=3)
        e2 = Line(a2.c2p(*(-3.8 * wz)), a2.c2p(*(3.8 * wz)), color=AMBER, stroke_width=3)
        self.play(Create(e1), Create(e2), run_time=1.0)
        v1 = VGroup(tex(r"\mathrm{PVE}=(93.04\%,\ 6.96\%)", 0.5, CYAN), tex(r"u_1\approx(0.8037,\,0.5950)", 0.5)).arrange(DOWN, buff=0.12).next_to(a1, DOWN, buff=0.2)
        v2 = VGroup(tex(r"\mathrm{PVE}=\big(\tfrac{1+\rho}{2},\tfrac{1-\rho}{2}\big)=(92.53\%,\ 7.47\%)", 0.5, MINT),
                    tex(r"u_1=(0.7071,\,0.7071)\ \text{para todo }\rho", 0.5)).arrange(DOWN, buff=0.12).next_to(a2, DOWN, buff=0.2)
        self.play(FadeIn(v1), FadeIn(v2), run_time=1.0)
        self.cue("No existe una opción")
        msg = txt("justificar qué geometría queremos analizar", 17, AMBER).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(msg), run_time=0.6)
        self.cierre()


class E08Fuga(Narrada):
    episodio, numero = "V020", 8

    def construct(self):
        self.add(titulo("Reducir dimensión sin fugas de información"))
        self.cue("PCA organiza la variabilidad")
        nc = txt("organiza la variabilidad; no descubre causas", 17, MUTED).move_to(UP * 2.3)
        self.play(FadeIn(nc), run_time=0.6)
        self.cue("Si calculamos la media")
        ent = VGroup(Rectangle(width=3.2, height=0.6, color=CYAN, fill_opacity=0.3), txt("entrenamiento (20)", 15, CYAN))
        pru = VGroup(Rectangle(width=3.2, height=0.6, color=VIOLET, fill_opacity=0.3), txt("datos nuevos (20)", 15, VIOLET))
        for g in (ent, pru):
            g[1].move_to(g[0])
        barra = VGroup(ent, pru).arrange(RIGHT, buff=0).move_to(UP * 1.2)
        dim = tex(r"40\times30", 0.55, MUTED).next_to(barra, LEFT, buff=0.3)
        self.play(FadeIn(barra), FadeIn(dim), run_time=0.8)
        pipe = VGroup(*[VGroup(panel(2.1, 0.6, MINT), txt(t, 14, MINT)) for t in ("escalador", "PCA, k = 2")]).arrange(RIGHT, buff=0.5)
        for g in pipe:
            g[1].move_to(g[0])
        pipe.add(Arrow(pipe[0].get_right(), pipe[1].get_left(), buff=0.05, color=MINT))
        pipe.move_to(DOWN * 0.1)
        self.play(FadeIn(pipe), run_time=0.7)
        hon = CurvedArrow(ent.get_bottom() + DOWN * 0.05, pipe.get_top() + LEFT * 1.0 + UP * 0.05, color=CYAN, angle=0.5)
        fug = CurvedArrow(pru.get_bottom() + DOWN * 0.05, pipe.get_top() + RIGHT * 1.0 + UP * 0.05, color=RED, angle=-0.5)
        self.play(Create(hon), run_time=0.6)
        self.play(Create(fug), run_time=0.6)
        lf = txt("fuga: el ajuste ya vio los datos nuevos", 15, RED).next_to(fug, RIGHT, buff=0.2)
        self.play(FadeIn(lf), run_time=0.5)
        self.cue("En un ejemplo de cuarenta registros")
        g = Axes(x_range=[0, 3, 1], y_range=[0, 1.2, 0.4], x_length=3.4, y_length=1.8,
                 axis_config={"color": GRID, "font_size": 13}, y_axis_config={"include_numbers": True}).move_to(DOWN * 2.3)
        b1 = Rectangle(width=0.7, height=1.055 * g.y_axis.get_unit_size(), color=CYAN, fill_opacity=0.8).move_to(g.c2p(1, 1.055 / 2))
        b2 = Rectangle(width=0.7, height=0.853 * g.y_axis.get_unit_size(), color=RED, fill_opacity=0.8).move_to(g.c2p(2, 0.853 / 2))
        lb = VGroup(tex("1.055", 0.45, CYAN).next_to(b1, UP, buff=0.05), tex("0.853", 0.45, RED).next_to(b2, UP, buff=0.05),
                    txt("honesto", 13, CYAN).next_to(g.c2p(1, 0), DOWN, buff=0.1), txt("con fuga", 13, RED).next_to(g.c2p(2, 0), DOWN, buff=0.1))
        lg = txt("error cuadrático medio de reconstrucción\nen datos nuevos", 14, MUTED).next_to(g, RIGHT, buff=0.4)
        self.play(Create(g), GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(lb), FadeIn(lg), run_time=1.4)
        self.cue("La cifra con fuga")
        self.play(Circumscribe(b2, color=RED), run_time=1.0)
        self.cierre()


class E09Vigilar(Narrada):
    episodio, numero = "V020", 9

    def construct(self):
        self.add(titulo("Vigilar un proceso; una componente no es una causa"))
        ax = plano(x_range=(-3, 6), y_range=(-5, 3), unidad=0.5, nums=True).move_to(LEFT * 3.7 + DOWN * 0.3)
        self.cue("Las componentes también sirven")
        self.play(Create(ax), FadeIn(nube(ax, X, CYAN, 0.025, 0.6)), run_time=1.0)
        f = tex(r"D^2=(x-\bar x)^{\mathsf T}S^{-1}(x-\bar x)", 0.55).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.play(FadeIn(f), run_time=0.6)
        self.cue("Un punto a tres coma tres")
        cen = Dot(ax.c2p(*MU), color=MUTED, radius=0.05)
        da = Dot(ax.c2p(*PA), color=MINT, radius=0.09)
        db = Dot(ax.c2p(*PB), color=RED, radius=0.09)
        la = tex(r"\|d\|=3.30,\ D^2=3.31", 0.45, MINT).next_to(da, UR, buff=0.05)
        lb = tex(r"\|d\|=1.65,\ D^2=11.02", 0.45, RED).next_to(db, UP, buff=0.45).shift(LEFT * 1.35)
        self.play(FadeIn(cen), FadeIn(da, scale=1.6), FadeIn(la), run_time=0.8)
        self.play(FadeIn(db, scale=1.6), FadeIn(lb), run_time=0.8)
        self.cue("El umbral se toma")
        el = elipse(ax, MU, UMBRAL, AMBER)
        lu = tex(r"D^2=8.23\ (\text{percentil }99)", 0.45, AMBER).next_to(ax, DOWN, buff=0.15)
        self.play(Create(el), FadeIn(lu), run_time=1.2)
        self.cue("En un proceso con seis sensores")
        g1 = Axes(x_range=[0, 100, 25], y_range=[0, 14, 7], x_length=5.0, y_length=1.6,
                  axis_config={"color": GRID, "font_size": 12}, y_axis_config={"include_numbers": True}).move_to(RIGHT * 3.6 + UP * 1.2)
        g2 = Axes(x_range=[0, 100, 25], y_range=[0, 3.5, 1], x_length=5.0, y_length=1.6,
                  axis_config={"color": GRID, "font_size": 12}, y_axis_config={"include_numbers": True}).move_to(RIGHT * 3.6 + DOWN * 1.2)
        lg = VGroup(tex("T^2", 0.5, CYAN).next_to(g1, LEFT, buff=0.15), tex("Q", 0.5, VIOLET).next_to(g2, LEFT, buff=0.15))
        p1 = VGroup(*[Dot(g1.c2p(i, min(v, 14)), radius=0.025, color=CYAN) for i, v in enumerate(T2P)])
        p2 = VGroup(*[Dot(g2.c2p(i, min(v, 3.5)), radius=0.025, color=VIOLET) for i, v in enumerate(QP)])
        u1 = DashedLine(g1.c2p(0, LT2), g1.c2p(100, LT2), color=RED)
        u2 = DashedLine(g2.c2p(0, LQ), g2.c2p(100, LQ), color=RED)
        falla = VGroup(DashedLine(g1.c2p(50, 0), g1.c2p(50, 14), color=MUTED, stroke_width=1.5), DashedLine(g2.c2p(50, 0), g2.c2p(50, 3.5), color=MUTED, stroke_width=1.5))
        lfa = txt("T salida +2.5 °C", 13, MUTED).next_to(g1.c2p(50, 14), UP, buff=0.05)
        self.play(Create(g1), Create(g2), FadeIn(lg), Create(u1), Create(u2), run_time=1.0)
        self.play(FadeIn(p1), FadeIn(p2), Create(falla), FadeIn(lfa), run_time=1.2)
        res = VGroup(tex(r"T^2:\ \text{detecta }4\%", 0.45, CYAN).next_to(g1, DOWN, buff=0.05).align_to(g1, RIGHT),
                     tex(r"Q:\ \text{detecta }94\%", 0.45, VIOLET).next_to(g2, DOWN, buff=0.05).align_to(g2, RIGHT))
        self.play(FadeIn(res), run_time=0.6)
        self.cue("Aun así")
        fin = txt("una componente es una dirección de variación, no una causa", 16, AMBER).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(fin), run_time=0.6)
        self.cierre()
