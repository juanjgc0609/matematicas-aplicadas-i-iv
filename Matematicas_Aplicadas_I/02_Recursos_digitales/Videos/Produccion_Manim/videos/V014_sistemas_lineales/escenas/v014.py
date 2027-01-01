"""V014 — Cuando una solución no merece confianza. Ocho escenas.

Guion canónico: ``Guiones/V014_SISTEMAS_LINEALES`` (Matemáticas Aplicadas III).
Ejemplo del Cuaderno 1, matriz de Hilbert de orden 12 y simulador de
condicionamiento; todos los valores se recalculan aquí.
"""

from __future__ import annotations

import numpy as np
import scipy.linalg as sl
from manim import *

from estudio.estilo import AMBER, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

A3 = np.array([[0, 2, 1], [1, 1, 0], [2, 0, 1.0]])
X3 = np.array([1, 2, -1.0])
B3 = A3 @ X3
P3, L3, U3 = sl.lu(A3)
Y3 = np.linalg.solve(L3, P3.T @ B3)
assert np.allclose(B3, [3, 3, 1]) and np.allclose(Y3, [1, 3, 1])

A1 = np.array([[1, -2, -2], [3, -6, -6.0]])
RES_FUERA = np.linalg.norm(A1 @ np.linalg.lstsq(A1, [1, 0], rcond=None)[0] - [1, 0])
assert abs(RES_FUERA - 0.9487) < 1e-4

H12 = sl.hilbert(12)
XT = np.ones(12)
BH = H12 @ XT
XH = np.linalg.solve(H12, BH)
RES_H = np.linalg.norm(H12 @ XH - BH) / np.linalg.norm(BH)
ERR_H = np.linalg.norm(XH - XT) / np.linalg.norm(XT)
KAPPA_H = 1.7132e16  # valor exacto (50 dígitos); en doble precisión np.linalg.cond da ~1.6e16
RANGO_NUM = np.linalg.matrix_rank(H12)
assert abs(ERR_H - 0.129) < 0.005 and RANGO_NUM == 11


def sim(eps, delta=0.02):
    A = np.array([[1, 1], [1, 1 + eps]])
    return np.linalg.solve(A, [2, 2 + delta]), np.linalg.cond(A)


assert np.allclose(sim(0.1)[0], [1.8, 0.2]) and np.allclose(sim(0.01)[0], [0, 2])


def mat(M, fmt="{:g}", scale=0.62, color=WHITE):
    filas = r"\\".join(" & ".join(fmt.format(0.0 if abs(x) < 1e-12 else x) for x in fila) for fila in M)
    return tex(r"\begin{pmatrix}" + filas + r"\end{pmatrix}", scale, color)


def vec(v, fmt="{:g}", scale=0.62, color=WHITE):
    return mat(np.array(v, dtype=float).reshape(-1, 1), fmt, scale, color)


def canales():
    """Tres señales ocultas que se mezclan en tres lecturas (esquema sin escala)."""
    entradas = VGroup(*[VGroup(RoundedRectangle(width=1.1, height=0.75, corner_radius=0.12, stroke_color=c, fill_color=PANEL,
                                                fill_opacity=0.9), tex(f"x_{i + 1}", 0.75, c))
                        for i, c in enumerate([CYAN, VIOLET, MINT])]).arrange(DOWN, buff=0.45).shift(LEFT * 4)
    for g in entradas:
        g[1].move_to(g[0])
    salidas = VGroup(*[VGroup(RoundedRectangle(width=1.1, height=0.75, corner_radius=0.12, stroke_color=AMBER, fill_color=PANEL,
                                               fill_opacity=0.9), tex(f"b_{i + 1}", 0.75, AMBER))
                       for i in range(3)]).arrange(DOWN, buff=0.45).shift(RIGHT * 1.2)
    for g in salidas:
        g[1].move_to(g[0])
    caja = VGroup(RoundedRectangle(width=1.5, height=3.2, corner_radius=0.16, stroke_color=GRID, fill_color=FAINT, fill_opacity=0.6),
                  tex("A", 1.1)).move_to(LEFT * 1.4)
    caja[1].move_to(caja[0])
    lineas = VGroup()
    for e in entradas:
        for s in salidas:
            lineas.add(Line(e.get_right(), caja[0].get_left(), stroke_width=1.2, color=e[0].get_stroke_color()).set_opacity(0.5))
    for s in salidas:
        lineas.add(Arrow(caja[0].get_right(), s.get_left(), buff=0.05, stroke_width=2, color=AMBER, max_tip_length_to_length_ratio=0.12))
    return entradas, caja, salidas, lineas


