"""V000 — Cuando la frecuencia cambia demasiado rápido. Nueve escenas.

Guion canónico: ``Guiones/V000_DERIVADAS_REFERENCIA`` (Matemáticas Aplicadas I, U2).
Las escenas antiguas de ``V000_piloto/escenas`` pertenecen a una versión previa y no se usan.
La curva de frecuencia es esquemática: sigue las fases y los valores que reportan Ofgem y ESO,
pero no es el registro medido.
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.interpolate import PchipInterpolator

from estudio.estilo import AMBER, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

# Curva esquemática del 9 de agosto de 2019 (t en segundos desde 16:52:33).
_TK = np.array([0, 2, 4, 8, 14, 20, 25, 32, 40, 50, 58, 64, 70, 76, 80, 88, 100, 120, 150, 180])
_FK = np.array([50.00, 49.70, 49.50, 49.30, 49.17, 49.11, 49.10, 49.16, 49.20, 49.20, 49.19, 49.05, 48.92, 48.80, 48.79, 48.88, 49.10, 49.40, 49.75, 49.92])
FREC = PchipInterpolator(_TK, _FK)
DFREC = FREC.derivative()
assert -DFREC(0.5) > 0.125 and abs(FREC(25) - 49.1) < 0.02 and abs(FREC(45) - 49.2) < 0.02 and FREC(80) < 48.8


def J(q):
    return 0.4 * q ** 2 + 50 / q


def dJ(q):
    return 0.8 * q - 50 / q ** 2


assert abs(dJ(2) + 10.9) < 1e-9 and abs(dJ(5) - 2) < 1e-9 and 150 + 737 + 244 == 1131


def ejes_frec(ancho=8.0, alto=3.6, t1=180):
    return Axes(x_range=[0, t1, 30], y_range=[48.6, 50.1, 0.2], x_length=ancho, y_length=alto,
                axis_config={"color": GRID, "include_numbers": True, "font_size": 12},
                y_axis_config={"decimal_number_config": {"num_decimal_places": 1}}, tips=False)


def curva_frec(ax, t0=0, t1=180, color=CYAN, ancho=3):
    return ax.plot(lambda t: float(FREC(t)), x_range=[t0, t1, 0.5], color=color, stroke_width=ancho)


def tangente(ax, f, df, x0, largo, color=AMBER):
    y0, m = f(x0), df(x0)
    ux, uy = ax.x_axis.get_unit_size(), ax.y_axis.get_unit_size()
    v = np.array([ux, m * uy, 0])
    v = v / np.linalg.norm(v) * largo / 2
    p = ax.c2p(x0, y0)
    return Line(p - v, p + v, color=color, stroke_width=4)


def caja(texto, color, ancho=3.3, alto=0.9, tam=16, sub=None):
    contenido = VGroup(txt(texto, tam, color))
    if sub:
        contenido.add(txt(sub, 12, MUTED))
    contenido.arrange(DOWN, buff=0.06)
    g = VGroup(panel(ancho, alto, color), contenido)
    g[1].move_to(g[0])
    return g


class E01Falla(Narrada):
    episodio, numero = "V000", 1

    def construct(self):
        self.add(titulo("La red no espera a que el valor llegue al límite"))
        reloj = VGroup(txt("9 de agosto de 2019", 16, MUTED), txt("16:52:33 BST", 30, CYAN)).arrange(DOWN, buff=0.1).move_to(LEFT * 4.6 + UP * 2.0)
        self.play(FadeIn(reloj), run_time=0.8)
        torres = VGroup(*[VGroup(Line(DOWN * 0.7, UP * 0.7, color=GRID, stroke_width=3), Line(LEFT * 0.35 + UP * 0.5, RIGHT * 0.35 + UP * 0.5, color=GRID, stroke_width=3)).move_to(LEFT * 4.5 + RIGHT * 2.2 * i + DOWN * 0.2) for i in range(4)])
        linea = VGroup(*[Line(torres[i][1].get_right(), torres[i + 1][1].get_left(), color=MUTED, stroke_width=2) for i in range(3)])
        self.play(FadeIn(torres), Create(linea), run_time=0.9)
        self.cue("un rayo provocó una falla breve")
        rayo = VMobject(color=AMBER, stroke_width=5).set_points_as_corners([UP * 2.4 + LEFT * 1.0, UP * 1.4 + LEFT * 1.35, UP * 1.5 + LEFT * 0.95, UP * 0.35 + LEFT * 1.25])
        self.play(Create(rayo), linea[1].animate.set_color(RED), run_time=0.5)
        self.cue("La línea se protegió")
        desp = txt("falla despejada en ≈ 80 ms", 16, MINT).next_to(torres, DOWN, buff=0.35)
        self.play(FadeOut(rayo), linea[1].animate.set_color(MUTED), FadeIn(desp), run_time=0.8)
        self.cue("varias fuentes de generación dejaron")
        med = VGroup(panel(2.6, 1.3, CYAN), txt("frecuencia", 13, MUTED))
        med[1].move_to(med[0].get_top() + DOWN * 0.22)
        med.move_to(RIGHT * 4.5 + UP * 1.9)
        k = ValueTracker(0.0)
        val = always_redraw(lambda: txt(f"{float(FREC(k.get_value())):.2f} Hz", 26, CYAN).move_to(med[0].get_center() + DOWN * 0.15))
        self.play(FadeIn(med), FadeIn(val), run_time=0.5)
        self.play(k.animate.set_value(6.0), run_time=2.4, rate_func=linear)
        self.cue("Lo decisivo no fue únicamente")
        self.play(Indicate(med[0], color=CYAN), run_time=0.8)
        self.cue("También importaba qué tan rápido")
        q = txt("¿cuánto vale ahora?   ·   ¿qué tan rápido cambia?", 18, AMBER).to_edge(DOWN, buff=1.0)
        self.play(FadeIn(q), run_time=0.7)
        self.cue("necesitamos una idea del cálculo")
        p = txt("la pendiente", 22, AMBER).next_to(q, DOWN, buff=0.3)
        self.play(FadeIn(p, shift=0.1 * UP), run_time=0.6)
        self.cierre()


class E02ValorTasa(Narrada):
    episodio, numero = "V000", 2

    def construct(self):
        self.add(titulo("Un valor y una rapidez cuentan historias distintas"))
        a1 = Axes(x_range=[0, 4, 1], y_range=[49.0, 50.2, 0.5], x_length=4.6, y_length=2.8, axis_config={"color": GRID}, tips=False).move_to(LEFT * 3.4 + DOWN * 0.3)
        a2 = a1.copy().move_to(RIGHT * 3.0 + DOWN * 0.3)
        r1 = a1.plot(lambda t: 49.3 + 0.12 * t, x_range=[0, 4], color=MINT, stroke_width=3)
        r2 = a2.plot(lambda t: 50.0 - 0.18 * t, x_range=[0, 4], color=RED, stroke_width=3)
        self.cue("Una frecuencia puede estar por debajo")
        self.play(Create(a1), Create(r1), run_time=0.9)
        l1 = VGroup(txt("por debajo de 50 Hz", 14, MINT), txt("pero subiendo", 14, MINT)).arrange(DOWN, buff=0.05).next_to(a1, UP, buff=0.15)
        self.play(FadeIn(l1), run_time=0.5)
        self.cue("También puede estar cerca de lo normal")
        self.play(Create(a2), Create(r2), run_time=0.9)
        l2 = VGroup(txt("cerca de 50 Hz", 14, RED), txt("pero cayendo rápido", 14, RED)).arrange(DOWN, buff=0.05).next_to(a2, UP, buff=0.15)
        self.play(FadeIn(l2), run_time=0.5)
        self.cue("El número que muestra el medidor")
        h = DashedLine(a1.c2p(0, 49.6), a2.c2p(4, 49.6), color=MUTED, stroke_width=2)
        lh = tex(r"f=49.6\ \mathrm{Hz}\ \text{en ambos paneles}", 0.55, MUTED).move_to(UP * 2.25)
        d1, d2 = Dot(a1.c2p(2.5, 49.6), color=MINT), Dot(a2.c2p(20 / 9, 49.6), color=RED)
        self.play(Create(h), FadeIn(d1, d2, lh), run_time=0.9)
        self.cue("La tasa de cambio responde otra pregunta")
        t1 = tangente(a1, lambda t: 49.3 + 0.12 * t, lambda t: 0.12, 2.5, 1.6, MINT)
        t2 = tangente(a2, lambda t: 50.0 - 0.18 * t, lambda t: -0.18, 20 / 9, 1.6, RED)
        s = VGroup(tex(r"f'=+0.12\ \mathrm{Hz/s}", 0.5, MINT).next_to(a1, DOWN, buff=0.3), tex(r"f'=-0.18\ \mathrm{Hz/s}", 0.5, RED).next_to(a2, DOWN, buff=0.3))
        self.play(Create(t1), Create(t2), FadeIn(s), run_time=0.9)
        self.cue("La frecuencia se mide en hercios")
        u = VGroup(tex(r"f\ [\mathrm{Hz}]:\ \text{estado}", 0.6, CYAN), tex(r"f'\ [\mathrm{Hz/s}]:\ \text{cómo evoluciona}", 0.6, AMBER)).arrange(RIGHT, buff=1.2).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(u[0]), run_time=0.5)
        self.cue("Su tasa de cambio se mide en hercios por segundo")
        self.play(FadeIn(u[1]), run_time=0.5)
        self.cue("No son dos formas de escribir")
        self.play(Circumscribe(u, color=AMBER), run_time=1.0)
        self.cierre()


class E03Secante(Narrada):
    episodio, numero = "V000", 3

    def construct(self):
        self.add(titulo("De una secante a la derivada"))
        ax = Axes(x_range=[0, 30, 5], y_range=[49.0, 50.1, 0.2], x_length=7.2, y_length=3.6, axis_config={"color": GRID, "include_numbers": True, "font_size": 12},
                  y_axis_config={"decimal_number_config": {"num_decimal_places": 1}}, tips=False).move_to(LEFT * 2.2 + DOWN * 0.4)
        lx = VGroup(txt("t (s)", 13, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.45), txt("f (Hz)", 13, MUTED).next_to(ax.y_axis.get_end(), UP, buff=0.1))
        c = ax.plot(lambda t: float(FREC(t)), x_range=[0, 30, 0.2], color=CYAN, stroke_width=3)
        self.add(ax, lx, c)
        self.cue("Registra muestras")
        mu = VGroup(*[Dot(ax.c2p(t, float(FREC(t))), radius=0.045, color=CYAN) for t in np.arange(0, 30.1, 2)])
        self.play(FadeIn(mu), run_time=0.7)
        x0 = 4.0
        h = ValueTracker(10.0)
        p0 = Dot(ax.c2p(x0, float(FREC(x0))), color=AMBER, radius=0.07)
        p1 = always_redraw(lambda: Dot(ax.c2p(x0 + h.get_value(), float(FREC(x0 + h.get_value()))), color=AMBER, radius=0.07))

        def secante():
            a, b = x0, x0 + h.get_value()
            pa, pb = np.array(ax.c2p(a, float(FREC(a)))), np.array(ax.c2p(b, float(FREC(b))))
            d = (pb - pa) / np.linalg.norm(pb - pa)
            return Line(pa - d * 1.2, pb + d * 1.2, color=AMBER, stroke_width=4)

        sec = always_redraw(secante)
        val = always_redraw(lambda: tex(rf"\frac{{\Delta f}}{{\Delta t}}\approx{(float(FREC(x0 + h.get_value())) - float(FREC(x0))) / h.get_value():.3f}\ \mathrm{{Hz/s}}", 0.6, AMBER).move_to(RIGHT * 4.3 + UP * 1.3))
        self.cue("Si tomamos dos lecturas")
        self.play(FadeIn(p0), FadeIn(p1), Create(sec), run_time=0.9)
        self.cue("Esa razón es la pendiente de una secante")
        self.play(FadeIn(val), run_time=0.5)
        self.cue("Al acercar los instantes de medición")
        self.play(h.animate.set_value(0.05), run_time=3.0, rate_func=smooth)
        self.cue("obtenemos la derivada")
        d = tex(r"f'(t)=\lim_{h\to0}\frac{f(t+h)-f(t)}{h}", 0.62, MINT).move_to(RIGHT * 4.3 + UP * 0.1)
        self.play(Write(d), run_time=1.0)
        self.cue("Un relé real no recibe una derivada")
        self.play(h.animate.set_value(2.0), run_time=0.8)
        n = VGroup(txt("medición real:", 14, MUTED), txt("muestras, filtros y lógica", 14, MUTED), txt("de protección", 14, MUTED)).arrange(DOWN, buff=0.05).next_to(d, DOWN, buff=0.5)
        self.play(FadeIn(n), run_time=0.6)
        self.cue("La diferencia finita nos ayuda")
        self.play(Indicate(val, color=AMBER), run_time=0.8)
        self.cierre()


class E04RoCoF(Narrada):
    episodio, numero = "V000", 4

    def construct(self):
        self.add(titulo("La primera perturbación y el umbral de RoCoF"))
        self.cue("la primera pérdida no tuvo una sola causa")
        capas = [("generación distribuida (vector shift)", 150, AMBER), ("Hornsea 1", 737, RED), ("Little Barford, unidad de vapor", 244, VIOLET)]
        filas = VGroup()
        for i, (n, mw, col) in enumerate(capas):
            barra = Rectangle(width=mw / 737 * 4.0, height=0.42, color=col, fill_opacity=0.35, stroke_width=2)
            fila = VGroup(txt(n, 14, col), barra, tex(rf"-{mw}\ \mathrm{{MW}}", 0.55, col)).arrange(RIGHT, buff=0.25)
            filas.add(fila)
        filas.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(LEFT * 1.6 + UP * 1.2)
        self.cue("Unos ciento cincuenta megavatios")
        self.play(FadeIn(filas[0]), run_time=0.6)
        self.cue("Hornsea uno redujo su generación")
        self.play(FadeIn(filas[1]), run_time=0.6)
        self.cue("una unidad de vapor de Little Barford")
        self.play(FadeIn(filas[2]), run_time=0.6)
        self.cue("En conjunto, las pérdidas iniciales")
        tot = tex(r"> 1130\ \mathrm{MW}\ \text{en}\approx1\ \mathrm{s}", 0.7, AMBER).next_to(filas, DOWN, buff=0.35)
        self.play(FadeIn(tot), run_time=0.6)
        ax = Axes(x_range=[0, 10, 2], y_range=[49.2, 50.05, 0.2], x_length=5.0, y_length=2.4, axis_config={"color": GRID, "include_numbers": True, "font_size": 11},
                  y_axis_config={"decimal_number_config": {"num_decimal_places": 1}}, tips=False).move_to(LEFT * 3.2 + DOWN * 2.0)
        c = ax.plot(lambda t: float(FREC(t)), x_range=[0, 10, 0.1], color=CYAN, stroke_width=3)
        self.cue("La frecuencia cayó con una rapidez")
        self.play(FadeOut(filas), tot.animate.to_edge(UP, buff=0.9).to_edge(LEFT, buff=0.5), Create(ax), Create(c), run_time=1.2)
        tg = tangente(ax, lambda t: float(FREC(t)), lambda t: float(DFREC(t)), 1.0, 1.6)
        banda = VGroup(tex(r"\mathrm{RoCoF}=\left|\frac{df}{dt}\right|>0.125\ \mathrm{Hz/s}", 0.7, AMBER), txt("umbral de tasa, no de valor", 15, MUTED)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.2 + DOWN * 0.6)
        self.play(Create(tg), run_time=0.6)
        self.cue("Ese es el umbral de RoCoF")
        self.play(FadeIn(banda), run_time=0.8)
        self.cue("Ofgem estimó que entre trescientos cincuenta")
        e = VGroup(txt("350–430 MW adicionales estimados", 18, RED), txt("generación distribuida con protecciones RoCoF antiguas", 13, MUTED)).arrange(DOWN, buff=0.08).next_to(banda, DOWN, buff=0.6)
        self.play(FadeIn(e), run_time=0.8)
        nt = nota("curva esquemática basada en los informes de Ofgem y ESO", size=12).to_edge(DOWN, buff=0.15).shift(LEFT * 3.2)
        self.play(FadeIn(nt), run_time=0.3)
        self.cierre()


class E05Fases(Narrada):
    episodio, numero = "V000", 5

    def construct(self):
        self.add(titulo("La caída se frena… y después vuelve a caer"))
        ax = ejes_frec(9.0, 4.2).move_to(LEFT * 0.9 + DOWN * 0.5)
        lx = VGroup(txt("t (s) desde 16:52:33", 13, MUTED).next_to(ax.x_axis, DOWN, buff=0.45).align_to(ax.x_axis, RIGHT), txt("f (Hz)", 13, MUTED).next_to(ax.y_axis.get_end(), UP, buff=0.1))
        nt = nota("curva esquemática basada en los informes de Ofgem y ESO", size=12).to_edge(DOWN, buff=0.12)
        self.add(ax, lx, nt)
        self.cue("La frecuencia no siguió cayendo")
        c1 = curva_frec(ax, 0, 25)
        self.play(Create(c1), run_time=1.0)
        self.cue("La respuesta automática frenó la primera caída")
        m1 = VGroup(Dot(ax.c2p(25, 49.10), color=MINT), txt("≈ 49.1 Hz, ≈ 25 s", 13, MINT))
        m1[1].next_to(m1[0], DOWN, buff=0.12)
        self.play(FadeIn(m1), run_time=0.6)
        self.cue("Luego se recuperó parcialmente")
        c2 = curva_frec(ax, 25, 58)
        m2 = txt("meseta ≈ 49.2 Hz", 13, MINT).next_to(ax.c2p(40, 49.2), UP, buff=0.18)
        self.play(Create(c2), FadeIn(m2), run_time=1.0)
        self.cue("una turbina de gas de Little Barford perdió")
        c3 = curva_frec(ax, 58, 70, RED)
        m3 = VGroup(Line(ax.c2p(58, 49.45), ax.c2p(58, 49.25), color=RED), txt("GT1A: −210 MW", 13, RED).next_to(ax.c2p(58, 49.45), UP, buff=0.08))
        self.play(FadeIn(m3), Create(c3), run_time=1.0)
        self.cue("Cerca de cuarenta y nueve hercios se registró")
        m4 = VGroup(txt("≈ 200 MW más cerca de 49 Hz", 13, RED), txt("(causa no identificada)", 12, MUTED)).arrange(DOWN, buff=0.04).move_to(ax.c2p(140, 49.05))
        f4 = Arrow(m4.get_left(), ax.c2p(70, 48.93), color=RED, buff=0.1, stroke_width=2, max_tip_length_to_length_ratio=0.08)
        c4 = curva_frec(ax, 70, 76, RED)
        self.play(FadeIn(m4), GrowArrow(f4), Create(c4), run_time=1.0)
        self.cue("Cuando la frecuencia cayó por debajo")
        um = DashedLine(ax.c2p(0, 48.8), ax.c2p(180, 48.8), color=RED, stroke_width=3)
        lu = tex(r"48.8\ \mathrm{Hz}:\ \mathrm{LFDD}", 0.55, RED).next_to(ax.c2p(150, 48.8), DOWN, buff=0.1)
        c5 = curva_frec(ax, 76, 180)
        self.play(Create(um), FadeIn(lu), run_time=0.8)
        self.play(Create(c5), Flash(ax.c2p(76, 48.8), color=RED), run_time=1.4)
        self.cierre()


class E06LFDD(Narrada):
    episodio, numero = "V000", 6

    def construct(self):
        self.add(titulo("LFDD mira el valor, no la pendiente"))
        self.cue("Aquí aparecen dos mecanismos")
        p1 = VGroup(panel(3.9, 2.4, AMBER), VGroup(txt("RoCoF", 20, AMBER), tex(r"\left|\tfrac{df}{dt}\right|\ [\mathrm{Hz/s}]", 0.65, AMBER), txt("mira la pendiente", 14, MUTED)).arrange(DOWN, buff=0.2))
        p2 = VGroup(panel(3.9, 2.4, RED), VGroup(txt("LFDD", 20, RED), tex(r"f<48.8\ \mathrm{Hz}", 0.65, RED), txt("mira el valor", 14, MUTED)).arrange(DOWN, buff=0.2))
        p3 = VGroup(panel(3.9, 2.4, CYAN), VGroup(txt("registros publicados", 17, CYAN), txt("892 MW netos · Ofgem final", 14, WHITE), txt("931 MW reportados por DNO · ESO técnico", 13, WHITE), txt("bases distintas: no se suman", 12, MUTED)).arrange(DOWN, buff=0.15))
        for p in (p1, p2, p3):
            p[1].move_to(p[0])
        VGroup(p1, p2, p3).arrange(RIGHT, buff=0.35).move_to(UP * 0.5)
        self.play(FadeIn(p1), run_time=0.6)
        self.cue("LFDD se activa cuando la frecuencia cruza")
        self.play(FadeIn(p2), run_time=0.6)
        self.cue("El informe final de Ofgem registra")
        self.play(FadeIn(p3[0]), FadeIn(p3[1][0]), FadeIn(p3[1][1]), run_time=0.7)
        self.cue("El informe técnico contemporáneo de ESO")
        self.play(FadeIn(p3[1][2]), run_time=0.5)
        self.cue("Son cifras con bases de registro distintas")
        self.play(FadeIn(p3[1][3]), Circumscribe(p3[0], color=CYAN), run_time=0.9)
        self.cue("el sistema de transmisión observó una reducción neta")
        n = VGroup(txt("desde transmisión: reducción neta ≈ 350 MW", 15, MUTED), txt("también se perdió generación distribuida: demanda desconectada ≠ generación perdida", 13, MUTED)).arrange(DOWN, buff=0.1).next_to(VGroup(p1, p2, p3), DOWN, buff=0.6)
        self.play(FadeIn(n[0]), run_time=0.6)
        self.cue("Demanda desconectada y generación")
        self.play(FadeIn(n[1]), run_time=0.6)
        self.cierre()


class E07Ruido(Narrada):
    episodio, numero = "V000", 7

    def construct(self):
        self.add(titulo("Leer la curva también exige mirar el ruido"))
        rng = np.random.default_rng(2019)
        ts = np.arange(0, 20.01, 0.2)
        base = np.array([float(FREC(t)) for t in ts])
        med = base + rng.normal(0, 0.012, ts.size)
        a1 = Axes(x_range=[0, 20, 5], y_range=[49.0, 50.1, 0.2], x_length=6.0, y_length=2.6, axis_config={"color": GRID, "include_numbers": True, "font_size": 11},
                  y_axis_config={"decimal_number_config": {"num_decimal_places": 1}}, tips=False).move_to(LEFT * 3.3 + UP * 0.6)
        l1 = txt("f (Hz): muestras con ruido", 13, MUTED).next_to(a1, UP, buff=0.1)
        self.cue("las mediciones reales no son una línea perfecta")
        self.play(Create(a1), FadeIn(l1), run_time=0.7)
        self.play(FadeIn(VGroup(*[Dot(a1.c2p(t, y), radius=0.03, color=CYAN) for t, y in zip(ts, med)])), run_time=0.8)
        a2 = Axes(x_range=[0, 20, 5], y_range=[-0.3, 0.05, 0.1], x_length=6.0, y_length=2.6, axis_config={"color": GRID, "include_numbers": True, "font_size": 11},
                  y_axis_config={"decimal_number_config": {"num_decimal_places": 1}}, tips=False).move_to(RIGHT * 3.4 + UP * 0.6)
        l2 = txt("pendiente estimada (Hz/s)", 13, MUTED).next_to(a2, UP, buff=0.1)
        self.play(Create(a2), FadeIn(l2), run_time=0.6)

        def pend(k):
            d = (med[k:] - med[:-k]) / (ts[k:] - ts[:-k])
            return ts[k:], d

        tc, dc = pend(1)
        tl, dl = pend(15)
        cc = VMobject(color=RED, stroke_width=1.5).set_points_as_corners([a2.c2p(t, np.clip(d, -0.3, 0.05)) for t, d in zip(tc, dc)])
        cl = VMobject(color=MINT, stroke_width=3).set_points_as_corners([a2.c2p(t, d) for t, d in zip(tl, dl)])
        cv = VMobject(color=AMBER, stroke_width=2).set_points_smoothly([a2.c2p(t, float(DFREC(t))) for t in ts[5:]])
        self.cue("Si usamos una ventana demasiado corta")
        self.play(Create(cc), run_time=1.2)
        lc = txt("ventana de 0.2 s: nerviosa", 13, RED).next_to(a2, DOWN, buff=0.35).align_to(a2, LEFT)
        self.play(FadeIn(lc), run_time=0.4)
        self.cue("Si usamos una ventana demasiado amplia")
        self.play(Create(cl), run_time=1.2)
        ll = txt("ventana de 3 s: suave, pero llega tarde", 13, MINT).next_to(lc, DOWN, buff=0.12).align_to(lc, LEFT)
        lv = txt("pendiente de la curva sin ruido", 13, AMBER).next_to(ll, DOWN, buff=0.12).align_to(lc, LEFT)
        self.play(FadeIn(ll), Create(cv), FadeIn(lv), run_time=0.9)
        self.cue("Por eso estimar una tasa de cambio exige")
        m = txt("resolución temporal  ⇄  sensibilidad al ruido", 18, AMBER).move_to(LEFT * 3.3 + DOWN * 2.0)
        self.play(FadeIn(m), run_time=0.6)
        self.cue("No existe una ventana universal")
        s = nota("señal sintética para explicar el muestreo", size=13).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(s), run_time=0.4)
        self.cierre()


class E08Costo(Narrada):
    episodio, numero = "V000", 8

    def construct(self):
        self.add(titulo("La pendiente también permite leer un costo"))
        ax = Axes(x_range=[0, 8, 1], y_range=[0, 60, 10], x_length=7.0, y_length=4.0, axis_config={"color": GRID, "include_numbers": True, "font_size": 12}, tips=False).move_to(LEFT * 2.2 + DOWN * 0.5)
        lx = VGroup(txt("q (caudal)", 13, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.45), txt("J(q) (costo)", 13, MUTED).next_to(ax.y_axis.get_end(), UP, buff=0.1))
        self.cue("Un modelo sencillo del costo")
        f = tex(r"J(q)=0.4q^2+\frac{50}{q}", 0.75).move_to(RIGHT * 4.4 + UP * 1.6)
        self.play(Create(ax), FadeIn(lx), Write(f), run_time=1.0)
        cJ = ax.plot(J, x_range=[1.0, 8, 0.02], color=CYAN, stroke_width=3)
        self.play(Create(cJ), run_time=1.0)
        self.cue("Su derivada, jota prima de q")
        df = tex(r"J'(q)=0.8q-\frac{50}{q^2}", 0.75, AMBER).next_to(f, DOWN, buff=0.35)
        self.play(Write(df), run_time=0.9)
        self.cue("En q igual a dos")
        t2 = tangente(ax, J, dJ, 2, 2.2, RED)
        l2 = tex(r"J'(2)=-10.9", 0.6, RED).next_to(df, DOWN, buff=0.35)
        self.play(FadeIn(Dot(ax.c2p(2, J(2)), color=RED)), Create(t2), FadeIn(l2), run_time=0.9)
        self.cue("aumentar el caudal reduce el costo")
        self.play(Indicate(l2, color=RED), run_time=0.6)
        self.cue("En q igual a cinco")
        t5 = tangente(ax, J, dJ, 5, 2.2, MINT)
        l5 = tex(r"J'(5)=2", 0.6, MINT).next_to(l2, DOWN, buff=0.2)
        self.play(FadeIn(Dot(ax.c2p(5, J(5)), color=MINT)), Create(t5), FadeIn(l5), run_time=0.9)
        self.cue("Esa lectura del signo es una parte")
        s = VGroup(txt("el signo de J′ dice", 15, MUTED), txt("hacia dónde conviene moverse", 15, MUTED)).arrange(DOWN, buff=0.06).next_to(l5, DOWN, buff=0.4)
        self.play(FadeIn(s), run_time=0.6)
        self.cue("Encontrar dónde se detiene ese cambio de signo")
        q = txt("¿dónde cambia de signo?  →  video de optimización", 16, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(q), run_time=0.6)
        self.cierre()


class E09Laboratorio(Narrada):
    episodio, numero = "V000", 9

    def construct(self):
        self.add(titulo("La pregunta correcta depende de lo que cambia"))
        ax = ejes_frec(6.0, 2.8).move_to(LEFT * 3.4 + UP * 0.7)
        c = curva_frec(ax)
        self.cue("Una frecuencia puede estar baja")
        self.play(Create(ax), Create(c), run_time=1.0)
        tg1 = tangente(ax, lambda t: float(FREC(t)), lambda t: float(DFREC(t)), 2.0, 1.5, RED)
        tg2 = tangente(ax, lambda t: float(FREC(t)), lambda t: float(DFREC(t)), 48, 1.5, MINT)
        self.play(Create(tg1), Create(tg2), run_time=0.8)
        lt = VGroup(txt("caída: pendiente pronunciada", 13, RED), txt("meseta: pendiente casi nula", 13, MINT)).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(ax, DOWN, buff=0.3)
        self.play(FadeIn(lt), run_time=0.5)
        self.cue("Una pendiente no es el valor de una señal")
        self.play(Indicate(tg1, color=RED), run_time=0.6)
        self.cue("En el Laboratorio dos usarás esa lectura")
        card = VGroup(panel(6.0, 5.6, AMBER), txt("Laboratorio 2 · ¿Cuándo cosechar un bosque?", 16, AMBER))
        card[1].move_to(card[0].get_top() + DOWN * 0.3)
        card.move_to(RIGHT * 3.6 + DOWN * 0.3)
        self.play(FadeIn(card), run_time=0.7)
        aV = Axes(x_range=[0, 60, 10], y_range=[0, 1.1, 0.5], x_length=4.6, y_length=1.5, axis_config={"color": GRID}, tips=False).move_to(card[0].get_center() + UP * 1.2)
        Vf = lambda t: 1 / (1 + np.exp(-(t - 30) / 7))
        cV = aV.plot(Vf, x_range=[0, 60], color=MINT, stroke_width=3)
        inv = VGroup(*[Dot(aV.c2p(t, Vf(t)), radius=0.04, color=MINT) for t in range(5, 61, 5)])
        lV = tex(r"V(t)", 0.5, MINT).next_to(aV, LEFT, buff=0.1)
        self.cue("Esperar da más madera")
        self.play(Create(aV), Create(cV), FadeIn(inv), FadeIn(lV), run_time=1.0)
        aR = Axes(x_range=[0, 60, 10], y_range=[0, 0.16, 0.05], x_length=4.6, y_length=1.5, axis_config={"color": GRID}, tips=False).move_to(card[0].get_center() + DOWN * 0.9)
        rel = lambda t: (1 - Vf(t)) / 7
        cR = aR.plot(rel, x_range=[4, 60], color=CYAN, stroke_width=3)
        r = 0.04
        lr = DashedLine(aR.c2p(0, r), aR.c2p(60, r), color=RED, stroke_width=2)
        lR = VGroup(tex(r"\frac{V'}{V}", 0.5, CYAN).next_to(aR.c2p(8, rel(8)), RIGHT, buff=0.1), tex("r", 0.5, RED).next_to(aR.c2p(60, r), RIGHT, buff=0.1))
        self.cue("el dinero futuro vale menos")
        self.play(Create(aR), Create(cR), Create(lr), FadeIn(lR), run_time=1.0)
        self.cue("Conviene esperar mientras la madera crezca")
        tc = float(30 - 7 * np.log(1 / (1 - 7 * r) - 1))
        assert abs(rel(tc) - r) < 1e-9
        corte = VGroup(Line(aR.c2p(tc, 0), aV.c2p(tc, 1.05), color=AMBER, stroke_width=2), Dot(aR.c2p(tc, r), color=AMBER))
        self.play(Create(corte), run_time=0.8)
        self.cue("y cortar cuando las dos tasas se igualen")
        rule = tex(r"\text{cortar cuando }\ \frac{V'(t)}{V(t)}=r", 0.6, AMBER).next_to(card[0], DOWN, buff=0.15)
        self.play(FadeIn(rule), run_time=0.6)
        self.cue("la estimarás a partir de inventarios")
        self.play(Indicate(inv, color=MINT), run_time=0.7)
        self.cue("La derivada convierte la pendiente")
        m = txt("pendiente → decisión; los datos deciden si es confiable", 15, MUTED).next_to(lt, DOWN, buff=0.4)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()
