"""V004 — Interpolar: construir lo que falta entre los datos. Diez escenas.

Guion canónico: ``Guiones/V004_INTERPOLACION``. Tabla del Cuaderno 05; los valores
de Lagrange, splines (not-a-knot y natural), Runge y Chebyshev-Lobatto se calculan
aquí con SciPy y coinciden con ``verificacion_y_modelo.md``.
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.interpolate import BarycentricInterpolator, CubicSpline

from estudio.estilo import (AMBER, CYAN, FAINT, GRID, MINT, MUTED, RED, VIOLET,
                            ejes, nota, tarjeta, tex, titulo, txt)
from estudio.narrado import Narrada

X = np.arange(7.0)
Y = np.array([0.2, 1.5, 3.8, 6.3, 8.9, 11.7, 14.8])
P = BarycentricInterpolator(X, Y)
S_NAK = CubicSpline(X, Y)
S_NAT = CubicSpline(X, Y, bc_type="natural")
RUNGE = lambda t: 1 / (1 + 25 * t * t)


def base_lagrange(i):
    e = np.zeros(7)
    e[i] = 1.0
    return BarycentricInterpolator(X, e)


def plano_tabla(x_rango=(-0.3, 6.6), y_rango=(-1, 16), ancho=8.6, alto=4.6, colocar=None, paso_y=4):
    ax = ejes([x_rango[0], x_rango[1], 1], [y_rango[0], y_rango[1], paso_y], x_length=ancho, y_length=alto,
              axis_config={"include_numbers": False})
    if colocar is not None:
        colocar(ax)
    return ax


def nodos(ax, color=AMBER, r=0.075):
    return VGroup(*[Dot(ax.c2p(a, b), color=color, radius=r) for a, b in zip(X, Y)])


def marcas(ax, valores, eje="x", size=16):
    if eje == "x":
        return VGroup(*[txt(f"{v:g}", size, MUTED).next_to(ax.c2p(v, ax.y_range[0]), DOWN, buff=0.12) for v in valores])
    return VGroup(*[txt(f"{v:g}", size, MUTED).next_to(ax.c2p(ax.x_range[0], v), LEFT, buff=0.12) for v in valores])


class V004(Narrada):
    episodio = "V004"


class E01ValorQueFalta(V004):
    numero = 1

    def construct(self):
        tabla = VGroup(VGroup(tex("V", 0.65, MUTED), tex("y", 0.65, MUTED)).arrange(RIGHT, buff=0.9))
        for a, b in zip(X, Y):
            tabla.add(VGroup(txt(f"{a:g}", 22), txt(f"{b:.1f}", 22)).arrange(RIGHT, buff=0.9))
        for fila in tabla[1:]:
            fila[0].align_to(tabla[0][0], RIGHT)
        tabla.arrange(DOWN, buff=0.22).to_edge(LEFT, buff=0.8)
        linea = Line(tabla[0].get_corner(DL) + DOWN * 0.08 + LEFT * 0.2, tabla[0].get_corner(DR) + DOWN * 0.08 + RIGHT * 0.2,
                     color=GRID, stroke_width=1.5)
        ax = plano_tabla(ancho=7.2, alto=4.6, colocar=lambda a: a.to_edge(RIGHT, buff=0.5).shift(DOWN * 0.2))
        etiqueta = nota("ejercicio académico", MUTED, 16).to_corner(UR, buff=0.35)
        self.add(etiqueta)
        self.cue("siete pares")
        self.play(FadeIn(tabla[0]), Create(linea), LaggedStart(*[FadeIn(f) for f in tabla[1:]], lag_ratio=0.12), run_time=1.6)
        self.play(Create(ax), FadeIn(marcas(ax, range(7))), run_time=0.8)
        puntos = nodos(ax)
        self.play(LaggedStart(*[TransformFromCopy(f, d) for f, d in zip(tabla[1:], puntos)], lag_ratio=0.1), run_time=1.4)

        self.cue("dos coma cinco")
        cursor = DashedLine(ax.c2p(2.5, -0.5), ax.c2p(2.5, 15.5), color=CYAN, dash_length=0.08)
        interroga = txt("?", 34, CYAN).next_to(ax.c2p(2.5, 5.0), RIGHT, buff=0.1)
        hueco = SurroundingRectangle(VGroup(tabla[3], tabla[4]), color=CYAN, buff=0.08, stroke_width=2)
        self.play(Create(cursor), FadeIn(interroga), Create(hueco), run_time=0.9)
        self.cue("segmentos rectos")
        poligonal = VMobject(color=MUTED, stroke_width=2).set_points_as_corners([ax.c2p(a, b) for a, b in zip(X, Y)])
        self.play(Create(poligonal), run_time=0.9)
        self.cue("una curva suave")
        suave = ax.plot(lambda t: float(S_NAK(t)), x_range=[0, 6], color=MINT, stroke_width=2.5)
        self.play(Create(suave), poligonal.animate.set_opacity(0.4), run_time=0.9)
        self.cue("otra regla")
        otra = ax.plot(lambda t: float(P(t)) + 0.9 * np.sin(np.pi * t), x_range=[0, 6], color=VIOLET, stroke_width=2.5)
        self.play(Create(otra), run_time=0.9)
        self.cue("conjunto finito")
        self.play(Indicate(puntos, color=AMBER, scale_factor=1.3), run_time=1.0)
        self.cierre()


class E02MuchasCurvas(V004):
    numero = 2

    def construct(self):
        self.add(titulo("muchas curvas por los mismos puntos"))
        ax = plano_tabla(colocar=lambda a: a.shift(DOWN * 0.3 + LEFT * 0.6))
        puntos = nodos(ax)
        self.add(ax, marcas(ax, range(7)), puntos)
        self.cue("todavía no hemos determinado")
        candidatas = VGroup(*[ax.plot(lambda t, a=a: float(P(t)) + a * np.sin(np.pi * t), x_range=[0, 6], color=c,
                                      stroke_width=2.5)
                              for a, c in [(1.4, VIOLET), (-1.1, RED), (0.6, CYAN)]])
        self.play(LaggedStart(*[Create(c) for c in candidatas], lag_ratio=0.35), run_time=2.4)
        self.cue("infinitas curvas")
        familia = tex(r"p(x)+a\,\sin(\pi x)", 0.62, MUTED).to_corner(UR, buff=0.5).shift(DOWN * 0.6)
        nula = txt("se anula en los siete nodos", 18, MUTED).next_to(familia, DOWN, buff=0.15)
        self.play(FadeIn(familia), FadeIn(nula), run_time=0.8)
        a = ValueTracker(0.6)
        movil = always_redraw(lambda: ax.plot(lambda t: float(P(t)) + a.get_value() * np.sin(np.pi * t),
                                              x_range=[0, 6], color=CYAN, stroke_width=3))
        self.remove(candidatas[2])
        self.add(movil)
        self.play(a.animate.set_value(-1.6), run_time=1.6, rate_func=there_and_back)
        self.cue("grado como máximo seis")
        regla = VGroup(txt("7 abscisas distintas", 22, WHITE), tex(r"\Rightarrow\ \exists!\ p\ \text{con}\ \deg p\le 6", 0.7, MINT))
        regla.arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(nula, DOWN, buff=0.5).to_edge(RIGHT, buff=0.4)
        self.play(FadeIn(regla[0]), run_time=0.5)
        unica = ax.plot(lambda t: float(P(t)), x_range=[0, 6], color=MINT, stroke_width=4.5)
        self.cue("existe un único polinomio")
        self.play(FadeOut(candidatas[:2]), FadeOut(movil), Create(unica), Write(regla[1]), run_time=1.4)
        self.cierre()


class E03Lagrange(V004):
    numero = 3

    def construct(self):
        arriba = ejes([-0.3, 6.6, 1], [-1.4, 1.6, 1], x_length=6.6, y_length=2.2,
                      axis_config={"include_numbers": False}).to_edge(UP, buff=0.55).shift(LEFT * 2.6)
        abajo = plano_tabla(y_rango=(-7, 16), ancho=6.6, alto=3.4, colocar=lambda a: a.to_edge(DOWN, buff=0.45).shift(LEFT * 2.6))
        uno = DashedLine(arriba.c2p(-0.3, 1), arriba.c2p(6.6, 1), color=FAINT, dash_length=0.06)
        r_up = tex(r"L_i(x)", 0.6, MUTED).next_to(arriba, LEFT, buff=0.15)
        r_dn = tex(r"\textstyle\sum y_iL_i", 0.6, MUTED).next_to(abajo, LEFT, buff=0.15)
        formula = tex(r"L_i(x)=\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}", 0.7).to_edge(RIGHT, buff=0.5).shift(UP * 1.6)
        cardinal = tex(r"L_i(x_j)=\delta_{ij}", 0.7, AMBER).next_to(formula, DOWN, buff=0.35)
        suma = tex(r"p(x)=\sum_i y_i\,L_i(x)", 0.7, MINT).next_to(cardinal, DOWN, buff=0.45)
        self.cue("la fórmula de Lagrange")
        self.play(Create(arriba), Create(abajo), Create(uno), FadeIn(r_up), FadeIn(r_dn), Write(formula), run_time=1.5)
        marcas_nodo = VGroup(*[Dot(arriba.c2p(a, 0), color=MUTED, radius=0.04) for a in X])
        self.add(marcas_nodo)

        self.cue("vale uno en su propio nodo")
        base = base_lagrange(3)
        curva = arriba.plot(lambda t: float(base(t)), x_range=[0, 6], color=AMBER, stroke_width=3)
        foco = Dot(arriba.c2p(3, 1), color=AMBER, radius=0.08)
        self.play(Create(curva), GrowFromCenter(foco), run_time=1.0)
        self.cue("cero en todos los demás")
        ceros = VGroup(*[Circle(radius=0.09, color=RED, stroke_width=2).move_to(arriba.c2p(a, 0)) for a in X if a != 3])
        self.play(Create(ceros), FadeIn(cardinal), run_time=0.8)
        self.play(FadeOut(ceros), run_time=0.3)

        self.cue("multiplicarla por el dato")
        acumulada = None
        for i in range(7):
            bi = base_lagrange(i)
            nueva_base = arriba.plot(lambda t, bi=bi: float(bi(t)), x_range=[0, 6], color=AMBER, stroke_width=3)
            nuevo_foco = Dot(arriba.c2p(i, 1), color=AMBER, radius=0.08)
            k = i
            suma_k = lambda t, k=k: float(sum(Y[m] * base_lagrange(m)(t) for m in range(k + 1)))
            nueva_acumulada = abajo.plot(suma_k, x_range=[0, 6], color=MINT if i == 6 else CYAN, stroke_width=3)
            punto = Dot(abajo.c2p(i, Y[i]), color=AMBER, radius=0.07)
            rt = 0.9 if i < 2 else 0.6
            anims = [Transform(curva, nueva_base), Transform(foco, nuevo_foco), FadeIn(punto)]
            anims.append(Create(nueva_acumulada) if acumulada is None else Transform(acumulada, nueva_acumulada))
            if i == 1:
                self.cue("sumar todas las contribuciones")
            self.play(*anims, run_time=rt)
            if acumulada is None:
                acumulada = nueva_acumulada
        self.play(Write(suma), run_time=0.8)
        self.cue("sobrevive exactamente")
        self.play(Indicate(acumulada, color=MINT), run_time=0.9)
        self.cue("no aparece por adivinación")
        lema = VGroup(txt("construida para pasar", 20, MINT), txt("por cada dato", 20, MINT)).arrange(DOWN, buff=0.08)
        lema.next_to(suma, DOWN, buff=0.35)
        self.play(FadeIn(lema), run_time=0.6)
        self.cierre()


def _clip(v, lo, hi):
    return float(np.clip(v, lo, hi))


class E04Runge(V004):
    numero = 4

    def construct(self):
        self.add(titulo("fenómeno de Runge"))
        ax = ejes([-1, 1, 0.5], [-1.2, 2.2, 1], x_length=6.4, y_length=4.2,
                  axis_config={"include_numbers": False}).to_edge(LEFT, buff=0.6).shift(DOWN * 0.3)
        err = ejes([-1, 1, 0.5], [0, 8.5, 1], x_length=4.6, y_length=4.2,
                   axis_config={"include_numbers": False}).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.3)
        e_lbl = VGroup(*[tex(f"10^{{{k}}}", 0.42, MUTED).next_to(err.c2p(-1, k + 6), LEFT, buff=0.1) for k in (-6, -3, 0, 2)])
        e_tit = txt("error absoluto (escala log)", 17, MUTED).next_to(err, UP, buff=0.15)
        funcion = tex(r"f(x)=\frac{1}{1+25x^2}", 0.65, CYAN).next_to(ax, UP, buff=0.2)
        self.cue("uno dividido entre uno más veinticinco")
        cinta = ax.plot(RUNGE, x_range=[-1, 1], color=CYAN, stroke_width=7, stroke_opacity=0.6)
        self.play(Create(ax), FadeIn(marcas(ax, [-1, 0, 1])), Write(funcion), Create(cinta), run_time=1.6)

        def interp(n):
            xs = np.linspace(-1, 1, n)
            q = BarycentricInterpolator(xs, RUNGE(xs))
            curva = ax.plot(lambda t: _clip(q(t), -1.2, 2.2), x_range=[-1, 1, 0.002], color=AMBER, stroke_width=3)
            puntos = VGroup(*[Dot(ax.c2p(a, RUNGE(a)), color=AMBER, radius=0.05) for a in xs])
            e = err.plot(lambda t: float(np.log10(abs(q(t) - RUNGE(t)) + 1e-6) + 6), x_range=[-1, 1, 0.002],
                         color=AMBER, stroke_width=2)
            return curva, puntos, e

        self.cue("igualmente espaciados")
        c11, p11, e11 = interp(11)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in p11], lag_ratio=0.05), run_time=0.8)
        self.play(Create(c11), run_time=1.2)
        self.play(Create(err), FadeIn(e_lbl), FadeIn(e_tit), Create(e11), run_time=1.0)
        m11 = tex(r"n=11:\ \max|e|\approx1.92", 0.55, AMBER).next_to(ax, DOWN, buff=0.3).align_to(ax, LEFT)
        self.play(FadeIn(m11), run_time=0.5)
        self.cue("de once a veintiuno")
        c21, p21, e21 = interp(21)
        self.play(Transform(p11, p21), Transform(c11, c21), Transform(e11, e21.set_color(RED)), c11.animate.set_color(RED), run_time=1.6)
        m21 = tex(r"n=21:\ \max|e|\approx59.8", 0.55, RED).next_to(m11, RIGHT, buff=0.6)
        recorte = nota("curva recortada al encuadre", MUTED, 14).next_to(ax, DOWN, buff=0.75).align_to(ax, LEFT)
        self.play(FadeIn(m21), FadeIn(recorte), run_time=0.6)
        self.cue("donde la función parecía más sencilla")
        extremos = VGroup(*[Circle(radius=0.45, color=RED).move_to(ax.c2p(s * 0.93, 0.6)) for s in (-1, 1)])
        self.play(Create(extremos), run_time=0.8)
        self.cue("es el fenómeno de Runge")
        lema = tarjeta("más nodos ≠ mejor aproximación", RED, 19).to_edge(DOWN, buff=0.25).shift(RIGHT * 3)
        self.play(FadeIn(lema, shift=UP * 0.1), FadeOut(extremos), run_time=0.7)
        self.cierre()


class E05Chebyshev(V004):
    numero = 5

    def construct(self):
        self.add(titulo("mover los nodos"))
        self.cue("el producto de las distancias")
        resto = tex(r"f(x)-p(x)=\frac{f^{(N)}(\xi)}{N!}\,\omega(x),\qquad \omega(x)=\prod_i (x-x_i)", 0.62)
        resto.to_edge(UP, buff=0.9)
        self.play(Write(resto), run_time=1.5)

        ax = ejes([-1, 1, 0.5], [0, 1.05, 0.5], x_length=5.6, y_length=1.9,
                  axis_config={"include_numbers": False}).shift(LEFT * 3.2 + UP * 0.35)
        n = 11
        equi = np.linspace(-1, 1, n)
        cheb = np.cos(np.pi * np.arange(n) / (n - 1))[::-1]

        malla = np.linspace(-1, 1, 4001)
        escala = np.abs(np.prod(malla[:, None] - equi[None, :], axis=1)).max()

        def omega_norm(xs):
            return lambda t: float(np.abs(np.prod(t - xs)) / escala)

        w_eq = omega_norm(equi)
        curva_w = ax.plot(w_eq, x_range=[-1, 1, 0.002], color=AMBER, stroke_width=2.5)
        r_w = tex(r"|\omega(x)|", 0.55, AMBER).next_to(ax, LEFT, buff=0.1)
        r_n = nota("11 nodos, escala relativa a los equiespaciados", MUTED, 13).next_to(ax, DOWN, buff=0.1)
        self.cue("cerca de los extremos")
        self.play(Create(ax), FadeIn(r_w), FadeIn(r_n), Create(curva_w), run_time=1.2)
        picos = VGroup(*[Circle(radius=0.35, color=RED).move_to(ax.c2p(s * 0.95, 0.55)) for s in (-1, 1)])
        self.play(Create(picos), run_time=0.6)
        self.play(FadeOut(picos), run_time=0.3)

        self.cue("se concentran más")
        centro = np.array([ax.c2p(0, 0)[0], -3.35, 0])
        radio = 2.3
        semic = Arc(radius=radio, start_angle=0, angle=PI, color=FAINT, stroke_width=2).move_arc_center_to(centro)
        eje_n = Line(centro + LEFT * radio, centro + RIGHT * radio, color=GRID, stroke_width=1.5)
        puntos = VGroup(*[Dot(centro + RIGHT * radio * a, color=CYAN, radius=0.06) for a in equi])
        self.play(Create(eje_n), FadeIn(puntos), run_time=0.6)
        self.play(Create(semic), run_time=0.6)
        angulos = np.pi * np.arange(n) / (n - 1)
        en_arco = VGroup(*[Dot(centro + radio * np.array([np.cos(a), np.sin(a), 0]), color=MINT, radius=0.05) for a in angulos])
        proyecciones = VGroup(*[DashedLine(d.get_center(), [d.get_center()[0], centro[1], 0], color=MINT, dash_length=0.04,
                                           stroke_width=1.5) for d in en_arco])
        self.play(FadeIn(en_arco), Create(proyecciones), run_time=0.9)
        destino = [centro + RIGHT * radio * np.cos(a) for a in angulos]
        self.play(*[p.animate.move_to(q).set_color(MINT) for p, q in zip(puntos, destino[::-1])],
                  Transform(curva_w, ax.plot(omega_norm(cheb), x_range=[-1, 1, 0.002], color=MINT, stroke_width=2.5)),
                  run_time=1.6)
        rot_c = txt("Chebyshev-Lobatto", 18, MINT).next_to(semic, RIGHT, buff=0.25).shift(UP * 0.4)
        self.play(FadeIn(rot_c), run_time=0.4)

        self.cue("la oscilación disminuye")
        cab = VGroup(txt("máx. error", 18, MUTED), txt("equiesp.", 18, AMBER), txt("Chebyshev", 18, MINT))
        f11 = VGroup(txt("11 nodos", 20), tex("1.916", 0.6, AMBER), tex("0.1322", 0.6, MINT))
        f21 = VGroup(txt("21 nodos", 20), tex("59.82", 0.6, RED), tex("0.01774", 0.6, MINT))
        tabla = VGroup(cab, f11, f21)
        for fila in tabla:
            fila.arrange(RIGHT, buff=0.45)
        for fila in tabla[1:]:
            for k in range(3):
                fila[k].move_to([cab[k].get_center()[0], 0, 0])
        tabla.arrange(DOWN, buff=0.3).to_edge(RIGHT, buff=0.6).shift(UP * 0.4)
        for fila in tabla[1:]:
            for k in range(3):
                fila[k].set_x(cab[k].get_x())
        self.play(FadeIn(tabla[:2]), run_time=0.7)
        self.cue("veintiún nodos")
        self.play(FadeIn(tabla[2]), run_time=0.6)
        base = Line(LEFT * 1.3, RIGHT * 1.3, color=GRID).next_to(tabla, DOWN, buff=2.2)
        unidad = 0.45

        def barra(v, color, dx):
            h = (np.log10(v) + 2) * unidad
            return Rectangle(width=0.55, height=h, fill_color=color, fill_opacity=0.65, stroke_width=0).move_to(
                base.get_center() + RIGHT * dx, aligned_edge=DOWN)

        b_eq, b_ch = barra(59.82, RED, -0.6), barra(0.01774, MINT, 0.6)
        refs = VGroup(*[VGroup(DashedLine(base.get_left(), base.get_right(), color=FAINT, dash_length=0.05).shift(UP * (k + 2) * unidad),
                               tex(f"10^{{{k}}}", 0.4, MUTED).next_to(base.get_left() + UP * (k + 2) * unidad, LEFT, buff=0.08))
                        for k in (0, 2)])
        barras = VGroup(base, refs)
        log_r = nota("escala log · 21 nodos · factor ≈ 3 400", MUTED, 14).next_to(base, DOWN, buff=0.12)
        self.cue("menos de dos centésimas")
        self.play(Create(barras), GrowFromEdge(b_eq, DOWN), GrowFromEdge(b_ch, DOWN), FadeIn(log_r), run_time=1.2)
        self.cue("dónde tomamos los datos")
        self.play(Indicate(rot_c, color=MINT), run_time=0.8)
        self.cierre()


class E06Splines(V004):
    numero = 6

    def construct(self):
        self.add(titulo("splines cúbicos"))
        ax = plano_tabla(ancho=7.4, alto=4.4, colocar=lambda a: a.to_edge(LEFT, buff=0.6).shift(DOWN * 0.35))
        puntos = nodos(ax)
        self.add(ax, marcas(ax, range(7)), puntos)
        colores = [CYAN, VIOLET, CYAN, VIOLET, CYAN, VIOLET]
        tramos = VGroup(*[ax.plot(lambda t: float(S_NAK(t)), x_range=[k, k + 1], color=colores[k], stroke_width=4)
                          for k in range(6)])
        self.cue("un polinomio cúbico en cada tramo")
        self.play(LaggedStart(*[Create(t) for t in tramos], lag_ratio=0.3), run_time=2.2)
        self.cue("coincidan el valor")
        union = Circle(radius=0.35, color=AMBER).move_to(ax.c2p(3, Y[3]))
        conds = VGroup(tex(r"S_k(x_k)=S_{k+1}(x_k)", 0.5), tex(r"S_k'(x_k)=S_{k+1}'(x_k)", 0.5),
                       tex(r"S_k''(x_k)=S_{k+1}''(x_k)", 0.5)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        conds.move_to(UP * 1.7).align_to(RIGHT * 1.6, LEFT)
        self.play(Create(union), FadeIn(conds[0]), run_time=0.7)
        self.cue("la pendiente")
        tang = Line(ax.c2p(2.4, float(S_NAK(3)) - 0.6 * float(S_NAK(3, 1))), ax.c2p(3.6, float(S_NAK(3)) + 0.6 * float(S_NAK(3, 1))),
                    color=AMBER, stroke_width=2.5)
        self.play(Create(tang), FadeIn(conds[1]), run_time=0.6)
        self.cue("la curvatura")
        self.play(FadeIn(conds[2]), run_time=0.5)
        self.play(FadeOut(tang), FadeOut(union), run_time=0.3)
        self.cue("cambia la familia de funciones")
        familia = tarjeta("misma tabla, otra familia", MINT, 17).next_to(conds, DOWN, buff=0.35).align_to(conds, LEFT)
        self.play(FadeIn(familia), run_time=0.6)

        self.cue("qué condiciones imponemos en los extremos")
        self.play(FadeOut(familia), run_time=0.3)
        nak = VGroup(txt("not-a-knot", 20, CYAN), txt("dos primeros y dos últimos tramos:", 15, MUTED),
                     txt("una misma cúbica", 15, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        nak.next_to(conds, DOWN, buff=0.35).align_to(conds, LEFT)
        self.play(FadeIn(nak), tramos[0].animate.set_color(CYAN), tramos[1].animate.set_color(CYAN),
                  tramos[4].animate.set_color(CYAN), tramos[5].animate.set_color(CYAN), run_time=0.8)
        self.cue("curvatura nula en los extremos")
        natural = ax.plot(lambda t: float(S_NAT(t)), x_range=[0, 6], color=RED, stroke_width=2.5)
        nat = VGroup(txt("natural", 20, RED), tex(r"S''(0)=S''(6)=0", 0.45, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        nat.next_to(nak, DOWN, buff=0.25).align_to(conds, LEFT)
        self.play(Create(natural), FadeIn(nat), run_time=1.0)
        self.cue("cinco coma cero cuatro dos cinco")
        guia = DashedLine(ax.c2p(2.5, -1), ax.c2p(2.5, 15), color=MUTED, dash_length=0.06)
        lupa = VGroup(tex(r"x=2.5", 0.5, MUTED), tex(r"S_{\mathrm{nak}}\approx5.04252", 0.52, CYAN),
                      tex(r"S_{\mathrm{nat}}\approx5.04865", 0.52, RED), tex(r"\Delta\approx0.00613", 0.52, AMBER))
        lupa.arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(nat, DOWN, buff=0.35).align_to(conds, LEFT)
        self.play(Create(guia), FadeIn(lupa[:3]), run_time=0.9)
        self.cue("unas seis milésimas")
        comparacion = tex(r"\text{frente a spline vs. Lagrange: }0.00219", 0.42, MUTED).next_to(lupa, DOWN, buff=0.1).align_to(conds, LEFT)
        self.play(FadeIn(lupa[3]), FadeIn(comparacion), run_time=0.7)
        self.cue("también forma parte del modelo")
        self.play(Indicate(nat[0], color=RED), Indicate(nak[0], color=CYAN), run_time=0.9)
        self.cierre()


class E07DosReconstrucciones(V004):
    numero = 7

    def construct(self):
        self.add(titulo("dos reconstrucciones cercanas"))
        ax = plano_tabla(ancho=7.0, alto=4.6, colocar=lambda a: a.to_edge(LEFT, buff=0.6).shift(DOWN * 0.3))
        puntos = nodos(ax)
        lag = ax.plot(lambda t: float(P(t)), x_range=[0, 6], color=MINT, stroke_width=3)
        spl = ax.plot(lambda t: float(S_NAK(t)), x_range=[0, 6], color=CYAN, stroke_width=3)
        spl.set_stroke(opacity=0.9)
        ley = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.4, color=MINT, stroke_width=4), txt("Lagrange", 18, MINT)).arrange(RIGHT, buff=0.15),
                     VGroup(Line(ORIGIN, RIGHT * 0.4, color=CYAN, stroke_width=4), txt("spline not-a-knot", 18, CYAN)).arrange(RIGHT, buff=0.15))
        ley.arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(ax.c2p(0, 15), RIGHT, buff=0.3)
        self.cue("volvamos a la tabla")
        self.play(FadeIn(ax), FadeIn(marcas(ax, range(7))), FadeIn(puntos), Create(lag), Create(spl), FadeIn(ley), run_time=1.6)
        filas = VGroup(VGroup(tex("x", 0.55, MUTED), tex("P(x)", 0.55, MINT), tex(r"S_{\mathrm{nak}}(x)", 0.55, CYAN)),
                       VGroup(tex("2.5", 0.55), tex("5.040332", 0.55, MINT), tex("5.042522", 0.55, CYAN)),
                       VGroup(tex("4.5", 0.55), tex("10.268457", 0.55, MINT), tex("10.268638", 0.55, CYAN)))
        for fila in filas:
            for k, m in enumerate(fila):
                m.set_x([0, 1.6, 3.4][k])
        filas.arrange(DOWN, buff=0.3)
        for fila in filas:
            for k, m in enumerate(fila):
                m.set_x([0, 1.6, 3.4][k])
        filas.to_edge(RIGHT, buff=0.4).shift(UP * 1.0)
        self.cue("en dos coma cinco")
        g25 = DashedLine(ax.c2p(2.5, -1), ax.c2p(2.5, float(P(2.5))), color=AMBER, dash_length=0.06)
        self.play(Create(g25), FadeIn(filas[0]), FadeIn(filas[1]), run_time=0.9)
        self.cue("en cuatro coma cinco")
        g45 = DashedLine(ax.c2p(4.5, -1), ax.c2p(4.5, float(P(4.5))), color=AMBER, dash_length=0.06)
        self.play(Create(g45), FadeIn(filas[2]), run_time=0.8)

        zoom = ejes([0, 6, 1], [-20, 45, 20], x_length=3.8, y_length=1.9, axis_config={"include_numbers": False})
        zoom.next_to(filas, DOWN, buff=0.45)
        z_dif = zoom.plot(lambda t: 1e3 * float(S_NAK(t) - P(t)), x_range=[0, 6, 0.01], color=AMBER, stroke_width=2.5)
        z_pts = VGroup(*[Dot(zoom.c2p(a, 1e3 * float(S_NAK(a) - P(a))), color=AMBER, radius=0.05) for a in (2.5, 4.5)])
        z_rot = tex(r"(S_{\mathrm{nak}}-P)\times10^{3}", 0.45, MUTED).next_to(zoom, DOWN, buff=0.1)
        self.play(Create(zoom), Create(z_dif), FadeIn(z_pts), FadeIn(z_rot), run_time=1.0)
        self.cue("no es el error verdadero")
        sello = tarjeta("comparación entre modelos ≠ error verdadero", AMBER, 18).to_edge(DOWN, buff=0.25).shift(LEFT * 2.6)
        self.play(FadeIn(sello, shift=UP * 0.1), run_time=0.7)
        self.cue("no conocemos la función")
        desconocida = txt("función real: desconocida", 18, MUTED).next_to(ley, DOWN, buff=0.25).align_to(ley, LEFT)
        self.play(FadeIn(desconocida), run_time=0.5)
        self.cue("puede ser tranquilizadora")
        self.play(Indicate(sello, color=AMBER), run_time=0.9)
        self.cierre()


class E08Extrapolar(V004):
    numero = 8

    def construct(self):
        ax = plano_tabla(x_rango=(-1, 8.2), y_rango=(-2, 22), ancho=8.0, alto=5.0,
                         colocar=lambda a: a.to_edge(LEFT, buff=0.7).shift(DOWN * 0.3))
        datos = Rectangle(width=ax.c2p(6, 0)[0] - ax.c2p(0, 0)[0], height=ax.c2p(0, 21)[1] - ax.c2p(0, -1.6)[1],
                          stroke_width=0, fill_color=MINT, fill_opacity=0.07).move_to((ax.c2p(0, -1.6) + ax.c2p(6, 21)) / 2)
        puntos = nodos(ax)
        self.add(ax, datos, marcas(ax, [0, 2, 4, 6, 8]), puntos)
        curvas = VGroup(ax.plot(lambda t: float(P(t)), x_range=[-0.8, 7.6], color=MINT, stroke_width=3),
                        ax.plot(lambda t: float(S_NAK(t)), x_range=[-0.8, 7.6], color=CYAN, stroke_width=3),
                        ax.plot(lambda t: float(S_NAT(t)), x_range=[-0.8, 7.6], color=RED, stroke_width=3))
        nombres = VGroup(txt("Lagrange", 18, MINT), txt("not-a-knot", 18, CYAN), txt("natural", 18, RED))
        nombres.arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_corner(UR, buff=0.5).shift(DOWN * 0.6)
        self.cue("los puntos sujetan")
        tramo_int = VGroup(*[ax.plot(lambda t, s=s: float(s(t)), x_range=[0, 6], color=c, stroke_width=3)
                             for s, c in [(P, MINT), (S_NAK, CYAN), (S_NAT, RED)]])
        self.play(Create(tramo_int), FadeIn(nombres), run_time=1.4)
        self.cue("estamos extrapolando")
        rotulo = tarjeta("extrapolación — fuera del intervalo de datos", AMBER, 17).to_edge(UP, buff=0.3)
        self.play(FadeIn(rotulo), FadeOut(tramo_int), FadeIn(curvas), run_time=1.0)
        self.cue("en siete coma cinco")
        g = DashedLine(ax.c2p(7.5, -1.5), ax.c2p(7.5, 21.5), color=AMBER, dash_length=0.06)
        vals = VGroup(tex(r"x=7.5", 0.5, MUTED), tex(r"20.5696", 0.55, MINT), tex(r"20.2273", 0.55, CYAN),
                      tex(r"19.3221", 0.55, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        vals.next_to(nombres, DOWN, buff=0.45).align_to(nombres, LEFT)
        marcas_v = VGroup(*[Dot(ax.c2p(7.5, float(s(7.5))), color=c, radius=0.06) for s, c in [(P, MINT), (S_NAK, CYAN), (S_NAT, RED)]])
        self.play(Create(g), FadeIn(marcas_v), FadeIn(vals), run_time=1.0)
        self.cue("ya no son pequeñas")
        g2 = DashedLine(ax.c2p(-0.5, -1.5), ax.c2p(-0.5, 6), color=AMBER, dash_length=0.06)
        vals2 = VGroup(tex(r"x=-0.5", 0.5, MUTED), tex(r"0.5571", 0.55, MINT), tex(r"0.2291", 0.55, CYAN),
                       tex(r"-0.3544", 0.55, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        vals2.next_to(vals, DOWN, buff=0.35).align_to(nombres, LEFT)
        self.play(Create(g2), FadeIn(vals2), run_time=0.9)
        self.cue("depende mucho más de las hipótesis")
        self.play(Indicate(rotulo, color=AMBER), run_time=0.9)
        self.cierre()


class E09InterpolarNoEsAjustar(V004):
    numero = 9

    def construct(self):
        self.add(titulo("interpolar no es ajustar"))
        rng = np.random.default_rng(4)
        xs = np.arange(8.0)
        ys = 1.0 + 0.55 * xs + rng.normal(0, 0.18, 8)
        ys[5] += 1.3
        izq = ejes([-0.3, 7.5, 1], [0, 7, 1], x_length=5.6, y_length=3.8, axis_config={"include_numbers": False})
        der = izq.copy()
        izq.to_edge(LEFT, buff=0.5).shift(DOWN * 0.4)
        der.to_edge(RIGHT, buff=0.5).shift(DOWN * 0.4)
        sep = DashedLine(UP * 2.4, DOWN * 3.2, color=FAINT)
        cab = VGroup(txt("interpolación", 22, VIOLET).next_to(izq, UP, buff=0.2), txt("mínimos cuadrados", 22, MINT).next_to(der, UP, buff=0.2))
        pi = VGroup(*[Dot(izq.c2p(a, b), color=AMBER if k != 5 else RED, radius=0.07) for k, (a, b) in enumerate(zip(xs, ys))])
        pd = VGroup(*[Dot(der.c2p(a, b), color=AMBER if k != 5 else RED, radius=0.07) for k, (a, b) in enumerate(zip(xs, ys))])
        sint = nota("mediciones sintéticas; el punto rojo es un atípico controlado", MUTED, 14).to_edge(DOWN, buff=0.25)
        self.cue("contienen ruido")
        self.play(Create(izq), Create(der), Create(sep), FadeIn(pi), FadeIn(pd), FadeIn(sint), run_time=1.2)
        self.cue("no queramos una curva")
        q = BarycentricInterpolator(xs, ys)
        interp = izq.plot(lambda t: float(np.clip(q(t), 0, 7)), x_range=[0, 7, 0.01], color=VIOLET, stroke_width=3)
        self.play(FadeIn(cab[0]), Create(interp), run_time=1.4)
        self.cue("representar la tendencia general")
        b1, b0 = np.polyfit(xs, ys, 1)
        recta = der.plot(lambda t: b0 + b1 * t, x_range=[-0.2, 7.3], color=MINT, stroke_width=3)
        self.play(FadeIn(cab[1]), Create(recta), run_time=1.0)
        self.cue("la suma de los cuadrados")
        residuos = VGroup(*[Line(der.c2p(a, b), der.c2p(a, b0 + b1 * a), color=RED if k == 5 else MUTED, stroke_width=2)
                            for k, (a, b) in enumerate(zip(xs, ys))])
        crit = tex(r"\min_{\beta_0,\beta_1}\ \sum_i r_i^2", 0.6, MINT).next_to(cab[1], DOWN, buff=0.15)
        self.play(Create(residuos), FadeIn(crit), run_time=1.0)
        self.cue("reproduce los datos conocidos")
        self.play(Indicate(pi, color=VIOLET), run_time=0.8)
        self.cue("Laboratorio uno")
        lab = tarjeta("Laboratorio 1: calibración lineal con dispersión", CYAN, 16).next_to(sint, UP, buff=0.15)
        self.play(FadeIn(lab), run_time=0.6)
        self.cierre()


class E10UnaHipotesis(V004):
    numero = 10

    def construct(self):
        self.add(titulo("una curva es una hipótesis"))
        pequenos = []
        for nombre, color, dibujo in [("nodos", AMBER, "puntos"), ("polinomio global", MINT, "P"),
                                      ("spline por tramos", CYAN, "S"), ("recta ajustada", VIOLET, "L")]:
            ax = ejes([-0.3, 6.6, 1], [-1, 16, 4], x_length=2.6, y_length=1.8, axis_config={"include_numbers": False})
            g = VGroup(ax)
            if dibujo == "puntos":
                g.add(VGroup(*[Dot(ax.c2p(a, b), color=color, radius=0.05) for a, b in zip(X, Y)]))
            elif dibujo == "P":
                g.add(ax.plot(lambda t: float(P(t)), x_range=[0, 6], color=color, stroke_width=3))
            elif dibujo == "S":
                g.add(ax.plot(lambda t: float(S_NAK(t)), x_range=[0, 6], color=color, stroke_width=3))
            else:
                b1, b0 = np.polyfit(X, Y, 1)
                g.add(ax.plot(lambda t: b0 + b1 * t, x_range=[0, 6], color=color, stroke_width=3))
                g.add(VGroup(*[Dot(ax.c2p(a, b), color=MUTED, radius=0.035) for a, b in zip(X, Y)]))
            g.add(txt(nombre, 18, color).next_to(ax, DOWN, buff=0.15))
            pequenos.append(g)
        rejilla = VGroup(*pequenos).arrange(RIGHT, buff=0.45).shift(UP * 0.5)
        self.cue("cada reconstrucción lleva supuestos")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.1) for p in pequenos[:1]], lag_ratio=0.3), run_time=0.6)
        self.cue("Lagrange, Chebyshev y los splines")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.1) for p in pequenos[1:3]], lag_ratio=0.3), run_time=1.0)
        self.cue("el ajuste responde a otra pregunta")
        self.play(FadeIn(pequenos[3], shift=UP * 0.1), run_time=0.6)
        self.cue("qué hace entre ellos")
        preguntas = VGroup(txt("¿qué hace entre los puntos?", 22, WHITE), txt("¿qué condiciones en los extremos?", 22, WHITE),
                           txt("¿qué evidencia respalda su forma?", 22, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        preguntas.next_to(rejilla, DOWN, buff=0.5)
        self.play(FadeIn(preguntas[0]), run_time=0.5)
        self.cue("qué condiciones impusiste")
        self.play(FadeIn(preguntas[1]), run_time=0.5)
        self.cue("qué evidencia respalda")
        self.play(FadeIn(preguntas[2]), run_time=0.5)
        sim = nota("explorar: simulador_interpolacion.html", MUTED, 15).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(sim), run_time=0.5)
        self.cierre()