class E01RespuestaPerfecta(Narrada):
    episodio, numero = "V014", 1

    def construct(self):
        self.add(titulo("La respuesta parece perfecta"))
        entradas, caja, salidas, lineas = canales()
        ocultas = VGroup(*[tex("?", 0.9, MUTED).move_to(e) for e in entradas])
        for e in entradas:
            e[1].set_opacity(0)
        aviso = nota("Ilustración esquemática sin escala: no son sensores ni unidades reales", size=14).to_edge(DOWN, buff=0.2)
        self.cue("Tres sensores reciben")
        self.play(FadeIn(entradas), FadeIn(ocultas), run_time=1.0)
        self.play(FadeIn(caja), Create(lineas), run_time=1.4)
        self.cue("solo observamos tres lecturas")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in salidas], lag_ratio=0.25), FadeIn(aviso), run_time=1.2)
        self.cue("La computadora entrega tres números")
        sol = VGroup(*[tex(rf"\hat x_{i + 1}", 0.7, c) for i, c in enumerate([CYAN, VIOLET, MINT])])
        for s, e in zip(sol, entradas):
            s.next_to(e, LEFT, buff=0.25)
        self.play(LaggedStart(*[Write(s) for s in sol], lag_ratio=0.2), run_time=1.2)
        self.cue("El residuo es diminuto")
        marco = Rectangle(width=3.0, height=0.34, stroke_color=GRID).move_to(RIGHT * 4.6 + UP * 0.2)
        barra = Rectangle(width=2.9, height=0.26, stroke_width=0, fill_color=RED, fill_opacity=0.9).align_to(marco, LEFT).shift(RIGHT * 0.05)
        barra.set_y(marco.get_y())
        rot = txt("residuo", 18, MUTED).next_to(marco, UP, buff=0.15)
        self.play(FadeIn(marco), FadeIn(barra), FadeIn(rot), run_time=0.6)
        self.play(barra.animate.stretch_to_fit_width(0.03, about_edge=LEFT).set_fill(MINT), run_time=1.6)
        casi = tex(r"\approx 0", 0.8, MINT).next_to(marco, DOWN, buff=0.2)
        self.play(FadeIn(casi), run_time=0.5)
        self.cue("Pero hay una pregunta más incómoda")
        preg = txt("¿Recuperamos las señales originales?", 24, AMBER).move_to(DOWN * 2.45)
        self.play(Write(preg), run_time=1.4)
        self.cue("Una solución puede reproducir los datos")
        self.play(Indicate(ocultas, color=AMBER), run_time=1.2)
        self.cierre()


