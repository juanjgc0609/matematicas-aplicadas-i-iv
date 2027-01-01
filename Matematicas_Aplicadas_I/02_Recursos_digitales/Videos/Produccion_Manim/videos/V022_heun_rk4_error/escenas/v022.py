"""V022 — Dos pendientes no son lo mismo que una buena predicción. Ocho escenas.

Guion canónico: ``Guiones/V022_HEUN_RUNGE_KUTTA_ERROR`` (Matemáticas Aplicadas IV).
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.integrate import solve_ivp

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

LAM = -10.0
EXACTA = np.exp(-5)


def f(y):
    return LAM * y


def heun_paso(y, h):
    k1 = f(y)
    k2 = f(y + h * k1)
    return y + h * (k1 + k2) / 2, (k1, k2, y + h * k1)


def rk4_paso(y, h):
    k1 = f(y)
    k2 = f(y + h / 2 * k1)
    k3 = f(y + h / 2 * k2)
    k4 = f(y + h * k3)
    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6, (k1, k2, k3, k4)


def trayecto(paso, n):
    h, ys = 0.5 / n, [1.0]
    for _ in range(n):
        ys.append(paso(ys[-1], h)[0])
    return np.array(ys)


NS = [5, 10, 20, 40, 80]
EH = np.array([abs(trayecto(heun_paso, n)[-1] - EXACTA) for n in NS])
ER = np.array([abs(trayecto(rk4_paso, n)[-1] - EXACTA) for n in NS])
assert abs(EXACTA - 0.006737947) < 1e-9
assert trayecto(heun_paso, 5)[-1] == 1 / 32 and abs(trayecto(rk4_paso, 5)[-1] - 0.375 ** 5) < 1e-15
assert np.allclose(EH, [0.0245121, 0.0023570, 0.0004367, 0.00009706, 0.00002303], rtol=2e-3)
assert np.allclose(ER, [6.778e-4, 2.673e-5, 1.352e-6, 7.608e-8, 4.513e-9], rtol=2e-3)
assert np.allclose(EH[:-1] / EH[1:], [10.40, 5.40, 4.50, 4.22], atol=0.01)
assert np.allclose(ER[:-1] / ER[1:], [25.36, 19.77, 17.77, 16.86], atol=0.01)


def _cruce(t, y):
    return y[0] - 0.5


_cruce.terminal, _cruce.direction = True, -1
SOL = solve_ivp(lambda t, y: -2 * y + np.sin(3 * t), (0, 3), [1.0], method="RK45", rtol=1e-7, atol=1e-9, events=_cruce, dense_output=True)
TEV = SOL.t_events[0][0]
assert abs(TEV - 0.85486) < 1e-4
SOL_LARGA = solve_ivp(lambda t, y: -2 * y + np.sin(3 * t), (0, 3), [1.0], method="RK45", rtol=1e-4, atol=1e-6)


X0, Y0 = -2.3, -9.0


def ejes_log(ancho, alto, tips=True):
    """Ejes log-log con origen desplazado: la abscisa es log10(h) − X0 y la ordenada log10(error) − Y0."""
    return Axes(x_range=[0, 1.4, 0.5], y_range=[0, 8, 2], x_length=ancho, y_length=alto, axis_config={"color": GRID}, tips=tips)


def ejes_y(t1=0.5, x_len=6.0, y_len=4.0):
    return Axes(x_range=[0, t1, 0.1], y_range=[0, 1, 0.25], x_length=x_len, y_length=y_len,
                axis_config={"color": GRID, "include_numbers": True, "font_size": 14})


def rot(ax):
    return VGroup(tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("y", 0.45, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))


def pendiente(ax, t, y, m, largo, color):
    d = np.array([ax.x_axis.get_unit_size(), m * ax.y_axis.get_unit_size(), 0])
    d = largo * d / np.linalg.norm(d)
    c = ax.c2p(t, y)
    return Line(c, c + d, color=color, stroke_width=4)


class E01Referencia(Narrada):
    episodio, numero = "V022", 1

    def construct(self):
        self.add(titulo("Una trayectoria exacta como referencia"))
        ax = ejes_y().move_to(LEFT * 2.2 + DOWN * 0.4)
        self.cue("Tomemos una variable que decae")
        self.play(Create(ax), FadeIn(rot(ax)), run_time=0.9)
        eq = tex(r"y'=-10\,y,\quad y(0)=1", 0.75).move_to(RIGHT * 4.0 + UP * 2.0)
        self.play(FadeIn(eq), run_time=0.6)
        ex = ax.plot(lambda t: np.exp(-10 * t), x_range=[0, 0.5], color=CYAN, stroke_width=3)
        self.play(Create(ex), run_time=1.4)
        self.cue("En medio segundo, la solución exacta")
        fin = Dot(ax.c2p(0.5, EXACTA), color=AMBER, radius=0.08)
        lf = tex(r"y(0.5)=e^{-5}\approx0.006737947", 0.6, AMBER).next_to(eq, DOWN, buff=0.4)
        self.play(FadeIn(fin, scale=1.8), FadeIn(lf), run_time=0.8)
        self.cue("La computadora no avanza de manera continua")
        malla = VGroup(*[DashedLine(ax.c2p(t, 0), ax.c2p(t, 1), color=FAINT, stroke_width=1.2) for t in np.arange(0.1, 0.51, 0.1)])
        dots = VGroup(*[Dot(ax.c2p(t, np.exp(-10 * t)), color=MUTED, radius=0.05) for t in np.arange(0, 0.51, 0.1)])
        self.play(Create(malla), FadeIn(dots), run_time=1.0)
        lm = txt("paso a paso: h = 0.1", 15, MUTED).next_to(lf, DOWN, buff=0.35)
        self.play(FadeIn(lm), run_time=0.5)
        self.cue("La pregunta es cuánto puede desviarse")
        preg = txt("¿cuánto puede desviarse y seguir siendo útil?", 16, AMBER).next_to(lm, DOWN, buff=0.35)
        self.play(FadeIn(preg), run_time=0.6)
        self.cierre()


class E02Heun(Narrada):
    episodio, numero = "V022", 2

    def construct(self):
        self.add(titulo("Heun mira el comienzo y el final previsto"))
        ax = Axes(x_range=[0, 0.12, 0.05], y_range=[-0.1, 1.1, 0.25], x_length=5.6, y_length=4.4,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 14}).move_to(LEFT * 3.0 + DOWN * 0.4)
        self.add(ax, rot(ax))
        h = 0.1
        y1, (k1, k2, ye) = heun_paso(1.0, h)
        assert (k1, k2, ye, y1) == (-10.0, 0.0, 0.0, 0.5)
        ex = ax.plot(lambda t: np.exp(-10 * t), x_range=[0, 0.11], color=FAINT, stroke_width=2)
        self.add(ex)
        p0 = Dot(ax.c2p(0, 1), color=MUTED, radius=0.08)
        self.cue("Euler, que ya conoces")
        self.play(FadeIn(p0), run_time=0.4)
        e1 = Line(ax.c2p(0, 1), ax.c2p(h, ye), color=RED, stroke_width=3)
        pe = Dot(ax.c2p(h, ye), color=RED, radius=0.07)
        self.play(Create(e1), FadeIn(pe), run_time=0.9)
        f1 = tex(r"k_1=f(t_n,y_n)=-10", 0.55, RED).move_to(RIGHT * 3.6 + UP * 2.2)
        self.play(FadeIn(f1), run_time=0.5)
        self.cue("Heun mejora esa idea")
        f2 = tex(r"y^*=y_n+h\,k_1=0", 0.55, RED).next_to(f1, DOWN, buff=0.25)
        self.play(FadeIn(f2), run_time=0.5)
        self.cue("después evalúa la pendiente en el extremo predicho")
        s2 = Line(ax.c2p(h - 0.02, ye), ax.c2p(h + 0.015, ye), color=VIOLET, stroke_width=5)
        f3 = tex(r"k_2=f(t_n+h,\,y^*)=0", 0.55, VIOLET).next_to(f2, DOWN, buff=0.25)
        self.play(Create(s2), FadeIn(f3), run_time=0.8)
        self.cue("La primera pendiente estima")
        prom = Line(ax.c2p(0, 1), ax.c2p(h, y1), color=AMBER, stroke_width=4)
        p1 = Dot(ax.c2p(h, y1), color=AMBER, radius=0.08)
        f4 = tex(r"y_{n+1}=y_n+\tfrac h2(k_1+k_2)=0.5", 0.6, AMBER).next_to(f3, DOWN, buff=0.3)
        self.play(Create(prom), FadeIn(p1), FadeIn(f4), run_time=1.0)
        exv = tex(r"e^{-1}\approx0.368", 0.5, MUTED).next_to(ax.c2p(h, np.exp(-1)), RIGHT, buff=0.15)
        self.play(FadeIn(exv), run_time=0.4)
        self.cue("La actualización no es una media arbitraria")
        trap = tex(r"\int_{t_n}^{t_n+h}f\,dt\approx\tfrac h2\big(f(t_n)+f(t_n+h)\big)", 0.55, MINT).next_to(f4, DOWN, buff=0.35)
        lt = txt("regla del trapecio con el extremo que predijo Euler", 14, MINT).next_to(trap, DOWN, buff=0.15)
        self.play(FadeIn(trap), FadeIn(lt), run_time=0.9)
        self.cierre()


class E03RK4(Narrada):
    episodio, numero = "V022", 3

    def construct(self):
        self.add(titulo("RK4 toma cuatro muestras dentro del mismo paso"))
        ax = Axes(x_range=[0, 0.12, 0.05], y_range=[-0.1, 1.1, 0.25], x_length=5.6, y_length=4.4,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 14}).move_to(LEFT * 3.0 + DOWN * 0.4)
        self.add(ax, rot(ax), ax.plot(lambda t: np.exp(-10 * t), x_range=[0, 0.11], color=FAINT, stroke_width=2))
        h = 0.1
        y1, (k1, k2, k3, k4) = rk4_paso(1.0, h)
        assert (k1, k2, k3, k4) == (-10.0, -5.0, -7.5, -2.5) and abs(y1 - 0.375) < 1e-15
        self.cue("El método de Runge-Kutta de cuarto orden")
        muestras = [(0, 1.0, k1, CYAN, "k_1"), (h / 2, 1 + h / 2 * k1, k2, MINT, "k_2"), (h / 2, 1 + h / 2 * k2, k3, VIOLET, "k_3"), (h, 1 + h * k3, k4, RED, "k_4")]
        gs = VGroup()
        for t, y, m, c, nm in muestras:
            gs.add(VGroup(Dot(ax.c2p(t, y), color=c, radius=0.07), pendiente(ax, t, y, m, 0.7, c),
                          tex(rf"{nm}={m:g}", 0.5, c).next_to(ax.c2p(t, y), RIGHT if t == 0 else UR, buff=0.25 if t == 0 else 0.12)))
        for g in gs:
            self.play(FadeIn(g), run_time=0.6)
        self.cue("No las promedia por igual")
        form = tex(r"y_{n+1}=y_n+\frac h6\,(k_1+2k_2+2k_3+k_4)", 0.7).move_to(RIGHT * 3.6 + UP * 2.0)
        pesos = VGroup(tex("1", 0.6, CYAN), tex("2", 0.6, MINT), tex("2", 0.6, VIOLET), tex("1", 0.6, RED)).arrange(RIGHT, buff=0.6).next_to(form, DOWN, buff=0.35)
        self.play(Write(form), run_time=1.0)
        self.play(FadeIn(pesos), run_time=0.6)
        self.cue("La ponderación permite")
        p1 = Dot(ax.c2p(h, y1), color=AMBER, radius=0.08)
        lp = tex(r"y_1=0.375\ \ (e^{-1}\approx0.368)", 0.55, AMBER).next_to(pesos, DOWN, buff=0.4)
        self.play(FadeIn(p1, scale=1.6), FadeIn(lp), run_time=0.8)
        self.cue("Cuatro evaluaciones no significan")
        m = txt("4 evaluaciones ≠ 4 veces mejor:\nes otra estructura de aproximación", 15, MUTED).next_to(lp, DOWN, buff=0.4)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E04Comparar(Narrada):
    episodio, numero = "V022", 4

    def construct(self):
        self.add(titulo("En el mismo problema, los errores son distintos"))
        ax = Axes(x_range=[0, 0.5, 0.1], y_range=[0, 1, 0.25], x_length=6.2, y_length=4.0,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 14}).move_to(LEFT * 2.6 + DOWN * 0.3)
        self.add(ax, rot(ax), ax.plot(lambda t: np.exp(-10 * t), x_range=[0, 0.5], color=CYAN, stroke_width=3))
        ts = np.linspace(0, 0.5, 6)
        yh, yr = trayecto(heun_paso, 5), trayecto(rk4_paso, 5)
        self.cue("Con cinco pasos en medio segundo")
        lh = VMobject(color=RED, stroke_width=3).set_points_as_corners([ax.c2p(t, y) for t, y in zip(ts, yh)])
        dh = VGroup(*[Dot(ax.c2p(t, y), color=RED, radius=0.06) for t, y in zip(ts, yh)])
        self.play(Create(lh), FadeIn(dh), run_time=1.2)
        tab = VGroup(
            VGroup(txt("método", 15, MUTED), txt("y(0.5)", 15, MUTED)),
            VGroup(txt("exacta", 15, CYAN), tex("0.006738", 0.55, CYAN)),
            VGroup(txt("Heun", 15, RED), tex(r"1/32=0.03125", 0.55, RED)),
            VGroup(txt("RK4", 15, AMBER), tex(r"0.375^5\approx0.007416", 0.55, AMBER)))
        tabla = VGroup(*[m for fila in tab for m in fila]).arrange_in_grid(rows=4, cols=2, buff=(0.5, 0.25), col_alignments="lr").move_to(RIGHT * 4.0 + UP * 1.3)
        self.play(FadeIn(VGroup(*tabla[:6])), run_time=0.8)
        nh = tex(r"\approx4.64\times\text{exacta}", 0.5, RED).next_to(tabla, DOWN, buff=0.3)
        self.play(FadeIn(nh), run_time=0.5)
        self.cue("Erre ka cuatro termina en")
        lr = VMobject(color=AMBER, stroke_width=3).set_points_as_corners([ax.c2p(t, y) for t, y in zip(ts, yr)])
        dr = VGroup(*[Dot(ax.c2p(t, y), color=AMBER, radius=0.06) for t, y in zip(ts, yr)])
        self.play(Create(lr), FadeIn(dr), FadeIn(VGroup(*tabla[6:])), run_time=1.2)
        nr = tex(r"\text{error relativo RK4}\approx10\%", 0.5, AMBER).next_to(nh, DOWN, buff=0.2)
        self.play(FadeIn(nr), run_time=0.5)
        self.cue("No basta decir")
        m = txt("¿qué pasa al cambiar el paso? ¿cuánto cuesta?", 16, MUTED).next_to(nr, DOWN, buff=0.4)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E05Orden(Narrada):
    episodio, numero = "V022", 5

    def construct(self):
        self.add(titulo("Reducir el paso revela el orden"))
        hs = 0.5 / np.array(NS)
        ax = ejes_log(5.6, 4.4).move_to(LEFT * 3.2 + DOWN * 0.4)
        nx = VGroup(*[tex(rf"10^{{{e}}}", 0.4, MUTED).next_to(ax.c2p(e - X0, 0), DOWN, buff=0.12) for e in (-2, -1)])
        ny = VGroup(*[tex(rf"10^{{{e}}}", 0.4, MUTED).next_to(ax.c2p(0, e - Y0), LEFT, buff=0.12) for e in (-9, -7, -5, -3, -1)])
        lx = tex("h", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1)
        ly = txt("error global en t = 0.5", 13, MUTED).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.add(ax, nx, ny, lx, ly)
        self.cue("Ahora duplicamos el número de pasos")
        ph = VGroup(*[Dot(ax.c2p(np.log10(h) - X0, np.log10(e) - Y0), color=RED, radius=0.07) for h, e in zip(hs, EH)])
        pr = VGroup(*[Dot(ax.c2p(np.log10(h) - X0, np.log10(e) - Y0), color=AMBER, radius=0.07) for h, e in zip(hs, ER)])
        lh = VMobject(color=RED).set_points_as_corners([d.get_center() for d in ph])
        lr = VMobject(color=AMBER).set_points_as_corners([d.get_center() for d in pr])
        self.play(LaggedStart(*[FadeIn(d) for d in ph], lag_ratio=0.2), Create(lh), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(d) for d in pr], lag_ratio=0.2), Create(lr), run_time=1.4)
        ley = VGroup(txt("Heun", 14, RED), txt("RK4", 14, AMBER)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.1).shift(DOWN * 1.4)
        self.play(FadeIn(ley), run_time=0.4)
        self.cue("Para Heun, al reducir el paso a la mitad")
        c1 = VGroup(txt("cocientes Heun", 14, RED), tex(r"10.40,\ 5.40,\ 4.50,\ 4.22\ \to 4", 0.55, RED)).arrange(DOWN, buff=0.12).move_to(RIGHT * 3.7 + UP * 1.8)
        self.play(FadeIn(c1), run_time=0.7)
        self.cue("Para erre ka cuatro, tiende a reducirse por dieciséis")
        c2 = VGroup(txt("cocientes RK4", 14, AMBER), tex(r"25.36,\ 19.77,\ 17.77,\ 16.86\ \to 16", 0.55, AMBER)).arrange(DOWN, buff=0.12).next_to(c1, DOWN, buff=0.4)
        self.play(FadeIn(c2), run_time=0.7)
        self.cue("Esa es la huella de sus órdenes")
        ords = VGroup(tex(r"2^2=4\ \Rightarrow\ p=2", 0.6, RED), tex(r"2^4=16\ \Rightarrow\ p=4", 0.6, AMBER)).arrange(DOWN, buff=0.2).next_to(c2, DOWN, buff=0.4)
        self.play(FadeIn(ords), run_time=0.7)
        self.cue("Al principio pueden desviarse")
        asin = txt("régimen asintótico: los primeros cocientes aún no", 14, MUTED).next_to(ords, DOWN, buff=0.35)
        self.play(FadeIn(asin), run_time=0.5)
        self.cierre()


class E06LocalGlobal(Narrada):
    episodio, numero = "V022", 6

    def construct(self):
        self.add(titulo("Error local y global no son la misma cantidad"))
        ax = Axes(x_range=[0, 0.5, 0.1], y_range=[0, 1, 0.25], x_length=6.0, y_length=4.0, axis_config={"color": GRID, "font_size": 14}).move_to(LEFT * 2.8 + DOWN * 0.4)
        self.add(ax, rot(ax), ax.plot(lambda t: np.exp(-10 * t), x_range=[0, 0.5], color=CYAN, stroke_width=3))
        ts = np.linspace(0, 0.5, 6)
        yh = trayecto(heun_paso, 5)
        self.cue("El error local pregunta")
        t0 = 0.0
        ye0 = np.exp(-10 * t0)
        y_loc = heun_paso(ye0, 0.1)[0]
        a = Dot(ax.c2p(t0, ye0), color=CYAN, radius=0.07)
        b = Dot(ax.c2p(t0 + 0.1, y_loc), color=MINT, radius=0.07)
        seg = Line(ax.c2p(t0, ye0), ax.c2p(t0 + 0.1, y_loc), color=MINT, stroke_width=3)
        br = Line(ax.c2p(t0 + 0.1, y_loc), ax.c2p(t0 + 0.1, np.exp(-10 * (t0 + 0.1))), color=MINT, stroke_width=6)
        ll = txt("local: un paso desde el valor exacto", 14, MINT).move_to(ax.c2p(0.27, 0.62))
        pl = Arrow(ll.get_left() + DOWN * 0.1, br.get_center(), color=MINT, buff=0.1, stroke_width=2, max_tip_length_to_length_ratio=0.15)
        self.play(FadeIn(a), Create(seg), FadeIn(b), Create(br), FadeIn(ll), GrowArrow(pl), run_time=1.2)
        self.cue("El error global acumula")
        lh = VMobject(color=RED, stroke_width=3).set_points_as_corners([ax.c2p(t, y) for t, y in zip(ts, yh)])
        gb = Line(ax.c2p(0.3, yh[3]), ax.c2p(0.3, np.exp(-3)), color=RED, stroke_width=6)
        lg = txt("global: todo lo acumulado hasta t = 0.3", 14, RED).move_to(ax.c2p(0.33, 0.4))
        pg = Arrow(lg.get_bottom(), gb.get_top(), color=RED, buff=0.08, stroke_width=2, max_tip_length_to_length_ratio=0.15)
        self.play(Create(lh), Create(gb), FadeIn(lg), GrowArrow(pg), run_time=1.3)
        self.cue("Por eso el error local de Heun")
        tabla = VGroup(
            tex(r"\text{Heun: local }O(h^3),\ \text{global }O(h^2)", 0.6, RED),
            tex(r"\text{RK4: local }O(h^5),\ \text{global }O(h^4)", 0.6, AMBER),
            tex(r"\#\text{pasos}\propto 1/h", 0.6, MUTED)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.6 + UP * 1.4)
        self.play(FadeIn(tabla[0]), FadeIn(tabla[2]), run_time=0.9)
        self.cue("Para erre ka cuatro son hache a la quinta")
        self.play(FadeIn(tabla[1]), run_time=0.6)
        self.cue("El error no se controla solo mirando")
        m = txt("mirar la trayectoria, la regularidad\ny el rango de pasos usado", 15, MUTED).next_to(tabla, DOWN, buff=0.45)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E07Adaptativo(Narrada):
    episodio, numero = "V022", 7

    def construct(self):
        self.add(titulo("A veces conviene dejar que el método elija el paso"))
        ax = Axes(x_range=[0, 3, 0.5], y_range=[-0.4, 1.1, 0.5], x_length=7.0, y_length=3.6,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 14}).move_to(LEFT * 1.6 + DOWN * 0.2)
        self.add(ax, rot(ax))
        eq = tex(r"y'=-2y+\sin 3t,\ \ y(0)=1", 0.6).next_to(ax, UP, buff=0.15).align_to(ax, LEFT)
        self.add(eq)
        self.cue("Un paso muy pequeño puede ser costoso")
        fina = solve_ivp(lambda s, y: -2 * y + np.sin(3 * s), (0, 3), [1.0], dense_output=True, rtol=1e-9, atol=1e-11)
        cur = ax.plot(lambda t: float(fina.sol(t)[0]), x_range=[0, 3], color=CYAN, stroke_width=3)
        self.play(Create(cur), run_time=1.2)
        self.cue("Los integradores adaptativos")
        marcas = VGroup(*[Line(ax.c2p(t, -0.4), ax.c2p(t, -0.3), color=AMBER, stroke_width=2) for t in SOL_LARGA.t])
        lm = txt(f"pasos elegidos por RK45 (rtol = 1e-4): {len(SOL_LARGA.t) - 1}", 14, AMBER).next_to(ax, DOWN, buff=0.35)
        self.play(LaggedStart(*[Create(m) for m in marcas], lag_ratio=0.05), FadeIn(lm), run_time=1.4)
        tol = tex(r"\text{rtol},\ \text{atol}\ \to\ \text{error local estimado}", 0.55, AMBER).move_to(RIGHT * 4.6 + UP * 2.1)
        self.play(FadeIn(tol), run_time=0.5)
        self.cue("Los eventos permiten detener")
        um = DashedLine(ax.c2p(0, 0.5), ax.c2p(3, 0.5), color=RED, stroke_width=2)
        ev = Dot(ax.c2p(TEV, 0.5), color=RED, radius=0.09)
        le = tex(r"y=0.5\ \text{en}\ t\approx0.855", 0.55, RED).next_to(ev, UR, buff=0.1)
        self.play(Create(um), FadeIn(ev, scale=1.8), FadeIn(le), run_time=1.0)
        self.cue("Las tolerancias guían el control numérico")
        g = txt("tolerancias: guía del control numérico,\nno cota garantizada del error global", 15, MUTED).move_to(RIGHT * 4.6 + UP * 1.2)
        self.play(FadeIn(g), run_time=0.6)
        self.cierre()


class E08Decidir(Narrada):
    episodio, numero = "V022", 8

    def construct(self):
        self.add(titulo("Elegir un método es justificar una decisión"))
        self.cue("En el Cuaderno cuatro y en la Entrega dos")
        rec = VGroup(*[VGroup(panel(3.6, 0.9, c), VGroup(txt(a, 16, c), txt(b, 13, MUTED)).arrange(DOWN, buff=0.08)) for a, b, c in (
            ("Cuaderno 4", "Euler, Heun y RK4 con la misma ecuación", CYAN),
            ("Entrega 2", "y' = t − y con h = 0.2, 0.1, 0.05", AMBER),
            ("Laboratorio 1", "orden medido en la caída del paracaidista", MINT))]).arrange(RIGHT, buff=0.3).move_to(UP * 1.6)
        for g in rec:
            g[1].move_to(g[0])
        self.play(LaggedStart(*[FadeIn(g) for g in rec[:2]], lag_ratio=0.3), run_time=1.0)
        self.cue("En el Laboratorio uno medirás el orden")
        self.play(FadeIn(rec[2]), run_time=0.6)
        self.cue("La decisión no se reduce")
        crit = VGroup(*[VGroup(panel(2.7, 0.6, c), txt(s, 14, c)) for s, c in (
            ("precisión requerida", AMBER), ("costo de evaluar f", RED), ("suavidad", CYAN), ("eventos y escalas rápidas", VIOLET))]).arrange(RIGHT, buff=0.15).move_to(DOWN * 0.2)
        for g in crit:
            g[1].move_to(g[0])
        self.play(LaggedStart(*[FadeIn(g) for g in crit], lag_ratio=0.25), run_time=1.4)
        self.cue("La gráfica de convergencia convierte")
        ax = ejes_log(3.4, 1.9, tips=False).move_to(DOWN * 2.3)
        hs = np.log10(0.5 / np.array(NS))
        lh = VMobject(color=RED).set_points_as_corners([ax.c2p(h - X0, np.log10(e) - Y0) for h, e in zip(hs, EH)])
        lr = VMobject(color=AMBER).set_points_as_corners([ax.c2p(h - X0, np.log10(e) - Y0) for h, e in zip(hs, ER)])
        ev = txt("evidencia", 16, MINT).next_to(ax, RIGHT, buff=0.3)
        self.play(Create(ax), Create(lh), Create(lr), FadeIn(ev), run_time=1.2)
        self.cierre()
