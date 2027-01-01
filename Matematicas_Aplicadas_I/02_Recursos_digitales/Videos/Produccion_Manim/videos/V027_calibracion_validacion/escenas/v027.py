"""V027 — Ajustar parámetros no significa descubrir la verdad. Ocho escenas.

Guion canónico: ``Guiones/V027_CALIBRACION_VALIDACION`` (Matemáticas Aplicadas IV).
Los datos se generan exactamente como en el Cuaderno 12 (semilla 2026).
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

from estudio.estilo import AMBER, CYAN, FAINT, GRID, MINT, MUTED, RED, VIOLET, panel, tex, titulo, txt
from estudio.narrado import Narrada

T = np.linspace(0, 10, 51)
TH_V = np.array([0.45, 0.18])


def simular(theta, tiempos):
    k12, k2 = theta
    s = solve_ivp(lambda tau, X: [-k12 * X[0], k12 * X[0] - k2 * X[1]], (0.0, float(tiempos[-1])), [1.0, 0.0],
                  t_eval=tiempos, rtol=1e-9, atol=1e-11)
    return s.y.T


def x_cerrada(theta, t):
    k12, k2 = theta
    return np.exp(-k12 * t), k12 / (k2 - k12) * (np.exp(-k12 * t) - np.exp(-k2 * t))


_rng = np.random.default_rng(2026)
XOBS = simular(TH_V, T) + _rng.normal(0, 0.008, size=(T.size, 2))
VAL = np.arange(T.size) % 5 == 0
ENT = ~VAL
AJ = least_squares(lambda th: (simular(th, T[ENT]) - XOBS[ENT]).ravel(), x0=[0.3, 0.3], bounds=([1e-4, 1e-4], [2.0, 2.0]))
XAJ = simular(AJ.x, T)
RMSE_E = np.sqrt(np.mean((XAJ[ENT] - XOBS[ENT]) ** 2))
RMSE_V = np.sqrt(np.mean((XAJ[VAL] - XOBS[VAL]) ** 2))
SV = np.linalg.svd(AJ.jac, compute_uv=False)
_m = ENT & (T <= 1.5)
AJ15 = least_squares(lambda th: (simular(th, T[_m]) - XOBS[_m]).ravel(), x0=AJ.x, bounds=([1e-4, 1e-4], [2.0, 2.0]))
SV15 = np.linalg.svd(AJ15.jac, compute_uv=False)
Y2 = XOBS[:, 1]
FA = least_squares(lambda th: simular(th, T[ENT])[:, 1] - Y2[ENT], x0=[0.3, 0.3], bounds=([1e-4, 1e-4], [2.0, 2.0]))
ALT = lambda p, tt: p[0] * tt * np.exp(-p[1] * tt)
FB = least_squares(lambda p: ALT(p, T[ENT]) - Y2[ENT], x0=[0.5, 0.3])
PA, PB = simular(FA.x, T)[:, 1], ALT(FB.x, T)


def stats(pred):
    re, rv = pred[ENT] - Y2[ENT], pred[VAL] - Y2[VAL]
    return np.sqrt(np.mean(re ** 2)), np.sqrt(np.mean(rv ** 2)), np.corrcoef(re[:-1], re[1:])[0, 1], re


SA, SB = stats(PA), stats(PB)
assert np.allclose(AJ.x, [0.45165, 0.17907], atol=5e-6)
assert abs(RMSE_E - 0.00802) < 5e-6 and abs(RMSE_V - 0.00874) < 5e-6
assert np.allclose(SV, [8.98, 3.93], atol=5e-3) and abs(SV[0] / SV[1] - 2.28) < 5e-3
assert np.allclose(SV15, [1.76, 0.32], atol=5e-3) and SV[1] / SV15[1] > 10
assert abs(SA[1] - 0.0073) < 1e-4 and abs(SA[2] + 0.12) < 5e-3 and abs(SB[1] - 0.0093) < 1e-4 and abs(SB[2] - 0.18) < 5e-3
assert SB[0] > SA[0] and SB[0] < 1.2 * 0.008
assert np.allclose(simular(TH_V, T), np.column_stack(x_cerrada(TH_V, T)), atol=1e-8)


def ejes(ancho=5.6, alto=3.2, ymax=1.0, paso=0.25):
    return Axes(x_range=[0, 10, 2], y_range=[0, ymax, paso], x_length=ancho, y_length=alto,
                axis_config={"color": GRID, "include_numbers": True, "font_size": 12})


def curva(ax, t, y, color, ancho=3):
    return VMobject(color=color, stroke_width=ancho).set_points_smoothly([ax.c2p(a, b) for a, b in zip(t, y)])


def puntos(ax, t, y, color, r=0.035, op=1.0):
    return VGroup(*[Dot(ax.c2p(a, b), radius=r, color=color, fill_opacity=op) for a, b in zip(t, y)])


def comp(nombre, color):
    g = VGroup(RoundedRectangle(width=1.7, height=1.1, corner_radius=0.15, color=color, fill_opacity=0.12), tex(nombre, 0.8, color))
    g[1].move_to(g[0])
    return g


class E01Compartimentos(Narrada):
    episodio, numero = "V027", 1

    def construct(self):
        self.add(titulo("Tenemos trayectorias, pero no conocemos sus parámetros"))
        c1, c2 = comp("x_1", CYAN), comp("x_2", AMBER)
        VGroup(c1, c2).arrange(RIGHT, buff=2.2).move_to(LEFT * 3.2 + UP * 1.2)
        self.cue("Dos compartimentos intercambian")
        self.play(FadeIn(c1), FadeIn(c2), run_time=0.8)
        f12 = Arrow(c1.get_right(), c2.get_left(), color=MUTED, buff=0.1)
        l12 = tex(r"k_{12}\,x_1", 0.55, MUTED).next_to(f12, UP, buff=0.08)
        self.cue("En el primero, la cantidad disminuye")
        self.play(GrowArrow(f12), FadeIn(l12), run_time=0.8)
        f2 = Arrow(c2.get_bottom(), c2.get_bottom() + DOWN * 1.0, color=RED, buff=0.05)
        l2 = tex(r"k_2\,x_2", 0.55, RED).next_to(f2, RIGHT, buff=0.1)
        self.cue("En el segundo, la cantidad aumenta")
        self.play(GrowArrow(f2), FadeIn(l2), run_time=0.8)
        ax = ejes(5.0, 2.8).move_to(RIGHT * 3.4 + DOWN * 0.3)
        lt = tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1)
        self.cue("Podemos medir ambas cantidades")
        self.play(Create(ax), FadeIn(lt), run_time=0.6)
        self.play(FadeIn(puntos(ax, T, XOBS[:, 0], CYAN)), FadeIn(puntos(ax, T, XOBS[:, 1], AMBER)), run_time=1.0)
        self.cue("pero no conocemos las dos tasas")
        q = VGroup(tex(r"k_{12}=\ ?", 0.65, MUTED), tex(r"k_2=\ ?", 0.65, MUTED)).arrange(RIGHT, buff=0.6).next_to(VGroup(c1, c2), DOWN, buff=1.5)
        self.play(FadeIn(q), run_time=0.6)
        self.cue("El problema ya no es simular hacia adelante")
        m = txt("de las observaciones a los parámetros", 17, AMBER).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E02Modelo(Narrada):
    episodio, numero = "V027", 2

    def construct(self):
        self.add(titulo("Primero construimos el modelo dinámico"))
        e1 = tex(r"x_1'=-k_{12}\,x_1", 0.85, CYAN)
        e2 = tex(r"x_2'=k_{12}\,x_1-k_2\,x_2", 0.85, AMBER)
        VGroup(e1, e2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(LEFT * 3.0 + UP * 1.4)
        self.cue("El primer compartimento sigue una caída exponencial")
        self.play(Write(e1), run_time=0.9)
        s1 = tex(r"x_1(t)=e^{-k_{12}t}", 0.65, CYAN).next_to(e1, RIGHT, buff=0.7)
        self.play(FadeIn(s1), run_time=0.6)
        self.cue("El segundo recibe esa transferencia")
        self.play(Write(e2), run_time=0.9)
        self.cue("Las constantes k uno dos y k dos")
        r1 = SurroundingRectangle(e2[0][4:9], color=MINT, buff=0.06)
        r2 = SurroundingRectangle(e2[0][10:], color=RED, buff=0.06)
        lm = VGroup(txt("transferencia", 14, MINT).next_to(r1, DOWN, buff=0.12), txt("pérdida propia", 14, RED).next_to(r2, DOWN, buff=0.12))
        self.play(Create(r1), Create(r2), FadeIn(lm), run_time=0.9)
        gen = tex(r"k_{12}=0.45,\ \ k_2=0.18\quad(\text{valores generadores, experimento sintético})", 0.55, MUTED).next_to(VGroup(e1, e2), DOWN, buff=1.0).shift(RIGHT * 2.6)
        self.play(FadeIn(gen), run_time=0.6)
        self.cue("Si una medición observa solo el primer compartimento")
        q = txt("¿qué diría x₁ sobre la pérdida del segundo?", 17, AMBER).next_to(gen, DOWN, buff=0.6)
        self.play(FadeIn(q), Indicate(s1, color=CYAN), run_time=0.9)
        self.cue("Todavía no ajustemos nada")
        self.wait(0.3)
        self.cierre()


class E03Residuos(Narrada):
    episodio, numero = "V027", 3

    def construct(self):
        self.add(titulo("El optimizador compara observaciones y predicciones"))
        ax = ejes(7.0, 3.6).move_to(LEFT * 2.2 + DOWN * 0.5)
        lt = tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1)
        self.add(ax, lt, puntos(ax, T[ENT], XOBS[ENT, 0], CYAN), puntos(ax, T[ENT], XOBS[ENT, 1], AMBER))
        self.cue("Para cada par de parámetros")
        th0 = np.array([0.3, 0.3])
        tt = np.linspace(0, 10, 300)
        p0 = x_cerrada(th0, tt)
        g1, g2 = curva(ax, tt, p0[0], CYAN, 2), curva(ax, tt, p0[1], AMBER, 2)
        lth = tex(r"\theta=(0.3,\ 0.3)", 0.55, MUTED).next_to(ax, UP, buff=0.1).align_to(ax, RIGHT)
        self.play(Create(g1), Create(g2), FadeIn(lth), run_time=1.2)
        self.cue("la diferencia es un residuo")
        pr = x_cerrada(th0, T[ENT])
        res = VGroup(*[Line(ax.c2p(a, b), ax.c2p(a, c), color=RED, stroke_width=2) for a, b, c in zip(T[ENT], XOBS[ENT, 1], pr[1])],
                     *[Line(ax.c2p(a, b), ax.c2p(a, c), color=RED, stroke_width=2) for a, b, c in zip(T[ENT], XOBS[ENT, 0], pr[0])])
        self.play(LaggedStart(*[Create(r) for r in res], lag_ratio=0.02), run_time=1.2)
        self.cue("Juntamos todos los residuos")
        f = VGroup(tex(r"r_i(\theta)=x_{\text{modelo}}(t_i;\theta)-x_i^{\text{obs}}", 0.55),
                   tex(r"\min_{\theta=(k_{12},k_2)}\ \tfrac12\|r(\theta)\|^2", 0.6, AMBER)).arrange(DOWN, buff=0.3).to_edge(RIGHT, buff=0.3).shift(UP * 0.6)
        self.play(FadeIn(f), run_time=0.9)
        self.cue("Como el modelo depende de los parámetros")
        pa = x_cerrada(AJ.x, tt)
        self.play(FadeOut(res), Transform(g1, curva(ax, tt, pa[0], CYAN, 2)), Transform(g2, curva(ax, tt, pa[1], AMBER, 2)),
                  Transform(lth, tex(r"\hat\theta\ \text{(mínimos cuadrados no lineales)}", 0.5, MINT).next_to(ax, UP, buff=0.1).align_to(ax, RIGHT)), run_time=1.4)
        self.cierre()


class E04Jacobiano(Narrada):
    episodio, numero = "V027", 4

    def construct(self):
        self.add(titulo("La sensibilidad está en el Jacobiano de residuos"))
        self.cue("El Jacobiano describe cuánto cambia")
        j = tex(r"J_r(\theta)=\frac{\partial r}{\partial\theta}=\Big[\ \frac{\partial r}{\partial k_{12}}\ \ \Big|\ \ \frac{\partial r}{\partial k_2}\ \Big]", 0.75).move_to(UP * 2.0)
        self.play(Write(j), run_time=1.0)
        self.cue("Una columna corresponde a la sensibilidad")
        tt = np.linspace(0, 10, 300)
        h = 1e-6
        d12 = (np.array(x_cerrada(AJ.x + [h, 0], tt)) - np.array(x_cerrada(AJ.x - [h, 0], tt))) / (2 * h)
        d2 = (np.array(x_cerrada(AJ.x + [0, h], tt)) - np.array(x_cerrada(AJ.x - [0, h], tt))) / (2 * h)
        ax = Axes(x_range=[0, 10, 2], y_range=[-2.5, 1.0, 0.5], x_length=6.0, y_length=3.2, axis_config={"color": GRID, "include_numbers": True, "font_size": 11}).move_to(LEFT * 2.6 + DOWN * 1.1)
        lt = tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1)
        self.play(Create(ax), FadeIn(lt), run_time=0.6)
        c12 = VGroup(curva(ax, tt, d12[0], CYAN, 2.5), curva(ax, tt, d12[1], AMBER, 2.5))
        c2 = curva(ax, tt, d2[1], RED, 2.5)
        ley = VGroup(tex(r"\partial x_1/\partial k_{12}", 0.45, CYAN), tex(r"\partial x_2/\partial k_{12}", 0.45, AMBER), tex(r"\partial x_2/\partial k_2", 0.45, RED)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.2).shift(DOWN * 0.6)
        self.play(Create(c12), FadeIn(ley[:2]), run_time=1.2)
        self.cue("otra, frente a k dos")
        self.play(Create(c2), FadeIn(ley[2]), run_time=0.9)
        self.cue("Si ambas columnas apuntan casi en la misma dirección")
        o = VGroup(Arrow(ORIGIN, RIGHT * 1.4 + UP * 0.2, color=CYAN, buff=0), Arrow(ORIGIN, RIGHT * 1.4 + UP * 0.35, color=RED, buff=0)).move_to(RIGHT * 4.4 + UP * 0.6)
        lo = txt("columnas casi paralelas:\nefectos parecidos en los datos", 14, MUTED).next_to(o, DOWN, buff=0.2)
        self.play(GrowArrow(o[0]), GrowArrow(o[1]), FadeIn(lo), run_time=0.9)
        self.cue("Los valores singulares del Jacobiano")
        sv = tex(r"J_r=U\Sigma V^{\mathsf T}:\ \ V\ \text{da las combinaciones de parámetros}", 0.55, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(sv), run_time=0.8)
        self.cierre()


class E05Invisible(Narrada):
    episodio, numero = "V027", 5

    def construct(self):
        self.add(titulo("Un parámetro puede ser invisible si no observamos el estado adecuado"))
        self.cue("En este modelo hay una prueba clara")
        e1 = tex(r"x_1'=-k_{12}\,x_1\ \ \Rightarrow\ \ x_1(t)=e^{-k_{12}t}", 0.75, CYAN).move_to(UP * 2.0)
        self.play(FadeIn(e1), run_time=0.8)
        self.cue("depende de k uno dos, pero no de k dos")
        d = tex(r"\frac{\partial x_1}{\partial k_2}=0", 0.8, RED).next_to(e1, DOWN, buff=0.35)
        self.play(FadeIn(d), run_time=0.7)
        tt = np.linspace(0, 10, 300)
        a1 = ejes(4.8, 2.6).move_to(LEFT * 3.5 + DOWN * 1.4)
        a2 = ejes(4.8, 2.6, ymax=0.75).move_to(RIGHT * 3.0 + DOWN * 1.4)
        t1, t2 = txt("lo que se observa: x₁", 15, CYAN).next_to(a1, UP, buff=0.1), txt("lo que no se observa: x₂", 15, AMBER).next_to(a2, UP, buff=0.1)
        self.cue("Si solo medimos el primer compartimento")
        self.play(Create(a1), Create(a2), FadeIn(t1, t2), run_time=0.8)
        ks = [0.09, 0.18, 0.36]
        cs = [MINT, AMBER, RED]
        x1c = curva(a1, tt, x_cerrada((0.45, 0.18), tt)[0], CYAN)
        self.play(Create(x1c), run_time=0.8)
        self.play(LaggedStart(*[Create(curva(a2, tt, x_cerrada((0.45, k), tt)[1], c)) for k, c in zip(ks, cs)], lag_ratio=0.3), run_time=1.5)
        lk = VGroup(*[tex(rf"k_2={k}", 0.42, c) for k, c in zip(ks, cs)]).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(a2, RIGHT, buff=0.1)
        self.play(FadeIn(lk), run_time=0.4)
        self.cue("El optimizador podría devolver un número")
        m = txt("las tres tasas dan la misma x₁", 15, RED).next_to(a1, DOWN, buff=0.25)
        self.play(FadeIn(m), run_time=0.6)
        self.cue("Observar también el segundo compartimento")
        m2 = txt("medir x₂ aporta la información que falta", 15, MINT).next_to(a2, DOWN, buff=0.25)
        self.play(FadeIn(m2), run_time=0.6)
        self.cierre()


class E06Validacion(Narrada):
    episodio, numero = "V027", 6

    def construct(self):
        self.add(titulo("La validación pregunta qué ocurre con datos que no ajustamos"))
        ax = ejes(7.0, 3.6).move_to(LEFT * 2.2 + DOWN * 0.4)
        lt = tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1)
        self.cue("El cuaderno genera cincuenta y un instantes")
        self.play(Create(ax), FadeIn(lt), run_time=0.6)
        pe = VGroup(puntos(ax, T[ENT], XOBS[ENT, 0], CYAN), puntos(ax, T[ENT], XOBS[ENT, 1], AMBER))
        pv = VGroup(*[Square(0.11, color=c, fill_opacity=0).move_to(ax.c2p(a, b)) for j, c in ((0, CYAN), (1, AMBER)) for a, b in zip(T[VAL], XOBS[VAL, j])])
        self.play(FadeIn(pe), FadeIn(pv), run_time=0.9)
        ley = VGroup(VGroup(Dot(radius=0.05, color=MUTED), txt("entrenamiento (40)", 14, MUTED)).arrange(RIGHT, buff=0.12),
                     VGroup(Square(0.11, color=MUTED), txt("validación (11): uno de cada cinco", 14, MUTED)).arrange(RIGHT, buff=0.12)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.play(FadeIn(ley), run_time=0.5)
        self.cue("Los parámetros se estiman con las restantes")
        tt = np.linspace(0, 10, 300)
        pa = x_cerrada(AJ.x, tt)
        self.play(Create(curva(ax, tt, pa[0], CYAN, 2)), Create(curva(ax, tt, pa[1], AMBER, 2)), run_time=1.2)
        self.cue("El ajuste recupera tasas muy cercanas")
        tab = VGroup(tex(r"\theta_{\text{gen}}=(0.45,\ 0.18)", 0.55, MUTED), tex(rf"\hat\theta\approx({AJ.x[0]:.5f},\ {AJ.x[1]:.5f})", 0.55, MINT),
                     tex(rf"\text{{RMSE entrenamiento}}\approx{RMSE_E:.5f}", 0.5), tex(rf"\text{{RMSE validación}}\approx{RMSE_V:.5f}", 0.5),
                     tex(r"\text{error de medición}\ 0.008", 0.5, MUTED)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).to_edge(RIGHT, buff=0.3).shift(UP * 0.3)
        self.play(LaggedStart(*[FadeIn(x) for x in tab[:2]], lag_ratio=0.3), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(x) for x in tab[2:]], lag_ratio=0.3), run_time=0.9)
        self.cue("Eso es evidencia favorable")
        m = txt("evidencia favorable, no garantía de verdad", 16, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E07Diagnostico(Narrada):
    episodio, numero = "V027", 7

    def construct(self):
        self.add(titulo("Un ajuste pequeño todavía necesita diagnóstico"))
        self.cue("El Jacobiano del ajuste tiene dos valores singulares")
        sv = VGroup(tex(rf"\sigma(J)\approx({SV[0]:.2f},\ {SV[1]:.2f}),\ \ \kappa\approx{SV[0] / SV[1]:.2f}", 0.6, MINT),
                    tex(rf"\text{{solo hasta }}t=1.5:\ \sigma\approx({SV15[0]:.2f},\ {SV15[1]:.2f})", 0.6, RED)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).to_edge(UP, buff=0.95).to_edge(LEFT, buff=0.6)
        self.play(FadeIn(sv[0]), run_time=0.7)
        self.cue("Si solo midiéramos hasta t igual a uno coma cinco")
        self.play(FadeIn(sv[1]), run_time=0.7)
        lm = txt("la eliminación casi no se ve antes de t = 1.5", 14, RED).next_to(sv, RIGHT, buff=0.5)
        self.play(FadeIn(lm), run_time=0.5)
        self.cue("Una alternativa con el mismo número de parámetros")
        a1 = Axes(x_range=[0, 10, 2], y_range=[-0.03, 0.03, 0.01], x_length=5.0, y_length=2.6, axis_config={"color": GRID, "include_numbers": True, "font_size": 10},
                  x_axis_config={"decimal_number_config": {"num_decimal_places": 0}},
                  y_axis_config={"decimal_number_config": {"num_decimal_places": 2}}).move_to(LEFT * 3.4 + DOWN * 1.3)
        a2 = a1.copy().move_to(RIGHT * 3.0 + DOWN * 1.3)
        ti = VGroup(txt("residuos: dos compartimentos", 14, MINT).next_to(a1, UP, buff=0.1), tex(r"\text{residuos: }A\,t\,e^{-kt}", 0.5, RED).next_to(a2, UP, buff=0.1))
        self.play(Create(a1), Create(a2), FadeIn(ti), run_time=0.8)
        te = T[ENT]
        ra = VMobject(color=MINT, stroke_width=1.5).set_points_as_corners([a1.c2p(a, b) for a, b in zip(te, SA[3])])
        rb = VMobject(color=RED, stroke_width=1.5).set_points_as_corners([a2.c2p(a, b) for a, b in zip(te, SB[3])])
        self.play(Create(ra), FadeIn(puntos(a1, te, SA[3], MINT, 0.03)), Create(rb), FadeIn(puntos(a2, te, SB[3], RED, 0.03)), run_time=1.5)
        self.cue("predice peor los datos reservados")
        ea = tex(rf"\text{{validación}}\ {SA[1]:.4f},\ \ \rho_1\approx{SA[2]:+.2f}", 0.48, MINT).next_to(a1, DOWN, buff=0.2)
        eb = tex(rf"\text{{validación}}\ {SB[1]:.4f},\ \ \rho_1\approx{SB[2]:+.2f}", 0.48, RED).next_to(a2, DOWN, buff=0.2)
        self.play(FadeIn(ea), FadeIn(eb), run_time=0.7)
        self.cue("Menor error de entrenamiento no significa")
        m = txt("menor error de entrenamiento ≠ mayor verdad", 16, AMBER).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E08Contrastar(Narrada):
    episodio, numero = "V027", 8

    def construct(self):
        self.add(titulo("Calibrar es contrastar el modelo con evidencia nueva"))
        self.cue("En el Cuaderno doce y en la Entrega siete")
        rec = VGroup(*[VGroup(panel(3.3, 0.9, c), VGroup(txt(a, 15, c), txt(b, 12, MUTED)).arrange(DOWN, buff=0.06)) for a, b, c in (
            ("Cuaderno 12", "calibración y validación", CYAN), ("Entrega 7", "ajustar y reservar datos", AMBER),
            ("Laboratorio 3", "modelo epidémico e identificabilidad", MINT))]).arrange(RIGHT, buff=0.3).move_to(UP * 1.8)
        for g in rec:
            g[1].move_to(g[0])
        self.play(LaggedStart(*[FadeIn(g) for g in rec[:2]], lag_ratio=0.3), run_time=1.0)
        self.cue("En el Laboratorio tres")
        self.play(FadeIn(rec[2]), run_time=0.6)
        self.cue("La pregunta final no es solo")
        preg = VGroup(*[txt(s, 17, c) for s, c in (("¿los datos permiten identificar los parámetros?", CYAN), ("¿los residuos respaldan el modelo?", AMBER),
                                                   ("¿la predicción se mantiene en datos nuevos?", MINT))]).arrange(DOWN, buff=0.3).move_to(DOWN * 0.4)
        self.play(LaggedStart(*[FadeIn(p) for p in preg], lag_ratio=0.4), run_time=1.6)
        self.cue("Un optimizador encuentra una solución")
        m = txt("el optimizador resuelve el problema escrito; no decide si es el correcto", 16, RED).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(m), run_time=0.7)
        self.cierre()
