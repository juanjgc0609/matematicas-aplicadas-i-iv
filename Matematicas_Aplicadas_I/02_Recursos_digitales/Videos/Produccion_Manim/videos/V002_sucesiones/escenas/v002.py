"""V002 — ¿Cuándo podemos confiar en una aproximación? Siete escenas.

Cada escena sigue el guion canónico de ``Guiones/V002_SUCESIONES_CONVERGENCIA_SERIES``.
Las cifras se calculan aquí mismo desde la iteración de Herón y las series.
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import (AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, RED,
                            ejes, nota, rotular_ejes, tarjeta, tex, titulo, txt)
from estudio.narrado import Narrada

SQRT2 = np.sqrt(2.0)


def heron(n: int, x0: float = 1.0) -> list[float]:
    xs = [x0]
    for _ in range(n):
        xs.append(0.5 * (xs[-1] + 2 / xs[-1]))
    return xs


X = heron(5)
ERR = [abs(v - SQRT2) for v in X]


class LogEje:
    """Ejes cuyo valor vertical es log10 de una distancia; la base dibuja e + 13."""

    def __init__(self, base, desplazamiento=13.0):
        self.base, self.d = base, desplazamiento

    def c2p(self, x, e):
        return self.base.c2p(x, e + self.d)


class V002(Narrada):
    episodio = "V002"


class E01MaquinaSeAcerca(V002):
    numero = 1

    def construct(self):
        recurrencia = tex(r"x_{n+1}=\tfrac12\left(x_n+\frac{2}{x_n}\right),\qquad x_0=1", 0.75, MUTED)
        recurrencia.to_edge(UP, buff=0.45)
        linea = NumberLine(x_range=[0.9, 1.6, 0.1], length=11.0, color=GRID,
                           include_numbers=True, decimal_number_config={"num_decimal_places": 1}, font_size=26)
        linea.shift(DOWN * 1.0)
        self.play(FadeIn(recurrencia, shift=DOWN * 0.1), Create(linea), run_time=1.2)

        rotulos = ["1", "1.5", "1.41667", "1.41421569"]
        frases = ["empieza con uno", "uno coma cinco", "uno coma cuatro uno seis seis seis",
                  "uno coma cuatro uno cuatro dos uno seis"]
        lectura = VGroup()
        puntos = VGroup()
        for k, (r, f) in enumerate(zip(rotulos, frases)):
            self.cue(f)
            fila = VGroup(tex(f"x_{k}=", 0.8, MUTED), txt(r, 32, WHITE))
            fila[1].next_to(fila[0], RIGHT, buff=0.15)
            if lectura:
                fila.next_to(lectura[-1], DOWN, aligned_edge=LEFT, buff=0.22)
            else:
                fila.move_to(LEFT * 3.6 + UP * 1.75, aligned_edge=LEFT)
            p = Dot(linea.n2p(X[k]), radius=0.1, color=AMBER if k == 3 else CYAN)
            indice = tex(f"x_{k}", 0.55, CYAN).next_to(p, UP, buff=0.15 + 0.32 * (k % 2))
            anim = [FadeIn(fila, shift=RIGHT * 0.1), GrowFromCenter(p), FadeIn(indice)]
            if puntos:
                anim += [puntos[-1].animate.set_color(FAINT), lectura[-1].animate.set_opacity(0.45)]
            self.play(*anim, run_time=0.6 + 0.25 * k)
            lectura.add(fila)
            puntos.add(VGroup(p, indice))

        self.cue("parecen estabilizarse")
        zoom = SurroundingRectangle(VGroup(lectura[2][1], lectura[3][1]), color=MUTED, buff=0.15)
        self.play(Create(zoom), run_time=0.6)
        self.play(FadeOut(zoom), run_time=0.4)

        boton = VGroup(RoundedRectangle(width=2.3, height=0.75, corner_radius=0.18,
                                        stroke_color=RED, fill_color="#3A1820", fill_opacity=1),
                       txt("DETENER", 22, RED, weight=BOLD))
        boton.to_corner(DR, buff=0.55)
        self.cue("imagina que eres")
        self.play(FadeIn(boton, scale=0.9), run_time=0.6)

        preguntas = VGroup(
            txt("¿diez decimales?", 22, MUTED),
            txt("¿dos resultados casi iguales?", 22, MUTED),
            txt("¿una garantía del error?", 22, AMBER),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.8).shift(UP * 1.2)
        for frase, p in zip(["diez decimales", "dos resultados consecutivos", "razón matemática"], preguntas):
            self.cue(frase)
            self.play(FadeIn(p, shift=RIGHT * 0.15), run_time=0.5)

        self.cue("vamos a seguir")
        self.play(Indicate(preguntas[2], color=AMBER, scale_factor=1.06),
                  boton[0].animate.set_stroke(width=4), run_time=1.0)
        self.cierre()


class E02ListaDeAproximaciones(V002):
    numero = 2

    def construct(self):
        self.add(titulo("una lista ordenada de términos"))
        ax = ejes([0, 6.5, 1], [0.9, 1.6, 0.1], x_length=9.5, y_length=4.2,
                  axis_config={"include_numbers": False})
        ax.shift(DOWN * 0.35)
        rot = rotular_ejes(ax, "índice n (correcciones)", "valor")
        rot[1].become(tex("x_n", 0.7, MUTED).next_to(ax.y_axis, LEFT, buff=0.55))
        marcas = VGroup(*[txt(str(n), 18, MUTED).next_to(ax.c2p(n, 0.9), DOWN, buff=0.12) for n in range(7)])
        y_marcas = VGroup(*[txt(f"{v:.1f}", 16, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.12)
                            for v in (1.0, 1.2, 1.4, 1.6)])
        self.play(Create(ax), FadeIn(rot), FadeIn(marcas), FadeIn(y_marcas), run_time=1.2)

        self.cue("una sucesión")
        puntos = VGroup()
        etiquetas = VGroup()
        for n in range(6):
            d = Dot(ax.c2p(n, X[n]), radius=0.085, color=CYAN)
            e = tex(f"x_{n}", 0.6, CYAN).next_to(d, UR if n else RIGHT, buff=0.12)
            puntos.add(d)
            etiquetas.add(e)
        self.play(LaggedStart(*[AnimationGroup(GrowFromCenter(d), FadeIn(e))
                                for d, e in zip(puntos[:4], etiquetas[:4])], lag_ratio=0.35), run_time=2.0)

        self.cue("el índice cuenta")
        flechas = VGroup(*[CurvedArrow(ax.c2p(n, 0.95) + UP * 0.05, ax.c2p(n + 1, 0.95) + UP * 0.05,
                                       angle=-PI / 3, color=AMBER, stroke_width=2.5, tip_length=0.15)
                           for n in range(3)])
        self.play(LaggedStart(*[Create(f) for f in flechas], lag_ratio=0.3), run_time=1.2)
        self.play(FadeOut(flechas), run_time=0.4)

        self.cue("no es una curva continua")
        curva = ax.plot(lambda t: np.interp(t, range(4), X[:4]), x_range=[0, 3], color=RED,
                        stroke_width=3).set_opacity(0.8)
        tache = Cross(VGroup(curva), stroke_color=RED, stroke_width=5).scale(0.4)
        self.play(Create(curva), run_time=0.8)
        self.play(Create(tache), run_time=0.4)
        self.play(FadeOut(curva), FadeOut(tache), run_time=0.5)

        self.cue("son puntos")
        self.play(LaggedStart(*[Flash(d, color=CYAN, line_length=0.15, flash_radius=0.2)
                                for d in puntos[:4]], lag_ratio=0.25), run_time=1.4)

        self.cue("no basta con mirar")
        self.play(FadeIn(puntos[4]), FadeIn(etiquetas[4]), FadeIn(puntos[5]), FadeIn(etiquetas[5]), run_time=0.8)
        puntos_suspensivos = txt("…", 34, CYAN).next_to(ax.c2p(6, X[5]), RIGHT, buff=0.1)
        llave = BraceBetweenPoints(ax.c2p(3, 1.33), ax.c2p(6.3, 1.33), direction=DOWN, color=AMBER)
        texto = txt("¿todos los términos avanzados?", 20, AMBER).next_to(llave, DOWN, buff=0.1)
        self.cue("todos los términos")
        self.play(FadeIn(puntos_suspensivos), GrowFromCenter(llave), FadeIn(texto), run_time=1.0)
        referencia = DashedLine(ax.c2p(0, SQRT2), ax.c2p(6.4, SQRT2), color=MUTED,
                                dash_length=0.08).set_opacity(0.35)
        self.play(Create(referencia), run_time=0.8)
        self.cierre()


class E03Suficientemente(V002):
    numero = 3

    def construct(self):
        definicion = tex(r"\forall\varepsilon>0,\ \exists N:\quad n>N\ \Rightarrow\ |x_n-L|<\varepsilon", 0.85)
        definicion.to_edge(UP, buff=0.4)
        self.play(Write(definicion), run_time=1.6)

        base = Axes(x_range=[0, 5.5, 1], y_range=[0, 13.5, 1], x_length=8.6, y_length=4.6,
                    axis_config={"color": GRID, "stroke_width": 2, "include_tip": True}, tips=True)
        base.shift(DOWN * 0.55 + RIGHT * 0.4)
        ax = LogEje(base)
        rot = rotular_ejes(base, "índice n", "distancia al límite")
        rot[1].shift(LEFT * 0.45)
        y_marcas = VGroup(*[tex(f"10^{{{e}}}", 0.5, MUTED).next_to(ax.c2p(0, e), LEFT, buff=0.12)
                            for e in (0, -3, -6, -9, -12)])
        n_marcas = VGroup(*[txt(str(n), 18, MUTED).next_to(ax.c2p(n, -13), DOWN, buff=0.12) for n in range(5)])
        aviso = nota("escala logarítmica: cada marca es mil veces más cerca", MUTED, 14).next_to(base, DOWN, buff=0.45)
        self.cue("cualquier tolerancia")
        self.play(Create(base), FadeIn(rot), FadeIn(y_marcas), FadeIn(n_marcas), FadeIn(aviso), run_time=1.4)

        eps = ValueTracker(-1.0)
        banda = always_redraw(lambda: Polygon(ax.c2p(0, -13), ax.c2p(5.4, -13), ax.c2p(5.4, eps.get_value()),
                                              ax.c2p(0, eps.get_value()), stroke_width=0,
                                              fill_color=MINT, fill_opacity=0.12))
        borde = always_redraw(lambda: DashedLine(ax.c2p(0, eps.get_value()), ax.c2p(5.4, eps.get_value()),
                                                 color=MINT, dash_length=0.1))
        rot_eps = always_redraw(lambda: tex(r"\varepsilon", 0.7, MINT).next_to(ax.c2p(5.4, eps.get_value()), RIGHT, buff=0.1))
        self.play(FadeIn(banda), Create(borde), FadeIn(rot_eps), run_time=0.8)
        self.cue("por pequeña que sea")
        self.play(eps.animate.set_value(-3.0), run_time=1.0)
        self.play(eps.animate.set_value(-1.5), run_time=0.7)

        self.cue("la palabra decisiva es todos")
        self.play(Indicate(definicion, color=AMBER, scale_factor=1.04), run_time=1.0)

        self.cue("nuestra raíz cuadrada de dos")
        l_igual = tex(r"L=\sqrt2", 0.75, CYAN).next_to(definicion, DOWN, buff=0.18)
        self.play(FadeIn(l_igual, shift=DOWN * 0.1), run_time=0.6)

        self.cue("una cienmilésima")
        self.play(eps.animate.set_value(-5.0), run_time=1.0)
        eps_val = tex(r"\varepsilon=10^{-5}", 0.6, MINT).next_to(ax.c2p(5.4, -5), UR, buff=0.12)
        self.play(FadeIn(eps_val), run_time=0.4)

        puntos = VGroup()
        for n in range(4):
            y = np.log10(ERR[n])
            d = Dot(ax.c2p(n, y), radius=0.09, color=RED if y > -5 else MINT)
            puntos.add(d)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in puntos[:3]], lag_ratio=0.3), run_time=1.0)
        fuera = tex(r"|x_2-\sqrt2|\approx2.45\times10^{-3}", 0.55, RED).next_to(puntos[2], UR, buff=0.12)
        self.play(FadeIn(fuera), run_time=0.4)
        self.cue("la tercera corrección")
        self.play(GrowFromCenter(puntos[3]), run_time=0.5)
        dentro = tex(r"|x_3-\sqrt2|\approx2.12\times10^{-6}", 0.55, MINT).next_to(puntos[3], RIGHT, buff=0.15)
        n_rot = tex(r"N=2", 0.65, AMBER).next_to(ax.c2p(2, -13), UP, buff=0.25)
        self.play(FadeIn(dentro), FadeIn(n_rot), run_time=0.6)

        self.cue("todos los términos posteriores")
        resto = VGroup(*[Dot(ax.c2p(n, max(np.log10(max(ERR[n], 1e-13)), -12.8)), radius=0.08, color=MINT)
                         for n in (4, 5)])
        flecha_sig = Arrow(ax.c2p(5.05, -12.6), ax.c2p(5.45, -12.6), color=MINT, buff=0, stroke_width=3)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in resto], lag_ratio=0.3), GrowArrow(flecha_sig), run_time=1.0)
        marco = SurroundingRectangle(VGroup(puntos[3], resto), color=MINT, buff=0.2)
        self.play(Create(marco), run_time=0.6)
        self.cierre()


class E04ResiduoVsError(V002):
    numero = 4

    def construct(self):
        self.add(titulo("residuo pequeño, ¿error pequeño?"))
        self.cue("residuo")
        defs = VGroup(tex(r"\text{residuo}=|f(x)|", 0.7, AMBER),
                      tex(r"\text{error}=|x-x^\ast|", 0.7, CYAN)).arrange(RIGHT, buff=1.2).next_to(
            ORIGIN, UP, buff=2.1)
        self.play(FadeIn(defs[0]), run_time=0.6)
        self.cue("no es automáticamente")
        self.play(FadeIn(defs[1]), run_time=0.6)

        def panel_func(centro, f, u_max, u_fin, y_max, etq_x, etq_f):
            ax = ejes([-u_max * 0.2, u_max, u_max / 2], [-0.2 * y_max, y_max, y_max / 2],
                      x_length=4.8, y_length=3.0, axis_config={"include_numbers": False}).move_to(centro)
            curva = ax.plot(f, x_range=[-u_max * 0.15, u_fin], color=CYAN, stroke_width=4)
            fx = tex(etq_x, 0.5, MUTED).next_to(ax, DOWN, buff=0.55)
            ff = tex(etq_f, 0.6, CYAN).next_to(ax, UP, buff=0.1)
            return ax, curva, fx, ff

        # Unidades locales: A en 1e-10 (x) y 1e-9 (f); B en 1e-3 (x) y 1e-9 (f).
        pa = LEFT * 3.4 + DOWN * 0.6
        pb = RIGHT * 3.4 + DOWN * 0.6
        axA, cA, xA, fA = panel_func(pa, lambda u: 2 * SQRT2 * u * 0.1, 5.0, 4.9, 1.5,
                                     r"\text{eje: } x-\sqrt2\ \text{ en unidades de }10^{-10}", r"f(x)=x^2-2")
        axB, cB, xB, fB = panel_func(pb, lambda u: u ** 3, 1.4, 1.13, 1.5,
                                     r"\text{eje: } x-1\ \text{ en unidades de }10^{-3}", r"g(x)=(x-1)^3")
        self.cue("comparemos dos problemas")
        self.play(Create(axA), Create(axB), FadeIn(xA), FadeIn(xB), run_time=1.0)
        self.play(Create(cA), Write(fA), run_time=0.9)
        uA = 1.0 / (2 * SQRT2 * 0.1)
        self.cue("una milmillonésima")
        for ax in (axA, axB):
            self.play(Create(DashedLine(ax.c2p(ax.x_range[0], 1), ax.c2p(ax.x_range[1], 1),
                                        color=AMBER, dash_length=0.08)), run_time=0.4)
        res = VGroup(*[tex(r"|f(x)|=10^{-9}", 0.5, AMBER).next_to(ax.c2p(ax.x_range[0], 1), UP, buff=0.08)
                       .shift(RIGHT * 0.6) for ax in (axA, axB)])
        self.play(FadeIn(res), run_time=0.5)

        self.cue("distancia real")
        pA = Dot(axA.c2p(uA, 1), color=AMBER)
        dA = DoubleArrow(axA.c2p(0, -0.12), axA.c2p(uA, -0.12), color=CYAN, buff=0, stroke_width=3,
                         tip_length=0.15)
        eA = tex(r"\approx3.54\times10^{-10}", 0.5, CYAN).next_to(dA, DOWN, buff=0.08)
        self.play(GrowFromCenter(pA), GrowArrow(dA), FadeIn(eA), run_time=1.0)

        self.cue("x menos uno al cubo")
        self.play(Create(cB), Write(fB), run_time=1.0)
        self.cue("uno coma cero cero uno")
        pB = Dot(axB.c2p(1.0, 1), color=AMBER)
        dB = DoubleArrow(axB.c2p(0, -0.12), axB.c2p(1.0, -0.12), color=RED, buff=0, stroke_width=3,
                         tip_length=0.15)
        eB = tex(r"10^{-3}", 0.55, RED).next_to(dB, DOWN, buff=0.08)
        self.play(GrowFromCenter(pB), GrowArrow(dB), FadeIn(eB), run_time=1.0)

        self.cue("el residuo es idéntico")
        self.play(Indicate(res, color=AMBER), run_time=0.8)
        razon = tex(r"\frac{10^{-3}}{3.54\times10^{-10}}\approx2.83\times10^{6}", 0.75, RED)
        razon.scale(0.8).to_edge(DOWN, buff=0.12)
        self.cue("dos coma ocho millones")
        self.play(Write(razon), run_time=1.0)

        self.cue("la forma de cada función")
        pendA = Line(axA.c2p(0, 0), axA.c2p(uA * 1.2, 1.2), color=MINT, stroke_width=6).set_opacity(0.5)
        self.play(Create(pendA), cB.animate.set_stroke(color=MINT, width=6), run_time=1.0)
        etiquetas = VGroup(txt("inclinada", 18, MINT).next_to(fA, UP, buff=0.12),
                           txt("muy plana cerca de la raíz", 18, MINT).next_to(fB, UP, buff=0.12))
        self.play(FadeIn(etiquetas), run_time=0.6)
        self.cierre()


class E05SerieConCola(V002):
    numero = 5

    def construct(self):
        self.add(titulo("acumular infinitos aportes"))
        escala = 5.2
        x0 = -4.3
        y0 = 1.2
        meta = DashedLine([x0 + 1.5 * escala, y0 - 0.7, 0], [x0 + 1.5 * escala, y0 + 0.7, 0], color=MINT)
        meta_t = tex(r"\tfrac32", 0.7, MINT).next_to(meta, RIGHT, buff=0.12).shift(UP * 0.35)
        base = Line([x0, y0 - 0.45, 0], [x0 + 1.6 * escala, y0 - 0.45, 0], color=GRID)
        serie = tex(r"1+\tfrac13+\tfrac19+\tfrac1{27}+\cdots=\sum_{k=0}^{\infty}\left(\tfrac13\right)^k", 0.75)
        serie.next_to(base, DOWN, buff=0.35)
        self.cue("uno más un tercio")
        self.play(Create(base), FadeIn(serie), run_time=1.0)

        bloques = VGroup()
        x = x0
        colores = [CYAN, MINT]
        for k in range(9):
            w = escala * (1 / 3) ** k
            r = Rectangle(width=w, height=0.6, stroke_color=BG, stroke_width=1.2,
                          fill_color=colores[k % 2], fill_opacity=0.85)
            r.move_to([x + w / 2, y0, 0])
            bloques.add(r)
            x += w
        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in bloques[:3]], lag_ratio=0.4), run_time=1.6)

        self.cue("un tercio del anterior")
        llaves = VGroup(Brace(bloques[0], UP, color=MUTED), Brace(bloques[1], UP, color=MUTED))
        factor = txt("× 1/3", 20, AMBER).next_to(llaves[1], UP, buff=0.08)
        self.play(GrowFromCenter(llaves[1]), FadeIn(factor), run_time=0.7)
        self.play(FadeOut(llaves[1]), FadeOut(factor), run_time=0.3)

        self.cue("sumas parciales")
        self.play(Create(meta), FadeIn(meta_t), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(b) for b in bloques[3:]], lag_ratio=0.2), run_time=1.6)

        self.cue("nueve términos")
        s8 = tex(r"S_8=\sum_{k=0}^{8}\left(\tfrac13\right)^k", 0.6, CYAN).to_corner(UL, buff=0.5).shift(DOWN * 0.6)
        lupa_c = Circle(radius=0.45, color=AMBER).move_to(meta.get_center())
        r8 = tex(r"R_8=\frac{1}{2\cdot3^8}\approx7.62\times10^{-5}<10^{-4}", 0.6, AMBER)
        r8.next_to(lupa_c, DOWN, buff=1.5).shift(LEFT * 1.2)
        guia = Line(lupa_c.get_bottom(), r8.get_top(), color=AMBER, stroke_width=2)
        self.play(FadeIn(s8), Create(lupa_c), run_time=0.7)
        self.play(Create(guia), Write(r8), run_time=1.0)

        self.cue("pero cuidado")
        self.play(FadeOut(VGroup(serie, s8, lupa_c, r8, guia)),
                  VGroup(base, bloques, meta, meta_t).animate.shift(UP * 0.7).set_opacity(0.35), run_time=0.8)

        y1 = -1.9
        base2 = Line([x0, y1 - 0.4, 0], [6.6, y1 - 0.4, 0], color=GRID)
        armo = tex(r"1+\tfrac12+\tfrac13+\tfrac14+\cdots", 0.65, RED).next_to(base2, DOWN, buff=0.2).align_to(base2, LEFT)
        self.cue("la serie armónica")
        self.play(Create(base2), FadeIn(armo), run_time=0.8)
        esc2 = 1.3
        bloques2 = VGroup()
        x = x0
        for n in range(1, 33):
            w = esc2 / n
            r = Rectangle(width=w, height=0.5, stroke_color=BG, stroke_width=0.8,
                          fill_color=RED if n % 2 else "#C4566A", fill_opacity=0.85).move_to([x + w / 2, y1, 0])
            bloques2.add(r)
            x += w
        self.play(LaggedStart(*[FadeIn(b) for b in bloques2], lag_ratio=0.08), run_time=2.4)
        # Agrupación de Oresme: cada grupo desde 1/3 suma al menos 1/2.
        grupos = [(2, 4), (4, 8), (8, 16), (16, 32)]
        llaves = VGroup()
        for i, j in grupos:
            g = VGroup(*bloques2[i:j])
            br = Brace(g, UP, buff=0.05, color=AMBER)
            et = tex(r"\ge\tfrac12", 0.5, AMBER).next_to(br, UP, buff=0.05)
            llaves.add(VGroup(br, et))
        self.play(LaggedStart(*[FadeIn(l, shift=DOWN * 0.1) for l in llaves], lag_ratio=0.3), run_time=1.4)
        self.cue("crece sin límite")
        tabla = VGroup(*[tex(fr"S_{{{n}}}\approx{s}", 0.55, RED) for n, s in
                         [("10", "2.93"), ("100", "5.19"), ("1000", "7.49"), ("10^6", "14.39")]])
        tabla.arrange(RIGHT, buff=0.5).next_to(base2, DOWN, buff=0.2).align_to(base2, RIGHT)
        self.play(LaggedStart(*[FadeIn(t) for t in tabla], lag_ratio=0.4), run_time=1.6)

        self.cue("importa cómo disminuye")
        cierre = txt("no basta con que cada aporte disminuya", 22, AMBER).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(cierre, shift=UP * 0.1), run_time=0.7)
        self.cierre()


class E06Rapidez(V002):
    numero = 6

    def construct(self):
        self.add(titulo("la rapidez también importa"))
        base = Axes(x_range=[0, 4.6, 1], y_range=[0, 13.5, 1], x_length=5.6, y_length=4.4,
                    axis_config={"color": GRID, "stroke_width": 2, "include_tip": True}, tips=True)
        base.to_edge(LEFT, buff=1.3).shift(DOWN * 0.4)
        ax = LogEje(base)
        rot = rotular_ejes(base, "corrección n", "error (escala log)")
        rot[1].shift(LEFT * 0.45)
        y_marcas = VGroup(*[tex(f"10^{{{e}}}", 0.5, MUTED).next_to(ax.c2p(0, e), LEFT, buff=0.12)
                            for e in (0, -4, -8, -12)])
        n_marcas = VGroup(*[txt(str(n), 18, MUTED).next_to(ax.c2p(n, -13), DOWN, buff=0.12) for n in range(5)])
        self.cue("regresemos")
        self.play(Create(base), FadeIn(rot), FadeIn(y_marcas), FadeIn(n_marcas), run_time=1.2)

        digitos = ["1", "1.5", "1.41667", "1.41421569", "1.41421356237"]
        correctos = [1, 1, 4, 7, 13]  # caracteres que coinciden con √2 = 1.4142135623730…
        puntos = VGroup(*[Dot(ax.c2p(n, np.log10(ERR[n])), radius=0.085, color=CYAN) for n in range(5)])
        linea = VMobject(color=CYAN, stroke_width=2).set_points_as_corners([p.get_center() for p in puntos])
        panel_d = VGroup()
        for n in range(5):
            fila = VGroup(tex(f"x_{n}", 0.6, MUTED),
                          txt(digitos[n][:correctos[n]], 26, MINT),
                          txt(digitos[n][correctos[n]:], 26, MUTED))
            fila[1].next_to(fila[0], RIGHT, buff=0.35)
            fila[2].next_to(fila[1], RIGHT, buff=0.02)
            panel_d.add(fila)
        panel_d.arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.8).shift(UP * 0.2)
        for f in panel_d:
            if len(f[2].submobjects):
                f[2].align_to(f[1], DOWN)
        self.cue("reducir el error")
        for n in range(5):
            self.play(GrowFromCenter(puntos[n]), FadeIn(panel_d[n], shift=LEFT * 0.1), run_time=0.45)
        self.play(Create(linea), run_time=0.6)

        self.cue("proporcional al cuadrado")
        ley = tex(r"e_{n+1}\approx\frac{e_n^{\,2}}{2\sqrt2}", 0.8, AMBER).next_to(panel_d, DOWN, buff=0.45)
        self.play(Write(ley), run_time=1.0)
        self.cue("cifras correctas")
        self.play(LaggedStart(*[Indicate(f[1], color=MINT) for f in panel_d[2:]], lag_ratio=0.3), run_time=1.4)

        self.cue("método de Newton")
        newton = tex(r"x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}", 0.75, WHITE)
        con_f = tex(r"f(x)=x^2-2\ \Rightarrow\ x_{n+1}=\tfrac12\left(x_n+\tfrac{2}{x_n}\right)", 0.65, AMBER)
        grupo = VGroup(newton, con_f).arrange(DOWN, buff=0.22)
        self.play(FadeOut(ley), panel_d.animate.scale(0.85).to_corner(UR, buff=0.45).shift(DOWN * 0.45), run_time=0.5)
        grupo.scale(0.85).next_to(panel_d, DOWN, buff=0.35).to_edge(RIGHT, buff=0.45)
        self.play(Write(newton), run_time=0.9)
        self.play(FadeIn(con_f, shift=UP * 0.1), run_time=0.8)

        self.cue("no significa que cualquier")
        alerta = txt("local: depende del inicio y de la función", 18, RED).next_to(grupo, DOWN, buff=0.25).to_edge(RIGHT, buff=0.45)
        self.play(FadeIn(alerta), run_time=0.6)
        self.cue("el siguiente video")
        siguiente = tarjeta("V003 · Búsqueda de raíces").to_corner(DR, buff=0.35)
        self.play(FadeIn(siguiente, shift=LEFT * 0.2), run_time=0.7)
        self.cierre()


class E07Detenerse(V002):
    numero = 7

    def construct(self):
        self.cue("cuándo podemos detener")
        izq = VGroup()
        linea = NumberLine(x_range=[1.40, 1.52, 0.04], length=5.2, color=GRID, include_numbers=True,
                           decimal_number_config={"num_decimal_places": 2}, font_size=18)
        linea.move_to(LEFT * 3.4 + DOWN * 0.2)
        cab_i = txt("cálculo: error numérico", 22, CYAN).next_to(linea, UP, buff=1.4)
        pts = VGroup(*[Dot(linea.n2p(X[n]), radius=0.08, color=CYAN) for n in (1, 2, 3)])
        banda = Rectangle(width=0.12, height=0.7, stroke_width=0, fill_color=MINT, fill_opacity=0.4)
        banda.move_to(linea.n2p(SQRT2))
        eps = tex(r"|x_3-\sqrt2|<10^{-5}", 0.6, MINT).next_to(linea, DOWN, buff=0.7)
        boton = VGroup(RoundedRectangle(width=2.0, height=0.6, corner_radius=0.15, stroke_color=MINT,
                                        fill_color="#14382E", fill_opacity=1),
                       txt("DETENER ✓", 19, MINT, weight=BOLD)).next_to(eps, DOWN, buff=0.35)
        izq.add(linea, cab_i, pts, banda, eps)
        self.play(Create(linea), FadeIn(cab_i), run_time=0.8)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in pts], lag_ratio=0.3), FadeIn(banda), run_time=1.0)
        self.cue("respaldado por una garantía")
        self.play(Write(eps), FadeIn(boton, scale=0.9), run_time=1.0)

        self.cue("Laboratorio uno")
        rng = np.random.default_rng(1)
        T = np.repeat([10.0, 20, 30, 40, 50, 60], 3)
        V = 0.18 + 0.032 * T + rng.normal(0, 0.07, T.size)
        b1, b0 = np.polyfit(T, V, 1)
        ax = ejes([0, 70, 10], [0.3, 2.4, 0.5], x_length=5.0, y_length=3.0,
                  axis_config={"include_numbers": False}).move_to(RIGHT * 3.4 + DOWN * 0.3)
        rot = rotular_ejes(ax, "temperatura de referencia", "señal", 14)
        cab_d = txt("datos: dispersión de medición", 22, AMBER).next_to(ax, UP, buff=0.75).align_to(cab_i, UP)
        sint = nota("mediciones sintéticas", MUTED, 14).next_to(ax, DOWN, buff=0.55)
        self.play(Create(ax), FadeIn(rot), FadeIn(cab_d), FadeIn(sint), run_time=0.9)
        nube = VGroup(*[Dot(ax.c2p(t, v), radius=0.05, color=AMBER) for t, v in zip(T, V)])
        self.cue("mediciones con dispersión")
        self.play(LaggedStart(*[FadeIn(d) for d in nube], lag_ratio=0.05), run_time=1.2)
        recta = ax.plot(lambda t: b0 + b1 * t, x_range=[5, 65], color=WHITE, stroke_width=2.5)
        self.play(Create(recta), run_time=0.7)
        self.cue("los datos pueden variar")
        resid = VGroup(*[Line(ax.c2p(t, v), ax.c2p(t, b0 + b1 * t), color=AMBER, stroke_width=1.6)
                         for t, v in zip(T, V)])
        self.play(Create(resid), run_time=0.8)

        self.cue("no elimina el ruido")
        desigual = tex(r"\text{error numérico}\neq\text{variabilidad de los datos}", 0.75, WHITE)
        desigual.to_edge(DOWN, buff=0.35)
        separador = DashedLine(UP * 2.6, DOWN * 2.2, color=FAINT)
        self.play(Create(separador), Write(desigual), run_time=1.1)

        self.cue("la confianza depende")
        tres = VGroup(*[tarjeta(s, c) for s, c in [("cálculo", CYAN), ("datos", AMBER), ("hipótesis", MINT)]])
        tres.arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.35)
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.1) for t in tres], lag_ratio=0.35), run_time=1.3)
        self.cierre()
