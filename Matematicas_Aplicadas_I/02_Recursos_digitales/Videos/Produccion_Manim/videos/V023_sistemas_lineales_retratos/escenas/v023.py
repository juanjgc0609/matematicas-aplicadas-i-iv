"""V023 — El movimiento completo está escondido en una matriz. Ocho escenas.

Guion canónico: ``Guiones/V023_SISTEMAS_LINEALES_ESPECTRO_RETRATOS_FASE`` (Matemáticas Aplicadas IV).
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

M, K = 1.0, 4.0


def A(beta):
    return np.array([[0.0, 1.0], [-K / M, -beta / M]])


_esperado = {0: [2j, -2j], 0.5: [-0.25 + 1.98431j, -0.25 - 1.98431j], 4: [-2, -2], 5: [-1, -4]}
for _b, _l in _esperado.items():
    assert np.allclose(sorted(np.linalg.eigvals(A(_b)), key=lambda z: (z.real, z.imag)), sorted(np.array(_l, complex), key=lambda z: (z.real, z.imag)), atol=1e-4)
A6 = np.array([[2.0, 8.0], [-1.0, -2.0]])
assert np.trace(A6) == 0 and abs(np.linalg.det(A6) - 4) < 1e-12
JORD = A(4)
assert np.allclose(JORD @ [-1, 2], -2 * np.array([-1, 2])) and np.linalg.matrix_rank(JORD + 2 * np.eye(2)) == 1
AMP = 1 / np.sqrt((K - M * 1.5 ** 2) ** 2 + (0.5 * 1.5) ** 2)
assert abs(AMP - 0.525) < 1e-3


def tray(Am, x0, t1, n=400):
    ts = np.linspace(0, t1, n)
    return np.array([expm(Am * t) @ x0 for t in ts])


def plano(rx=1.5, rv=2.6, ancho=3.0, alto=3.0, nums=False):
    return Axes(x_range=[-rx, rx, 1], y_range=[-rv, rv, 1], x_length=ancho, y_length=alto,
                axis_config={"color": GRID, "include_numbers": nums, "font_size": 12, "stroke_width": 1.5}, tips=False)


def curva(ax, P, color, ancho=2.5):
    return VMobject(color=color, stroke_width=ancho).set_points_smoothly([ax.c2p(*p) for p in P])


def resorte(x0, x1, y, n=10, amp=0.18):
    xs = np.linspace(x0, x1, 2 * n + 1)
    pts = [[x, y + (amp if i % 2 else -amp) * (0 < i < 2 * n), 0] for i, x in enumerate(xs)]
    return VMobject(color=MUTED, stroke_width=3).set_points_as_corners(pts)


class E01Estado(Narrada):
    episodio, numero = "V023", 1

    def construct(self):
        self.add(titulo("Una masa no tiene una sola variable de estado"))
        y0 = 1.6
        pared = Line([-6.2, y0 - 0.6, 0], [-6.2, y0 + 0.6, 0], color=MUTED, stroke_width=6)
        piso = Line([-6.2, y0 - 0.42, 0], [-1.2, y0 - 0.42, 0], color=FAINT, stroke_width=2)
        xt = ValueTracker(0.0)
        pos = lambda t: np.exp(-0.25 * t) * np.cos(1.984 * t)
        xc = lambda: -3.8 + 1.1 * pos(xt.get_value())
        bloque = always_redraw(lambda: Square(0.7, color=AMBER, fill_opacity=0.5).move_to([xc(), y0 - 0.07, 0]))
        muelle = always_redraw(lambda: resorte(-6.2, xc() - 0.35, y0 - 0.07))
        eq = DashedLine([-3.8, y0 - 0.6, 0], [-3.8, y0 + 0.5, 0], color=FAINT)
        self.cue("Una masa unida a un resorte")
        self.play(FadeIn(pared, piso, eq), FadeIn(muelle), FadeIn(bloque), run_time=0.8)
        ax = Axes(x_range=[0, 12, 2], y_range=[-1.1, 1.1, 1], x_length=5.0, y_length=2.2, axis_config={"color": GRID, "font_size": 12}).move_to(LEFT * 3.6 + DOWN * 1.5)
        lx = VGroup(tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("x", 0.45, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        graf = always_redraw(lambda: ax.plot(pos, x_range=[0, max(xt.get_value(), 0.01)], color=CYAN))
        self.add(ax, lx, graf)
        self.play(xt.animate.set_value(5.0), run_time=3.0, rate_func=linear)
        self.cue("Si solo conocemos su posición")
        amb = VGroup(Arrow([-3.0, y0 + 0.9, 0], [-2.2, y0 + 0.9, 0], color=MINT, buff=0), Arrow([-3.0, y0 + 0.9, 0], [-3.8, y0 + 0.9, 0], color=RED, buff=0))
        q = txt("¿avanza o regresa?", 15, MUTED).next_to(amb, UP, buff=0.1)
        self.play(FadeIn(amb), FadeIn(q), run_time=0.7)
        self.cue("La posición y la velocidad forman el estado")
        st = tex(r"X=\begin{pmatrix}x\\ v\end{pmatrix}", 0.8, AMBER).move_to(RIGHT * 1.8 + UP * 1.4)
        self.play(FadeIn(st), run_time=0.6)
        self.cue("Con ellas podemos describir el movimiento")
        pf = plano().move_to(RIGHT * 4.3 + DOWN * 1.0)
        lp = VGroup(tex("x", 0.45, MUTED).next_to(pf.x_axis.get_end(), RIGHT, buff=0.08), tex("v", 0.45, MUTED).next_to(pf.y_axis.get_end(), UP, buff=0.08))
        P = tray(A(0.5), np.array([1.0, 0.0]), 12)
        orb = curva(pf, P, AMBER)
        self.play(Create(pf), FadeIn(lp), run_time=0.6)
        self.play(Create(orb), xt.animate.set_value(12.0), run_time=2.4, rate_func=linear)
        self.cierre()


class E02Newton(Narrada):
    episodio, numero = "V023", 2

    def construct(self):
        self.add(titulo("Newton convierte las fuerzas en una ley de estado"))
        y0 = 1.8
        self.add(Line([-6.2, y0 - 0.6, 0], [-6.2, y0 + 0.6, 0], color=MUTED, stroke_width=6), resorte(-6.2, -3.4, y0))
        b = Square(0.8, color=AMBER, fill_opacity=0.5).move_to([-3.0, y0, 0])
        self.add(b)
        self.cue("La fuerza del resorte apunta")
        f1 = VGroup(Arrow(b.get_corner(UL) + UP * 0.15, b.get_corner(UL) + UP * 0.15 + LEFT * 1.2, color=CYAN, buff=0), tex("-kx", 0.55, CYAN).next_to(b.get_corner(UL) + UP * 0.15 + LEFT * 0.6, UP, buff=0.08))
        f2 = VGroup(Arrow(b.get_corner(DL) + DOWN * 0.15, b.get_corner(DL) + DOWN * 0.15 + LEFT * 0.9, color=RED, buff=0), tex(r"-\beta v", 0.55, RED).next_to(b.get_corner(DL) + DOWN * 0.15 + LEFT * 0.45, DOWN, buff=0.08))
        self.play(GrowArrow(f1[0]), FadeIn(f1[1]), run_time=0.7)
        self.play(GrowArrow(f2[0]), FadeIn(f2[1]), run_time=0.7)
        self.cue("Con la segunda ley de Newton")
        nw = tex(r"m\,x''=-kx-\beta x'+F(t)", 0.8).move_to(RIGHT * 2.6 + UP * 1.8)
        self.play(Write(nw), run_time=1.0)
        self.cue("Si definimos la velocidad como la derivada")
        sis = VGroup(tex(r"x'=v", 0.7), tex(r"v'=-\tfrac km\,x-\tfrac\beta m\,v+\tfrac{F(t)}m", 0.7)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(LEFT * 2.6 + DOWN * 1.0)
        self.play(FadeIn(sis), run_time=0.9)
        self.cue("La matriz reúne")
        mat = tex(r"\begin{pmatrix}x\\v\end{pmatrix}'=\underbrace{\begin{pmatrix}0&1\\-k/m&-\beta/m\end{pmatrix}}_{A}\begin{pmatrix}x\\v\end{pmatrix}+\underbrace{\begin{pmatrix}0\\F(t)/m\end{pmatrix}}_{g(t)}", 0.6, AMBER).move_to(RIGHT * 3.2 + DOWN * 1.0)
        self.play(Write(mat), run_time=1.4)
        self.cierre()


class E03Espectro(Narrada):
    episodio, numero = "V023", 3

    def construct(self):
        self.add(titulo("Los autovalores son las tasas naturales del sistema"))
        self.cue("Si retiramos la fuerza externa")
        h = tex(r"X'=AX", 1.0).move_to(UP * 2.0)
        self.play(Write(h), run_time=0.8)
        self.cue("Buscamos modos que cambien")
        modo = tex(r"X(t)=v\,e^{\lambda t}\ \Rightarrow\ \lambda v\,e^{\lambda t}=Av\,e^{\lambda t}\ \Rightarrow\ Av=\lambda v", 0.7, CYAN).next_to(h, DOWN, buff=0.45)
        self.play(FadeIn(modo), run_time=1.0)
        pf = plano(rx=2, rv=2, ancho=3.4, alto=3.4).move_to(LEFT * 3.5 + DOWN * 1.4)
        v = np.array([1.0, 0.6]) / np.linalg.norm([1, 0.6])
        amp = ValueTracker(1.8)
        vec = always_redraw(lambda: Arrow(pf.c2p(0, 0), pf.c2p(*(amp.get_value() * v)), color=AMBER, buff=0, stroke_width=5))
        dire = DashedLine(pf.c2p(*(-2 * v)), pf.c2p(*(2 * v)), color=FAINT)
        self.play(Create(pf), Create(dire), GrowArrow(vec), run_time=0.8)
        self.add(vec)
        self.play(amp.animate.set_value(0.4), run_time=1.6)
        lv = VGroup(txt("la dirección se conserva;", 14, MUTED), tex(r"\text{la amplitud cambia como }e^{\lambda t}", 0.45, MUTED)).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(pf, RIGHT, buff=0.3).shift(UP * 0.9)
        self.play(FadeIn(lv), run_time=0.5)
        self.cue("Los autovalores indican si un modo crece")
        car = tex(r"\det(A-\lambda I)=\lambda^2+\tfrac\beta m\lambda+\tfrac km=0", 0.65, AMBER).move_to(RIGHT * 3.9 + DOWN * 1.4)
        self.play(FadeIn(car), run_time=0.8)
        tipos = VGroup(txt("Re λ > 0: crece", 14, RED), txt("Re λ < 0: decae", 14, MINT), txt("Im λ ≠ 0: oscila", 14, CYAN)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(car, DOWN, buff=0.3)
        self.play(FadeIn(tipos), run_time=0.7)
        self.cue("La matriz no solo contiene coeficientes")
        m = txt("su espectro organiza los movimientos posibles", 15, AMBER).next_to(tipos, DOWN, buff=0.3)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E04Tipos(Narrada):
    episodio, numero = "V023", 4

    def construct(self):
        self.add(titulo("Un mismo resorte puede ser centro, foco o nodo"))
        datos = [(0.0, r"\pm2i", "centro", CYAN, 3.2), (0.5, r"-0.25\pm1.984i", "foco estable", MINT, 14),
                 (4.0, r"-2\ \text{doble}", "crítico", AMBER, 5), (5.0, r"-1,\ -4", "nodo estable", VIOLET, 5)]
        cel = VGroup()
        for beta, lam, nombre, c, t1 in datos:
            pf = plano(ancho=2.8, alto=2.8)
            P = tray(A(beta), np.array([1.0, 0.0]), t1)
            et = VGroup(tex(rf"\beta={beta:g}", 0.5, c), tex(rf"\lambda={lam}", 0.45), txt(nombre, 14, c)).arrange(DOWN, buff=0.08)
            cel.add(VGroup(pf, curva(pf, P, c), Dot(pf.c2p(1, 0), color=c, radius=0.05), et))
        for g in cel:
            g[3].next_to(g[0], DOWN, buff=0.12)
        cel.arrange(RIGHT, buff=0.45).move_to(DOWN * 0.1)
        self.cue("En el modelo del cuaderno")
        mk = tex(r"m=1,\ k=4,\ \ \lambda^2+\beta\lambda+4=0", 0.6).to_edge(UP, buff=1.0)
        self.play(FadeIn(mk), run_time=0.6)
        self.cue("Sin amortiguamiento")
        self.play(Create(cel[0][0]), Create(cel[0][1]), FadeIn(cel[0][2:]), run_time=1.4)
        self.cue("Con amortiguamiento pequeño")
        self.play(Create(cel[1][0]), Create(cel[1][1]), FadeIn(cel[1][2:]), run_time=1.6)
        self.cue("Con amortiguamiento crítico")
        self.play(Create(cel[2][0]), Create(cel[2][1]), FadeIn(cel[2][2:]), run_time=1.2)
        self.cue("con beta igual a cinco")
        self.play(Create(cel[3][0]), Create(cel[3][1]), FadeIn(cel[3][2:]), run_time=1.2)
        self.cierre()


class E05PlanoComplejo(Narrada):
    episodio, numero = "V023", 5

    def construct(self):
        self.add(titulo("Una parte real decide si la espiral entra o sale"))
        cp = Axes(x_range=[-2, 2, 1], y_range=[-2.5, 2.5, 1], x_length=4.0, y_length=4.2, axis_config={"color": GRID, "include_numbers": True, "font_size": 12}).move_to(LEFT * 4.2 + DOWN * 0.4)
        lc = VGroup(tex(r"\operatorname{Re}\lambda", 0.45, MUTED).next_to(cp.x_axis.get_end(), DOWN, buff=0.1), tex(r"\operatorname{Im}\lambda", 0.45, MUTED).next_to(cp.y_axis.get_end(), LEFT, buff=0.1))
        self.add(cp, lc)
        self.cue("Cuando aparecen autovalores complejos conjugados")
        al = ValueTracker(-0.4)
        par = always_redraw(lambda: VGroup(Dot(cp.c2p(al.get_value(), 2), color=AMBER, radius=0.08), Dot(cp.c2p(al.get_value(), -2), color=AMBER, radius=0.08)))
        self.play(FadeIn(par), run_time=0.5)
        self.add(par)
        fm = tex(r"\lambda=\alpha\pm i\omega", 0.7, AMBER).next_to(cp, UP, buff=0.1).shift(RIGHT * 1.1)
        self.play(FadeIn(fm), run_time=0.5)
        pf = plano(ancho=3.4, alto=3.4, rv=1.5).move_to(RIGHT * 0.3 + DOWN * 0.4)
        def espiral():
            a = al.get_value()
            ts = np.linspace(0, 6 if a <= 0 else 1.6, 500)
            return curva(pf, np.c_[0.8 * np.exp(a * ts) * np.cos(2 * ts), -0.8 * np.exp(a * ts) * np.sin(2 * ts)], AMBER)

        assert np.allclose(tray(np.array([[-0.4, 2.0], [-2.0, -0.4]]), np.array([0.8, 0.0]), 6, 50)[-1],
                           [0.8 * np.exp(-2.4) * np.cos(12), -0.8 * np.exp(-2.4) * np.sin(12)])
        orb = always_redraw(espiral)
        self.play(Create(pf), run_time=0.5)
        self.add(orb)
        self.cue("Si la parte real es negativa")
        self.wait(0.6)
        self.play(al.animate.set_value(0.4), run_time=2.0)
        self.cue("Si es cero, en el sistema lineal plano")
        self.play(al.animate.set_value(0.0), run_time=1.2)
        lz = txt("α = 0: órbitas cerradas (centro)", 14, CYAN).next_to(pf, DOWN, buff=0.15)
        self.play(FadeIn(lz), run_time=0.4)
        c6 = tex(r"A=\begin{pmatrix}2&8\\-1&-2\end{pmatrix}:\ \operatorname{tr}=0,\ \det=4,\ \lambda=\pm2i", 0.5, CYAN).next_to(lz, DOWN, buff=0.15)
        self.play(FadeIn(c6), run_time=0.6)
        self.cue("si los dos autovalores son reales y de signos opuestos")
        sp = plano(ancho=2.8, alto=2.8, rv=1.5).move_to(RIGHT * 4.7 + UP * 0.2)
        sill = VGroup(*[curva(sp, tray(np.diag([1.0, -2.0]), np.array([sx * x0, sy * 1.5]), np.log(1.5 / x0)), VIOLET, 2)
                        for x0 in (0.2, 0.45, 0.8) for sx in (1, -1) for sy in (1, -1)])
        sill.add(DashedLine(sp.c2p(-1.5, 0), sp.c2p(1.5, 0), color=RED, stroke_width=1.5), DashedLine(sp.c2p(0, -1.5), sp.c2p(0, 1.5), color=MINT, stroke_width=1.5))
        ls = VGroup(tex(r"\operatorname{diag}(1,-2)", 0.5, VIOLET), txt("silla: una dirección atrae,\nla otra repele", 13, VIOLET)).arrange(DOWN, buff=0.1).next_to(sp, DOWN, buff=0.15)
        self.play(Create(sp), LaggedStart(*[Create(s) for s in sill], lag_ratio=0.15), FadeIn(ls), run_time=1.6)
        self.cue("importa dónde se ubican")
        self.play(Circumscribe(cp, color=AMBER), run_time=1.0)
        self.cierre()


class E06Repetido(Narrada):
    episodio, numero = "V023", 6

    def construct(self):
        self.add(titulo("Un autovalor repetido no cuenta toda la historia"))
        self.cue("Si el mismo autovalor aparece dos veces")
        p1 = plano(ancho=3.6, alto=3.6, rx=1.5, rv=1.5).move_to(LEFT * 3.4 + DOWN * 0.5)
        p2 = plano(ancho=3.6, alto=3.6, rx=1.5, rv=3.0).move_to(RIGHT * 3.0 + DOWN * 0.5)
        t1 = VGroup(tex(r"-2I", 0.7, CYAN), txt("dos vectores propios", 14, CYAN)).arrange(DOWN, buff=0.08).next_to(p1, UP, buff=0.1)
        t2 = VGroup(tex(r"\begin{pmatrix}0&1\\-4&-4\end{pmatrix}\sim\begin{pmatrix}-2&1\\0&-2\end{pmatrix}", 0.55, AMBER), txt("un solo vector propio: (-1, 2)", 14, AMBER)).arrange(DOWN, buff=0.08).next_to(p2, UP, buff=0.1)
        ang = np.linspace(0, 2 * np.pi, 12, endpoint=False)
        est = VGroup(*[curva(p1, tray(-2 * np.eye(2), 1.4 * np.array([np.cos(a), np.sin(a)]), 3), CYAN, 2) for a in ang])
        self.play(Create(p1), FadeIn(t1), run_time=0.6)
        self.cue("Si tiene dos, la solución combina")
        self.play(LaggedStart(*[Create(e) for e in est], lag_ratio=0.05), run_time=1.4)
        self.cue("Si solo tiene una, aparece un bloque de Jordan")
        dire = DashedLine(p2.c2p(-0.75, 1.5), p2.c2p(0.75, -1.5), color=AMBER)
        self.play(Create(p2), FadeIn(t2), Create(dire), run_time=0.9)
        jor = VGroup(*[curva(p2, tray(JORD, np.array(x0), 4), AMBER, 2) for x0 in ([1.2, 0], [-1.2, 0], [0.6, 2.4], [-0.6, -2.4], [1.0, -2.6], [-1.0, 2.6])])
        self.play(LaggedStart(*[Create(j) for j in jor], lag_ratio=0.15), run_time=1.6)
        tt = tex(r"X(t)=e^{-2t}\big(c_1v+c_2(tv+w)\big):\ \text{aparece }t\,e^{-2t}", 0.55, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(tt), run_time=0.7)
        self.cue("Ese término cambia la forma del transitorio")
        self.play(Indicate(tt, color=RED), run_time=1.0)
        self.cierre()


class E07Forzado(Narrada):
    episodio, numero = "V023", 7

    def construct(self):
        self.add(titulo("La fuerza externa separa transitorio y respuesta forzada"))
        f = lambda t, X: [X[1], -4 * X[0] - 0.5 * X[1] + np.cos(1.5 * t)]
        s = solve_ivp(f, (0, 40), [1.5, 0.0], dense_output=True, rtol=1e-9, atol=1e-11, max_step=0.05)
        ts = np.linspace(0, 40, 1200)
        xs = s.sol(ts)
        assert abs(np.abs(xs[0][ts > 30]).max() - AMP) < 5e-3
        ax = Axes(x_range=[0, 40, 10], y_range=[-1.6, 1.6, 0.5], x_length=6.6, y_length=3.2,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 12}).move_to(LEFT * 2.8 + DOWN * 0.6)
        lx = VGroup(tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("x", 0.45, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        eq = tex(r"x''+0.5x'+4x=\cos(1.5t)", 0.65).next_to(ax, UP, buff=0.3)
        self.cue("Cuando actúa una fuerza periódica")
        self.play(Create(ax), FadeIn(lx, eq), run_time=0.8)
        cur = VMobject(color=CYAN, stroke_width=2.5).set_points_smoothly([ax.c2p(t, x) for t, x in zip(ts, xs[0])])
        self.play(Create(cur), run_time=2.6)
        self.cue("Los autovalores describen el transitorio")
        zona1 = Rectangle(width=ax.c2p(12, 0)[0] - ax.c2p(0, 0)[0], height=3.2, color=MINT, fill_opacity=0.08, stroke_width=0).move_to([(ax.c2p(0, 0)[0] + ax.c2p(12, 0)[0]) / 2, ax.get_center()[1], 0])
        l1 = tex(r"\text{transitorio: }e^{-0.25t}", 0.45, MINT).next_to(zona1, UP, buff=0.05)
        self.play(FadeIn(zona1, l1), run_time=0.7)
        bandas = VGroup(DashedLine(ax.c2p(20, AMP), ax.c2p(40, AMP), color=AMBER), DashedLine(ax.c2p(20, -AMP), ax.c2p(40, -AMP), color=AMBER))
        la = tex(r"\frac{F_0}{\sqrt{(k-m\Omega^2)^2+(\beta\Omega)^2}}\approx0.525", 0.55, AMBER).move_to(RIGHT * 3.9 + UP * 2.0)
        self.play(Create(bandas), FadeIn(la), run_time=0.9)
        self.cue("Por eso un sistema amortiguado")
        pf = plano(rx=1.6, rv=3.2, ancho=3.0, alto=3.0).move_to(RIGHT * 4.6 + DOWN * 1.0)
        orb = VMobject(color=CYAN, stroke_width=1.8).set_points_smoothly([pf.c2p(x, v) for x, v in zip(xs[0], xs[1])])
        ciclo = VMobject(color=AMBER, stroke_width=3).set_points_smoothly([pf.c2p(x, v) for t, x, v in zip(ts, xs[0], xs[1]) if t > 30])
        self.play(Create(pf), Create(orb), run_time=1.8)
        self.cue("El retrato de fase ayuda")
        self.play(Create(ciclo), run_time=1.0)
        lc = txt("oscilación impuesta", 13, AMBER).next_to(pf, DOWN, buff=0.1)
        self.play(FadeIn(lc), run_time=0.4)
        self.cierre()


class E08Leer(Narrada):
    episodio, numero = "V023", 8

    def construct(self):
        self.add(titulo("Leer el espectro permite anticipar el retrato"))
        self.cue("En la Entrega tres")
        rec = VGroup(*[VGroup(panel(3.0, 0.9, c), VGroup(txt(a, 15, c), txt(b, 12, MUTED)).arrange(DOWN, buff=0.06)) for a, b, c in (
            ("Entrega 3", "x'' + 0.72x' + 4x = 0", CYAN), ("Cuaderno 7", "retratos de fase lineales", AMBER),
            ("Simuladores", "retratos de fase · masa y resorte", MINT), ("Laboratorio 2", "amortiguamiento de una suspensión", VIOLET))]).arrange_in_grid(rows=2, cols=2, buff=0.3).move_to(UP * 1.1)
        for g in rec:
            g[1].move_to(g[0])
        self.play(LaggedStart(*[FadeIn(g) for g in rec[:3]], lag_ratio=0.3), run_time=1.2)
        self.cue("En el Laboratorio dos")
        self.play(FadeIn(rec[3]), run_time=0.6)
        self.cue("La predicción no debe empezar")
        pasos = VGroup(*[VGroup(panel(2.8, 0.6, c), txt(s, 15, c)) for s, c in (("1. leer el espectro", AMBER), ("2. construir el retrato", CYAN), ("3. interpretar el transitorio", MINT))]).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.4)
        for g in pasos:
            g[1].move_to(g[0])
        fl = VGroup(*[Arrow(pasos[i].get_right(), pasos[i + 1].get_left(), buff=0.05, color=MUTED) for i in range(2)])
        self.play(LaggedStart(*[FadeIn(p) for p in pasos], lag_ratio=0.35), Create(fl), run_time=1.6)
        self.cue("La matriz convierte un conjunto de ecuaciones")
        m = txt("analizar antes de simular", 17, AMBER).next_to(pasos, DOWN, buff=0.5)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()