class E02ProblemaInverso(Narrada):
    episodio, numero = "V014", 2

    def construct(self):
        self.add(titulo("Del sistema directo al problema inverso"))
        x = VGroup(panel(1.5, 1.0, CYAN), tex("x", 1.0, CYAN)).move_to(LEFT * 4.2 + UP * 0.8)
        a = VGroup(panel(1.5, 1.0, GRID), tex("A", 1.0)).move_to(UP * 0.8)
        b = VGroup(panel(1.5, 1.0, AMBER), tex("b", 1.0, AMBER)).move_to(RIGHT * 4.2 + UP * 0.8)
        for g in (x, a, b):
            g[1].move_to(g[0])
        f1 = Arrow(x.get_right(), a.get_left(), buff=0.1, color=MUTED)
        f2 = Arrow(a.get_right(), b.get_left(), buff=0.1, color=MUTED)
        self.cue("En el sentido directo")
        self.play(FadeIn(x), run_time=0.6)
        self.play(GrowArrow(f1), FadeIn(a), run_time=0.9)
        self.play(GrowArrow(f2), FadeIn(b), run_time=0.9)
        self.cue("A por equis igual a be")
        ec = tex("Ax = b", 1.2).shift(DOWN * 0.9)
        self.play(Write(ec), run_time=1.0)
        self.cue("La matriz describe cómo se mezclan")
        rx = txt("lo que queremos conocer", 17, CYAN).next_to(x, DOWN, buff=0.2)
        rb = txt("observaciones", 17, AMBER).next_to(b, DOWN, buff=0.2)
        ra = txt("modelo", 17, MUTED).next_to(a, DOWN, buff=0.2)
        self.play(FadeIn(ra), run_time=0.5)
        self.play(FadeIn(rx), run_time=0.5)
        self.cue("el vector be reúne las observaciones")
        self.play(FadeIn(rb), run_time=0.5)
        self.cue("El problema inverso recorre el camino al revés")
        g1 = Arrow(b.get_left(), a.get_right(), buff=0.1, color=AMBER).shift(UP * 0.75)
        g2 = Arrow(a.get_left(), x.get_right(), buff=0.1, color=AMBER).shift(UP * 0.75)
        self.play(GrowArrow(g1), run_time=0.8)
        self.play(GrowArrow(g2), Circumscribe(x[0], color=AMBER, buff=0.05), run_time=0.9)
        self.cue("La dificultad no está solamente")
        self.play(ec.animate.shift(UP * 0.3).scale(0.8), run_time=0.6)
        preguntas = VGroup(*[VGroup(panel(3.6, 0.9, c), txt(s, 21, c)) for s, c in
                             [("¿existe?", CYAN), ("¿es única?", VIOLET), ("¿es estable frente a los datos?", AMBER)]])
        preguntas.arrange(RIGHT, buff=0.35).shift(DOWN * 2.3)
        for p in preguntas:
            p[1].move_to(p[0])
        self.cue("si existe una solución")
        self.play(FadeIn(preguntas[0], shift=UP * 0.2), run_time=0.6)
        self.cue("si es única")
        self.play(FadeIn(preguntas[1], shift=UP * 0.2), run_time=0.6)
        self.cue("de manera estable")
        self.play(FadeIn(preguntas[2], shift=UP * 0.2), run_time=0.6)
        self.cue("Son tres preguntas diferentes")
        self.play(LaggedStart(*[Circumscribe(p[0], color=p[1].get_color(), buff=0.05) for p in preguntas], lag_ratio=0.3), run_time=1.5)
        self.cierre()


