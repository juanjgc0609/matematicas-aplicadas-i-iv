"""V024 — Cuando el método numérico impone un paso imposible. Ocho escenas.

Guion canónico: ``Guiones/V024_RIGIDEZ_ESTABILIDAD_NUMERICA`` (Matemáticas Aplicadas IV).
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.integrate import solve_ivp

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

LAMB = -1000.0


def f(t, y):
    return LAMB * (y - np.cos(t)) - np.sin(t)


def exacta(t):
    return np.cos(t) - np.exp(LAMB * t)


_t = np.linspace(0, 0.02, 2001)
assert np.allclose(np.gradient(exacta(_t), _t, edge_order=2), f(_t, exacta(_t)), rtol=1e-3, atol=2e-2)


def euler(h, n):
    y, ys = 0.0, [0.0]
    for i in range(n):
        y = y + h * f(i * h, y)
        ys.append(y)
    return np.array(ys)


EXPL = euler(0.01, 5)
assert np.allclose(EXPL, [0, 10, -80.0006, 730.0032, -6560.0336, 59050.294], rtol=1e-6)
assert abs(euler(0.001, 10)[-1] - exacta(0.01)) < 1e-4

CONTEOS = {}
for _m in ("RK45", "Radau", "BDF"):
    _s = solve_ivp(f, (0, 1), [0.0], method=_m, rtol=1e-6, atol=1e-8)
    CONTEOS[_m] = (len(_s.t) - 1, _s.nfev, _s.njev, _s.nlu)
assert CONTEOS == {"RK45": (378, 2270, 0, 0), "Radau": (54, 398, 3, 46), "BDF": (113, 240, 4, 28)}


def lam_dif(dx):
    j = np.arange(1, int(round(1 / dx)))
    return -(4 / dx ** 2) * np.sin(j * np.pi * dx / 2) ** 2


for _dx in (0.1, 0.05):
    _N = int(round(1 / _dx)) - 1
    _A = (np.diag(-2 * np.ones(_N)) + np.diag(np.ones(_N - 1), 1) + np.diag(np.ones(_N - 1), -1)) / _dx ** 2
    assert np.allclose(np.sort(lam_dif(_dx)), np.linalg.eigvalsh(_A))


def complejo(rx=(-3.2, 1.2), ry=(-2, 2), ancho=4.4, alto=4.0):
    ax = Axes(x_range=[*rx, 1], y_range=[*ry, 1], x_length=ancho, y_length=alto,
              axis_config={"color": GRID, "include_numbers": True, "font_size": 12})
    et = VGroup(tex(r"\operatorname{Re}z", 0.42, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1),
                tex(r"\operatorname{Im}z", 0.42, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
    return ax, et


def tarjeta(a, b, c, ancho=3.2):
    g = VGroup(panel(ancho, 0.9, c), VGroup(txt(a, 15, c), txt(b, 12, MUTED)).arrange(DOWN, buff=0.06))
    g[1].move_to(g[0])
    return g


class E01Escondido(Narrada):
    episodio, numero = "V024", 1

    def construct(self):
        self.add(titulo("Una solución lenta puede esconder un modo rapidísimo"))
        eq = VGroup(tex(r"y'=-1000\,(y-\cos t)-\sin t,\quad y(0)=0", 0.6), tex(r"y(t)=\cos t-e^{-1000t}", 0.65, CYAN)).arrange(DOWN, buff=0.15).to_edge(UP, buff=0.95)
        self.cue("Consideremos una ecuación")
        self.play(FadeIn(eq), run_time=1.0)
        ax = Axes(x_range=[0, 3, 0.5], y_range=[-1.1, 1.1, 0.5], x_length=6.2, y_length=3.6,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 12}).move_to(LEFT * 2.6 + DOWN * 1.2)
        lx = VGroup(tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("y", 0.45, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        self.cue("Después del instante inicial")
        self.play(Create(ax), FadeIn(lx), run_time=0.7)
        pts = [ax.c2p(0, 0)] + [ax.c2p(t, exacta(t)) for t in np.linspace(0.004, 3, 300)]
        cur = VMobject(color=CYAN, stroke_width=3).set_points_as_corners(pts)
        self.play(Create(cur), run_time=1.6)
        self.cue("al principio contiene un transitorio")
        zoom = Axes(x_range=[0, 0.006, 0.002], y_range=[0, 1.05, 0.5], x_length=3.6, y_length=2.6,
                    axis_config={"color": GRID, "include_numbers": True, "font_size": 11, "decimal_number_config": {"num_decimal_places": 3}}).move_to(RIGHT * 4.3 + DOWN * 1.2)
        zc = zoom.plot(exacta, x_range=[0, 0.006], color=AMBER, stroke_width=3)
        lz = txt("primeros 0.006 s", 13, AMBER).next_to(zoom, UP, buff=0.08)
        marco = SurroundingRectangle(Dot(ax.c2p(0, 0.5)), color=AMBER, buff=0.25)
        self.play(Create(marco), Create(zoom), FadeIn(lz), run_time=0.8)
        self.play(Create(zc), run_time=1.2)
        self.cue("un método explícito lo sigue sintiendo")
        m = txt("el modo rápido ya no se ve, pero sigue limitando el paso", 15, RED).next_to(ax, UP, buff=0.15)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E02Escalas(Narrada):
    episodio, numero = "V024", 2

    def construct(self):
        self.add(titulo("Dos escalas temporales compiten"))
        self.cue("El modo rápido tiene una escala temporal")
        esc = VGroup(VGroup(tex(r"\tau_{\text{rápido}}\approx\frac1{1000}=0.001", 0.7, RED)), VGroup(tex(r"\tau_{\text{lento}}\approx1", 0.7, CYAN))).arrange(RIGHT, buff=1.6).move_to(UP * 1.9)
        self.play(FadeIn(esc[0]), run_time=0.6)
        self.cue("el movimiento lento cambia")
        self.play(FadeIn(esc[1]), run_time=0.6)
        nl = NumberLine(x_range=[0, 1, 0.1], length=10, color=GRID, include_numbers=True, font_size=16).move_to(DOWN * 0.2)
        self.play(Create(nl), run_time=0.6)
        self.cue("No necesitamos seguir cada detalle")
        lento = VGroup(*[Line(nl.n2p(t) + UP * 0.2, nl.n2p(t) + UP * 0.55, color=CYAN, stroke_width=3) for t in np.arange(0, 1.01, 0.1)])
        ll = txt("malla para la parte lenta: h = 0.1 (10 pasos)", 15, CYAN).next_to(nl, UP, buff=0.75)
        self.play(LaggedStart(*[Create(l) for l in lento], lag_ratio=0.05), FadeIn(ll), run_time=0.9)
        self.cue("un método explícito puede estar obligado")
        rap = VGroup(*[Line(nl.n2p(t) + DOWN * 0.5, nl.n2p(t) + DOWN * 0.8, color=RED, stroke_width=1) for t in np.arange(0, 1.0001, 0.002)])
        lr = txt("Euler explícito estable: h < 0.002 (más de 500 pasos)", 15, RED).next_to(nl, DOWN, buff=0.95)
        self.play(Create(rap), FadeIn(lr), run_time=1.6)
        self.cue("Esa es la tensión de un problema rígido")
        m = txt("rígido: la estabilidad, no la precisión, fija el paso", 18, AMBER).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(m), run_time=0.7)
        self.cierre()


class E03Prueba(Narrada):
    episodio, numero = "V024", 3

    def construct(self):
        self.add(titulo("La estabilidad se estudia con una ecuación de prueba"))
        self.cue("Para estudiar qué hace un método")
        tp = tex(r"y'=\lambda y,\qquad z=h\lambda", 0.9).move_to(UP * 1.9)
        self.play(Write(tp), run_time=0.9)
        self.cue("En cada paso de tamaño hache")
        ex = tex(r"\text{exacto: }y(t+h)=e^{z}\,y(t)", 0.7, CYAN).next_to(tp, DOWN, buff=0.5)
        self.play(FadeIn(ex), run_time=0.7)
        self.cue("Un método numérico produce")
        me = tex(r"\text{método: }y_{n+1}=R(z)\,y_n\ \Rightarrow\ y_n=R(z)^n\,y_0", 0.7, AMBER).next_to(ex, DOWN, buff=0.35)
        self.play(FadeIn(me), run_time=0.8)
        self.cue("Si ese factor tiene módulo mayor que uno")
        ax = Axes(x_range=[0, 8, 2], y_range=[-3, 3, 1], x_length=5.0, y_length=2.2, axis_config={"color": GRID, "font_size": 12}, tips=False).move_to(DOWN * 2.0 + LEFT * 2.6)
        bien = VGroup(*[Dot(ax.c2p(n, 2.5 * 0.5 ** n), color=MINT, radius=0.05) for n in range(9)])
        mal = VGroup(*[Dot(ax.c2p(n, np.clip(0.3 * (-1.4) ** n, -3, 3)), color=RED, radius=0.05) for n in range(9)])
        lb = VGroup(tex(r"|R|<1", 0.5, MINT), tex(r"|R|>1", 0.5, RED)).arrange(DOWN, buff=0.15).next_to(ax, RIGHT, buff=0.3)
        self.play(Create(ax), FadeIn(bien), FadeIn(mal), FadeIn(lb), run_time=1.2)
        self.cue("La región de estabilidad pertenece al método")
        r = VGroup(tex(r"\{z:\ |R(z)|\le 1\}", 0.65, AMBER), txt("pertenece al método,\nno al fenómeno físico", 14, MUTED)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.9 + DOWN * 2.0)
        self.play(FadeIn(r), run_time=0.7)
        self.cierre()


class E04Euler(Narrada):
    episodio, numero = "V024", 4

    def construct(self):
        self.add(titulo("Euler explícito tiene una región limitada"))
        ax, et = complejo()
        ax.move_to(LEFT * 3.6 + DOWN * 0.3)
        et = VGroup(tex(r"\operatorname{Re}z", 0.42, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex(r"\operatorname{Im}z", 0.42, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        self.add(ax, et)
        self.cue("Para Euler explícito, el factor")
        rz = tex(r"R(z)=1+z", 0.8, AMBER).move_to(RIGHT * 3.4 + UP * 2.2)
        self.play(FadeIn(rz), run_time=0.6)
        disco = Circle(radius=ax.x_axis.get_unit_size(), color=MINT, fill_opacity=0.25).move_to(ax.c2p(-1, 0))
        ld = tex(r"|1+z|<1", 0.55, MINT).next_to(disco, UP, buff=0.05)
        self.play(DrawBorderThenFill(disco), FadeIn(ld), run_time=1.0)
        self.cue("Eso equivale a que el producto")
        seg = Line(ax.c2p(-2, 0), ax.c2p(0, 0), color=AMBER, stroke_width=7)
        ls = tex(r"-2<h\lambda<0", 0.6, AMBER).next_to(rz, DOWN, buff=0.35)
        self.play(Create(seg), FadeIn(ls), run_time=0.8)
        self.cue("En nuestro modo rápido")
        ll = tex(r"\lambda=-1000\ \Rightarrow\ 0<h<0.002", 0.6, RED).next_to(ls, DOWN, buff=0.3)
        self.play(FadeIn(ll), run_time=0.7)
        p1 = Dot(ax.c2p(-1, 0), color=MINT, radius=0.08)
        l1 = tex(r"h=0.001:\ z=-1,\ R=0", 0.5, MINT).next_to(ll, DOWN, buff=0.3)
        fl = Arrow(ax.c2p(-2.6, 1.2), ax.c2p(-3.2, 0.1), color=RED, buff=0)
        l2 = tex(r"h=0.01:\ z=-10,\ R=-9", 0.5, RED).next_to(l1, DOWN, buff=0.15)
        fuera = tex(r"z=-10\ \text{fuera}", 0.45, RED).next_to(fl.get_start(), UP, buff=0.05)
        self.play(FadeIn(p1), FadeIn(l1), run_time=0.6)
        self.play(GrowArrow(fl), FadeIn(fuera), FadeIn(l2), run_time=0.7)
        self.cue("Un paso más grande no solo pierde exactitud")
        tab = tex(r"y_n:\ 0,\ 10,\ -80,\ 730,\ -6560,\ 59050", 0.5, RED).next_to(l2, DOWN, buff=0.3)
        self.play(FadeIn(tab), run_time=0.8)
        self.cierre()


class E05Implicitos(Narrada):
    episodio, numero = "V024", 5

    def construct(self):
        self.add(titulo("Los métodos implícitos cambian la región de estabilidad"))
        self.cue("Los métodos implícitos calculan el nuevo estado")
        ie = tex(r"y_{n+1}=y_n+h\,f(t_{n+1},\,y_{n+1})", 0.75, CYAN).move_to(UP * 2.0)
        self.play(Write(ie), run_time=0.9)
        self.cue("Eso requiere resolver una ecuación algebraica")
        c = txt("en cada paso: ecuación algebraica · Jacobiano · factorización LU", 15, MUTED).next_to(ie, DOWN, buff=0.3)
        self.play(FadeIn(c), run_time=0.6)
        self.cue("A cambio, métodos como Radau")
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 2400, 600], x_length=5.6, y_length=3.0,
                  axis_config={"color": GRID, "font_size": 12}, y_axis_config={"include_numbers": True}).move_to(LEFT * 2.2 + DOWN * 1.5)
        cols = {"RK45": RED, "Radau": MINT, "BDF": VIOLET}
        barras = VGroup()
        for i, (m, (pa, ev, jac, lu)) in enumerate(CONTEOS.items()):
            x = i + 1
            u = ax.y_axis.get_unit_size()
            bp = Rectangle(width=0.32, height=max(pa * u, 0.02), color=cols[m], fill_opacity=0.9).move_to(ax.c2p(x - 0.2, pa / 2))
            be = Rectangle(width=0.32, height=ev * u, color=cols[m], fill_opacity=0.35).move_to(ax.c2p(x + 0.2, ev / 2))
            lab = VGroup(txt(m, 14, cols[m]), tex(rf"{pa}\ /\ {ev}", 0.42, cols[m])).arrange(DOWN, buff=0.05).next_to(ax.c2p(x, 0), DOWN, buff=0.12)
            barras.add(VGroup(bp, be, lab))
        ley = VGroup(txt("barra llena: pasos", 13, MUTED), txt("barra clara: evaluaciones", 13, MUTED)).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.play(Create(ax), FadeIn(ley), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(b) for b in barras], lag_ratio=0.3), run_time=1.6)
        det = VGroup(txt("rtol = 1e-6, atol = 1e-8", 14, MUTED), tex(r"\text{Radau: 3 Jacobianos, 46 LU}", 0.5, MINT), tex(r"\text{BDF: 4 Jacobianos, 28 LU}", 0.5, VIOLET)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(RIGHT * 4.0 + DOWN * 1.3)
        self.play(FadeIn(det), run_time=0.7)
        self.cue("No son gratis ni universalmente superiores")
        m = txt("comparar error, costo y estructura del problema", 16, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E06AL(Narrada):
    episodio, numero = "V024", 6

    def construct(self):
        self.add(titulo("A-estabilidad y L-estabilidad responden preguntas distintas"))
        self.cue("Un método es A estable")
        ax, _ = complejo(rx=(-3, 3), ry=(-2, 2), ancho=4.2, alto=3.0)
        ax.move_to(LEFT * 3.8 + UP * 0.4)
        semi = Rectangle(width=ax.x_axis.get_unit_size() * 3, height=ax.y_axis.get_unit_size() * 4, color=MINT, fill_opacity=0.2, stroke_width=0).move_to(ax.c2p(-1.5, 0))
        la = VGroup(tex(r"\operatorname{Re}z\le0\ \Rightarrow\ |R(z)|\le1", 0.55, MINT), txt("A-estable", 14, MINT)).arrange(DOWN, buff=0.08).next_to(ax, DOWN, buff=0.15)
        self.play(Create(ax), FadeIn(semi), FadeIn(la), run_time=1.0)
        self.cue("La estabilidad L añade")
        ll = VGroup(tex(r"R(z)\to0\ \text{cuando}\ z\to-\infty", 0.55, AMBER), txt("L-estable", 14, AMBER)).arrange(DOWN, buff=0.08).next_to(la, DOWN, buff=0.2)
        self.play(FadeIn(ll), run_time=0.7)
        g = Axes(x_range=[-50, 0, 10], y_range=[-1.1, 1.1, 0.5], x_length=5.6, y_length=3.2,
                 axis_config={"color": GRID, "include_numbers": True, "font_size": 12}).move_to(RIGHT * 3.3 + DOWN * 0.2)
        lg = VGroup(tex(r"z=h\lambda", 0.45, MUTED).next_to(g.x_axis.get_start(), DOWN, buff=0.35), tex("R(z)", 0.45, MUTED).next_to(g.y_axis.get_end(), RIGHT, buff=0.1))
        self.cue("Euler implícito es A estable y L estable")
        ei = g.plot(lambda z: 1 / (1 - z), x_range=[-50, 0], color=CYAN, stroke_width=3)
        lei = tex(r"\text{Euler implícito: }\frac{1}{1-z}\to0", 0.5, CYAN).next_to(g, UP, buff=0.1)
        self.play(Create(g), FadeIn(lg), run_time=0.6)
        self.play(Create(ei), FadeIn(lei), run_time=1.1)
        self.cue("la regla del trapecio es A estable pero no L estable")
        tr = g.plot(lambda z: (1 + z / 2) / (1 - z / 2), x_range=[-50, 0], color=RED, stroke_width=3)
        ltr = tex(r"\text{trapecio: }\frac{1+z/2}{1-z/2}\to-1", 0.5, RED).next_to(g, DOWN, buff=0.15)
        self.play(Create(tr), FadeIn(ltr), run_time=1.1)
        osc = txt("los modos rígidos oscilan sin amortiguarse", 14, RED).next_to(ltr, DOWN, buff=0.1)
        self.play(FadeIn(osc), run_time=0.5)
        self.cue("Radau dos A es L estable")
        notas = VGroup(txt("Radau IIA: L-estable", 14, MINT), txt("BDF: depende del orden", 14, VIOLET)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).to_corner(DL, buff=0.35)
        self.play(FadeIn(notas), run_time=0.6)
        self.cierre()


class E07Difusion(Narrada):
    episodio, numero = "V024", 7

    def construct(self):
        self.add(titulo("La rigidez también aparece al discretizar el espacio"))
        self.cue("Una ecuación de difusión en el espacio")
        pde = tex(r"u_t=u_{xx},\ x\in[0,1]\ \xrightarrow{\ \Delta x\ }\ \mathbf u'=A\,\mathbf u", 0.75).move_to(UP * 2.0)
        self.play(Write(pde), run_time=1.0)
        malla = VGroup(*[Dot([x, 1.05, 0], radius=0.05, color=CYAN) for x in np.linspace(-3, 3, 11)])
        self.play(FadeIn(malla), run_time=0.6)
        self.cue("Al refinar la malla")
        lj = tex(r"\lambda_j=-\frac{4}{\Delta x^2}\sin^2\!\Big(\frac{j\pi\Delta x}{2}\Big)", 0.7, AMBER).move_to(UP * 0.1)
        self.play(FadeIn(lj), run_time=0.8)
        nl = NumberLine(x_range=[-1700, 0, 400], length=11, color=GRID, include_numbers=True, font_size=14).move_to(DOWN * 1.6)
        self.play(Create(nl), run_time=0.6)
        d1 = VGroup(*[Dot(nl.n2p(l) + UP * 0.25, radius=0.05, color=CYAN) for l in lam_dif(0.1)])
        d2 = VGroup(*[Dot(nl.n2p(l) + UP * 0.55, radius=0.05, color=RED) for l in lam_dif(0.05)])
        l1 = tex(r"\Delta x=0.1:\ \max|\lambda|\approx390",0.5, CYAN).next_to(nl, DOWN, buff=0.45).align_to(nl, LEFT)
        l2 = tex(r"\Delta x=0.05:\ \max|\lambda|\approx1590", 0.5, RED).next_to(l1, RIGHT, buff=0.8)
        self.play(FadeIn(d1), FadeIn(l1), run_time=0.8)
        self.play(FadeIn(d2), FadeIn(l2), run_time=0.8)
        self.cue("Así, una malla más fina")
        h = VGroup(tex(r"\max|\lambda|\approx\frac{4}{\Delta x^2}", 0.6, AMBER), tex(r"\text{Euler explícito: }h\le\frac{\Delta x^2}{2}", 0.6, RED)).arrange(RIGHT, buff=0.8).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(h), run_time=0.8)
        self.cue("Es una conexión entre discretización")
        self.play(Indicate(h[1], color=RED), run_time=1.0)
        self.cierre()


class E08Elegir(Narrada):
    episodio, numero = "V024", 8

    def construct(self):
        self.add(titulo("Elegir el integrador exige mirar el problema y el error"))
        self.cue("En el Cuaderno ocho")
        rec = VGroup(tarjeta("Cuaderno 8", "un explícito y dos rígidos", CYAN), tarjeta("Entrega 6", "Euler explícito e implícito", AMBER),
                     tarjeta("Laboratorio 2", "pasos y evaluaciones, problema químico", MINT)).arrange(RIGHT, buff=0.3).move_to(UP * 1.6)
        self.play(LaggedStart(*[FadeIn(r) for r in rec[:2]], lag_ratio=0.3), run_time=1.0)
        self.cue("En el Laboratorio dos contarás pasos")
        self.play(FadeIn(rec[2]), run_time=0.6)
        self.cue("El número de pasos no es el error")
        nos = VGroup(tex(r"\#\text{pasos}\neq\text{error}", 0.65, RED), tex(r"\#\text{evaluaciones}\neq\text{precisión}", 0.65, RED),
                     txt("suave en apariencia ≠ sin dinámica rápida", 16, RED)).arrange(DOWN, buff=0.2).move_to(DOWN * 0.1)
        self.play(LaggedStart(*[FadeIn(n) for n in nos], lag_ratio=0.3), run_time=1.2)
        self.cue("La decisión debe combinar")
        crit = VGroup(*[VGroup(panel(2.2, 0.55, c), txt(s, 13, c)) for s, c in (("estabilidad", MINT), ("error medido", AMBER), ("tolerancias", CYAN), ("costo", RED), ("horizonte físico", VIOLET))]).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=0.5)
        for g in crit:
            g[1].move_to(g[0])
        self.play(LaggedStart(*[FadeIn(g) for g in crit], lag_ratio=0.2), run_time=1.2)
        self.cierre()
