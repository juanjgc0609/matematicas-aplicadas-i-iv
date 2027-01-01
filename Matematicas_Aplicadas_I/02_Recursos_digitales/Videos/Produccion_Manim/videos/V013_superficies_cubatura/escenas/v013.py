"""V013 — Área de superficies e integración numérica en varias dimensiones. Ocho escenas.

Guion canónico: ``Guiones/V013_MAII_U3_02_AREA_SUPERFICIES_CUBATURA`` (Matemáticas Aplicadas II).
Ejemplos del Cuaderno 12; todos los valores se recalculan aquí.
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.integrate import dblquad

from estudio.estilo import AMBER, BG, CYAN, GRID, MINT, MUTED, PANEL, RED, VIOLET, ejes, nota, tex, titulo, txt
from estudio.narrado import Narrada, Narrada3D

C_H, L_H = 20.0, 10.0
F_FOC, A_AP = 1.2, 1.5
G_H = lambda x, y: np.sqrt(1 + (x * x + y * y) / C_H ** 2)
A_HYP = dblquad(lambda y, x: G_H(x, y), -L_H, L_H, -L_H, L_H, epsabs=1e-13)[0]
A_ANT = 8 * np.pi * F_FOC ** 2 / 3 * ((1 + A_AP ** 2 / (4 * F_FOC ** 2)) ** 1.5 - 1)


def gauss(g, n, a, b, c, d):
    x, w = np.polynomial.legendre.leggauss(n)
    X, Y = (b - a) / 2 * x + (a + b) / 2, (d - c) / 2 * x + (c + d) / 2
    XX, YY = np.meshgrid(X, Y, indexing="ij")
    return np.sum(np.outer(w, w) * (b - a) * (d - c) / 4 * g(XX, YY))


def trapecio(g, n, a, b, c, d):
    x, y = np.linspace(a, b, n), np.linspace(c, d, n)
    wx = np.full(n, (b - a) / (n - 1)); wx[[0, -1]] /= 2
    wy = np.full(n, (d - c) / (n - 1)); wy[[0, -1]] /= 2
    XX, YY = np.meshgrid(x, y, indexing="ij")
    return np.sum(np.outer(wx, wy) * g(XX, YY))


R_C, RHO_AC = 2.0, 7850.0
ESP = lambda p: 0.004 + 0.004 * p / (np.pi / 2)
M_C = dblquad(lambda p, t: RHO_AC * ESP(p) * R_C ** 2 * np.sin(p), 0, 2 * np.pi, 0, np.pi / 2)[0]
Z_C = dblquad(lambda p, t: R_C * np.cos(p) * RHO_AC * ESP(p) * R_C ** 2 * np.sin(p), 0, 2 * np.pi, 0, np.pi / 2)[0] / M_C
M_CONST = RHO_AC * 0.006 * 2 * np.pi * R_C ** 2
SING = 2 * np.log(1 + np.sqrt(2))

assert abs(A_HYP - 431.6148) < 1e-3 and abs(A_ANT - 7.7195) < 1e-3 and abs(M_C - 1291.57) < 0.1


def coma(x, d):
    return f"{x:.{d}f}".replace(".", "{,}")


class V013(Narrada):
    episodio = "V013"


class V013_3D(Narrada3D):
    episodio = "V013"


def ejes_h():
    return ThreeDAxes(x_range=[-10, 10, 5], y_range=[-10, 10, 5], z_range=[-5, 5, 5], x_length=5, y_length=5, z_length=2.5,
                      axis_config={"color": GRID, "stroke_width": 1.5})


class E01Cubierta(V013_3D):
    numero = 1

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-50 * DEGREES, zoom=0.95)
        t = titulo("¿cuánta membrana lleva una cubierta curva?")
        self.add_fixed_in_frame_mobjects(t)
        ax = ejes_h()
        planta = Polygon(*[ax.c2p(x, y, 0) for x, y in [(-10, -10), (10, -10), (10, 10), (-10, 10)]], color=MUTED, fill_color=MUTED, fill_opacity=0.18)
        self.cue("Un estadio se cubre")
        self.play(Create(planta), run_time=0.8)
        sup = Surface(lambda u, v: ax.c2p(u, v, u * v / C_H), u_range=[-10, 10], v_range=[-10, 10], resolution=(14, 14),
                      fill_color=ManimColor(CYAN), fill_opacity=0.55, checkerboard_colors=[ManimColor(CYAN), ManimColor(CYAN)], stroke_color=ManimColor(BG), stroke_width=0.4)
        self.play(Create(sup), run_time=1.6)
        self.cue("cuatrocientos metros cuadrados")
        et = VGroup(tex(r"z=\frac{xy}{20}", 0.6), txt("planta: 400 m²", 18, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_corner(UL, buff=0.5).shift(DOWN * 0.5)
        self.add_fixed_in_frame_mobjects(et)
        self.play(FadeIn(et), run_time=0.6)
        self.cue("¿Alcanzan cuatrocientos metros cuadrados de tela?")
        preg = tex(r"A(S)=\ ?", 0.9, AMBER).to_corner(UR, buff=0.6).shift(DOWN * 0.5)
        self.add_fixed_in_frame_mobjects(preg)
        self.play(FadeIn(preg), run_time=0.5)
        self.cue("mide más que su sombra")
        self.begin_ambient_camera_rotation(rate=0.12)
        self.wait(2.5)
        self.stop_ambient_camera_rotation()
        self.cue("necesitamos dos cosas")
        dos = VGroup(txt("1. medir el área de una superficie curva", 17, MINT), txt("2. integrales dobles sin primitiva", 17, MINT)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        dos.to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(dos)
        self.play(FadeIn(dos), run_time=0.7)
        self.cierre()


def ejes_a():
    return ThreeDAxes(x_range=[-1.6, 1.6, 1], y_range=[-1.6, 1.6, 1], z_range=[0, 0.6, 0.5], x_length=5, y_length=5, z_length=1.8,
                      axis_config={"color": GRID, "stroke_width": 1.5})


def antena(ax, color=CYAN, res=(10, 24)):
    return Surface(lambda r, th: ax.c2p(r * np.cos(th), r * np.sin(th), r * r / (4 * F_FOC)), u_range=[0, A_AP], v_range=[0, TAU], resolution=res,
                   fill_color=ManimColor(color), fill_opacity=0.4, checkerboard_colors=[ManimColor(color), ManimColor(color)], stroke_color=ManimColor(GRID), stroke_width=0.6)


class E02Parametros(V013_3D):
    numero = 2

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES, zoom=1.1)
        t = titulo("dos parámetros para describir una superficie")
        self.add_fixed_in_frame_mobjects(t)
        ax = ejes_a()
        self.cue("una superficie necesita dos")
        sup = antena(ax)
        self.play(Create(sup), run_time=1.5)
        r0, t0 = 1.0, np.pi / 4
        P = ax.c2p(r0 * np.cos(t0), r0 * np.sin(t0), r0 ** 2 / (4 * F_FOC))
        param = tex(r"\mathbf r(\rho,\theta)=\big(\rho\cos\theta,\ \rho\sin\theta,\ \tfrac{\rho^2}{4f}\big)", 0.6).to_corner(UL, buff=0.5).shift(DOWN * 0.5)
        self.add_fixed_in_frame_mobjects(param)
        self.play(FadeIn(param), run_time=0.6)
        self.cue("el punto recorre una curva sobre la antena")
        radial = ParametricFunction(lambda r: ax.c2p(r * np.cos(t0), r * np.sin(t0), r * r / (4 * F_FOC)), t_range=[0, A_AP], color=AMBER, stroke_width=4)
        self.play(Create(radial), run_time=1.0)
        tu = np.array([np.cos(t0), np.sin(t0), r0 / (2 * F_FOC)])
        tv = np.array([-r0 * np.sin(t0), r0 * np.cos(t0), 0.0])
        esc = ax.c2p(1, 0, 0)[0] - ax.c2p(0, 0, 0)[0]
        fu = Arrow3D(P, P + tu * esc * 0.55, color=AMBER)
        self.play(Create(fu), run_time=0.6)
        self.cue("obtenemos otro")
        circ = ParametricFunction(lambda th: ax.c2p(r0 * np.cos(th), r0 * np.sin(th), r0 ** 2 / (4 * F_FOC)), t_range=[0, TAU], color=VIOLET, stroke_width=4)
        fv = Arrow3D(P, P + tv * esc * 0.55, color=VIOLET)
        self.play(Create(circ), Create(fv), run_time=1.0)
        self.cue("su producto cruz es perpendicular")
        N = np.cross(tu, tv); N = N / np.linalg.norm(N)
        fn = Arrow3D(P, P + N * esc * 0.7, color=MINT)
        self.play(Create(fn), run_time=0.7)
        form = VGroup(tex(r"\mathbf r_\rho,\ \mathbf r_\theta\ \text{tangentes}", 0.55), tex(r"\mathbf N=\mathbf r_\rho\times\mathbf r_\theta", 0.6, MINT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        form.to_corner(UR, buff=0.5).shift(DOWN * 0.5)
        self.add_fixed_in_frame_mobjects(form)
        self.play(FadeIn(form), run_time=0.6)
        self.cierre()


class E03Paralelogramos(V013):
    numero = 3

    def construct(self):
        self.add(titulo("el área es una suma de paralelogramos"))
        plano = NumberPlane(x_range=[0, 1.5, 0.5], y_range=[0, TAU, np.pi / 2], x_length=3.0, y_length=3.0,
                            background_line_style={"stroke_color": GRID, "stroke_width": 1}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        lab = VGroup(tex(r"\rho", 0.55, MUTED).next_to(plano, DOWN, buff=0.15), tex(r"\theta", 0.55, MUTED).next_to(plano, LEFT, buff=0.15))
        self.cue("Un rectángulo pequeño")
        celda = Rectangle(width=0.5, height=0.5, color=AMBER, fill_color=AMBER, fill_opacity=0.5).move_to(plano.c2p(1.0, np.pi / 2))
        self.play(Create(plano), FadeIn(lab), FadeIn(celda), run_time=1.0)
        self.cue("casi un paralelogramo")
        para = Polygon(ORIGIN, RIGHT * 1.6, RIGHT * 2.2 + UP * 1.0, UP * 1.0, color=AMBER, fill_color=AMBER, fill_opacity=0.35).move_to(RIGHT * 1.0 + UP * 0.6)
        fl = Arrow(celda.get_right(), para.get_left(), color=MUTED, buff=0.15)
        lados = VGroup(tex(r"\mathbf r_u\,\Delta u", 0.5, AMBER).next_to(para, DOWN, buff=0.1), tex(r"\mathbf r_v\,\Delta v", 0.5, VIOLET).next_to(para, UP, buff=0.1).align_to(para, LEFT))
        self.play(GrowArrow(fl), TransformFromCopy(celda, para), FadeIn(lados), run_time=1.2)
        self.cue("la norma del producto cruz")
        dA = tex(r"\Delta A\approx\|\mathbf r_u\times\mathbf r_v\|\,\Delta u\,\Delta v", 0.65).next_to(para, UP, buff=0.7)
        self.play(Write(dA), run_time=0.9)
        self.cue("obtenemos una integral doble")
        integ = tex(r"A(S)=\iint_D\|\mathbf r_u\times\mathbf r_v\|\,du\,dv", 0.7, MINT).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.8)
        self.play(Write(integ), run_time=1.0)
        self.cue("el mismo papel que el jacobiano")
        jac = nota("como |det J| en un cambio de variables", MUTED, 16).next_to(integ, DOWN, buff=0.2)
        self.play(FadeIn(jac), run_time=0.5)
        self.cue("cuatro pi erre al cuadrado")
        esf = tex(r"\text{esfera: } dS=R^2\sin\varphi\,d\varphi\,d\theta\ \Rightarrow\ 4\pi R^2", 0.55).next_to(jac, DOWN, buff=0.35)
        self.play(FadeIn(esf), run_time=0.7)
        self.cue("siete coma setenta y dos metros cuadrados")
        res = VGroup(tex(r"A_{\text{antena}}\approx " + coma(A_ANT, 2) + r"\ \mathrm{m^2}", 0.6, CYAN),
                     tex(r"\pi a^2\approx " + coma(np.pi * A_AP ** 2, 2) + r"\ \mathrm{m^2}\quad(+" + coma(100 * (A_ANT / (np.pi * A_AP ** 2) - 1), 1) + r"\,\%)", 0.55, MUTED))
        res.arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(esf, DOWN, buff=0.35)
        self.play(FadeIn(res), run_time=0.8)
        self.cierre()


class E04Casco(V013):
    numero = 4

    def construct(self):
        self.add(titulo("integrar sobre una superficie: el casco de un tanque"))
        ax = ejes([0, 1, 1], [0, 1, 1], x_length=4.0, y_length=4.0).set_opacity(0)
        cen = LEFT * 3.4 + DOWN * 1.6
        arcos = VGroup()
        for k in range(12):
            p0, p1 = k * (PI / 2) / 12, (k + 1) * (PI / 2) / 12
            grosor = 2 + 10 * (p0 + p1) / PI
            col = interpolate_color(ManimColor(CYAN), ManimColor(RED), (p0 + p1) / PI)
            for s in (1, -1):
                a = Arc(radius=2.6, start_angle=PI / 2 - s * p0, angle=-s * (p1 - p0), arc_center=cen, color=col, stroke_width=grosor)
                arcos.add(a)
        self.cue("la misma construcción da su masa")
        self.play(Create(arcos), run_time=1.4)
        et = VGroup(txt("4 mm en la cima", 15, CYAN).next_to(cen + UP * 2.6, UP, buff=0.1), txt("8 mm en el borde", 15, RED).next_to(cen + RIGHT * 2.6, DOWN, buff=0.1))
        self.play(FadeIn(et), run_time=0.5)
        form = tex(r"M=\iint_S\delta\,dS,\qquad dS=R^2\sin\varphi\,d\varphi\,d\theta", 0.6).to_edge(UP, buff=1.0).shift(RIGHT * 2.2)
        self.play(Write(form), run_time=0.9)
        self.cue("mil doscientos noventa y dos kilogramos")
        chart_ax = ejes([0, 3, 1], [0, 1400, 500], x_length=3.6, y_length=3.0).move_to(RIGHT * 3.0 + DOWN * 0.6)
        def barra(i, v, c):
            return Rectangle(width=0.7, height=chart_ax.c2p(0, v)[1] - chart_ax.c2p(0, 0)[1], stroke_width=0, fill_color=c, fill_opacity=0.8).move_to(chart_ax.c2p(i, 0), aligned_edge=DOWN)
        b1 = barra(0.8, M_C, AMBER)
        e1 = txt(f"{M_C:.0f} kg", 15, AMBER).next_to(b1, UP, buff=0.08)
        self.play(Create(chart_ax), GrowFromEdge(b1, DOWN), FadeIn(e1), run_time=1.0)
        self.cue("el espesor promedio")
        b2 = barra(2.0, M_CONST, MUTED)
        e2 = txt(f"{M_CONST:.0f} kg (6 mm)", 15, MUTED).next_to(b2, UP, buff=0.08)
        self.play(GrowFromEdge(b2, DOWN), FadeIn(e2), run_time=0.8)
        self.cue("el elemento de área crece hacia el borde")
        self.play(Indicate(arcos[-4:], color=RED), run_time=1.0)
        self.cue("el centro de masa baja")
        cm = VGroup(Dot(cen + UP * 2.6 * 0.5 / 2 * 2 * 0.5, color=MUTED), Dot(cen + UP * 2.6 * Z_C / R_C, color=AMBER))
        cm[0].move_to(cen + UP * 2.6 * 0.5)
        lab_cm = VGroup(txt("1,00 m", 14, MUTED).next_to(cm[0], LEFT, buff=0.1), txt(f"{Z_C:.2f} m".replace(".", ","), 14, AMBER).next_to(cm[1], RIGHT, buff=0.1))
        self.play(FadeIn(cm[0]), FadeIn(lab_cm[0]), run_time=0.4)
        self.play(TransformFromCopy(cm[0], cm[1]), FadeIn(lab_cm[1]), run_time=0.8)
        self.cierre()


class E05Reglas(V013):
    numero = 5

    def construct(self):
        self.add(titulo("cuando no hay primitiva: reglas de producto"))
        self.cue("sin primitiva elemental")
        integ = tex(r"A=\iint_{[-10,10]^2}\sqrt{1+\frac{x^2+y^2}{400}}\,dA", 0.6).to_edge(UP, buff=0.9)
        self.play(Write(integ), run_time=1.0)
        self.cue("Una regla de producto")
        caja1 = Square(2.4, color=GRID).move_to(LEFT * 4.6 + UP * 0.6)
        caja2 = Square(2.4, color=GRID).move_to(LEFT * 1.6 + UP * 0.6)
        xg, _ = np.polynomial.legendre.leggauss(4)
        pg = VGroup(*[Dot(caja1.get_center() + 1.2 * np.array([a, b, 0]), radius=0.05, color=CYAN) for a in xg for b in xg])
        xt = np.linspace(-1, 1, 9)
        pt = VGroup(*[Dot(caja2.get_center() + 1.2 * np.array([a, b, 0]), radius=0.035, color=VIOLET) for a in xt for b in xt])
        nom = VGroup(txt("Gauss 4×4", 15, CYAN).next_to(caja1, DOWN, buff=0.1), txt("trapecio 9×9", 15, VIOLET).next_to(caja2, DOWN, buff=0.1))
        self.play(Create(caja1), Create(caja2), FadeIn(pg), FadeIn(pt), FadeIn(nom), run_time=1.2)
        ax = ejes([0, 3.2, 1], [0, 12, 3], x_length=4.2, y_length=3.4).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.4)
        ylab = VGroup(*[tex(f"10^{{{e}}}", 0.38, MUTED).next_to(ax.c2p(0, e + 10), LEFT, buff=0.08) for e in (-10, -7, -4, -1, 2)])
        xlab = VGroup(*[tex(f"10^{{{e}}}", 0.38, MUTED).next_to(ax.c2p(e, 0), DOWN, buff=0.08) for e in (0, 1, 2, 3)])
        names = VGroup(txt("evaluaciones", 13, MUTED).next_to(ax, DOWN, buff=0.35), txt("|error| (m²)", 13, MUTED).next_to(ax, UP, buff=0.05).align_to(ax, LEFT))
        self.cue("dieciséis evaluaciones")
        self.play(Create(ax), FadeIn(ylab), FadeIn(xlab), FadeIn(names), run_time=0.8)
        eg = [(n * n, abs(gauss(G_H, n, -10, 10, -10, 10) - A_HYP)) for n in (2, 3, 4, 6, 8)]
        et = [(n * n, abs(trapecio(G_H, n, -10, 10, -10, 10) - A_HYP)) for n in (3, 5, 9, 17, 33)]
        cg = VMobject(color=CYAN).set_points_as_corners([ax.c2p(np.log10(k), max(0, np.log10(e) + 10)) for k, e in eg])
        dg = VGroup(*[Dot(ax.c2p(np.log10(k), max(0, np.log10(e) + 10)), radius=0.05, color=CYAN) for k, e in eg])
        self.play(Create(cg), FadeIn(dg), run_time=1.2)
        self.cue("mil ochenta y nueve evaluaciones")
        ct = VMobject(color=VIOLET).set_points_as_corners([ax.c2p(np.log10(k), np.log10(e) + 10) for k, e in et])
        dt = VGroup(*[Dot(ax.c2p(np.log10(k), np.log10(e) + 10), radius=0.05, color=VIOLET) for k, e in et])
        self.play(Create(ct), FadeIn(dt), run_time=1.2)
        self.cue("cuatrocientos treinta y uno coma seis")
        res = tex(r"A\approx " + coma(A_HYP, 1) + r"\ \mathrm{m^2}\quad(+" + coma(100 * (A_HYP / 400 - 1), 1) + r"\,\%)", 0.65, AMBER).to_edge(DOWN, buff=0.45).shift(LEFT * 2.5)
        self.play(FadeIn(res), run_time=0.6)
        self.cue("la elección de la regla importa más")
        self.play(Indicate(cg, color=CYAN), run_time=0.9)
        self.cierre()


class E06Dimension(V013):
    numero = 6

    def construct(self):
        self.add(titulo("el precio de la dimensión"))
        self.cue("n a la d evaluaciones")
        ley = tex(r"n^d\ \text{evaluaciones}", 0.8, AMBER).to_edge(UP, buff=1.0)
        self.play(Write(ley), run_time=0.8)
        self.cue("en dos dimensiones son dieciséis")
        grid = VGroup(*[Dot(LEFT * 4.6 + np.array([0.45 * i, 0.45 * j, 0]), radius=0.06, color=CYAN) for i in range(4) for j in range(4)]).shift(DOWN * 0.4)
        self.play(FadeIn(grid), run_time=0.7)
        self.cue("sesenta y cuatro")
        capas = VGroup(*[grid.copy().set_opacity(0.9 - 0.2 * k).shift(RIGHT * 0.22 * k + UP * 0.22 * k) for k in range(1, 4)])
        self.play(LaggedStart(*[FadeIn(c) for c in capas], lag_ratio=0.3), run_time=1.0)
        ax = ejes([0, 4.6, 1], [0, 10, 2], x_length=5.0, y_length=3.4).to_edge(RIGHT, buff=0.7).shift(DOWN * 0.5)
        ylab = VGroup(*[tex(f"10^{{{e}}}", 0.38, MUTED).next_to(ax.c2p(0, e), LEFT, buff=0.08) for e in (0, 2, 4, 6, 8, 10)])
        self.play(Create(ax), FadeIn(ylab), run_time=0.6)
        datos = [(2, 16), (3, 64), (6, 4 ** 6), (10, 4 ** 10)]
        barras = VGroup()
        for k, (d, v) in enumerate(datos):
            b = Rectangle(width=0.7, height=ax.c2p(0, np.log10(v))[1] - ax.c2p(0, 0)[1], stroke_width=0, fill_color=AMBER, fill_opacity=0.8)
            b.move_to(ax.c2p(k + 0.6, 0), aligned_edge=DOWN)
            barras.add(VGroup(b, txt(f"d={d}", 14, MUTED).next_to(b, DOWN, buff=0.1), txt(f"{v:,}".replace(",", " "), 13, AMBER).next_to(b, UP, buff=0.06)))
        self.play(FadeIn(barras[0]), FadeIn(barras[1]), run_time=0.6)
        self.cue("cuatro mil noventa y seis")
        self.play(FadeIn(barras[2]), run_time=0.6)
        self.cue("más de un millón")
        self.play(FadeIn(barras[3]), run_time=0.6)
        self.cue("la maldición de la dimensión")
        mal = txt("maldición de la dimensión", 20, RED).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(mal), run_time=0.6)
        self.cue("las dimensiones de este curso")
        ok = txt("d = 2 y d = 3: reglas de producto excelentes", 17, MINT).next_to(mal, UP, buff=0.15)
        self.play(FadeIn(ok), run_time=0.6)
        self.cierre()


class E07Singularidad(V013):
    numero = 7

    def construct(self):
        self.add(titulo("mirar el integrando antes de aumentar puntos"))
        self.cue("uno sobre la distancia al origen")
        integ = tex(r"\iint_{[0,1]^2}\frac{dA}{\sqrt{x^2+y^2}}=2\ln(1+\sqrt2)\approx " + coma(SING, 6), 0.6).to_edge(UP, buff=0.9)
        self.play(Write(integ), run_time=1.0)
        cuad = Square(3.0, color=GRID).move_to(LEFT * 3.6 + DOWN * 0.6)
        origen = Dot(cuad.get_corner(DL), color=RED, radius=0.09)
        aro = VGroup(*[Circle(radius=r, color=RED, stroke_opacity=0.9 - 1.5 * r / 3, stroke_width=3).move_arc_center_to(cuad.get_corner(DL)) for r in (0.2, 0.45, 0.8)])
        for a in aro:
            a.set_stroke(opacity=0.6)
        self.play(Create(cuad), FadeIn(origen), Create(aro), run_time=0.9)
        self.cue("¿Bastará con aumentar los nodos?")
        filas = VGroup(tex(r"n\times n", 0.5, MUTED), tex(r"\text{error}", 0.5, MUTED))
        tabla = VGroup(filas)
        for n in (4, 16, 64):
            e = gauss(lambda x, y: 1 / np.sqrt(x * x + y * y), n, 0, 1, 0, 1) - SING
            m, ex = f"{e:.1e}".split("e")
            tabla.add(VGroup(tex(f"{n}\\times{n}", 0.5), tex(m.replace(".", "{,}") + r"\times10^{" + str(int(ex)) + "}", 0.5, AMBER)))
        for f in tabla:
            f.arrange(RIGHT, buff=0.8)
        tabla.arrange(DOWN, buff=0.22).move_to(RIGHT * 2.6 + UP * 0.4)
        self.play(LaggedStart(*[FadeIn(f) for f in tabla], lag_ratio=0.3), run_time=1.5)
        self.cue("En coordenadas polares")
        diag = DashedLine(cuad.get_corner(DL), cuad.get_corner(UR), color=MUTED)
        self.play(Create(diag), FadeOut(aro), run_time=0.7)
        self.cue("el factor r del jacobiano cancela")
        canc = tex(r"\frac{1}{r}\,r\,dr\,d\theta=dr\,d\theta", 0.65, MINT).next_to(tabla, DOWN, buff=0.5)
        self.play(Write(canc), run_time=0.9)
        uno = tex(r"2\int_0^{\pi/4}\frac{d\theta}{\cos\theta}\quad(\text{error}\sim10^{-16})", 0.6, MINT).next_to(canc, DOWN, buff=0.3)
        self.cue("precisión de máquina")
        self.play(FadeIn(uno), run_time=0.7)
        self.cierre()


class E08Cupula(V013_3D):
    numero = 8

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-70 * DEGREES, zoom=1.0)
        t = titulo("la cúpula bajo el sol")
        self.add_fixed_in_frame_mobjects(t)
        elev = ValueTracker(90)
        R = 1.8

        def cupula():
            e = np.radians(elev.get_value())
            s = np.array([np.cos(e), 0, np.sin(e)])
            sup = Surface(lambda ph, th: R * np.array([np.sin(ph) * np.cos(th), np.sin(ph) * np.sin(th), np.cos(ph)]) + LEFT * 2.2,
                          u_range=[0, PI / 2], v_range=[0, TAU], resolution=(8, 20), stroke_width=0.3, stroke_color=ManimColor(BG))
            for f in sup:
                c = f.get_center() - (LEFT * 2.2)
                n = c / np.linalg.norm(c)
                k = max(0.0, float(n @ s))
                f.set_fill(interpolate_color(ManimColor(PANEL), ManimColor(AMBER), k), opacity=0.95)
            return sup

        cup = always_redraw(cupula)
        self.cue("Cada trozo de una cúpula")
        self.play(FadeIn(cup), run_time=1.0)
        form = tex(r"P=I_0\iint_S\max(0,\ \mathbf n\cdot\mathbf s)\,dS", 0.6).to_corner(UR, buff=0.5).shift(DOWN * 0.4)
        self.add_fixed_in_frame_mobjects(form)
        self.cue("una integral de superficie")
        self.play(FadeIn(form), run_time=0.7)
        ax = ejes([0, 90, 30], [0, 1.0, 0.5], x_length=3.0, y_length=2.0, numeros=True).to_corner(DR, buff=0.9)
        curva = ax.plot(lambda e: (1 + np.sin(np.radians(e))) / 2, x_range=[0, 90], color=AMBER)
        lab = VGroup(txt("elevación del sol (°)", 12, MUTED).next_to(ax, DOWN, buff=0.3), tex(r"P/(\pi R^2I_0)", 0.4, MUTED).next_to(ax, UP, buff=0.05).align_to(ax, LEFT))
        self.add_fixed_in_frame_mobjects(ax, lab)
        self.cue("doscientos ochenta y tres kilovatios")
        p90 = tex(r"\pi R^2I_0\approx " + str(round(np.pi * 100 * 900 / 1000)) + r"\ \mathrm{kW}", 0.5, AMBER).next_to(form, DOWN, buff=0.25)
        self.add_fixed_in_frame_mobjects(p90)
        self.play(FadeIn(p90), run_time=0.5)
        self.add_fixed_in_frame_mobjects(curva)
        self.play(Create(curva), run_time=0.8)
        self.cue("Con el sol a treinta grados")
        self.play(elev.animate.set_value(30), run_time=1.6)
        d30 = Dot(ax.c2p(30, 0.75), color=AMBER)
        self.add_fixed_in_frame_mobjects(d30)
        self.cue("a diez grados todavía casi el sesenta por ciento")
        self.play(elev.animate.set_value(10), run_time=1.0)
        d10 = Dot(ax.c2p(10, (1 + np.sin(np.radians(10))) / 2), color=AMBER)
        self.add_fixed_in_frame_mobjects(d10)
        self.cue("el simulador de superficies y cubatura")
        rot = nota("simulador de superficies y cubatura · Laboratorio 3: masa de un lote cilíndrico", MUTED, 15).to_edge(DOWN, buff=0.25).shift(LEFT * 1.6)
        self.add_fixed_in_frame_mobjects(rot)
        self.play(FadeIn(rot), run_time=0.6)
        self.cierre()