class E03Pivote(Narrada):
    episodio, numero = "V014", 3

    def construct(self):
        self.add(titulo("Un pivote que obliga a cambiar de fila"))
        rotulo = nota("Ejemplo numérico del Cuaderno 1; no es la matriz del esquema de sensores", size=15).to_edge(DOWN, buff=0.3)
        self.cue("Dejemos por un momento")
        self.play(FadeIn(rotulo), run_time=0.6)
        self.cue("La matriz tiene tres filas")
        filas = [VGroup(*[tex(f"{int(v)}", 0.8) for v in fila]).arrange(RIGHT, buff=0.55) for fila in A3]
        cuerpo = VGroup(*filas).arrange(DOWN, buff=0.35)
        for k in range(3):
            for f in filas:
                f[k].set_x(filas[0][k].get_x())
        pl = tex(r"\left(\vphantom{\begin{matrix}1\\1\\1\end{matrix}}\right.", 1.3).next_to(cuerpo, LEFT, buff=0.1)
        pr = tex(r"\left.\vphantom{\begin{matrix}1\\1\\1\end{matrix}}\right)", 1.3).next_to(cuerpo, RIGHT, buff=0.1)
        Am = VGroup(pl, cuerpo, pr).move_to(LEFT * 3.2 + UP * 0.4)
        nombre = tex("A =", 0.9).next_to(Am, LEFT, buff=0.2)
        self.play(FadeIn(nombre), FadeIn(Am), run_time=1.0)
        self.cue("su primera entrada es cero")
        circ = Circle(radius=0.32, color=RED).move_to(filas[0][0])
        self.play(Create(circ), run_time=0.6)
        self.cue("Si empezáramos la eliminación")
        div = txt("dividir por 0", 20, RED).next_to(Am, UP, buff=0.3)
        self.play(FadeIn(div), run_time=0.6)
        self.cue("Al intercambiar filas")
        p0, p1, p2 = (f.get_center().copy() for f in filas)
        self.play(FadeOut(circ), FadeOut(div), run_time=0.3)
        nombre2 = tex(r"P^{\mathsf T}\!A =", 0.9).next_to(Am, LEFT, buff=0.2)
        self.play(filas[2].animate.move_to(p0), filas[0].animate.move_to(p1), filas[1].animate.move_to(p2),
                  ReplacementTransform(nombre, nombre2), run_time=1.2)
        piv = Circle(radius=0.32, color=MINT).move_to(filas[2][0])
        self.play(Create(piv), run_time=0.5)
        self.cue("La factorización P, L, U")
        self.play(FadeOut(piv), run_time=0.2)
        fact = VGroup(tex("A = P\\,L\\,U", 0.85),
                      VGroup(mat(P3, "{:.0f}", 0.55, VIOLET), mat(L3, "{:g}", 0.55, CYAN), mat(U3, "{:g}", 0.55, AMBER)).arrange(RIGHT, buff=0.2)
                      ).arrange(DOWN, buff=0.3).move_to(RIGHT * 2.9 + UP * 1.2)
        etq = VGroup(*[txt(s, 14, c) for s, c in [("permutación", VIOLET), ("triangular inferior", CYAN), ("triangular superior", AMBER)]])
        for e, m in zip(etq, fact[1]):
            e.next_to(m, DOWN, buff=0.12)
        self.play(Write(fact[0]), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(m) for m in fact[1]], lag_ratio=0.3), FadeIn(etq), run_time=1.5)
        self.cue("primero resolvemos hacia adelante")
        pasos = VGroup(tex(r"L\,y = P^{\mathsf T} b = (1,\,3,\,3)^{\mathsf T}", 0.7, CYAN),
                       tex(r"y = (1,\,3,\,1)^{\mathsf T}", 0.7, CYAN)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(RIGHT * 2.9 + DOWN * 1.1)
        self.play(Write(pasos[0]), run_time=1.0)
        self.play(Write(pasos[1]), run_time=0.8)
        self.cue("después hacia atrás")
        paso2 = tex(r"U\,x = y \;\Rightarrow\; x = (1,\,2,\,-1)^{\mathsf T}", 0.7, AMBER).next_to(pasos, DOWN, buff=0.25, aligned_edge=LEFT)
        self.play(Write(paso2), run_time=1.0)
        self.cue("el vector original es uno, dos y menos uno")
        verif = tex(r"b = A x = (3,\,3,\,1)^{\mathsf T}", 0.75, MINT).next_to(Am, DOWN, buff=0.5)
        self.play(Write(verif), run_time=1.0)
        self.cue("No necesitamos calcular la inversa")
        sin = tex(r"A^{-1}", 0.9, MUTED).next_to(verif, DOWN, buff=0.4)
        tacha = Line(sin.get_corner(DL), sin.get_corner(UR), color=RED, stroke_width=4)
        self.play(FadeIn(sin), run_time=0.4)
        self.play(Create(tacha), run_time=0.5)
        self.cierre()


class E04Rango(Narrada):
    episodio, numero = "V014", 4

    def construct(self):
        self.add(titulo("¿Hay solución, una sola o muchas?"))
        izq = VGroup(txt("A del Cuaderno 1", 18, MUTED), mat(A3, "{:.0f}", 0.6),
                     tex(r"\operatorname{rango}A = 3", 0.75, MINT), tex(r"C(A) = \mathbb{R}^3", 0.75, MINT)).arrange(DOWN, buff=0.3)
        izq.move_to(LEFT * 4.4 + DOWN * 0.2)
        ax = NumberPlane(x_range=[-1.5, 3.5, 1], y_range=[-1, 7, 1], x_length=4.2, y_length=4.6,
                         background_line_style={"stroke_color": FAINT, "stroke_width": 1},
                         axis_config={"stroke_color": GRID}).move_to(RIGHT * 0.4 + DOWN * 0.3)
        recta = ax.plot(lambda t: 3 * t, x_range=[-0.33, 2.33], color=CYAN, stroke_width=4)
        a1 = VGroup(mat(A1, "{:.0f}", 0.55), tex(r"\operatorname{rango}A_1 = 1", 0.65, CYAN),
                    tex(r"\dim N(A_1) = 2", 0.65, VIOLET)).arrange(DOWN, buff=0.25).move_to(RIGHT * 5.0 + UP * 0.2)
        self.cue("El número de ecuaciones y el número de incógnitas")
        self.play(FadeIn(izq), run_time=1.2)
        self.cue("Lo decisivo es la relación entre las columnas")
        self.play(Create(ax), run_time=1.0)
        self.play(FadeIn(a1[0]), run_time=0.6)
        self.cue("El rango cuenta cuántas direcciones")
        rc = tex(r"C(A_1)=\operatorname{gen}\{(1,3)\}", 0.55, CYAN).next_to(ax.c2p(1.2, 3.6), RIGHT, buff=0.25)
        self.play(Create(recta), FadeIn(a1[1]), FadeIn(rc), run_time=1.2)
        self.cue("Si faltan direcciones")
        self.play(FadeIn(a1[2]), run_time=0.6)
        self.cue("distintas entradas pueden producir la misma salida")
        pd = Dot(ax.c2p(2, 6), color=MINT, radius=0.09)
        ld = tex(r"b=(2,6)=A_1(2,0,0)", 0.55, MINT).next_to(pd, LEFT, buff=0.15)
        self.play(FadeIn(pd), Write(ld), run_time=1.0)
        self.cue("o puede que una salida ni siquiera pertenezca")
        pf = Dot(ax.c2p(1, 0), color=RED, radius=0.09)
        lf = tex(r"b=(1,0)", 0.55, RED).next_to(pf, DOWN, buff=0.15)
        proy = np.array([1, 3]) * (1 / 10)
        pie = Dot(ax.c2p(*proy), color=AMBER, radius=0.06)
        seg = DashedLine(ax.c2p(1, 0), ax.c2p(*proy), color=AMBER)
        lr = tex(rf"\min\|A_1x-b\|_2 \approx {RES_FUERA:.4f}", 0.55, AMBER).next_to(ax, DOWN, buff=0.2)
        self.play(FadeIn(pf), Write(lf), run_time=0.8)
        self.play(Create(seg), FadeIn(pie), Write(lr), run_time=1.2)
        self.cue("Por eso la forma escalonada y los pivotes")
        self.play(Indicate(a1[1], color=CYAN), Indicate(izq[2], color=MINT), run_time=1.4)
        self.cierre()


class E05Hilbert(Narrada):
    episodio, numero = "V014", 5

    def construct(self):
        self.add(titulo("Hilbert: otro sistema, otra pregunta"))
        cap = nota("Caso numérico deliberadamente mal condicionado: Hilbert 12", AMBER, 17).next_to(titulo("x"), DOWN, buff=0.25)
        self.cue("Ahora cambiamos de ejemplo")
        self.play(FadeIn(cap), run_time=0.6)
        self.cue("construimos deliberadamente una matriz de Hilbert")
        lado = 0.26
        celdas = VGroup()
        for i in range(12):
            for j in range(12):
                v = np.log10(H12[i, j])
                c = interpolate_color(ManimColor(CYAN), ManimColor(FAINT), (-v) / np.log10(23))
                celdas.add(Square(lado, stroke_width=0.4, stroke_color=BLACK, fill_color=c, fill_opacity=1).move_to(
                    np.array([(j - 5.5) * lado, (5.5 - i) * lado, 0])))
        celdas.move_to(LEFT * 4.3 + DOWN * 0.5)
        form = tex(r"H_{ij} = \frac{1}{i+j-1}", 0.7).next_to(celdas, UP, buff=0.25)
        self.play(LaggedStart(*[FadeIn(c) for c in celdas], lag_ratio=0.004), Write(form), run_time=1.8)
        self.cue("Generamos las observaciones")
        gen = tex(r"x_{\text{true}} = (1,\dots,1),\quad b = H_{12}\,x_{\text{true}}", 0.62).move_to(RIGHT * 2.2 + UP * 2.0)
        self.play(Write(gen), run_time=1.2)
        self.cue("La computadora devuelve un residuo relativo")
        r1 = VGroup(txt("residuo relativo", 18, MUTED), tex(r"\approx 1.15\times 10^{-16}", 0.8, MINT)).arrange(RIGHT, buff=0.3)
        r1.move_to(RIGHT * 2.2 + UP * 1.1)
        self.play(FadeIn(r1), run_time=0.8)
        self.cue("Sin embargo, la solución calculada se aparta")
        ax = Axes(x_range=[0, 13, 1], y_range=[0.6, 1.4, 0.2], x_length=6.0, y_length=2.1,
                  axis_config={"color": GRID, "stroke_width": 2}, tips=False,
                  y_axis_config={"include_numbers": True, "font_size": 16, "decimal_number_config": {"num_decimal_places": 1}}).move_to(RIGHT * 2.3 + DOWN * 1.75)
        ref = DashedLine(ax.c2p(0.5, 1), ax.c2p(12.5, 1), color=MUTED)
        puntos = VGroup(*[Dot(ax.c2p(k + 1, XH[k]), color=AMBER, radius=0.06) for k in range(12)])
        tallos = VGroup(*[Line(ax.c2p(k + 1, 1), ax.c2p(k + 1, XH[k]), color=AMBER, stroke_width=2) for k in range(12)])
        ley = VGroup(txt("solución calculada", 15, AMBER), txt("valor verdadero 1", 15, MUTED)).arrange(RIGHT, buff=0.5).next_to(ax, DOWN, buff=0.15)
        self.play(Create(ax), Create(ref), run_time=0.8)
        self.play(LaggedStart(*[AnimationGroup(Create(t), FadeIn(p)) for t, p in zip(tallos, puntos)], lag_ratio=0.08), FadeIn(ley), run_time=1.6)
        r2 = VGroup(txt("error relativo", 18, MUTED), tex(rf"\approx {ERR_H:.3f}\;(\approx 13\,\%)", 0.8, RED)).arrange(RIGHT, buff=0.3)
        r2.next_to(r1, DOWN, buff=0.25, aligned_edge=LEFT)
        self.play(FadeIn(r2), run_time=0.8)
        self.cue("No es una contradicción")
        d1 = txt("residuo: ¿satisface las ecuaciones?", 17, MINT)
        d2 = txt("error: ¿se parece a la solución verdadera?", 17, RED)
        defs = VGroup(d1, d2).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(celdas, DOWN, buff=0.35).align_to(celdas, LEFT)
        self.play(FadeIn(d1), run_time=0.6)
        self.cue("El error hacia delante mide")
        self.play(FadeIn(d2), run_time=0.6)
        self.cue("Cuando la matriz está muy mal condicionada")
        k = tex(r"\kappa_2(H_{12}) \approx 1.71\times 10^{16}", 0.75, AMBER).next_to(r2, DOWN, buff=0.25, aligned_edge=LEFT)
        self.play(Write(k), run_time=1.0)
        nd = nota("Resultados en doble precisión; número de condición exacto, calculado con 50 dígitos", size=13).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(nd), run_time=0.5)
        self.cierre()


