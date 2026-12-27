"""V005 — Optimización: el caudal que minimiza un costo. Nueve escenas.

Guion canónico: ``Guiones/V005_OPTIMIZACION``. Modelo ilustrativo del Laboratorio 2,
J(q)=a q²+b/q con a=0.4, b=50, q∈[1,10]; unidades sin especificar.
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.optimize import minimize_scalar

from estudio.estilo import (AMBER, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET,
                            ejes, nota, tarjeta, tex, titulo, txt)
from estudio.narrado import Narrada

A, B = 0.4, 50.0
J = lambda q, a=A, b=B: a * q * q + b / q
QS = (B / (2 * A)) ** (1 / 3)
JS = J(QS)
assert abs(minimize_scalar(J, bounds=(1, 10), method="bounded").x - QS) < 1e-4


def plano_costo(y_max=60, colocar=None, ancho=7.6, alto=4.4, x_max=10.6):
    ax = ejes([0, x_max, 1], [0, y_max, 10 if y_max <= 60 else 50], x_length=ancho, y_length=alto,
              axis_config={"include_numbers": False})
    if colocar is not None:
        colocar(ax)
    return ax


def marcas_q(ax, valores=(1, 4, 7, 10), size=16):
    return VGroup(*[txt(f"{v:g}", size, MUTED).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v in valores])


def marcas_y(ax, valores, size=15):
    return VGroup(*[txt(f"{v:g}", size, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in valores])


def rotulos(ax, x="caudal q", y="costo J"):
    return VGroup(txt(x, 17, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.35).shift(LEFT * 0.4),
                  txt(y, 17, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.15))


class V005(Narrada):
    episodio = "V005"


class E01Extremos(V005):
    numero = 1

    def construct(self):
        ax = plano_costo(colocar=lambda a: a.shift(DOWN * 0.4 + LEFT * 0.8))
        self.add(ax, marcas_q(ax, (1, 5.5, 10)), marcas_y(ax, (20, 40, 60)), rotulos(ax))
        intervalo = Line(ax.c2p(1, 0), ax.c2p(10, 0), color=MINT, stroke_width=6)
        self.play(Create(intervalo), run_time=0.6)

        def revelar(q, texto, color):
            p = Dot(ax.c2p(q, J(q)), color=color, radius=0.09)
            g = DashedLine(ax.c2p(q, 0), ax.c2p(q, J(q)), color=color, dash_length=0.06)
            e = tex(texto, 0.6, color).next_to(p, RIGHT if q < 5 else (LEFT if q > 8 else UR), buff=0.15)
            self.play(Create(g), GrowFromCenter(p), FadeIn(e), run_time=0.8)

        self.cue("cuando el caudal es uno")
        revelar(1, r"J(1)=50.4", AMBER)
        self.cue("hasta diez")
        revelar(10, r"J(10)=45", AMBER)
        self.cue("parece que cuanto más")
        tendencia = Arrow(ax.c2p(1.8, 52), ax.c2p(9.2, 47), color=MUTED, buff=0, stroke_width=3)
        self.play(GrowArrow(tendencia), run_time=0.7)
        self.cue("el punto medio")
        self.play(FadeOut(tendencia), run_time=0.3)
        revelar(5.5, r"J(5.5)\approx21.19", MINT)
        self.cue("todavía puede bajar")
        flecha_baja = Arrow(ax.c2p(5.5, 30), ax.c2p(5.5, 22.5), color=MINT, buff=0).shift(RIGHT * 0.5)
        self.play(GrowArrow(flecha_baja), run_time=0.6)
        self.cue("haz una predicción")
        pregunta = VGroup(txt("¿centro?", 22), txt("¿extremo?", 22), txt("¿otro punto?", 22, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        pregunta.to_edge(RIGHT, buff=0.5).shift(UP * 0.8)
        self.play(LaggedStart(*[FadeIn(p) for p in pregunta], lag_ratio=0.4), run_time=1.4)
        oculto = nota("curva continua todavía oculta", MUTED, 15).to_corner(UR, buff=0.35)
        self.play(FadeIn(oculto), run_time=0.4)
        self.cierre()


class E02DosEfectos(V005):
    numero = 2

    def construct(self):
        self.add(titulo("dos efectos que compiten"))
        tanque = VGroup(Rectangle(width=1.8, height=2.4, stroke_color=GRID, fill_color=PANEL, fill_opacity=1),
                        Rectangle(width=1.8, height=1.6, stroke_width=0, fill_color=CYAN, fill_opacity=0.35))
        tanque[1].align_to(tanque[0], DOWN)
        tanque.shift(LEFT * 4.6 + DOWN * 0.2)
        r_t = txt("volumen fijo", 18, MUTED).next_to(tanque, DOWN, buff=0.15)
        bomba = VGroup(Circle(radius=0.55, stroke_color=GRID, fill_color=PANEL, fill_opacity=1),
                       Triangle(color=CYAN, fill_opacity=0.8).scale(0.28).rotate(-PI / 2))
        bomba.shift(LEFT * 1.9 + DOWN * 0.2)
        r_b = txt("bomba", 18, MUTED).next_to(bomba, DOWN, buff=0.15)
        tubo = Line(tanque.get_right(), bomba.get_left(), color=GRID, stroke_width=6)
        salida = Arrow(bomba.get_right(), bomba.get_right() + RIGHT * 1.1, color=CYAN, buff=0)
        self.cue("procesar un volumen fijo")
        self.play(FadeIn(tanque), FadeIn(r_t), Create(tubo), FadeIn(bomba), FadeIn(r_b), GrowArrow(salida), run_time=1.4)

        q = ValueTracker(3.0)
        riel = Line(LEFT * 1.6, RIGHT * 1.6, color=GRID, stroke_width=4).move_to(LEFT * 2.0 + DOWN * 2.6)
        perilla = always_redraw(lambda: Dot(riel.point_from_proportion((q.get_value() - 1) / 9), color=AMBER, radius=0.13))
        r_q = always_redraw(lambda: tex(f"q={q.get_value():.1f}", 0.6, AMBER).next_to(riel, LEFT, buff=0.3))
        self.cue("aumenta el caudal")
        self.play(Create(riel), FadeIn(perilla), FadeIn(r_q), run_time=0.6)

        def indicador(valor, color, x, nombre):
            base = np.array([x, -1.4, 0])
            return VGroup(Rectangle(width=0.7, height=max(0.02, valor), stroke_width=0, fill_color=color, fill_opacity=0.75)
                          .move_to(base, aligned_edge=DOWN), txt(nombre, 16, color).next_to(base, DOWN, buff=0.15))

        ener = always_redraw(lambda: indicador(0.4 * q.get_value() ** 2 / 14, RED, 2.6, "energía"))
        tiempo = always_redraw(lambda: indicador(50 / q.get_value() / 14, VIOLET, 4.4, "tiempo"))
        marco = Rectangle(width=3.4, height=3.8, stroke_color=FAINT).move_to([3.5, 0.3, 0])
        self.add(marco, ener, tiempo)
        self.cue("componente energético")
        self.play(q.animate.set_value(9.0), run_time=1.8)
        self.cue("demasiado bajo")
        self.play(q.animate.set_value(1.3), run_time=1.8)
        self.cue("la suma de dos efectos")
        self.play(q.animate.set_value(4.0), run_time=1.2)
        rotulo = nota("modelo idealizado del Laboratorio 2", MUTED, 15).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(rotulo), run_time=0.5)
        self.cue("dentro de un intervalo admisible")
        limites = VGroup(tex("1", 0.5, MINT).next_to(riel.get_start(), DOWN, buff=0.15),
                         tex("10", 0.5, MINT).next_to(riel.get_end(), DOWN, buff=0.15))
        self.play(FadeIn(limites), Indicate(riel, color=MINT), run_time=0.9)
        self.cierre()


class E03FuncionObjetivo(V005):
    numero = 3

    def construct(self):
        self.add(titulo("la función reúne los dos costos"))
        ax = plano_costo(colocar=lambda a: a.to_edge(LEFT, buff=0.7).shift(DOWN * 0.4), ancho=7.0)
        self.add(ax, marcas_q(ax), marcas_y(ax, (20, 40, 60)), rotulos(ax))
        formula = tex(r"J(q)=a\,q^2+\frac{b}{q}", 0.85).to_edge(RIGHT, buff=0.6).shift(UP * 1.6)
        caso = tex(r"a=0.4,\quad b=50,\quad q\in[1,10]", 0.6, MUTED).next_to(formula, DOWN, buff=0.3)
        self.cue("función objetivo")
        self.play(Write(formula), run_time=1.0)
        e1 = ax.plot(lambda q: A * q * q, x_range=[0.3, 10.6], color=RED, stroke_width=3)
        e2 = ax.plot(lambda q: B / q, x_range=[0.85, 10.6], color=VIOLET, stroke_width=3)
        ley = VGroup(tex(r"a\,q^2", 0.6, RED), tex(r"b/q", 0.6, VIOLET), tex(r"J=a\,q^2+b/q", 0.6, MINT))
        ley.arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(caso, DOWN, buff=0.5).align_to(formula, LEFT)
        self.cue("el primer término aumenta")
        self.play(Create(e1), FadeIn(ley[0]), run_time=1.0)
        self.cue("el segundo disminuye")
        self.play(Create(e2), FadeIn(ley[1]), run_time=1.0)
        self.cue("para el caso de referencia")
        self.play(FadeIn(caso), run_time=0.6)
        self.cue("al sumar ambas curvas")
        suma = ax.plot(J, x_range=[0.92, 10.6], color=MINT, stroke_width=4.5)
        muestras = VGroup(*[Line(ax.c2p(q, 0), ax.c2p(q, J(q)), color=MINT, stroke_width=1.5, stroke_opacity=0.5)
                            for q in (2, 4, 6, 8)])
        self.play(Create(muestras), run_time=0.6)
        self.play(Create(suma), FadeIn(ley[2]), FadeOut(muestras), run_time=1.4)
        self.cue("no se obtiene igualando")
        cruce = Dot(ax.c2p(5, 10), color=AMBER, radius=0.08)
        r_c = tex(r"a q^2=b/q\ \text{en } q=5", 0.5, AMBER).next_to(cruce, UR, buff=0.1)
        tachon = Cross(r_c, stroke_width=3, stroke_color=RED)
        self.play(GrowFromCenter(cruce), FadeIn(r_c), run_time=0.6)
        self.play(Create(tachon), run_time=0.4)
        self.cue("deja de disminuir")
        valle = Dot(ax.c2p(QS, JS), color=MINT, radius=0.1)
        self.play(GrowFromCenter(valle), Flash(valle, color=MINT), run_time=0.9)
        self.cierre()


class E04Pendientes(V005):
    numero = 4

    def construct(self):
        self.add(titulo("en el mínimo se equilibran las pendientes"))
        ax = plano_costo(y_max=40, colocar=lambda a: a.to_edge(LEFT, buff=0.7).shift(DOWN * 0.4), ancho=7.0)
        self.add(ax, marcas_q(ax), marcas_y(ax, (10, 20, 30, 40)), rotulos(ax))
        e1 = ax.plot(lambda q: A * q * q, x_range=[0.3, 9.9], color=RED, stroke_width=3)
        e2 = ax.plot(lambda q: B / q, x_range=[1.3, 10.6], color=VIOLET, stroke_width=3)
        suma = ax.plot(J, x_range=[1.35, 10.0], color=MINT, stroke_width=4)
        self.add(e1, e2, suma)
        deriv = tex(r"J'(q)=2aq-\frac{b}{q^2}", 0.75).to_edge(RIGHT, buff=0.5).shift(UP * 1.8)
        self.cue("la pendiente de la función total es cero")
        self.play(Write(deriv), run_time=1.0)

        def tangente(fun, dfun, q0, color, largo=1.6):
            m = dfun(q0)
            return Line(ax.c2p(q0 - largo, fun(q0) - largo * m), ax.c2p(q0 + largo, fun(q0) + largo * m), color=color, stroke_width=3)

        self.cue("el primero aporta una pendiente")
        t1 = tangente(lambda q: A * q * q, lambda q: 2 * A * q, QS, RED)
        self.play(Create(t1), run_time=0.8)
        self.cue("una pendiente negativa")
        t2 = tangente(lambda q: B / q, lambda q: -B / q ** 2, QS, VIOLET)
        self.play(Create(t2), run_time=0.8)
        self.cue("esas pendientes se compensan")
        t3 = tangente(J, lambda q: 2 * A * q - B / q ** 2, QS, MINT, 2.0)
        igual = tex(r"2a\,q^\ast=\frac{b}{q^{\ast2}}\approx3.17", 0.65, MINT).next_to(deriv, DOWN, buff=0.35)
        self.play(Create(t3), Write(igual), run_time=1.0)

        self.cue("no significa que los dos costos")
        self.play(FadeOut(t1), FadeOut(t2), run_time=0.4)
        self.cue("seis coma treinta")
        y0 = -2.6
        b1 = Rectangle(width=0.6, height=6.30 * 0.13, stroke_width=0, fill_color=RED, fill_opacity=0.75).move_to([2.6, y0, 0], aligned_edge=DOWN)
        b2 = Rectangle(width=0.6, height=12.60 * 0.13, stroke_width=0, fill_color=VIOLET, fill_opacity=0.75).move_to([3.6, y0, 0], aligned_edge=DOWN)
        v1 = tex(r"6.30", 0.5, RED).next_to(b1, UP, buff=0.08)
        v2 = tex(r"12.60", 0.5, VIOLET).next_to(b2, UP, buff=0.08)
        r_q = tex(r"\text{en } q^\ast\approx3.97", 0.5, MUTED).next_to(VGroup(b1, b2), DOWN, buff=0.12)
        self.play(GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(v1), FadeIn(v2), FadeIn(r_q), run_time=0.9)
        self.cue("uno a dos")
        razon = tex(r"1:2", 0.8, AMBER).next_to(b2, RIGHT, buff=0.4)
        self.play(FadeIn(razon), run_time=0.5)
        self.cue("efectos marginales")
        contraste = VGroup(tex(r"q=5:\ 10=10", 0.5, MUTED), tex(r"J(5)=20>J(q^\ast)\approx18.90", 0.5, MUTED))
        contraste.arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(razon, RIGHT, buff=0.4)
        p5 = Dot(ax.c2p(5, J(5)), color=MUTED, radius=0.07)
        self.play(FadeIn(contraste), GrowFromCenter(p5), run_time=0.8)
        self.cierre()


class E05MinimoGlobal(V005):
    numero = 5

    def construct(self):
        self.add(titulo("¿mínimo global?"))
        ax = plano_costo(colocar=lambda a: a.to_edge(LEFT, buff=0.7).shift(DOWN * 0.4), ancho=7.0)
        self.add(ax, marcas_q(ax), marcas_y(ax, (20, 40, 60)), rotulos(ax))
        curva = ax.plot(J, x_range=[0.92, 10.4], color=MINT, stroke_width=4)
        self.add(curva)
        self.cue("nos da un candidato")
        cand = tex(r"J'(q)=0\ \Rightarrow\ q^\ast=\left(\frac{b}{2a}\right)^{1/3}", 0.7).to_edge(RIGHT, buff=0.4).shift(UP * 1.9)
        self.play(Write(cand), run_time=1.1)
        self.cue("otros tipos de puntos críticos")
        otros = VGroup(*[ejes([-1, 1, 1], [-1, 1, 1], x_length=1.2, y_length=0.8, axis_config={"include_numbers": False, "include_tip": False,
                                                                                                "stroke_opacity": 0.3})
                         for _ in range(2)]).arrange(RIGHT, buff=0.4).next_to(cand, DOWN, buff=0.3)
        otros.add(otros[0].plot(lambda t: -t * t * 0.9, x_range=[-1, 1], color=RED, stroke_width=2.5),
                  otros[1].plot(lambda t: t ** 3, x_range=[-1, 1], color=RED, stroke_width=2.5))
        self.play(FadeIn(otros), run_time=0.7)

        q = ValueTracker(1.6)
        def tangente():
            q0 = q.get_value()
            m = 2 * A * q0 - B / q0 ** 2
            return Line(ax.c2p(q0 - 1.3, J(q0) - 1.3 * m), ax.c2p(q0 + 1.3, J(q0) + 1.3 * m), color=AMBER, stroke_width=3)
        tang = always_redraw(tangente)
        punto = always_redraw(lambda: Dot(ax.c2p(q.get_value(), J(q.get_value())), color=AMBER, radius=0.08))
        self.cue("la forma de la función")
        self.play(FadeOut(otros), FadeIn(tang), FadeIn(punto), run_time=0.5)
        self.play(q.animate.set_value(8.5), run_time=3.0, rate_func=smooth)
        self.cue("la segunda derivada")
        seg = tex(r"J''(q)=2a+\frac{2b}{q^3}>0", 0.7, MINT).next_to(cand, DOWN, buff=0.35)
        self.play(Write(seg), run_time=1.0)
        self.cue("estrictamente convexa")
        conv = txt("estrictamente convexa ⇒ mínimo único", 20, MINT).next_to(seg, DOWN, buff=0.25)
        self.play(FadeIn(conv), q.animate.set_value(QS), run_time=1.2)
        numeros = tex(r"q^\ast\approx3.9685,\quad J(q^\ast)\approx18.8988", 0.6, MINT).next_to(conv, DOWN, buff=0.3)
        self.play(FadeIn(numeros), run_time=0.6)
        self.cue("comparar con las fronteras")
        fr = VGroup(Dot(ax.c2p(1, J(1)), color=AMBER), Dot(ax.c2p(10, J(10)), color=AMBER))
        r_fr = tex(r"J(1)=50.4,\quad J(10)=45", 0.6, AMBER).next_to(numeros, DOWN, buff=0.25)
        self.play(FadeIn(fr), FadeIn(r_fr), run_time=0.8)
        self.cierre()


class E06Restriccion(V005):
    numero = 6

    def construct(self):
        self.add(titulo("cuando la restricción cambia la decisión"))
        ax = plano_costo(y_max=250, colocar=lambda a: a.to_edge(LEFT, buff=0.7).shift(DOWN * 0.4), ancho=7.4, x_max=11.6)
        self.add(ax, marcas_q(ax, (1, 4, 7, 10)), marcas_y(ax, (50, 100, 150, 200, 250)), rotulos(ax))
        banda = Rectangle(width=ax.c2p(10, 0)[0] - ax.c2p(1, 0)[0], height=ax.c2p(0, 250)[1] - ax.c2p(0, 0)[1],
                          stroke_width=0, fill_color=MINT, fill_opacity=0.06).move_to((ax.c2p(1, 0) + ax.c2p(10, 250)) / 2)
        bordes = VGroup(DashedLine(ax.c2p(1, 0), ax.c2p(1, 250), color=MINT, dash_length=0.08),
                        DashedLine(ax.c2p(10, 0), ax.c2p(10, 250), color=MINT, dash_length=0.08))
        self.add(banda, bordes)
        b = ValueTracker(B)
        curva = always_redraw(lambda: ax.plot(lambda q: min(J(q, A, b.get_value()), 250), x_range=[0.5, 11.5, 0.02], color=MINT, stroke_width=4))
        libre = always_redraw(lambda: Dot(ax.c2p((b.get_value() / (2 * A)) ** (1 / 3), J((b.get_value() / (2 * A)) ** (1 / 3), A, b.get_value())),
                                          color=AMBER, radius=0.09))
        restr = always_redraw(lambda: Dot(ax.c2p(min(10, (b.get_value() / (2 * A)) ** (1 / 3)),
                                                 J(min(10, (b.get_value() / (2 * A)) ** (1 / 3)), A, b.get_value())),
                                          color=RED, radius=0.07))
        r_b = always_redraw(lambda: tex(f"b={b.get_value():.0f}", 0.65, AMBER).to_edge(RIGHT, buff=0.6).shift(UP * 1.9))
        self.cue("cae dentro del intervalo")
        self.play(Create(curva), FadeIn(libre), FadeIn(r_b), run_time=1.2)
        self.cue("cuando los parámetros cambian")
        self.add(restr)
        self.cue("escenario diagnóstico")
        etiqueta = tarjeta("escenario diagnóstico; b = 900 fuera del caso base", AMBER, 16).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(etiqueta), run_time=0.6)
        self.cue("elevamos b a novecientos")
        self.play(b.animate.set_value(900), run_time=3.0)
        self.cue("diez coma cuatro")
        r1 = tex(r"q^\ast_{\text{libre}}\approx10.4004", 0.6, AMBER).next_to(r_b, DOWN, buff=0.3).align_to(r_b, RIGHT)
        self.play(FadeIn(r1), Indicate(libre, color=AMBER), run_time=0.8)
        self.cue("fuera del intervalo")
        self.play(Indicate(bordes[1], color=RED), run_time=0.7)
        self.cue("pegada al límite superior")
        r2 = tex(r"q^\ast_{\text{restr}}=10,\quad J(10)=130", 0.6, RED).next_to(r1, DOWN, buff=0.25).align_to(r_b, RIGHT)
        self.play(FadeIn(r2), Flash(restr, color=RED), run_time=0.8)
        self.cue("no es una línea decorativa")
        self.play(Indicate(bordes, color=MINT), run_time=0.9)
        self.cierre()


class E07BusquedaNumerica(V005):
    numero = 7

    def construct(self):
        self.add(titulo("la búsqueda numérica y sus hipótesis"))
        cols = VGroup(*[Rectangle(width=4.0, height=4.6, stroke_color=FAINT, fill_color=PANEL, fill_opacity=0.4) for _ in range(3)])
        cols.arrange(RIGHT, buff=0.3).shift(DOWN * 0.35)
        cabs = VGroup(txt("candidato analítico", 19, MINT), txt("Laboratorio 2: bounded", 19, CYAN),
                      txt("Cuaderno 14", 19, VIOLET))
        for c, t in zip(cols, cabs):
            t.next_to(c.get_top(), DOWN, buff=0.2)
        self.cue("la solución analítica")
        self.play(FadeIn(cols[0]), FadeIn(cabs[0]), run_time=0.5)
        ana = VGroup(tex(r"q^\ast=\left(\tfrac{b}{2a}\right)^{1/3}", 0.6, MINT), tex(r"=3.9685026299", 0.55),
                     tex(r"J(q^\ast)\approx18.8988157484", 0.5)).arrange(DOWN, buff=0.25).move_to(cols[0])
        self.play(FadeIn(ana), run_time=0.8)
        self.cue("búsqueda numérica acotada")
        self.play(FadeIn(cols[1]), FadeIn(cabs[1]), run_time=0.5)
        mini = ejes([1, 10, 3], [0, 55, 25], x_length=3.2, y_length=2.2, axis_config={"include_numbers": False}).move_to(cols[1]).shift(UP * 0.1)
        curva = mini.plot(J, x_range=[1, 10], color=MINT, stroke_width=2.5)
        self.play(Create(mini), Create(curva), run_time=0.7)
        self.cue("conserva un intervalo")
        lo, hi = 1.0, 10.0
        y_b = mini.c2p(0, 0)[1] - 0.3
        caja = Rectangle(width=mini.c2p(hi, 0)[0] - mini.c2p(lo, 0)[0], height=0.18, stroke_color=CYAN, fill_color=CYAN,
                         fill_opacity=0.35).move_to([(mini.c2p(lo, 0)[0] + mini.c2p(hi, 0)[0]) / 2, y_b, 0])
        self.play(FadeIn(caja), run_time=0.4)
        phi = (np.sqrt(5) - 1) / 2
        for _ in range(4):
            c, d = hi - phi * (hi - lo), lo + phi * (hi - lo)
            if J(c) < J(d):
                hi = d
            else:
                lo = c
            nueva = Rectangle(width=mini.c2p(hi, 0)[0] - mini.c2p(lo, 0)[0], height=0.18, stroke_color=CYAN, fill_color=CYAN,
                              fill_opacity=0.35).move_to([(mini.c2p(lo, 0)[0] + mini.c2p(hi, 0)[0]) / 2, y_b, 0])
            self.play(Transform(caja, nueva), run_time=0.45)
        self.cue("interpolación parabólica")
        q0 = [2.5, 4.0, 6.0]
        coef = np.polyfit(q0, [J(t) for t in q0], 2)
        parab = mini.plot(lambda t: np.polyval(coef, t), x_range=[1.8, 7.0], color=AMBER, stroke_width=2)
        r_b = VGroup(txt("áurea + parábola", 16, CYAN), tex(r"\texttt{minimize\_scalar(method='bounded')}", 0.38, MUTED))
        r_b.arrange(DOWN, buff=0.1).next_to(caja, DOWN, buff=0.3)
        self.play(Create(parab), FadeIn(r_b), run_time=0.9)
        self.cue("no es el código manual")
        aviso = txt("no es la sección áurea manual", 15, AMBER).next_to(r_b, DOWN, buff=0.12)
        self.play(FadeIn(aviso), run_time=0.5)
        self.cue("el Cuaderno catorce")
        self.play(FadeIn(cols[2]), FadeIn(cabs[2]), run_time=0.5)
        c14 = VGroup(txt("sección áurea manual", 18), txt("reduce el intervalo", 15, MUTED),
                     txt("descenso por gradiente", 18), tex(r"x_{k+1}=x_k-\alpha\,F'(x_k)", 0.5, MUTED),
                     txt("necesita un paso adecuado", 15, MUTED)).arrange(DOWN, buff=0.18).move_to(cols[2]).shift(DOWN * 0.15)
        self.play(LaggedStart(*[FadeIn(m) for m in c14], lag_ratio=0.25), run_time=1.4)
        self.cue("hipótesis diferentes")
        self.play(Indicate(cabs, color=AMBER), run_time=0.9)
        self.cierre()


class E08TamanoDePaso(V005):
    numero = 8

    def construct(self):
        self.add(titulo("el tamaño de paso también es una decisión"))
        regla = tex(r"F(x)=\tfrac12 c\,x^2,\qquad x_{k+1}=(1-\alpha c)\,x_k", 0.7).to_edge(UP, buff=0.9)
        self.cue("repite una regla")
        self.play(Write(regla), run_time=1.1)
        casos = [(0.3, MINT, r"\alpha=0.3/c", "monótona"), (1.8, AMBER, r"\alpha=1.8/c", "alterna y decrece"),
                 (2.15, RED, r"\alpha=2.15/c", "diverge")]
        paneles = VGroup()
        for alfa, color, eti, desc in casos:
            ax = ejes([-2.2, 2.2, 1], [0, 2.6, 1], x_length=3.6, y_length=2.6, axis_config={"include_numbers": False})
            parab = ax.plot(lambda x: 0.5 * x * x, x_range=[-2.2, 2.2], color=MUTED, stroke_width=2)
            cab = VGroup(tex(eti, 0.55, color), txt(desc, 16, color)).arrange(DOWN, buff=0.08).next_to(ax, DOWN, buff=0.2)
            paneles.add(VGroup(ax, parab, cab))
        paneles.arrange(RIGHT, buff=0.5).shift(DOWN * 0.6)
        self.play(FadeIn(paneles), run_time=0.8)
        frases = ["si el paso es pequeño", "saltar al otro lado", "alejarse"]
        for k, ((alfa, color, _, _), panel) in enumerate(zip(casos, paneles)):
            ax = panel[0]
            x = 1.6
            ruta = VGroup()
            prev = Dot(ax.c2p(x, 0.5 * x * x), color=color, radius=0.07)
            self.cue(frases[k])
            self.play(GrowFromCenter(prev), run_time=0.3)
            for _ in range(5 if k < 2 else 4):
                xn = (1 - alfa) * x
                if abs(xn) > 2.25:
                    ruta.add(Arrow(ax.c2p(x, 0.5 * x * x), ax.c2p(np.sign(xn) * 2.25, 2.5), color=color, buff=0, stroke_width=3))
                    self.play(GrowArrow(ruta[-1]), run_time=0.35)
                    break
                seg = Line(ax.c2p(x, 0.5 * x * x), ax.c2p(xn, 0.5 * xn * xn), color=color, stroke_width=2.5)
                d = Dot(ax.c2p(xn, 0.5 * xn * xn), color=color, radius=0.06)
                ruta.add(seg, d)
                self.play(Create(seg), FadeIn(d), run_time=0.35)
                x = xn
        self.cue("un factor de multiplicación")
        factor = tex(r"|1-\alpha c|<1\ \Longleftrightarrow\ 0<\alpha<\tfrac{2}{c}", 0.65, AMBER).next_to(regla, DOWN, buff=0.3)
        self.play(Write(factor), run_time=1.0)
        self.cue("separado de sus parámetros")
        self.play(Indicate(factor, color=AMBER), run_time=0.9)
        self.cierre()


class E09Condicionado(V005):
    numero = 9

    def construct(self):
        self.add(titulo("una respuesta condicionada por el modelo"))
        ax = plano_costo(colocar=lambda a: a.shift(LEFT * 2.2 + DOWN * 0.4), ancho=7.0)
        self.add(ax, marcas_q(ax), rotulos(ax))
        curva = ax.plot(J, x_range=[0.92, 10.4], color=MINT, stroke_width=4)
        self.cue("por qué el costo baja")
        self.play(Create(curva), run_time=1.0)
        etiquetas = VGroup(tarjeta("modelo", MINT, 17), tarjeta("derivada", AMBER, 17), tarjeta("curvatura", VIOLET, 17),
                           tarjeta("frontera", RED, 17)).arrange(DOWN, buff=0.25).to_edge(RIGHT, buff=0.6).shift(UP * 0.3)
        tang = Line(ax.c2p(QS - 2, JS), ax.c2p(QS + 2, JS), color=AMBER, stroke_width=3)
        bordes = VGroup(DashedLine(ax.c2p(1, 0), ax.c2p(1, 58), color=RED, dash_length=0.07),
                        DashedLine(ax.c2p(10, 0), ax.c2p(10, 58), color=RED, dash_length=0.07))
        self.cue("dónde se detiene")
        self.play(FadeIn(etiquetas[:2]), Create(tang), run_time=0.8)
        self.cue("las restricciones cambian")
        self.play(FadeIn(etiquetas[2:]), Create(bordes), run_time=0.8)
        self.cue("función idealizada")
        rotulo = nota("modelo ilustrativo; requiere calibración", MUTED, 16).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(rotulo), run_time=0.5)
        self.cue("el episodio de derivadas")
        pendiente = ax.plot(lambda q: max(0, min(60, 25 + 6 * (2 * A * q - B / q ** 2))), x_range=[1.25, 10], color=AMBER, stroke_width=3)
        r_p = tex(r"J'(q)", 0.6, AMBER).next_to(ax.c2p(8.5, 25 + 6 * (2 * A * 8.5 - B / 72.25)), UP, buff=0.1)
        cero = DashedLine(ax.c2p(0.9, 25), ax.c2p(10.4, 25), color=FAINT, dash_length=0.06)
        self.play(Transform(curva, pendiente), FadeIn(r_p), Create(cero), run_time=1.4)
        self.play(Flash(ax.c2p(QS, 25), color=AMBER), run_time=0.6)
        self.cue("dónde deja de ser conveniente")
        self.play(Transform(curva, ax.plot(J, x_range=[0.92, 10.4], color=MINT, stroke_width=4)), FadeOut(r_p), FadeOut(cero), run_time=1.2)
        self.cue("calibrar los parámetros")
        pregunta = txt("¿qué representa realmente cada parámetro?", 22, AMBER).next_to(rotulo, UP, buff=0.2)
        self.play(FadeIn(pregunta, shift=UP * 0.1), run_time=0.7)
        self.cierre()
