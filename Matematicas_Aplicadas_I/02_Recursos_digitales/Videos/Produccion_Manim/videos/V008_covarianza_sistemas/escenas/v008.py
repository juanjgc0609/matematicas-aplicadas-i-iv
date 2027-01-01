"""V008 — Datos, covarianza y sistemas lineales. Nueve escenas.

Guion canónico: ``Guiones/V008_MAII_U1_02_COVARIANZA_SISTEMAS`` (Matemáticas Aplicadas II).
Datos sintéticos y aleta del Cuaderno 3; todos los valores se recalculan aquí.
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, ejes, nota, tex, titulo, txt
from estudio.narrado import Narrada

X = np.array([[62, 2.1, 120], [65, 2.8, 135], [58, 1.9, 110], [71, 4.0, 160], [68, 3.2, 150], [60, 2.2, 118]])
MU = X.mean(axis=0)
XC = X - MU
S = np.cov(X, rowvar=False)
SD = np.sqrt(np.diag(S))
R = S / np.outer(SD, SD)
A = np.array([[4, -1, 0], [-1, 4, -1], [0, -1, 3.0]])
B = np.array([15, 10, 10.0])
L_A, M_A, TB = 0.10, 10.0, 80.0


def aleta(n):
    h = L_A / n
    dg = 2 + (M_A * h) ** 2
    Am = np.diag(np.full(n, dg)) + np.diag(-np.ones(n - 1), 1) + np.diag(-np.ones(n - 1), -1)
    Am[-1, -2] = -2
    d = np.zeros(n)
    d[0] = TB
    return np.linspace(h, L_A, n), Am, d


def rho_jacobi(n):
    return 2 * np.cos(np.pi / (2 * n)) / (2 + (M_A * L_A / n) ** 2)


def iters(rho, red=1e-6):
    return int(np.ceil(np.log(red) / np.log(rho)))


PUNTA = TB / np.cosh(M_A * L_A)
COLS = ["temperatura", "vibración", "consumo"]
UNID = ["°C", "mm/s", "kWh"]
CCOL = [RED, VIOLET, CYAN]


def jacobi(k):
    x = np.zeros(3)
    d = np.diag(A)
    resto = A - np.diag(d)
    for _ in range(k):
        x = (B - resto @ x) / d
    return x


def tabla_datos(datos, fmt=("{:.0f}", "{:.1f}", "{:.0f}"), size=22, cab=True):
    filas = VGroup()
    if cab:
        filas.add(VGroup(txt("equipo", 16, MUTED), *[VGroup(txt(c, 16, k), txt(u, 13, MUTED)).arrange(DOWN, buff=0.04)
                                                      for c, u, k in zip(COLS, UNID, CCOL)]))
    for i, fila in enumerate(datos):
        filas.add(VGroup(txt(str(i + 1), size, MUTED), *[txt(f.format(x), size) for f, x in zip(fmt, fila)]))
    xs = [-2.4, -0.8, 0.8, 2.4]
    for f in filas:
        for k, m in enumerate(f):
            m.set_x(xs[k])
    filas.arrange(DOWN, buff=0.2)
    for f in filas:
        for k, m in enumerate(f):
            m.set_x(xs[k])
    return filas


def mat(M, fmt="{:g}", scale=0.6, color=WHITE):
    filas = r"\\".join(" & ".join(fmt.format(x) for x in fila) for fila in M)
    return tex(r"\begin{pmatrix}" + filas + r"\end{pmatrix}", scale, color)


class V008(Narrada):
    episodio = "V008"


class E01Sensores(V008):
    numero = 1

    def construct(self):
        tabla = tabla_datos(X).shift(LEFT * 2.6)
        self.cue("seis equipos registran")
        self.play(FadeIn(tabla[0]), LaggedStart(*[FadeIn(f) for f in tabla[1:]], lag_ratio=0.12), run_time=1.6)
        self.cue("dieciocho números")
        self.play(LaggedStart(*[Indicate(m, color=AMBER, scale_factor=1.15) for f in tabla[1:] for m in f[1:]], lag_ratio=0.03), run_time=1.4)
        self.cue("si las variables se mueven juntas")
        fila = SurroundingRectangle(tabla[4], color=AMBER, buff=0.08)
        r_f = txt("fila = un equipo (observación)", 18, AMBER).to_edge(RIGHT, buff=0.5).shift(UP * 1.4)
        self.play(Create(fila), FadeIn(r_f), run_time=0.8)
        col = SurroundingRectangle(VGroup(*[f[1] for f in tabla]), color=RED, buff=0.08)
        r_c = txt("columna = una variable", 18, RED).next_to(r_f, DOWN, buff=0.3).align_to(r_f, LEFT)
        self.cue("también suele aumentar la vibración")
        self.play(ReplacementTransform(fila, col), FadeIn(r_c), run_time=0.9)
        self.cue("y el consumo")
        col3 = SurroundingRectangle(VGroup(*[f[3] for f in tabla]), color=CYAN, buff=0.08)
        self.play(Create(col3), run_time=0.6)
        self.wait(1.0)
        self.cue("organizar las observaciones")
        matriz = tex(r"X\in\mathbb{R}^{6\times3}", 0.8).next_to(r_c, DOWN, buff=0.6).align_to(r_f, LEFT)
        self.play(Write(matriz), run_time=0.8)
        sint = nota("datos sintéticos de ejercicio (Cuaderno 3)", MUTED, 15).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(sint), run_time=0.4)
        self.cierre()


class E02Centrar(V008):
    numero = 2

    def construct(self):
        self.add(titulo("antes de comparar, centrar"))
        paneles = VGroup()
        for k in range(3):
            lo, hi = X[:, k].min(), X[:, k].max()
            pad = 0.25 * (hi - lo)
            ax = ejes([0, 7, 1], [lo - pad, hi + pad, (hi - lo) / 2], x_length=3.4, y_length=3.0, axis_config={"include_numbers": False})
            puntos = VGroup(*[Dot(ax.c2p(i + 1, X[i, k]), color=CCOL[k], radius=0.07) for i in range(6)])
            media = DashedLine(ax.c2p(0.3, MU[k]), ax.c2p(6.7, MU[k]), color=AMBER, dash_length=0.07)
            r = VGroup(txt(COLS[k], 18, CCOL[k]), txt(UNID[k], 14, MUTED)).arrange(RIGHT, buff=0.15).next_to(ax, UP, buff=0.15)
            r_m = tex(f"\\bar x={MU[k]:.4g}", 0.5, AMBER).next_to(ax, DOWN, buff=0.15)
            paneles.add(VGroup(ax, puntos, media, r, r_m))
        paneles.arrange(RIGHT, buff=0.5).shift(DOWN * 0.1)
        self.cue("escalas muy distintas")
        self.play(*[FadeIn(VGroup(p[0], p[1], p[3])) for p in paneles], run_time=1.2)
        self.cue("el nivel medio de cada variable")
        self.play(*[Create(p[2]) for p in paneles], *[FadeIn(p[4]) for p in paneles], run_time=1.0)
        self.cue("restamos a cada observación")
        segs = VGroup()
        for k, p in enumerate(paneles):
            ax = p[0]
            for i in range(6):
                segs.add(Line(ax.c2p(i + 1, MU[k]), ax.c2p(i + 1, X[i, k]), color=CCOL[k], stroke_width=3))
        self.play(Create(segs), run_time=1.4)
        self.cue("cuánto se aparta del promedio")
        formula = tex(r"X_c=X-\mathbf{1}\mu^\top,\qquad \mu=(64,\ 2.7,\ 132.17)", 0.62).to_edge(DOWN, buff=0.35)
        self.play(Write(formula), run_time=1.0)
        self.cue("restar una constante no altera")
        claves = VGroup(tex(r"\mathrm{cov}(X+c,\,Y)=\mathrm{cov}(X,Y)", 0.5, MINT),
                        tex(r"\mathrm{cov}(aX,\,Y)=a\,\mathrm{cov}(X,Y)", 0.5, RED)).arrange(RIGHT, buff=0.8).next_to(formula, UP, buff=0.3)
        self.play(FadeIn(claves[0]), run_time=0.6)
        self.cue("multiplicar una columna por un factor")
        self.play(FadeIn(claves[1]), run_time=0.6)
        self.cierre()


class E03Covarianza(V008):
    numero = 3

    def construct(self):
        self.add(titulo("la covarianza pregunta si dos variables se acompañan"))
        ax = ejes([-8, 8, 4], [-25, 30, 10], x_length=5.0, y_length=4.4, axis_config={"include_numbers": False}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        rx = txt("desv. temperatura", 15, RED).next_to(ax.x_axis.get_end(), DOWN, buff=0.15).shift(LEFT * 0.6)
        ry = txt("desv. consumo", 15, CYAN).next_to(ax.y_axis.get_end(), RIGHT, buff=0.1)
        self.add(ax, rx, ry)
        cuad = VGroup(*[Rectangle(width=2.5, height=2.2, stroke_width=0, fill_color=c, fill_opacity=0.07).move_to(ax.c2p(*q))
                        for c, q in [(MINT, (4, 12)), (MINT, (-4, -12)), (RED, (-4, 12)), (RED, (4, -12))]])
        self.cue("multiplicamos, fila por fila")
        puntos = VGroup(*[Dot(ax.c2p(XC[i, 0], XC[i, 2]), color=AMBER, radius=0.08) for i in range(6)])
        self.play(FadeIn(cuad), LaggedStart(*[GrowFromCenter(p) for p in puntos], lag_ratio=0.15), run_time=1.2)
        productos = VGroup(*[Polygon(ax.c2p(0, 0), ax.c2p(XC[i, 0], 0), ax.c2p(XC[i, 0], XC[i, 2]), ax.c2p(0, XC[i, 2]),
                                     stroke_width=1, stroke_color=MINT, fill_color=MINT, fill_opacity=0.18) for i in range(6)])
        self.play(LaggedStart(*[FadeIn(p) for p in productos], lag_ratio=0.15), run_time=1.4)
        self.cue("dividimos entre ene menos uno")
        suma = tex(r"\frac{1}{n-1}\sum_i (x_i-\bar x)(y_i-\bar y)=96.6", 0.6).to_edge(RIGHT, buff=0.5).shift(UP * 2.0)
        self.play(Write(suma), run_time=1.0)
        self.cue("el mismo signo")
        signos = VGroup(txt("mismo signo: aporte positivo", 17, MINT), txt("signo opuesto: aporte negativo", 17, RED))
        signos.arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(suma, DOWN, buff=0.3).align_to(suma, LEFT)
        self.play(FadeIn(signos), run_time=0.7)
        self.cue("en la diagonal aparece la varianza")
        Sm = VGroup(tex(r"S=", 0.65), mat(S, "{:.4g}", 0.58)).arrange(RIGHT, buff=0.1).next_to(signos, DOWN, buff=0.4).align_to(suma, LEFT)
        self.play(FadeIn(Sm), run_time=0.8)
        nota_d = txt("diagonal: varianzas · fuera: covarianzas", 16, AMBER).next_to(Sm, DOWN, buff=0.2).align_to(suma, LEFT)
        self.play(FadeIn(nota_d), run_time=0.6)
        self.cue("conservan las unidades")
        unidades = VGroup(tex(r"S_{T,\mathrm{vib}}:\ {}^\circ\mathrm{C}\cdot\mathrm{mm/s}", 0.5, MUTED),
                          tex(r"S_{T,\mathrm{cons}}:\ {}^\circ\mathrm{C}\cdot\mathrm{kWh}", 0.5, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        unidades.next_to(nota_d, DOWN, buff=0.3).align_to(suma, LEFT)
        self.play(FadeIn(unidades), run_time=0.7)
        self.cierre()


class E04Correlacion(V008):
    numero = 4

    def construct(self):
        self.add(titulo("correlación: una escala común"))
        z = XC / SD
        ax = ejes([-2, 2, 1], [-2, 2, 1], x_length=4.4, y_length=4.4, axis_config={"include_numbers": False}).to_edge(LEFT, buff=0.9).shift(DOWN * 0.3)
        self.add(ax)
        self.cue("dividimos cada covarianza")
        formula = tex(r"R_{ij}=\frac{S_{ij}}{s_i\,s_j}\in[-1,1]", 0.75).to_edge(RIGHT, buff=0.7).shift(UP * 2.0)
        self.play(Write(formula), run_time=1.0)
        p_vib = VGroup(*[Dot(ax.c2p(z[i, 0], z[i, 1]), color=VIOLET, radius=0.08) for i in range(6)])
        p_con = VGroup(*[Dot(ax.c2p(z[i, 0], z[i, 2]), color=CYAN, radius=0.08) for i in range(6)])
        rx = txt("temperatura estandarizada", 15, RED).next_to(ax, DOWN, buff=0.15)
        ley = VGroup(txt("● vibración", 15, VIOLET), txt("● consumo", 15, CYAN)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        ley.next_to(ax, RIGHT, buff=0.1).align_to(ax, UP)
        self.add(rx, ley)
        self.cue("cero coma noventa y siete")
        self.play(LaggedStart(*[GrowFromCenter(p) for p in p_vib], lag_ratio=0.12), run_time=1.0)
        r1 = tex(f"r(T,\\mathrm{{vib}})={R[0, 1]:.4f}", 0.6, VIOLET).next_to(formula, DOWN, buff=0.5).align_to(formula, LEFT)
        self.play(FadeIn(r1), run_time=0.5)
        self.cue("cero coma noventa y nueve")
        self.play(LaggedStart(*[GrowFromCenter(p) for p in p_con], lag_ratio=0.12), run_time=1.0)
        r2 = tex(f"r(T,\\mathrm{{consumo}})={R[0, 2]:.4f}", 0.6, CYAN).next_to(r1, DOWN, buff=0.25).align_to(formula, LEFT)
        self.play(FadeIn(r2), run_time=0.5)
        self.cue("con un factor positivo")
        inv = tex(r"r(aX+c,\,Y)=r(X,Y),\ a>0", 0.55, MINT).next_to(r2, DOWN, buff=0.45).align_to(formula, LEFT)
        self.play(FadeIn(inv), run_time=0.7)
        self.cue("seis filas no explican")
        aviso = VGroup(txt("n = 6: muestra pequeña", 18, AMBER), txt("correlación ≠ causalidad", 20, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        aviso.next_to(inv, DOWN, buff=0.45).align_to(formula, LEFT)
        self.play(FadeIn(aviso[0]), run_time=0.5)
        self.cue("no demuestra causalidad")
        self.play(FadeIn(aviso[1]), run_time=0.5)
        self.cierre()


class E05Balance(V008):
    numero = 5

    def construct(self):
        self.add(titulo("otra matriz: un balance que debe cerrarse"))
        nodos = VGroup(*[VGroup(Circle(radius=0.45, color=c, fill_color=PANEL, fill_opacity=1), tex(f"x_{k + 1}", 0.7, c))
                         for k, c in enumerate([CYAN, VIOLET, MINT])])
        nodos.arrange(RIGHT, buff=1.6).shift(LEFT * 2.6 + UP * 0.3)
        enlaces = VGroup(Line(nodos[0].get_right(), nodos[1].get_left(), color=GRID, stroke_width=4),
                         Line(nodos[1].get_right(), nodos[2].get_left(), color=GRID, stroke_width=4))
        self.cue("un sistema de balances")
        self.play(LaggedStart(*[GrowFromCenter(n) for n in nodos], lag_ratio=0.2), Create(enlaces), run_time=1.2)
        self.cue("tres ecuaciones simultáneamente")
        ecs = VGroup(tex(r"4x_1-x_2=15", 0.6), tex(r"-x_1+4x_2-x_3=10", 0.6), tex(r"-x_2+3x_3=10", 0.6)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        ecs.next_to(nodos, DOWN, buff=0.7)
        self.play(LaggedStart(*[Write(e) for e in ecs], lag_ratio=0.3), run_time=1.6)
        self.cue("ya no estamos describiendo")
        Am = VGroup(tex(r"A=", 0.65), mat(A, "{:g}", 0.6), tex(r",\ b=", 0.65), mat(B.reshape(3, 1), "{:g}", 0.6)).arrange(RIGHT, buff=0.1)
        Am.to_edge(RIGHT, buff=0.5).shift(UP * 1.6)
        self.play(FadeIn(Am), run_time=0.8)
        distinto = nota("no es la matriz X de las mediciones", MUTED, 15).next_to(Am, DOWN, buff=0.2)
        self.play(FadeIn(distinto), run_time=0.4)
        self.cue("la solución exacta")
        sol = tex(r"x=(5,\ 5,\ 5)^\top", 0.75, MINT).next_to(distinto, DOWN, buff=0.45)
        valores = VGroup(*[tex("5", 0.6, MINT).next_to(n, UP, buff=0.15) for n in nodos])
        self.play(Write(sol), FadeIn(valores), run_time=0.9)
        self.cue("vigilar cuánto incumplen")
        iter_ = txt("sistemas mayores: aproximaciones iterativas", 18, AMBER).next_to(sol, DOWN, buff=0.4)
        self.play(FadeIn(iter_), run_time=0.6)
        self.cierre()


class E06Jacobi(V008):
    numero = 6

    def construct(self):
        self.add(titulo("aproximar una solución y medir el residuo"))
        self.cue("un método iterativo")
        regla = tex(r"x^{(k+1)}=D^{-1}\big(b-(L+U)\,x^{(k)}\big)", 0.65).to_edge(UP, buff=0.9).shift(LEFT * 2.6)
        self.play(Write(regla), run_time=1.0)
        filas = VGroup(VGroup(tex("k", 0.5, MUTED), tex(r"x^{(k)}", 0.5, MUTED), tex(r"\|b-Ax\|_2", 0.5, MUTED)))
        for k in range(6):
            x = jacobi(k)
            filas.add(VGroup(tex(str(k), 0.5), tex(f"({x[0]:.4f},\\ {x[1]:.4f},\\ {x[2]:.4f})", 0.48),
                             tex(f"{np.linalg.norm(B - A @ x):.4f}", 0.5, AMBER)))
        xs = [-6.0, -3.4, -0.6]
        for f in filas:
            for j, m in enumerate(f):
                m.set_x(xs[j])
        filas.arrange(DOWN, buff=0.2).next_to(regla, DOWN, buff=0.4)
        for f in filas:
            for j, m in enumerate(f):
                m.set_x(xs[j])
        self.cue("Jacobi cada componente nueva")
        self.play(FadeIn(filas[0]), FadeIn(filas[1]), FadeIn(filas[2]), run_time=0.9)
        self.cue("Gauss-Seidel aprovecha")
        gs = VGroup(txt("Jacobi: usa x(k) completo", 17, CYAN), txt("Gauss-Seidel: reutiliza lo recién calculado", 17, VIOLET))
        gs.arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(RIGHT, buff=0.4).shift(UP * 2.0)
        self.play(FadeIn(gs), run_time=0.7)
        self.cue("parece estabilizarse")
        self.play(LaggedStart(*[FadeIn(f) for f in filas[3:]], lag_ratio=0.3), run_time=1.6)
        self.cue("calculamos el residuo")
        ancho = 2.8
        base = Line(ORIGIN, RIGHT * ancho, color=GRID).next_to(gs, DOWN, buff=0.9).align_to(gs, LEFT)
        barras = VGroup()
        for k in range(1, 6):
            r = np.linalg.norm(B - A @ jacobi(k))
            barras.add(Rectangle(width=ancho * r / 8, height=0.22, stroke_width=0, fill_color=AMBER, fill_opacity=0.7)
                       .move_to(base.get_left(), aligned_edge=LEFT).shift(DOWN * 0.32 * k))
        r_bar = tex(r"\|r\|_2=\|b-Ax^{(k)}\|_2", 0.5, AMBER).next_to(base, UP, buff=0.12).align_to(gs, LEFT)
        self.play(FadeIn(r_bar), LaggedStart(*[GrowFromEdge(b, LEFT) for b in barras], lag_ratio=0.2), run_time=1.4)
        self.cue("depende además del condicionamiento")
        cond = VGroup(txt("residuo pequeño ≠ error pequeño", 17, RED), txt("si A está mal condicionada", 17, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        cond.next_to(barras, DOWN, buff=0.3).align_to(gs, LEFT)
        self.play(FadeIn(cond), run_time=0.7)
        self.cue("dominancia diagonal estricta")
        dom = tex(r"|a_{ii}|>\sum_{j\ne i}|a_{ij}|\ \Rightarrow\ \text{Jacobi converge}", 0.5, MINT).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(dom), run_time=0.7)
        self.cierre()


class E07Aleta(V008):
    numero = 7

    def construct(self):
        self.add(titulo("cuando la matriz viene de un fenómeno: la aleta"))
        pared = Rectangle(width=0.5, height=2.2, stroke_width=0, fill_color=RED, fill_opacity=0.8).move_to(LEFT * 5.6 + UP * 1.6)
        barra = Rectangle(width=6.0, height=0.35, stroke_width=1, stroke_color=GRID).next_to(pared, RIGHT, buff=0)
        barra.set_fill(color=[CYAN, AMBER, RED], opacity=0.85)
        self.cue("una aleta de aluminio")
        self.play(FadeIn(pared), GrowFromEdge(barra, LEFT), run_time=1.2)
        rot = VGroup(txt("80 K sobre el aire", 15, RED).next_to(pared, DOWN, buff=0.15),
                     txt(f"punta ≈ {PUNTA:.2f} K", 15, CYAN).next_to(barra, DOWN, buff=0.15).align_to(barra, RIGHT))
        self.play(FadeIn(rot), run_time=0.5)
        self.cue("según una ecuación diferencial")
        edo = tex(r"\theta''=m^2\theta,\quad \theta(0)=80,\ \theta'(L)=0", 0.6).next_to(barra, UP, buff=0.3)
        self.play(Write(edo), run_time=0.9)
        self.cue("dividimos la aleta en tramos cortos")
        n = 8
        nodos = VGroup(*[Dot(barra.get_left() + RIGHT * 6.0 * (k + 1) / n, radius=0.07, color=WHITE) for k in range(n)])
        self.play(LaggedStart(*[FadeIn(d) for d in nodos], lag_ratio=0.08), run_time=0.9)
        self.cue("cada punto queda ligado solo a sus dos vecinos")
        k = 3
        arcos = VGroup(ArcBetweenPoints(nodos[k - 1].get_center(), nodos[k].get_center(), angle=-1.2, color=AMBER),
                       ArcBetweenPoints(nodos[k].get_center(), nodos[k + 1].get_center(), angle=-1.2, color=AMBER))
        ec = tex(r"-\theta_{i-1}+(2+m^2h^2)\,\theta_i-\theta_{i+1}=0", 0.6, AMBER).to_edge(LEFT, buff=0.6).shift(DOWN * 1.2)
        self.play(Indicate(nodos[k], color=AMBER), Create(arcos), Write(ec), run_time=1.3)
        self.cue("cientos o miles de incógnitas")
        _, Am, _ = aleta(n)
        celdas = VGroup()
        for i in range(n):
            for j in range(n):
                v = Am[i, j]
                col = AMBER if i == j else (CYAN if v != 0 else FAINT)
                celdas.add(Square(0.34, stroke_width=0.5, stroke_color=GRID, fill_color=col, fill_opacity=0.85 if v != 0 else 0.25)
                           .move_to(RIGHT * (2.6 + 0.36 * j) + DOWN * (0.2 + 0.36 * i)))
        self.play(LaggedStart(*[FadeIn(c) for c in celdas], lag_ratio=0.01), run_time=1.6)
        self.cue("Se llama tridiagonal")
        nombre = txt("tridiagonal: menos de 3n entradas no nulas", 17, MINT).next_to(celdas, DOWN, buff=0.25)
        self.play(FadeIn(nombre), run_time=0.6)
        self.cierre()


class E08Estructura(V008):
    numero = 8

    def construct(self):
        self.add(titulo("aprovechar la estructura o pagar por ignorarla"))
        self.cue("Haz tu apuesta")
        ax = ejes([0, 14000, 3500], [-6, 0, 1], x_length=6.0, y_length=2.6).to_edge(LEFT, buff=0.7).shift(UP * 1.0)
        ylab = VGroup(*[tex(f"10^{{{e}}}", 0.42, MUTED).next_to(ax.c2p(0, e), LEFT, buff=0.1) for e in (-6, -3, 0)])
        yname = txt("error relativo", 13, MUTED).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        xlab = VGroup(*[txt(f"{v}", 12, MUTED).next_to(ax.c2p(v, -6), DOWN, buff=0.08) for v in (0, 7000, 14000)])
        xname = txt("iteraciones", 13, MUTED).next_to(ax, DOWN, buff=0.3).align_to(ax, RIGHT)
        self.play(Create(ax), FadeIn(ylab), FadeIn(xlab), FadeIn(yname), FadeIn(xname), run_time=0.8)
        rj = rho_jacobi(40)
        rg = rj ** 2
        cj = ax.plot(lambda k: max(-6, k * np.log10(rj)), x_range=[0, 14000], color=CYAN)
        cg = ax.plot(lambda k: max(-6, k * np.log10(rg)), x_range=[0, 14000], color=VIOLET)
        self.cue("más de doce mil iteraciones")
        self.play(Create(cj), Create(cg), run_time=1.8)
        et = VGroup(txt(f"Jacobi: {iters(rj)} iteraciones", 15, CYAN), txt(f"Gauss-Seidel: {iters(rg)}", 15, VIOLET)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        et.next_to(ax, RIGHT, buff=0.3).shift(UP * 0.5)
        self.play(FadeIn(et), run_time=0.5)
        self.cue("el radio espectral de la iteración")
        rho = tex(r"\rho_J=\frac{2\cos\frac{\pi}{2n}}{2+(mh)^2}\approx" + f"{rj:.5f}", 0.55, CYAN).next_to(et, DOWN, buff=0.25).align_to(et, LEFT)
        self.play(FadeIn(rho), run_time=0.6)
        self.cue("la eliminación gaussiana respeta la banda")
        n = 8
        celdas = VGroup()
        for i in range(n):
            for j in range(n):
                if abs(i - j) <= 1:
                    celdas.add(Square(0.26, stroke_width=0.5, stroke_color=GRID, fill_color=AMBER if i == j else CYAN, fill_opacity=0.8)
                               .move_to(LEFT * 4.6 + RIGHT * 0.28 * j + DOWN * (1.0 + 0.28 * i)))
        self.play(FadeIn(celdas), run_time=0.6)
        barrido = SurroundingRectangle(celdas[:2], color=MINT, buff=0.03)
        self.cue("algoritmo de Thomas")
        self.play(Create(barrido), run_time=0.3)
        self.play(barrido.animate.move_to(celdas[-1]), run_time=1.0, rate_func=linear)
        self.play(barrido.animate.move_to(celdas[0]), run_time=0.8, rate_func=linear)
        costo = tex(r"\text{Thomas}\approx 8n\quad\text{vs.}\quad \tfrac23 n^3", 0.55, MINT).next_to(celdas, RIGHT, buff=0.5).shift(UP * 0.6)
        self.play(FadeIn(costo), run_time=0.5)
        self.cue("setenta y dos megabytes")
        nn = 3000
        mem = VGroup(txt(f"matriz completa: {nn * nn * 8 / 1e6:.0f} MB", 17, RED), txt(f"tres diagonales: {3 * nn * 8 / 1e3:.0f} kB", 17, MINT)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        mem.next_to(costo, DOWN, buff=0.35).align_to(costo, LEFT)
        self.play(FadeIn(mem), run_time=0.7)
        self.cue("a una milésima de grado")
        x, Am, d = aleta(40)
        err = abs(np.linalg.solve(Am, d)[-1] - PUNTA)
        mant, expo = f"{err:.1e}".split("e")
        punta = tex(r"|\theta_{40}-\theta(L)|\approx " + mant + r"\times10^{" + str(int(expo)) + r"}\ \mathrm{K}", 0.5, AMBER)
        punta.next_to(mem, DOWN, buff=0.3).align_to(costo, LEFT)
        self.play(FadeIn(punta), run_time=0.6)
        self.cierre()


class E09TresOrigenes(V008):
    numero = 9

    def construct(self):
        self.add(titulo("tres orígenes para una misma notación"))
        cajas = VGroup(*[RoundedRectangle(width=4.0, height=3.6, corner_radius=0.15, stroke_color=c, fill_color=PANEL, fill_opacity=0.5)
                         for c in (RED, AMBER, MINT)]).arrange(RIGHT, buff=0.3).shift(UP * 0.1)
        patron = VGroup()
        for i in range(7):
            for j in range(7):
                if abs(i - j) <= 1:
                    patron.add(Square(0.18, stroke_width=0, fill_color=MINT, fill_opacity=0.8).move_to(RIGHT * 0.2 * j + DOWN * 0.2 * i))
        contenidos = [VGroup(txt("datos", 22, RED), tex(r"X\ (6\times3)", 0.65), txt("asociaciones", 17, MUTED), tex(r"S,\ R", 0.6, MUTED)),
                      VGroup(txt("balance", 22, AMBER), tex(r"Ax=b", 0.7), txt("restricciones a satisfacer", 17, MUTED), tex(r"\|b-Ax\|", 0.6, MUTED)),
                      VGroup(txt("fenómeno discretizado", 20, MINT), tex(r"A\theta=d", 0.7), patron, txt("la estructura decide el método", 16, MUTED))]
        for c, caja in zip(contenidos, cajas):
            c.arrange(DOWN, buff=0.25).move_to(caja)
        frases = ["organiza observaciones", "un balance pequeño", "nace de discretizar un fenómeno físico"]
        for f, c, caja in zip(frases, contenidos, cajas):
            self.cue(f)
            self.play(FadeIn(caja), FadeIn(c), run_time=0.8)
        self.cue("lo que cambia es el significado")
        self.play(*[Indicate(c[1], color=AMBER) for c in contenidos], run_time=1.0)
        self.cue("predice qué les pasa a las iteraciones de Jacobi")
        pred = VGroup(txt(f"20 tramos: {iters(rho_jacobi(20))} iteraciones", 16, CYAN), txt("40 tramos: ?", 16, CYAN)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        pred.to_edge(DOWN, buff=0.75)
        self.play(FadeIn(pred), run_time=0.6)
        self.cue("a una placa disipadora")
        N = 4
        placa = VGroup()
        for i in range(N * N):
            for j in range(N * N):
                if i == j or abs(i - j) == N or (abs(i - j) == 1 and i // N == j // N):
                    placa.add(Square(0.09, stroke_width=0, fill_color=MINT, fill_opacity=0.85).move_to(RIGHT * 0.1 * j + DOWN * 0.1 * i))
        placa.move_to(patron)
        self.play(ReplacementTransform(patron, placa), run_time=1.2)
        rot = nota("simulador de sistemas lineales · Laboratorio 1: placa disipadora", MUTED, 15).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(rot), run_time=0.5)
        self.cierre()