class E06Condicion(Narrada):
    episodio, numero = "V014", 6

    def construct(self):
        self.add(titulo("Qué significa estar mal condicionado"))
        cota = tex(r"\frac{\|\Delta x\|}{\|x\|} \;\le\; \kappa_2(A)\,\frac{\|\Delta b\|}{\|b\|}", 0.85).move_to(UP * 2.3)
        self.cue("El número de condición resume")
        self.play(Write(cota), run_time=1.4)
        self.cue("No es el error de esta ejecución")
        peor = txt("cota de peor caso", 18, AMBER).next_to(cota, RIGHT, buff=0.4)
        self.play(FadeIn(peor), run_time=0.6)
        plano = NumberPlane(x_range=[-0.25, 1.5, 0.5], y_range=[-0.25, 1.75, 0.5], x_length=3.5, y_length=4.0,
                            background_line_style={"stroke_color": FAINT, "stroke_width": 1},
                            axis_config={"stroke_color": GRID}).move_to(LEFT * 4.3 + DOWN * 0.6)
        eps = ValueTracker(0.6)
        c1 = Arrow(plano.c2p(0, 0), plano.c2p(1, 1), buff=0, color=CYAN, stroke_width=4)
        c2 = always_redraw(lambda: Arrow(plano.c2p(0, 0), plano.c2p(1, 1 + eps.get_value()), buff=0, color=VIOLET, stroke_width=4))
        sistema = tex(r"A=\begin{pmatrix}1&1\\1&1+\varepsilon\end{pmatrix},\;\; b=\begin{pmatrix}2\\2+\delta\end{pmatrix}", 0.62).move_to(RIGHT * 1.2 + UP * 1.0)
        lec = always_redraw(lambda: tex(rf"\varepsilon = {eps.get_value():.2f}", 0.65, VIOLET).next_to(plano, DOWN, buff=0.2))
        self.cue("En el simulador puedes acercar dos columnas")
        self.play(Create(plano), GrowArrow(c1), FadeIn(c2), Write(sistema), FadeIn(lec), run_time=1.6)
        self.cue("Cuando eso ocurre")
        self.play(eps.animate.set_value(0.1), run_time=2.0)
        self.cue("Una pequeña variación en los datos")
        filas = VGroup(
            VGroup(tex(r"\varepsilon", 0.6), tex(r"\delta", 0.6), tex("x", 0.6), tex(r"\kappa_2(A)", 0.6)),
            VGroup(tex("0.1", 0.6), tex("0", 0.6), tex("(2,\\,0)", 0.6), tex(f"{sim(0.1)[1]:.2f}", 0.6)),
            VGroup(tex("0.1", 0.6), tex("0.02", 0.6), tex("(1.8,\\,0.2)", 0.6, AMBER), tex(f"{sim(0.1)[1]:.2f}", 0.6)),
            VGroup(tex("0.01", 0.6), tex("0.02", 0.6), tex("(0,\\,2)", 0.6, RED), tex(f"{sim(0.01)[1]:.1f}", 0.6, RED)))
        xs = [-0.3, 0.9, 2.5, 4.4]
        for f in filas:
            for k, m in enumerate(f):
                m.set_x(xs[k] + 0.5)
        filas.arrange(DOWN, buff=0.3)
        for f in filas:
            for k, m in enumerate(f):
                m.set_x(xs[k] + 0.5)
        filas.move_to(RIGHT * 2.3 + DOWN * 1.0)
        self.play(FadeIn(filas[0]), FadeIn(filas[1]), run_time=0.8)
        self.play(FadeIn(filas[2]), run_time=0.8)
        self.play(eps.animate.set_value(0.01), FadeIn(filas[3]), run_time=1.6)
        self.cue("El método numérico importa")
        msg = txt("Una factorización estable no crea la información que falta", 19, AMBER).to_edge(DOWN, buff=0.3).shift(RIGHT * 1.8)
        self.play(FadeIn(msg), run_time=0.8)
        self.cierre()


