"""V003 — Encontrar una raíz: cómo decide una calculadora. Nueve escenas.

Guion canónico: ``Guiones/V003_BUSQUEDA_DE_RAICES``. Las trayectorias de bisección,
punto fijo, Newton, secante y Brent se calculan aquí con f(x)=x³−x−1.
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.optimize import brentq

from estudio.estilo import (AMBER, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET,
                            ejes, nota, rotular_ejes, tarjeta, tex, titulo, txt)
from estudio.narrado import Narrada

f = lambda x: x ** 3 - x - 1
df = lambda x: 3 * x ** 2 - 1
RAIZ = brentq(f, 1, 2, xtol=1e-14)


def biseccion(a, b, n):
    out = []
    for _ in range(n):
        m = 0.5 * (a + b)
        out.append((a, b, m))
        if f(a) * f(m) < 0:
            b = m
        else:
            a = m
    return out


def iterar(g, x0, n):
    xs = [x0]
    for _ in range(n):
        xs.append(g(xs[-1]))
    return xs


def newton(x0, n):
    xs = [x0]
    for _ in range(n):
        xs.append(xs[-1] - f(xs[-1]) / df(xs[-1]))
    return xs


def secante(x0, x1, n):
    xs = [x0, x1]
    for _ in range(n):
        a, b = xs[-2], xs[-1]
        xs.append(b - f(b) * (b - a) / (f(b) - f(a)))
    return xs


def evaluaciones_brent():
    pts = []
    brentq(lambda x: (pts.append(x), f(x))[1], 1, 2, xtol=1e-10)
    return pts


def plano_cubica(x_rango=(0, 2.2), y_rango=(-2, 5.5), ancho=8.0, alto=4.4, colocar=None, grosor=4):
    ax = ejes([x_rango[0], x_rango[1], 0.5], [y_rango[0], y_rango[1], 1], x_length=ancho, y_length=alto,
              axis_config={"include_numbers": False})
    if colocar is not None:
        colocar(ax)
    tope = min(x_rango[1], 2.0 if y_rango[1] >= 5 else 1.85)
    curva = ax.plot(f, x_range=[x_rango[0], tope], color=CYAN, stroke_width=grosor)
    return ax, curva


def marcas_x(ax, valores, size=16):
    return VGroup(*[txt(f"{v:g}", size, MUTED).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v in valores])


class V003(Narrada):
    episodio = "V003"


class E01Calculadora(V003):
    numero = 1

    def construct(self):
        cuerpo = RoundedRectangle(width=4.2, height=5.4, corner_radius=0.3, stroke_color=GRID,
                                  fill_color=PANEL, fill_opacity=1).shift(LEFT * 3.2)
        pantalla = RoundedRectangle(width=3.6, height=1.5, corner_radius=0.12, stroke_color=MUTED,
                                    fill_color="#0B1B13", fill_opacity=1).move_to(cuerpo.get_top() + DOWN * 1.05)
        teclas = VGroup(*[RoundedRectangle(width=0.7, height=0.45, corner_radius=0.08, stroke_color=FAINT,
                                           fill_color="#0D2030", fill_opacity=1) for _ in range(16)])
        teclas.arrange_in_grid(4, 4, buff=0.15).next_to(pantalla, DOWN, buff=0.35)
        ecuacion = tex(r"x^3-x-1=0", 0.8, MINT).move_to(pantalla).shift(UP * 0.3)
        self.play(FadeIn(cuerpo), FadeIn(pantalla), FadeIn(teclas, lag_ratio=0.05), run_time=1.0)
        self.cue("escribes una ecuación")
        self.play(Write(ecuacion), run_time=1.0)
        self.cue("aparece una raíz")
        resultado = txt("1.3247…", 34, MINT).move_to(pantalla).shift(DOWN * 0.3)
        self.play(FadeIn(resultado, shift=UP * 0.1), run_time=0.6)

        preguntas = VGroup(txt("¿valores al azar?", 24, MUTED), txt("¿dibujó la curva?", 24, MUTED),
                           txt("¿una secuencia de aproximaciones?", 24, AMBER))
        preguntas.arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT * 2.6 + UP * 1.2)
        for frase, p in zip(["al azar", "dibujó la curva", "construyó una secuencia"], preguntas):
            self.cue(frase)
            self.play(FadeIn(p, shift=LEFT * 0.15), run_time=0.5)

        self.cue("la iteración de Herón")
        heron = tex(r"x_{n+1}=\tfrac12\left(x_n+\tfrac{2}{x_n}\right)", 0.7, MUTED).shift(RIGHT * 2.6 + DOWN * 1.0)
        rot_h = txt("V002: Newton para x² − 2", 18, MUTED).next_to(heron, DOWN, buff=0.2)
        self.play(FadeIn(heron), FadeIn(rot_h), run_time=0.8)
        self.cue("una ecuación distinta")
        nueva = tex(r"x^3-x-1=0", 0.9, CYAN).move_to(heron)
        self.play(ReplacementTransform(heron, nueva), FadeOut(rot_h), run_time=0.9)
        self.cue("comparar varias estrategias")
        metodos = VGroup(*[tarjeta(m, c, 18) for m, c in [("bisección", MINT), ("punto fijo", VIOLET),
                                                         ("Newton", AMBER), ("secante", CYAN), ("Brent", RED)]])
        metodos.arrange_in_grid(2, 3, buff=(0.2, 0.2)).next_to(nueva, DOWN, buff=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in metodos], lag_ratio=0.15), run_time=1.2)
        self.cierre()


class E02RaizEsUnCero(V003):
    numero = 2

    def construct(self):
        self.add(titulo("resolver es encontrar un cero"))
        ax, curva = plano_cubica(colocar=lambda a: a.shift(DOWN * 0.3))
        rot = rotular_ejes(ax, "x", "f(x)")
        definicion = tex(r"f(x)=x^3-x-1", 0.8, CYAN).to_corner(UL, buff=0.6).shift(DOWN * 0.5)
        self.cue("resolver la ecuación")
        self.play(Create(ax), FadeIn(rot), FadeIn(marcas_x(ax, [0.5, 1, 1.5, 2])), run_time=1.0)
        self.cue("definimos f de x")
        self.play(Write(definicion), Create(curva), run_time=1.6)
        self.cue("corta el eje horizontal")
        p = Dot(ax.c2p(RAIZ, 0), color=AMBER, radius=0.1)
        r = tex(r"x^\ast\approx1.3247179572", 0.65, AMBER).next_to(p, DR, buff=0.15)
        self.play(GrowFromCenter(p), FadeIn(r), run_time=0.8)

        self.cue("no necesita dibujar")
        x = ValueTracker(1.7)
        punto = always_redraw(lambda: Dot(ax.c2p(x.get_value(), f(x.get_value())), color=MINT, radius=0.08))
        barra = always_redraw(lambda: Line(ax.c2p(x.get_value(), 0), ax.c2p(x.get_value(), f(x.get_value())),
                                           color=MINT, stroke_width=4))
        etq = always_redraw(lambda: tex(r"|f(x)|", 0.55, MINT).next_to(barra, RIGHT, buff=0.1))
        self.play(FadeIn(punto), Create(barra), FadeIn(etq), run_time=0.8)
        self.cue("hace desaparecer el residuo")
        self.play(x.animate.set_value(RAIZ + 0.001), run_time=2.0)
        self.cue("una tolerancia y una justificación")
        lema = txt("cero · tolerancia · justificación", 22, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(lema, shift=UP * 0.1), run_time=0.6)
        self.cierre()


class E03Existencia(V003):
    numero = 3

    def construct(self):
        self.add(titulo("existencia y unicidad"))
        ax, curva = plano_cubica(ancho=5.6, alto=4.2, colocar=lambda a: a.to_edge(LEFT, buff=0.6).shift(DOWN * 0.4))
        self.add(ax, curva)
        self.cue("entre uno y dos")
        caja = Rectangle(width=ax.c2p(2, 0)[0] - ax.c2p(1, 0)[0], height=ax.c2p(0, 5.4)[1] - ax.c2p(0, -1.9)[1],
                         stroke_color=AMBER, fill_color=AMBER, fill_opacity=0.08)
        caja.move_to((ax.c2p(1, -1.9) + ax.c2p(2, 5.4)) / 2)
        self.play(FadeIn(caja), FadeIn(marcas_x(ax, [1, 2], 20)), run_time=0.6)
        self.cue("vale menos uno")
        p1 = Dot(ax.c2p(1, -1), color=RED)
        e1 = tex(r"f(1)=-1", 0.6, RED).next_to(p1, LEFT, buff=0.15)
        self.play(GrowFromCenter(p1), FadeIn(e1), run_time=0.5)
        self.cue("vale cinco")
        p2 = Dot(ax.c2p(2, 5), color=MINT)
        e2 = tex(r"f(2)=5", 0.6, MINT).next_to(p2, LEFT, buff=0.15)
        self.play(GrowFromCenter(p2), FadeIn(e2), run_time=0.5)
        self.cue("teorema del valor intermedio")
        tvi = VGroup(txt("continua + cambio de signo", 22, WHITE), txt("⇒ al menos una raíz", 22, MINT))
        tvi.arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(RIGHT, buff=0.6).shift(UP * 1.6)
        self.play(FadeIn(tvi), Indicate(Dot(ax.c2p(RAIZ, 0), color=AMBER)), run_time=1.0)

        self.cue("no demuestra que sea la única")
        dudoso = ax.plot(lambda x: f(x) + 1.4 * np.sin(9 * (x - 1)) * (x - 1) * (2 - x), x_range=[1, 2],
                         color=RED, stroke_width=3).set_opacity(0.7)
        self.play(Create(dudoso), run_time=0.9)
        self.play(FadeOut(dudoso), run_time=0.4)
        self.cue("comparar dos puntos")
        a, b = 1.2, 1.7
        pa, pb = Dot(ax.c2p(a, f(a)), color=VIOLET), Dot(ax.c2p(b, f(b)), color=VIOLET)
        la = tex("a", 0.6, VIOLET).next_to(ax.c2p(a, 0), DOWN, buff=0.35)
        lb = tex("b", 0.6, VIOLET).next_to(ax.c2p(b, 0), DOWN, buff=0.35)
        self.play(GrowFromCenter(pa), GrowFromCenter(pb), FadeIn(la), FadeIn(lb), run_time=0.6)
        self.cue("se factoriza")
        fact = tex(r"f(b)-f(a)=(b-a)\,(a^2+ab+b^2-1)", 0.6).to_edge(RIGHT, buff=0.4).shift(UP * 0.2)
        cota = tex(r"1\le a<b\le2\ \Rightarrow\ a^2+ab+b^2\ge3", 0.6, MUTED).next_to(fact, DOWN, buff=0.25)
        self.play(Write(fact), run_time=1.2)
        self.play(FadeIn(cota), run_time=0.6)
        self.cue("crece de manera estricta")
        signo = tex(r"f(b)-f(a)>0", 0.7, MINT).next_to(cota, DOWN, buff=0.25)
        self.play(Write(signo), run_time=0.6)
        self.cue("más de una vez")
        unica = txt("⇒ a lo sumo una raíz", 22, MINT).next_to(signo, DOWN, buff=0.2)
        self.play(FadeIn(unica), run_time=0.5)
        self.cue("existencia y unicidad son preguntas distintas")
        self.play(Indicate(tvi, color=AMBER), Indicate(unica, color=AMBER), run_time=1.0)
        self.cierre()


class E04Biseccion(V003):
    numero = 4

    def construct(self):
        self.add(titulo("bisección"))
        ax, curva = plano_cubica(x_rango=(0.9, 2.1), y_rango=(-2, 5.5), ancho=9.0, alto=3.6,
                                 colocar=lambda a: a.shift(DOWN * 0.1))
        self.add(ax, curva, marcas_x(ax, [1, 1.25, 1.5, 1.75, 2]))
        pasos = biseccion(1.0, 2.0, 7)
        y_p = ax.c2p(0, -1.6)[1]

        def tramo(a, b):
            return Rectangle(width=ax.c2p(b, 0)[0] - ax.c2p(a, 0)[0], height=0.35, stroke_color=MINT,
                             stroke_width=2, fill_color=MINT, fill_opacity=0.3).move_to(
                [(ax.c2p(a, 0)[0] + ax.c2p(b, 0)[0]) / 2, y_p, 0])

        actual = tramo(1, 2)
        signos = VGroup(tex("-", 0.8, RED).next_to(actual, LEFT, buff=0.1), tex("+", 0.8, MINT).next_to(actual, RIGHT, buff=0.1))
        self.cue("empieza con un intervalo")
        self.play(FadeIn(actual), FadeIn(signos), run_time=0.8)
        regla = tex(r"m=\frac{a+b}{2}", 0.7).to_corner(UR, buff=0.5).shift(DOWN * 0.5)
        ancho = tex(r"\text{ancho}=\frac{b-a}{2^n}", 0.65, MUTED).next_to(regla, DOWN, buff=0.25)
        self.cue("el punto medio")
        self.play(Write(regla), run_time=0.7)

        frases = ["conserva esa mitad", "conserva esa otra mitad", "después repite"]
        for k, (a, b, m) in enumerate(pasos):
            pm = Dot(ax.c2p(m, f(m)), color=AMBER, radius=0.07)
            linea = DashedLine(ax.c2p(m, 0), ax.c2p(m, f(m)), color=AMBER, dash_length=0.06)
            sm = tex("+" if f(m) > 0 else "-", 0.6, MINT if f(m) > 0 else RED).next_to(ax.c2p(m, 0), UP if f(m) < 0 else DOWN, buff=0.12)
            if k < len(frases):
                self.cue(frases[k])
            na, nb = (a, m) if f(a) * f(m) < 0 else (m, b)
            dur = 0.9 if k < 3 else 0.45
            self.play(GrowFromCenter(pm), Create(linea), FadeIn(sm), run_time=dur * 0.6)
            nuevo = tramo(na, nb)
            self.play(Transform(actual, nuevo), FadeOut(pm), FadeOut(linea), FadeOut(sm),
                      signos[0].animate.next_to(nuevo, LEFT, buff=0.1), signos[1].animate.next_to(nuevo, RIGHT, buff=0.1),
                      run_time=dur)
            if k == 2:
                self.cue("a la mitad la longitud")
                self.play(Write(ancho), run_time=0.7)
        self.cue("no necesita una buena conjetura")
        req = VGroup(txt("necesita: continuidad", 20, MINT), txt("y cambio de signo en los extremos", 20, MINT))
        req.arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(req), run_time=0.7)
        self.cierre()


class E05PuntoFijo(V003):
    numero = 5

    def construct(self):
        self.add(titulo("misma ecuación, distinta iteración"))
        ax = ejes([0.9, 2.6, 0.5], [0.9, 2.6, 0.5], x_length=4.8, y_length=4.8,
                  axis_config={"include_numbers": False}).shift(LEFT * 3.1 + DOWN * 0.45)
        diag = ax.plot(lambda x: x, x_range=[0.9, 2.55], color=MUTED, stroke_width=2)
        rd = tex("y=x", 0.55, MUTED).next_to(ax.c2p(2.55, 2.55), LEFT, buff=0.1).shift(DOWN * 0.25)
        self.cue("x igual a g de x")
        forma = tex(r"x=g(x),\qquad x_{n+1}=g(x_n)", 0.7).to_corner(UR, buff=0.55).shift(DOWN * 0.5)
        self.play(Create(ax), Create(diag), FadeIn(rd), Write(forma), run_time=1.2)

        g1 = lambda x: (x + 1) ** (1 / 3)
        c1 = ax.plot(g1, x_range=[0.9, 2.55], color=MINT, stroke_width=4)
        e1 = tex(r"g_1(x)=\sqrt[3]{x+1}", 0.62, MINT).next_to(forma, DOWN, buff=0.4).align_to(forma, LEFT)
        self.cue("la raíz cúbica de x más uno")
        self.play(Create(c1), FadeIn(e1), run_time=1.0)
        cota = tex(r"|g_1'(x)|\le0.21\ \text{en }[1,2]", 0.55, MINT).next_to(e1, DOWN, buff=0.15).align_to(e1, LEFT)
        self.play(FadeIn(cota), run_time=0.5)
        xs = iterar(g1, 1.5, 5)
        tela = VGroup()
        for a, b in zip(xs[:-1], xs[1:]):
            tela.add(Line(ax.c2p(a, a), ax.c2p(a, b), color=MINT, stroke_width=2.5),
                     Line(ax.c2p(a, b), ax.c2p(b, b), color=MINT, stroke_width=2.5))
        self.cue("desde uno coma cinco")
        inicio = Dot(ax.c2p(1.5, 1.5), color=AMBER)
        self.play(GrowFromCenter(inicio), run_time=0.4)
        self.play(Create(tela), run_time=2.4, rate_func=linear)
        res1 = tex(r"\text{converge: 14 pasos para }10^{-10}", 0.55, MINT).next_to(cota, DOWN, buff=0.3).align_to(e1, LEFT)
        self.cue("en catorce pasos")
        self.play(FadeIn(res1), run_time=0.6)

        self.cue("otra reorganización")
        self.play(FadeOut(tela), c1.animate.set_opacity(0.3), run_time=0.5)
        g2 = lambda x: x ** 3 - 1
        c2 = ax.plot(g2, x_range=[1.24, 1.53], color=RED, stroke_width=4)
        e2 = tex(r"g_2(x)=x^3-1", 0.62, RED).next_to(res1, DOWN, buff=0.4).align_to(e1, LEFT)
        self.play(Create(c2), FadeIn(e2), run_time=0.9)
        self.cue("se disparan")
        tela2 = VGroup(Line(ax.c2p(1.5, 1.5), ax.c2p(1.5, 2.375), color=RED, stroke_width=2.5),
                       Line(ax.c2p(1.5, 2.375), ax.c2p(2.375, 2.375), color=RED, stroke_width=2.5),
                       Arrow(ax.c2p(2.375, 2.375), ax.c2p(2.375, 2.375) + UP * 1.4, color=RED, buff=0))
        self.play(Create(tela2), run_time=1.4)
        res2 = VGroup(tex(r"x_2\approx12.4,\ x_3\approx1904,\ \dots", 0.55, RED),
                      tex(r"|g_2'(x^\ast)|\approx5.26", 0.55, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        res2.next_to(e2, DOWN, buff=0.15).align_to(e1, LEFT)
        self.play(FadeIn(res2), run_time=0.6)
        self.cue("cambió la regla")
        self.play(Indicate(self.mobjects[0], color=AMBER), Circumscribe(e2, color=RED), run_time=0.9)
        self.cierre()


class E06Newton(V003):
    numero = 6

    def construct(self):
        adelanto = tarjeta("Adelanto — Unidad 2", AMBER, 17).to_corner(UL, buff=0.35)
        self.add(adelanto)
        ax, curva = plano_cubica(x_rango=(0, 2.1), y_rango=(-2, 5.5), ancho=8.0, alto=4.6,
                                 colocar=lambda a: a.shift(DOWN * 0.35 + LEFT * 1.4))
        self.add(ax, curva, marcas_x(ax, [0.5, 1, 1.5, 2]))
        formula = tex(r"x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}", 0.7).to_corner(UR, buff=0.4)
        self.cue("la pendiente local")
        self.play(Write(formula), run_time=1.0)

        xs = newton(1.5, 3)
        self.cue("dibuja la tangente")
        for k in range(3):
            x0, x1 = xs[k], xs[k + 1]
            p = Dot(ax.c2p(x0, f(x0)), color=AMBER)
            tang = Line(ax.c2p(x0 - 0.35, f(x0) - 0.35 * df(x0)), ax.c2p(x1 - 0.05, -0.05 * df(x0)),
                        color=AMBER, stroke_width=3)
            corte = Dot(ax.c2p(x1, 0), color=MINT, radius=0.07)
            subida = DashedLine(ax.c2p(x1, 0), ax.c2p(x1, f(x1)), color=MUTED, dash_length=0.05)
            if k == 1:
                self.cue("repite el proceso")
            self.play(GrowFromCenter(p), Create(tang), run_time=0.8 if k == 0 else 0.5)
            self.play(GrowFromCenter(corte), Create(subida), run_time=0.5 if k == 0 else 0.35)
            self.play(FadeOut(tang), p.animate.set_opacity(0.3), run_time=0.3)
        self.cue("en cinco iteraciones")
        cuenta = VGroup(tex(r"x_0=1.5:\ 5\ \text{iteraciones}", 0.55, MINT),
                        tex(r"x_0=0.5:\ 21\ \text{iteraciones}", 0.55, AMBER))
        cuenta.arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(formula, DOWN, buff=0.4).align_to(formula, LEFT)
        self.play(FadeIn(cuenta[0]), run_time=0.5)
        self.cue("cero coma cinco")
        self.play(FadeIn(cuenta[1]), run_time=0.5)
        self.cue("la derivada se hace cero")
        xc = 1 / np.sqrt(3)
        pc = Dot(ax.c2p(xc, f(xc)), color=RED, radius=0.1)
        horiz = Line(ax.c2p(xc - 0.45, f(xc)), ax.c2p(xc + 0.45, f(xc)), color=RED, stroke_width=4)
        nota_c = tex(r"x_0=\tfrac1{\sqrt3}:\ f'(x_0)=0", 0.6, RED).next_to(cuenta, DOWN, buff=0.3).align_to(formula, LEFT)
        self.play(GrowFromCenter(pc), Create(horiz), FadeIn(nota_c), run_time=1.0)
        self.cue("no puede dividir")
        aviso = txt("la tangente no corta el eje", 19, RED).next_to(nota_c, DOWN, buff=0.15).align_to(formula, LEFT)
        self.play(FadeIn(aviso), Indicate(horiz, color=RED), run_time=0.9)
        self.cierre()


class E07SecanteBrent(V003):
    numero = 7

    def construct(self):
        self.add(titulo("secante y Brent"))
        izq, cizq = plano_cubica(x_rango=(0.9, 2.1), y_rango=(-2, 5.5), ancho=5.4, alto=3.6)
        der, cder = plano_cubica(x_rango=(0.9, 2.1), y_rango=(-2, 5.5), ancho=5.4, alto=3.6)
        izq.shift(LEFT * 3.3 + DOWN * 0.5)
        cizq = izq.plot(f, x_range=[0.9, 2.0], color=CYAN, stroke_width=3)
        der.shift(RIGHT * 3.3 + DOWN * 0.5)
        cder = der.plot(f, x_range=[0.9, 2.0], color=CYAN, stroke_width=3)
        cab = VGroup(txt("secante", 22, CYAN).next_to(izq, UP, buff=0.3),
                     txt("Brent", 22, RED).next_to(der, UP, buff=0.3))
        self.cue("la secante evita")
        self.play(Create(izq), Create(cizq), FadeIn(cab[0]), run_time=1.0)

        xs = secante(1.0, 2.0, 3)
        self.cue("dos aproximaciones anteriores")
        for k in range(3):
            a, b, c = xs[k], xs[k + 1], xs[k + 2]
            pa, pb = Dot(izq.c2p(a, f(a)), color=AMBER, radius=0.06), Dot(izq.c2p(b, f(b)), color=AMBER, radius=0.06)
            recta = Line(izq.c2p(b, f(b)), izq.c2p(c, 0), color=AMBER, stroke_width=2.5)
            corte = Dot(izq.c2p(c, 0), color=MINT, radius=0.06)
            self.play(FadeIn(pa), FadeIn(pb), Create(recta), run_time=0.7)
            self.play(GrowFromCenter(corte), FadeOut(recta), FadeOut(pa), FadeOut(pb), run_time=0.5)
        formula = tex(r"x_{n+1}=x_n-f(x_n)\frac{x_n-x_{n-1}}{f(x_n)-f(x_{n-1})}", 0.5, CYAN).next_to(izq, DOWN, buff=0.55)
        self.play(FadeIn(formula), run_time=0.6)
        self.cue("no conserva por sí sola")
        aviso = txt("sin encierro garantizado", 18, AMBER).next_to(formula, DOWN, buff=0.12)
        self.play(FadeIn(aviso), run_time=0.5)

        self.cue("Brent combina")
        self.play(Create(der), Create(cder), FadeIn(cab[1]), run_time=1.0)
        evals = evaluaciones_brent()
        a, b = 1.0, 2.0
        y_b = der.c2p(0, -1.5)[1]
        def tramo(a, b):
            return Rectangle(width=max(0.03, der.c2p(b, 0)[0] - der.c2p(a, 0)[0]), height=0.25, stroke_color=MINT,
                             stroke_width=1.5, fill_color=MINT, fill_opacity=0.3).move_to(
                [(der.c2p(a, 0)[0] + der.c2p(b, 0)[0]) / 2, y_b, 0])
        caja = tramo(a, b)
        self.play(FadeIn(caja), run_time=0.4)
        self.cue("interpolación cuadrática inversa")
        for x in evals[2:6]:
            d = Dot(der.c2p(x, 0), color=RED, radius=0.06)
            if f(a) * f(x) < 0:
                b = x
            else:
                a = x
            self.play(GrowFromCenter(d), Transform(caja, tramo(min(a, b), max(a, b))), run_time=0.7)
        self.cue("regresa a bisección")
        rotulo = VGroup(txt("paso interpolado si es seguro", 17, RED),
                        txt("bisección si hace falta", 17, MINT)).arrange(DOWN, buff=0.08).next_to(der, DOWN, buff=0.55)
        self.play(FadeIn(rotulo), run_time=0.7)
        self.cue("rapidez y robustez")
        self.play(Indicate(rotulo, color=AMBER), run_time=0.9)
        self.cierre()


class E08Conteos(V003):
    numero = 8

    def construct(self):
        self.add(titulo("una ejecución concreta"))
        self.add(tex(r"\texttt{xtol}=10^{-10}", 0.6, MUTED).to_edge(UP, buff=0.85))
        filas = [("bisección", "34", "36 de f", MINT), ("punto fijo", "14", "14 de g", VIOLET),
                 ("Brent", "8", "9 de f", RED), ("secante", "8", "9 de f", CYAN),
                 ("Newton", "5", "10 de f y f′", AMBER)]
        cab = VGroup(txt("método", 20, MUTED), txt("iteraciones", 20, MUTED), txt("evaluaciones", 20, MUTED))
        tabla = VGroup(cab)
        for nombre, it, ev, c in filas:
            tabla.add(VGroup(txt(nombre, 24, c), txt(it, 24, WHITE), txt(ev, 24, WHITE)))
        for fila in tabla:
            fila[0].move_to(LEFT * 4.2, aligned_edge=LEFT)
            fila[1].move_to(LEFT * 0.2)
            fila[2].move_to(RIGHT * 3.6)
        tabla.arrange(DOWN, buff=0.38).shift(DOWN * 0.1)
        for fila in tabla:
            fila[0].align_to(LEFT * 4.6, LEFT)
        self.play(FadeIn(cab), run_time=0.5)
        frases = ["bisección necesitó", "el punto fijo", "Brent necesitó", "secante también", "Newton necesitó"]
        for frase, fila in zip(frases, tabla[1:]):
            self.cue(frase)
            self.play(FadeIn(fila, shift=RIGHT * 0.1), run_time=0.6)
        self.cue("diez llamadas en total")
        self.play(Indicate(tabla[5][2], color=AMBER), run_time=0.8)
        self.cue("no son un ranking universal")
        sello = tarjeta("una ejecución; no ranking universal", AMBER, 20).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(sello, shift=UP * 0.1), run_time=0.6)
        self.cue("puede costar más")
        self.play(Indicate(tabla[5][2], color=RED), Indicate(tabla[2][2], color=VIOLET), run_time=1.0)
        self.cierre()


class E09RaizYModelo(V003):
    numero = 9

    def construct(self):
        self.cue("la iteración de Herón")
        heron = tex(r"x_{n+1}=\tfrac12\left(x_n+\tfrac{2}{x_n}\right)\ =\ \text{Newton para }x^2-2", 0.65, MUTED)
        heron.to_edge(UP, buff=0.45)
        self.play(FadeIn(heron), run_time=0.8)
        centro = Dot(ORIGIN + DOWN * 0.3, color=AMBER, radius=0.12)
        cero = tex(r"x^\ast", 0.7, AMBER).next_to(centro, DOWN, buff=0.15)
        metodos = [("bisección", "encierro", MINT), ("punto fijo", "transformación adecuada", VIOLET),
                   ("Newton", "derivadas", AMBER), ("secante", "sin derivada", CYAN), ("Brent", "salvaguarda", RED)]
        rutas = VGroup()
        for k, (m, d, c) in enumerate(metodos):
            ang = PI / 2 + k * TAU / 5
            p = centro.get_center() + 2.4 * np.array([np.cos(ang) * 1.5, np.sin(ang), 0])
            et = VGroup(txt(m, 20, c), txt(d, 15, MUTED)).arrange(DOWN, buff=0.05).move_to(p)
            camino = CurvedArrow(p * 0.82 + centro.get_center() * 0.18, centro.get_center(), angle=0.4,
                                 color=c, stroke_width=2.5, tip_length=0.15)
            rutas.add(VGroup(et, camino))
        self.play(GrowFromCenter(centro), FadeIn(cero), run_time=0.5)
        self.cue("la bisección ofrece un encierro")
        self.play(LaggedStart(*[AnimationGroup(FadeIn(r[0]), Create(r[1])) for r in rutas], lag_ratio=0.5), run_time=4.0)

        self.cue("Laboratorio uno")
        self.play(FadeOut(rutas), FadeOut(centro), FadeOut(cero), run_time=0.6)
        ax = ejes([0, 70, 10], [0, 2.6, 0.5], x_length=6.2, y_length=3.4,
                  axis_config={"include_numbers": False}).shift(DOWN * 0.6)
        rot = rotular_ejes(ax, "temperatura (°C)", "señal (V)", 15)
        b0, b1 = 0.17352997, 0.03225982
        recta = ax.plot(lambda t: b0 + b1 * t, x_range=[5, 65], color=CYAN, stroke_width=3)
        self.play(Create(ax), FadeIn(rot), Create(recta), run_time=1.0)
        self.cue("se puede invertir directamente")
        T = (1.30 - b0) / b1
        guia_h = DashedLine(ax.c2p(0, 1.30), ax.c2p(T, 1.30), color=AMBER, dash_length=0.06)
        guia_v = DashedLine(ax.c2p(T, 1.30), ax.c2p(T, 0), color=AMBER, dash_length=0.06)
        despeje = tex(r"\hat T=\frac{V-\hat\beta_0}{\hat\beta_1}\approx34.9\pm0.6\ ^\circ\mathrm{C}\quad(V=1.30\ \mathrm V)", 0.55, AMBER)
        despeje.next_to(ax, UP, buff=0.3)
        self.play(Create(guia_h), Create(guia_v), Write(despeje), run_time=1.4)
        aclar = VGroup(nota("recta del Laboratorio 1", MUTED, 16), nota("(semilla 2026)", MUTED, 16),
                       nota("±0.6 °C: solo incertidumbre", MUTED, 16), nota("de lectura del voltaje", MUTED, 16))
        aclar.arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(ax, RIGHT, buff=0.35).shift(DOWN * 0.3)
        self.play(FadeIn(aclar), run_time=0.5)
        self.cue("comprender el modelo")
        cierre = VGroup(tarjeta("modelo", CYAN), tarjeta("intervalo", MINT), tarjeta("error", AMBER)).arrange(RIGHT, buff=0.35)
        cierre.to_edge(DOWN, buff=0.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cierre], lag_ratio=0.3), run_time=1.0)
        self.cierre()
