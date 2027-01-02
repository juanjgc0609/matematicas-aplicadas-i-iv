"""V001, escena 9 — Del modelo al Laboratorio 3.

Las escenas 1 a 8 siguen en ``v001_revision.py`` con su voz aprobada. Esta escena reemplaza
la clase ``CierreAplicacionesLaboratorio`` de ese archivo, que describía un laboratorio anterior.
Las curvas son esquemáticas: no muestran el área mínima ni el coeficiente del goteo, que son
resultados del Laboratorio 3.
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, CYAN, GRID, MINT, MUTED, PANEL, RED, panel, tex, titulo, txt
from estudio.narrado import Narrada

# Tormenta esquemática: intensidad de entrada Q(t) y registros en instantes irregulares.
Q = lambda t: 3.2 * np.exp(-((t - 1.6) / 0.7) ** 2) + 0.6 * np.exp(-((t - 3.2) / 0.5) ** 2)
T_REG = np.array([0.0, 0.5, 0.8, 1.2, 1.4, 1.7, 2.1, 2.6, 3.0, 3.3, 3.9, 4.6, 5.0])
C_GOTEO, H_TANQUE, AREAS = 0.35, 1.0, (3.2, 4.0, 5.0)


def nivel_euler(A, h=0.05, t1=5.0):
    ts = np.arange(0, t1 + 1e-9, h)
    hs = [0.0]
    for t in ts[:-1]:
        hs.append(max(0.0, hs[-1] + h * (Q(t) - C_GOTEO * np.sqrt(hs[-1])) / A))
    return ts, np.array(hs)


_MAX = [nivel_euler(A)[1].max() for A in AREAS]
assert _MAX[0] > H_TANQUE and all(m < H_TANQUE for m in _MAX[1:])


class E09Laboratorio(Narrada):
    episodio, numero = "V001", 9

    def construct(self):
        self.add(titulo("Del modelo al Laboratorio 3"))
        self.cue("Electricidad, agua, movimiento y población")
        casos = VGroup(*[VGroup(panel(2.9, 1.6, CYAN), VGroup(txt(n, 15, CYAN), tex(a, 0.55), tex(b, 0.5, MINT)).arrange(DOWN, buff=0.12)) for n, a, b in (
            ("electricidad", r"P(t)\ [\mathrm{kW}]", r"E_0+\Delta E"), ("agua", r"q(t)\ [\mathrm{m^3/h}]", r"V_0+\Delta V"),
            ("movimiento", r"v(t)\ [\mathrm{km/h}]", r"x_0+\Delta x"), ("población", r"r(t)\ [\text{ind/año}]", r"N_0+\Delta N"))]).arrange(RIGHT, buff=0.3).move_to(UP * 0.9)
        for c in casos:
            c[1].move_to(c[0])
        self.play(LaggedStart(*[FadeIn(c, shift=0.1 * UP) for c in casos], lag_ratio=0.2), run_time=1.4)
        self.cue("La cantidad final es la inicial más lo acumulado")
        f = tex(r"Q(b)=Q(a)+\int_a^b r(t)\,dt", 0.9, AMBER).next_to(casos, DOWN, buff=0.7)
        self.play(Write(f), run_time=1.0)
        self.cue("En el Laboratorio tres usarás esta idea")
        self.play(FadeOut(casos), f.animate.scale(0.6).to_edge(UP, buff=0.9), run_time=0.8)
        paneles = VGroup(*[panel(4.3, 4.6, c) for c in (CYAN, MINT, AMBER)]).arrange(RIGHT, buff=0.25).move_to(DOWN * 0.6)
        cab = VGroup(*[txt(s, 15, c).move_to(p.get_top() + DOWN * 0.28) for s, c, p in zip(("entrada: la tormenta", "salida: el goteo", "nivel: entra y sale"), (CYAN, MINT, AMBER), paneles)])
        self.play(FadeIn(paneles), FadeIn(cab), run_time=0.8)

        a1 = Axes(x_range=[0, 5, 1], y_range=[0, 3.5, 1], x_length=3.5, y_length=2.6, axis_config={"color": GRID}, tips=False).move_to(paneles[0].get_center() + UP * 0.05)
        self.cue("Un pluviógrafo registra la intensidad")
        cQ = a1.plot(Q, x_range=[0, 5, 0.02], color=CYAN, stroke_width=2.5)
        reg = VGroup(*[Dot(a1.c2p(t, Q(t)), radius=0.045, color=CYAN) for t in T_REG])
        self.play(Create(a1), Create(cQ), FadeIn(reg), run_time=1.0)
        self.cue("con la regla del trapecio calcularás")
        trap = VGroup(*[Polygon(a1.c2p(a, 0), a1.c2p(a, Q(a)), a1.c2p(b, Q(b)), a1.c2p(b, 0), color=CYAN, fill_opacity=0.25, stroke_width=1) for a, b in zip(T_REG[:-1], T_REG[1:])])
        lt = tex(r"\int Q(t)\,dt\ \text{por trapecios}", 0.5, CYAN).next_to(a1, DOWN, buff=0.2)
        self.play(LaggedStart(*[FadeIn(p) for p in trap], lag_ratio=0.08), FadeIn(lt), run_time=1.2)

        self.cue("Una prueba de vaciado te dirá")
        base = paneles[1].get_center() + DOWN * 1.2
        tanque = Rectangle(width=1.5, height=2.4, color=MINT).move_to(base + UP * 1.2 + LEFT * 0.8)
        h0 = 2.2
        nivel = ValueTracker(h0)
        agua = always_redraw(lambda: Rectangle(width=1.46, height=max(0.01, nivel.get_value()), color=CYAN, fill_opacity=0.35, stroke_width=0).align_to(tanque, DOWN).move_to(tanque.get_bottom() + UP * max(0.01, nivel.get_value()) / 2))
        chorro = Line(tanque.get_corner(DR) + LEFT * 0.1, tanque.get_corner(DR) + RIGHT * 0.25 + DOWN * 0.35, color=CYAN, stroke_width=3)
        lt2 = tex(r"A_0\,h'=-c\sqrt{h}", 0.55, MINT).next_to(tanque, RIGHT, buff=0.35).shift(UP * 0.6)
        self.play(Create(tanque), FadeIn(agua), Create(chorro), FadeIn(lt2), run_time=0.9)
        tor = lambda s: (np.sqrt(h0) - 0.5 * s) ** 2
        self.play(UpdateFromAlphaFunc(nivel, lambda m, a: m.set_value(tor(2.4 * a))), run_time=2.2, rate_func=linear)
        lt3 = VGroup(txt("baja cada vez", 13, MUTED), txt("más despacio", 13, MUTED)).arrange(DOWN, buff=0.04).next_to(lt2, DOWN, buff=0.25)
        self.play(FadeIn(lt3), run_time=0.5)

        a3 = Axes(x_range=[0, 5, 1], y_range=[0, 1.4, 0.5], x_length=3.5, y_length=2.6, axis_config={"color": GRID}, tips=False).move_to(paneles[2].get_center() + UP * 0.05)
        lim = DashedLine(a3.c2p(0, H_TANQUE), a3.c2p(5, H_TANQUE), color=RED, stroke_width=2)
        ll = txt("altura del tanque", 12, RED).next_to(a3.c2p(0.15, H_TANQUE), UP, buff=0.05, aligned_edge=LEFT)
        self.cue("simularás el nivel con el método de Euler")
        self.play(Create(a3), Create(lim), FadeIn(ll), run_time=0.8)
        cols = (RED, AMBER, MINT)
        curvas = VGroup()
        for A, col in zip(AREAS, cols):
            ts, hs = nivel_euler(A)
            curvas.add(VMobject(color=col, stroke_width=2.5).set_points_as_corners([a3.c2p(t, min(h, 1.38)) for t, h in zip(ts[::2], hs[::2])]))
        self.play(LaggedStart(*[Create(c) for c in curvas], lag_ratio=0.3), run_time=2.0)
        le = VGroup(tex(r"A\,h'=Q(t)-c\sqrt{h}", 0.5, AMBER), txt("tres bases: la menor desborda", 12, MUTED)).arrange(DOWN, buff=0.08).next_to(a3, DOWN, buff=0.15)
        self.play(FadeIn(le), run_time=0.6)
        self.cue("el tanque más pequeño que no se desborda")
        self.play(Indicate(curvas[1], color=AMBER), run_time=0.9)
        self.cue("No basta con obtener una curva")
        cierre = txt("MEDIMOS  →  PARTIMOS  →  SUMAMOS  →  DECIDIMOS", 19, MUTED).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(cierre, shift=0.1 * UP), run_time=0.8)
        self.cierre()