class E07TresDiagnosticos(Narrada):
    episodio, numero = "V014", 7

    def construct(self):
        self.add(titulo("Tres diagnósticos, tres preguntas"))
        datos = [("rango", "¿hay información suficiente?", CYAN,
                  [r"\text{exacto: } 12", r"\texttt{matrix\_rank}: 11"]),
                 ("residuo", "¿reproduce las ecuaciones?", MINT, [r"\approx 1.15\times 10^{-16}"]),
                 ("condición", "¿cuánto cambia con los datos?", AMBER, [r"\kappa_2 \approx 1.71\times 10^{16}"])]
        paneles = VGroup()
        for nom, preg, c, fs in datos:
            p = panel(4.0, 3.6, c)
            cab = txt(nom, 26, c)
            q = txt(preg, 16, MUTED)
            vals = VGroup(*[tex(f, 0.62) for f in fs]).arrange(DOWN, buff=0.2)
            VGroup(cab, q, vals).arrange(DOWN, buff=0.35).move_to(p)
            paneles.add(VGroup(p, cab, q, vals))
        paneles.arrange(RIGHT, buff=0.3).shift(DOWN * 0.2)
        sub = nota("Los tres paneles, para la misma matriz de Hilbert de orden 12", size=15).next_to(paneles, UP, buff=0.25)
        self.play(FadeIn(sub), run_time=0.5)
        for (nom, *_), g, frase in zip(datos, paneles, ["El rango pregunta", "El residuo pregunta", "El condicionamiento pregunta"]):
            self.cue(frase)
            self.play(FadeIn(g[0]), Write(g[1]), run_time=0.6)
            self.play(FadeIn(g[2]), FadeIn(g[3]), run_time=0.8)
        tol = nota("El rango numérico depende de la tolerancia; la matriz de Hilbert es definida positiva", size=14).next_to(paneles, DOWN, buff=0.25)
        self.play(FadeIn(tol), run_time=0.5)
        self.cue("Ninguno sustituye a los otros")
        self.play(LaggedStart(*[Circumscribe(g[0], color=g[1].get_color(), buff=0.05) for g in paneles], lag_ratio=0.3), run_time=1.8)
        self.cue("Resolver un sistema es el comienzo")
        fin = txt("Resolver es el comienzo del análisis, no su conclusión", 22, AMBER).to_edge(DOWN, buff=0.25)
        self.play(FadeOut(tol), Write(fin), run_time=1.2)
        self.cierre()


