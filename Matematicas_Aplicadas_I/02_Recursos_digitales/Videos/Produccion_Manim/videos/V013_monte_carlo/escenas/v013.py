"""V013 — Monte Carlo y cuasi-Monte Carlo para integrales de alta dimensión. Nueve escenas.

Guion canónico: ``Guiones/V013_MAII_U3_02_MONTE_CARLO_CUASI_MONTE_CARLO`` (Matemáticas Aplicadas II).
Las cifras se recalculan aquí con las semillas del guion.
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.stats import qmc

from estudio.estilo import AMBER, CYAN, GRID, MINT, MUTED, RED, VIOLET, tex, titulo, txt
from estudio.narrado import Narrada, Narrada3D

_U2 = np.random.default_rng(2026).random((100000, 2))
_V2 = np.exp(_U2.sum(1))
MC2, SE2, EX2 = _V2.mean(), _V2.std(ddof=1) / np.sqrt(len(_V2)), (np.e - 1) ** 2
_U6 = np.random.default_rng(2026).random((65536, 6))
_V6 = np.exp(-_U6.sum(1))
MC6, SE6 = _V6.mean(), _V6.std(ddof=1) / 256
QMC6 = np.exp(-qmc.Sobol(d=6, scramble=True, seed=2026).random_base2(16).sum(1)).mean()
EX6 = (1 - np.exp(-1)) ** 6
assert abs(MC2 - 2.94436504) < 1e-8 and abs(SE2 - 0.00386189) < 1e-8
assert abs(MC6 - 0.064272643892) < 1e-11 and abs(QMC6 - 0.063797103868) < 1e-11


class V013(Narrada):
    episodio = "V013"


class V013_3D(Narrada3D):
    episodio = "V013"


def cuadro(lado=3.2, centro=ORIGIN):
    return Square(side_length=lado, color=GRID, stroke_width=2).move_to(centro)


def rejilla(c, lado, n):
    g = VGroup()
    for k in range(1, n):
        g.add(Line(c.get_corner(DL) + RIGHT * lado * k / n, c.get_corner(UL) + RIGHT * lado * k / n, stroke_width=0.8, color=GRID))
        g.add(Line(c.get_corner(DL) + UP * lado * k / n, c.get_corner(DR) + UP * lado * k / n, stroke_width=0.8, color=GRID))
    return g


def a_cuadro(c, lado, p):
    return c.get_corner(DL) + np.array([p[0] * lado, p[1] * lado, 0])


class E01Malla(V013):
    numero = 1

    def construct(self):
        self.add(titulo("una malla que explota con la dimensión"))
        lado = 3.4
        c = cuadro(lado, LEFT * 3.6 + DOWN * 0.3)
        self.add(c)
        cont = tex(r"N^d", 0.9, AMBER).move_to(RIGHT * 2.6 + UP * 1.6)
        self.cue("una malla de cien divisiones")
        self.play(FadeIn(cont), run_time=0.5)
        anterior = VGroup()
        for n, et in [(4, "16"), (10, "100"), (25, "625")]:
            m = VGroup(*[Line(c.get_corner(DL) + RIGHT * lado * k / n, c.get_corner(UL) + RIGHT * lado * k / n, stroke_width=1, color=CYAN) for k in range(1, n)],
                       *[Line(c.get_corner(DL) + UP * lado * k / n, c.get_corner(DR) + UP * lado * k / n, stroke_width=1, color=CYAN) for k in range(1, n)])
            self.play(ReplacementTransform(anterior, m) if len(anterior) else Create(m), run_time=0.7)
            anterior = m
        filas = VGroup(tex(r"d=2:\ 100^2=10^4", 0.62), tex(r"d=3:\ 100^3=10^6", 0.62), tex(r"d=6:\ 100^6=10^{12}", 0.62, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        filas.next_to(cont, DOWN, buff=0.4)
        self.cue("diez mil celdas")
        self.play(FadeIn(filas[0]), run_time=0.5)
        self.cue("en seis dimensiones")
        self.play(FadeIn(filas[1]), run_time=0.5)
        self.play(FadeIn(filas[2]), run_time=0.5)
        self.play(Indicate(filas[2], color=RED), run_time=0.6)
        self.cue("el costo crece demasiado rápido")
        self.play(anterior.animate.set_opacity(0.25), run_time=0.5)
        self.cue("sin visitar todas las celdas")
        q = txt("¿estimar sin visitar todas las celdas?", 22, AMBER).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(q), run_time=0.6)
        self.wait(2.0)
        self.cierre()


class E02Esperanza(V013_3D):
    numero = 2

    def construct(self):
        self.set_camera_orientation(phi=60 * DEGREES, theta=-55 * DEGREES, zoom=1.0)
        ax = ThreeDAxes(x_range=[0, 1.1, 1], y_range=[0, 1.1, 1], z_range=[0, 8, 2], x_length=3.4, y_length=3.4, z_length=3.0,
                        axis_config={"color": GRID, "stroke_width": 2})
        base = Polygon(ax.c2p(0, 0, 0), ax.c2p(1, 0, 0), ax.c2p(1, 1, 0), ax.c2p(0, 1, 0), color=MINT, fill_opacity=0.12)
        self.add(ax, base)
        pts = _U2[:40]
        self.cue("elegimos un punto al azar")
        dots = VGroup(*[Dot3D(ax.c2p(x, y, 0), radius=0.035, color=CYAN) for x, y in pts])
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.03), run_time=1.4)
        self.cue("el valor esperado de la función")
        barras = VGroup(*[Line(ax.c2p(x, y, 0), ax.c2p(x, y, np.exp(x + y)), color=AMBER, stroke_width=3) for x, y in pts])
        self.play(LaggedStart(*[Create(b) for b in barras], lag_ratio=0.03), run_time=1.6)
        f1 = tex(r"I=\int_{[0,1]^d} f(u)\,du=\mathbb{E}[f(U)],\ U\sim\mathrm{Unif}([0,1]^d)", 0.58).to_corner(UL, buff=0.35)
        self.add_fixed_in_frame_mobjects(f1)
        self.cue("la integral se convierte en una esperanza")
        self.play(FadeIn(f1), run_time=0.7)
        self.cue("un promedio de muestras")
        f2 = tex(r"\hat I_N=\frac1N\sum_{i=1}^N f(U_i)", 0.7, MINT).next_to(f1, DOWN, buff=0.3).align_to(f1, LEFT)
        self.add_fixed_in_frame_mobjects(f2)
        prom = np.exp(pts.sum(1)).mean()
        plano = Polygon(ax.c2p(0, 0, prom), ax.c2p(1, 0, prom), ax.c2p(1, 1, prom), ax.c2p(0, 1, prom), color=MINT, fill_opacity=0.25, stroke_width=1.5)
        self.play(FadeIn(f2), FadeIn(plano), run_time=0.9)
        self.cue("promediamos lo que la función vale")
        self.begin_ambient_camera_rotation(rate=0.12)
        self.cierre()


class E03Variabilidad(V013):
    numero = 3

    def construct(self):
        self.add(titulo("el promedio tiene variabilidad"))
        ax = Axes(x_range=[1, 4, 1], y_range=[2.6, 3.3, 0.1], x_length=7.4, y_length=4.4, axis_config={"color": GRID},
                  x_axis_config={"include_ticks": False}).move_to(LEFT * 2.2 + DOWN * 0.4)
        et = VGroup(tex(r"\log_{10}N", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.12),
                    *[tex(f"{v:.1f}", 0.42, MUTED).next_to(ax.c2p(1, v), LEFT, buff=0.1) for v in (2.7, 2.9, 3.1)])
        ref = DashedLine(ax.c2p(1, EX2), ax.c2p(4, EX2), color=MINT)
        self.add(ax, et, ref)
        Ns = np.unique(np.logspace(1, 4, 60).astype(int))
        colores = [CYAN, AMBER, VIOLET]
        curvas = VGroup()
        for k, c in enumerate(colores):
            v = np.exp(np.random.default_rng(10 + k).random((Ns[-1], 2)).sum(1))
            cs = np.cumsum(v) / np.arange(1, len(v) + 1)
            curvas.add(VMobject(color=c, stroke_width=2.5).set_points_as_corners([ax.c2p(np.log10(n), np.clip(cs[n - 1], 2.6, 3.3)) for n in Ns]))
        self.cue("dos corridas con el mismo número")
        self.play(Create(curvas[0]), Create(curvas[1]), run_time=2.2)
        sigma = _V2.std(ddof=1)
        banda = VMobject(fill_color=MINT, fill_opacity=0.15, stroke_width=0)
        top = [ax.c2p(np.log10(n), min(3.3, EX2 + 2 * sigma / np.sqrt(n))) for n in Ns]
        bot = [ax.c2p(np.log10(n), max(2.6, EX2 - 2 * sigma / np.sqrt(n))) for n in Ns[::-1]]
        banda.set_points_as_corners(top + bot + [top[0]])
        self.cue("el error estándar del promedio")
        se = tex(r"\mathrm{SE}(\hat I_N)\approx\frac{s}{\sqrt N}", 0.7, MINT).to_edge(RIGHT, buff=0.5).shift(UP * 1.8)
        self.play(FadeIn(banda), Write(se), run_time=1.0)
        self.cue("uno sobre la raíz de ene")
        orden = tex(r"\mathcal O(N^{-1/2})", 0.65).next_to(se, DOWN, buff=0.3)
        self.play(FadeIn(orden), run_time=0.5)
        self.cue("cuadruplicar las muestras")
        tabla = VGroup(tex(r"N\to4N:\ \text{error}\div2", 0.55, AMBER), tex(r"N\to100N:\ \text{error}\div10", 0.55, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        tabla.next_to(orden, DOWN, buff=0.35).to_edge(RIGHT, buff=0.4)
        self.play(FadeIn(tabla), run_time=0.7)
        self.cue("no es automáticamente el error absoluto")
        self.play(Create(curvas[2]), run_time=1.5)
        self.cue("puede empeorar temporalmente")
        nota = txt("no mejora en cada paso", 19, RED).next_to(tabla, DOWN, buff=0.4)
        self.play(FadeIn(nota), run_time=0.5)
        self.cierre()


class E04Experimento(V013):
    numero = 4

    def construct(self):
        self.add(titulo("un experimento que podemos comprobar"))
        lado = 3.6
        c = cuadro(lado, LEFT * 4.2 + DOWN * 0.4)
        self.add(c)
        f = tex(r"f(x,y)=e^{x+y}", 0.7).move_to(UP * 2.0).align_to(RIGHT * 0.9, LEFT)
        self.cue("la función exponencial")
        self.play(FadeIn(f), run_time=0.5)
        self.cue("se puede calcular exactamente")
        ex = tex(r"I=(e-1)^2\approx2.95249244", 0.65, MINT).next_to(f, DOWN, buff=0.35).align_to(f, LEFT)
        self.play(Write(ex), run_time=0.9)
        self.cue("cien mil muestras pseudoaleatorias")
        pts = _U2[:1500]
        col = [interpolate_color(ManimColor(CYAN), ManimColor(AMBER), (np.exp(x + y) - 1) / (np.e ** 2 - 1)) for x, y in pts]
        dots = VGroup(*[Dot(a_cuadro(c, lado, p), radius=0.018, color=k) for p, k in zip(pts, col)])
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.0015), run_time=2.0)
        semilla = txt("semilla 2026, N = 100 000 (se muestran 1500)", 16, MUTED).next_to(c, DOWN, buff=0.2)
        self.add(semilla)
        self.cue("el promedio es aproximadamente")
        mc = VGroup(tex(f"\\hat I\\approx{MC2:.8f}", 0.65, AMBER), tex(f"\\mathrm{{SE}}\\approx{SE2:.8f}", 0.6, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        mc.next_to(ex, DOWN, buff=0.45).align_to(f, LEFT)
        self.play(FadeIn(mc), run_time=0.8)
        regla = NumberLine(x_range=[2.93, 2.96, 0.01], length=4.6, color=GRID, include_numbers=True, font_size=20, decimal_number_config={"num_decimal_places": 2})
        regla.next_to(mc, DOWN, buff=0.7).align_to(f, LEFT)
        m_ex = Triangle(color=MINT, fill_opacity=1).scale(0.1).rotate(PI).next_to(regla.n2p(EX2), UP, buff=0.02)
        m_mc = Triangle(color=AMBER, fill_opacity=1).scale(0.1).next_to(regla.n2p(MC2), DOWN, buff=0.02)
        self.play(Create(regla), FadeIn(m_ex), FadeIn(m_mc), run_time=0.9)
        self.cue("el algoritmo Monte Carlo no lo conoce")
        nota = txt("el exacto solo sirve para evaluar la corrida", 17, MUTED).next_to(regla, DOWN, buff=0.6).align_to(f, LEFT)
        self.play(FadeIn(nota), run_time=0.5)
        self.cierre()


class E05Jacobiano(V013):
    numero = 5

    def construct(self):
        self.add(titulo("al transformar el dominio vuelve el Jacobiano"))
        lado = 2.8
        c = cuadro(lado, LEFT * 4.6 + DOWN * 0.4)
        pl = NumberPlane(x_range=[-0.2, 2.2, 1], y_range=[-0.2, 2.2, 1], x_length=3.6, y_length=3.6, background_line_style={"stroke_color": GRID, "stroke_opacity": 0.3},
                         axis_config={"stroke_color": MUTED}).move_to(RIGHT * 0.2 + DOWN * 0.4)
        T = lambda u, v: ((1 + u) * np.cos(np.pi * v / 2), (1 + u) * np.sin(np.pi * v / 2))
        reg = Polygon(*[pl.c2p(*T(1, t)) for t in np.linspace(0, 1, 30)], *[pl.c2p(*T(0, t)) for t in np.linspace(1, 0, 30)], color=MINT, fill_opacity=0.1)
        self.add(c, pl, reg)
        pts = np.random.default_rng(2026).random((2000, 2))
        u_dots = VGroup(*[Dot(a_cuadro(c, lado, p), radius=0.016, color=CYAN) for p in pts[:600]])
        self.cue("desde un dominio sencillo")
        self.play(FadeIn(u_dots, lag_ratio=0.002), run_time=1.0)
        x_dots = VGroup(*[Dot(pl.c2p(*T(*p)), radius=0.016, color=CYAN) for p in pts[:600]])
        self.cue("estirar unas zonas")
        self.play(TransformFromCopy(u_dots, x_dots), run_time=1.6)
        self.cue("ponderar cada muestra")
        w = (1 + pts[:600, 0]) * np.pi / 2
        pesos = VGroup(*[Dot(d.get_center(), radius=0.016 * (0.6 + 0.6 * (ww - np.pi / 2) / (np.pi / 2)) + 0.008,
                             color=interpolate_color(ManimColor(CYAN), ManimColor(AMBER), (ww - np.pi / 2) / (np.pi / 2))) for d, ww in zip(x_dots, w)])
        self.play(Transform(x_dots, pesos), run_time=1.0)
        T_tex = VGroup(tex(r"T(u,v)=(1+u)(\cos\tfrac{\pi v}{2},\sin\tfrac{\pi v}{2})", 0.48), tex(r"|\det DT|=\tfrac{\pi}{2}(1+u)", 0.55, AMBER),
                       tex(r"f=1:\ \tfrac1N\sum|\det DT(U_i)|", 0.52), tex(r"\approx" + f"{((1 + pts[:, 0]) * np.pi / 2).mean():.4f}", 0.55, AMBER),
                       tex(r"\text{área}=\tfrac{3\pi}{4}\approx2.3562", 0.55, MINT)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        T_tex.move_to(UP * 0.4).align_to(RIGHT * 2.75, LEFT)
        self.play(FadeIn(T_tex[:2]), run_time=0.7)
        self.cue("la misma geometría")
        self.play(FadeIn(T_tex[2:]), run_time=0.9)
        nota = txt("N = 2000, semilla 2026", 15, MUTED).next_to(T_tex, DOWN, buff=0.25).align_to(T_tex, LEFT)
        self.add(nota)
        self.cierre()


class E06Sobol(V013):
    numero = 6

    def construct(self):
        self.add(titulo("cuasi-Monte Carlo organiza los puntos"))
        lado = 3.4
        ci, cd = cuadro(lado, LEFT * 3.0 + DOWN * 0.5), cuadro(lado, RIGHT * 3.0 + DOWN * 0.5)
        rot = VGroup(txt("pseudoaleatorio", 20, CYAN).next_to(ci, UP, buff=0.2), txt("Sobol (baja discrepancia)", 20, MINT).next_to(cd, UP, buff=0.2))
        self.add(ci, cd, rot)
        n = 256
        pr = np.random.default_rng(7).random((n, 2))
        ps = qmc.Sobol(d=2, scramble=True, seed=7).random_base2(8)
        self.cue("puede dejar huecos")
        a = VGroup(*[Dot(a_cuadro(ci, lado, p), radius=0.03, color=CYAN) for p in pr])
        self.play(FadeIn(a, lag_ratio=0.01), run_time=1.6)
        self.cue("puntos de baja discrepancia")
        b = VGroup(*[Dot(a_cuadro(cd, lado, p), radius=0.03, color=MINT) for p in ps])
        self.play(FadeIn(b, lag_ratio=0.01), run_time=1.6)
        self.cue("las secuencias de Sobol")
        rej = VGroup(*[rejilla(c, lado, 16) for c in (ci, cd)])
        self.play(Create(rej), run_time=0.8)
        vac = lambda P: int(256 - len({(int(x * 16), int(y * 16)) for x, y in P}))
        conteo = VGroup(txt(f"celdas 16×16 vacías: {vac(pr)}", 17, CYAN).next_to(ci, DOWN, buff=0.2), txt(f"celdas 16×16 vacías: {vac(ps)}", 17, MINT).next_to(cd, DOWN, buff=0.2))
        self.cue("su distribución está estructurada")
        self.play(FadeIn(conteo), run_time=0.6)
        self.cue("no existe una mejora universal")
        nota = txt("N = 256 en ambos", 16, MUTED).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(nota), run_time=0.4)
        self.cierre()


class E07SeisD(V013):
    numero = 7

    def construct(self):
        self.add(titulo("una comparación reproducible en seis dimensiones"))
        fx = VGroup(tex(r"f(u)=e^{-(u_1+\cdots+u_6)},\ N=65\,536", 0.62), tex(r"I=(1-e^{-1})^6\approx0.063796887676", 0.62, MINT)).arrange(DOWN, buff=0.25).shift(UP * 1.9)
        self.cue("integremos la exponencial")
        self.play(FadeIn(fx[0]), run_time=0.6)
        self.cue("el valor exacto es aproximadamente")
        self.play(FadeIn(fx[1]), run_time=0.6)
        nl = NumberLine(x_range=[0.0637, 0.0646, 0.0001], length=11.4, color=GRID, include_numbers=True, font_size=20, decimal_number_config={"num_decimal_places": 4})
        nl.shift(DOWN * 0.6)
        self.play(Create(nl), run_time=0.7)
        mex = Line(nl.n2p(EX6) + UP * 0.5, nl.n2p(EX6) + DOWN * 0.3, color=MINT, stroke_width=4)
        self.add(mex)
        self.cue("Monte Carlo se aleja")
        mmc = Dot(nl.n2p(MC6), color=AMBER, radius=0.09)
        emc = tex(f"\\text{{MC}}\\approx{MC6:.6f}", 0.5, AMBER).next_to(mmc, UP, buff=0.25)
        bmc = Line(nl.n2p(MC6 - SE6), nl.n2p(MC6 + SE6), color=AMBER, stroke_width=6, stroke_opacity=0.5)
        self.play(FadeIn(mmc), FadeIn(emc), Create(bmc), run_time=0.8)
        self.cue("la corrida Sobol aleatorizada")
        mq = Dot(nl.n2p(QMC6), color=VIOLET, radius=0.09)
        eq = tex(f"\\text{{Sobol}}\\approx{QMC6:.9f}", 0.5, VIOLET).next_to(mq, UP, buff=0.65)
        self.play(FadeIn(mq), FadeIn(eq), run_time=0.8)
        errs = VGroup(tex(f"|\\text{{MC}}-I|\\approx{abs(MC6 - EX6):.1e}", 0.52, AMBER), tex(f"|\\text{{Sobol}}-I|\\approx{abs(QMC6 - EX6):.1e}", 0.52, VIOLET)).arrange(RIGHT, buff=1.0)
        errs.to_edge(DOWN, buff=1.0)
        self.cue("mucho más cerca en este experimento")
        self.play(FadeIn(errs), run_time=0.6)
        self.cue("una realización no demuestra")
        aviso = txt("una realización reproducible, no una garantía general", 19, RED).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(aviso), run_time=0.6)
        self.cierre()


class E08Densidad(V013_3D):
    numero = 8

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-50 * DEGREES, zoom=1.0)
        ax = ThreeDAxes(x_range=[0, 1.2, 1], y_range=[0, 1.2, 1], z_range=[0, 2.2, 1], x_length=3.2, y_length=3.2, z_length=2.8,
                        axis_config={"color": GRID, "stroke_width": 2}).shift(LEFT * 1.5)
        self.add(ax)
        sup = Surface(lambda u, v: ax.c2p(u, v, u + v), u_range=[0, 1], v_range=[0, 1], resolution=(10, 10), fill_color=ManimColor(CYAN), fill_opacity=0.45,
                      checkerboard_colors=[ManimColor(CYAN), ManimColor(CYAN)], stroke_width=0.3)
        self.cue("una densidad conjunta válida")
        self.play(Create(sup), run_time=1.2)
        f1 = VGroup(tex(r"p(x,y)=x+y,\ 0\le x,y\le1", 0.58), tex(r"\iint p\,dA=1", 0.58, MINT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_corner(UL, buff=0.35)
        self.add_fixed_in_frame_mobjects(f1)
        self.play(FadeIn(f1), run_time=0.6)
        self.cue("la marginal de equis")
        mx = Line(ax.c2p(0, 1.15, 0.5), ax.c2p(1, 1.15, 1.5), color=AMBER, stroke_width=5)
        mxt = tex(r"p_X(x)=x+\tfrac12", 0.58, AMBER).next_to(f1, DOWN, buff=0.3).align_to(f1, LEFT)
        self.add_fixed_in_frame_mobjects(mxt)
        self.play(Create(mx), FadeIn(mxt), run_time=0.9)
        self.cue("la de ye")
        my = Line(ax.c2p(1.15, 0, 0.5), ax.c2p(1.15, 1, 1.5), color=VIOLET, stroke_width=5)
        myt = tex(r"p_Y(y)=y+\tfrac12", 0.58, VIOLET).next_to(mxt, DOWN, buff=0.2).align_to(f1, LEFT)
        self.add_fixed_in_frame_mobjects(myt)
        self.play(Create(my), FadeIn(myt), run_time=0.9)
        self.cue("obtenemos su esperanza")
        e = tex(r"\mathbb{E}[X]=\mathbb{E}[Y]=\tfrac{7}{12}", 0.62, MINT).next_to(myt, DOWN, buff=0.3).align_to(f1, LEFT)
        cm = Dot3D(ax.c2p(7 / 12, 7 / 12, 0), radius=0.08, color=MINT)
        self.add_fixed_in_frame_mobjects(e)
        self.play(FadeIn(e), FadeIn(cm), run_time=0.8)
        self.cue("conecta geometría con probabilidades")
        self.begin_ambient_camera_rotation(rate=0.12)
        self.cierre()


class E09Elegir(V013):
    numero = 9

    def construct(self):
        self.add(titulo("cuadratura, Monte Carlo o cuasi-Monte Carlo"))
        casos = [("pocas variables, función suave", "cuadratura adaptativa", MINT), ("dimensión alta, varianza finita", "Monte Carlo + error estándar", AMBER),
                 ("integrando regular, estructura favorable", "evaluar cuasi-Monte Carlo", VIOLET)]
        filas = VGroup()
        for a, b, c in casos:
            filas.add(VGroup(txt(a, 20, MUTED), Arrow(LEFT * 0.5, RIGHT * 0.5, color=c, buff=0), txt(b, 20, c)).arrange(RIGHT, buff=0.35))
        filas.arrange(DOWN, aligned_edge=LEFT, buff=0.55).shift(UP * 0.3)
        for fr, f in zip(["la cuadratura adaptativa", "Monte Carlo y cuasi-Monte Carlo pueden", "la elección depende"], filas):
            self.cue(fr)
            self.play(FadeIn(f, shift=RIGHT * 0.2), run_time=0.7)
        crit = txt("dimensión · regularidad · dominio · varianza · presupuesto · tolerancia", 18, CYAN).next_to(filas, DOWN, buff=0.6)
        self.play(FadeIn(crit), run_time=0.6)
        self.cue("en el Laboratorio tres")
        lab = txt("Laboratorio 3: justificar por qué el método da evidencia suficiente", 19, AMBER).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(lab), run_time=0.6)
        self.cierre()