class E08Confianza(Narrada):
    episodio, numero = "V014", 8

    def construct(self):
        self.add(titulo("De la solución a la confianza"))
        entradas, caja, salidas, lineas = canales()
        grupo = VGroup(entradas, caja, salidas, lineas).scale(0.75).move_to(LEFT * 3 + UP * 0.3)
        self.play(FadeIn(grupo), run_time=0.3)
        self.cue("En el simulador de condicionamiento")
        ctrl = VGroup(VGroup(txt("Separación", 18, VIOLET), tex(r"\varepsilon", 0.7, VIOLET)).arrange(RIGHT, buff=0.15),
                      VGroup(txt("Perturbación", 18, AMBER), tex(r"\delta", 0.7, AMBER), txt("en", 18, AMBER), tex("b_2", 0.7, AMBER)).arrange(RIGHT, buff=0.15)
                      ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        marco = panel(ctrl.width + 0.7, ctrl.height + 0.6)
        ctrl.move_to(marco)
        sim_g = VGroup(marco, ctrl).move_to(RIGHT * 3.6 + UP * 1.2)
        self.play(FadeIn(sim_g), run_time=0.8)
        self.cue("En el Laboratorio uno")
        lab = txt("Laboratorio 1: justificar la confianza con evidencia", 17, MUTED).next_to(sim_g, DOWN, buff=0.3)
        self.play(FadeIn(lab), run_time=0.6)
        self.cue("La próxima vez que un programa")
        tarjeta = VGroup(*[txt(s, 24, c) for s, c in [("rango", CYAN), ("·", MUTED), ("residuo", MINT), ("·", MUTED), ("condición", AMBER)]]).arrange(RIGHT, buff=0.25)
        fondo = panel(tarjeta.width + 0.8, tarjeta.height + 0.5, AMBER)
        tarjeta.move_to(fondo)
        card = VGroup(fondo, tarjeta).next_to(grupo, DOWN, buff=0.5)
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.8)
        self.cue("Pregunta también cuánta información había")
        preg = txt("¿Cuánta información había y qué tan sensible es la respuesta?", 21, AMBER).to_edge(DOWN, buff=0.35)
        self.play(Write(preg), run_time=1.6)
        self.cierre()
