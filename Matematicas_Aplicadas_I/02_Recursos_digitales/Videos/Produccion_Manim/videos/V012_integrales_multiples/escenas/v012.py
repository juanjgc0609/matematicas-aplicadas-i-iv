"""V012 — Integrales dobles y triples, regiones, orden y Jacobiano. Nueve escenas.

Guion canónico: ``Guiones/V012_MAII_U3_01_INTEGRALES_DOBLES_TRIPLES_JACOBIANO`` (Matemáticas Aplicadas II).
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, BG, CYAN, GRID, MINT, MUTED, VIOLET, tex, titulo, txt
from estudio.narrado import Narrada, Narrada3D

FX = lambda x, y: x * x + y * y


def punto_medio(n):
    hx, hy = 2 / n, 1 / n
    return sum(FX(-1 + (i + 0.5) * hx, (j + 0.5) * hy) * hx * hy for i in range(n) for j in range(n))


assert [punto_medio(n) for n in (2, 4, 8)] == [1.125, 1.28125, 1.3203125]


def ejes_r():
    return ThreeDAxes(x_range=[-1.2, 1.2, 1], y_range=[-0.2, 1.2, 1], z_range=[0, 2.2, 1], x_length=4.8, y_length=2.8, z_length=3.0,
                      axis_config={"color": GRID, "stroke_width": 2})


def prismas(ax, n, color=CYAN):
    hx, hy = 2 / n, 1 / n
    ux = ax.c2p(1, 0, 0)[0] - ax.c2p(0, 0, 0)[0]
    uy = ax.c2p(0, 1, 0)[1] - ax.c2p(0, 0, 0)[1]
    uz = ax.c2p(0, 0, 1)[2] - ax.c2p(0, 0, 0)[2]
    g = VGroup()
    for i in range(n):
        for j in range(n):
            x, y = -1 + (i + 0.5) * hx, (j + 0.5) * hy
            h = FX(x, y)
            pr = Prism(dimensions=[hx * ux * 0.96, hy * uy * 0.96, max(0.01, h * uz)], fill_color=ManimColor(color), fill_opacity=0.55,
                       stroke_color=ManimColor(BG), stroke_width=0.6)
            pr.move_to(ax.c2p(x, y, h / 2))
            g.add(pr)
    return g


class V012(Narrada):
    episodio = "V012"


class V012_3D(Narrada3D):
    episodio = "V012"


class E01Aportes(V012_3D):
    numero = 1

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-60 * DEGREES, zoom=1.0)
        ax = ejes_r()
        self.cue("sumábamos pequeñas contribuciones")
        self.play(Create(ax), run_time=0.8)
        region = Polygon(ax.c2p(-1, 0, 0), ax.c2p(1, 0, 0), ax.c2p(1, 1, 0), ax.c2p(-1, 1, 0), color=MINT, fill_color=MINT, fill_opacity=0.15)
        self.cue("distribuida sobre una región")
        self.play(FadeIn(region), run_time=0.6)
        self.cue("pequeñas celdas de área")
        celdas = VGroup(*[Polygon(ax.c2p(-1 + i * 0.5, j * 0.25, 0), ax.c2p(-0.5 + i * 0.5, j * 0.25, 0), ax.c2p(-0.5 + i * 0.5, (j + 1) * 0.25, 0),
                                  ax.c2p(-1 + i * 0.5, (j + 1) * 0.25, 0), color=MINT, stroke_width=1.5) for i in range(4) for j in range(4)])
        self.play(Create(celdas), run_time=1.0)
        self.cue("multiplicado por su área")
        pr = prismas(ax, 4)
        self.play(LaggedStart(*[GrowFromEdge(p, IN) for p in pr], lag_ratio=0.04), run_time=2.0)
        self.cue("densidad superficial")
        sup = Surface(lambda u, v: ax.c2p(u, v, FX(u, v)), u_range=[-1, 1], v_range=[0, 1], resolution=(16, 8), fill_color=ManimColor(AMBER),
                      fill_opacity=0.35, checkerboard_colors=[ManimColor(AMBER), ManimColor(AMBER)], stroke_width=0.2)
        self.play(Create(sup), run_time=1.2)
        self.cue("la integral doble aparece")
        suma = tex(r"\iint_R f(x,y)\,dA\approx\sum_{i,j} f(x_i^\ast,y_j^\ast)\,\Delta A_{ij}", 0.7).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(suma)
        self.play(FadeIn(suma), run_time=0.8)
        self.cierre()


class E02Refinar(V012_3D):
    numero = 2

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-60 * DEGREES, zoom=1.0)
        ax = ejes_r()
        self.add(ax)
        datos = VGroup(tex(r"R=[-1,1]\times[0,1],\ f=x^2+y^2", 0.58), tex(r"\text{punto medio}", 0.5, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(datos)
        self.cue("celdas más pequeñas")
        pr = prismas(ax, 2)
        self.play(FadeIn(datos), FadeIn(pr), run_time=1.0)
        filas = VGroup()
        for n, frase in [(2, None), (4, "en filas y columnas"), (8, "la variable interior")]:
            fila = tex(f"{n}\\times{n}:\\ {punto_medio(n):g}", 0.6, AMBER if n < 8 else MINT)
            filas.add(fila)
            filas.arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(datos, DOWN, buff=0.35).align_to(datos, LEFT)
            self.add_fixed_in_frame_mobjects(fila)
            if frase:
                self.cue(frase)
                nuevo = prismas(ax, n)
                self.play(ReplacementTransform(pr, nuevo), FadeIn(fila), run_time=1.4)
                pr = nuevo
            else:
                self.play(FadeIn(fila), run_time=0.5)
        self.cue("las hipótesis de Fubini")
        iter_ = tex(r"\int_0^1\!\!\int_{-1}^1(x^2+y^2)\,dx\,dy=\tfrac43\approx1.3333", 0.62, MINT).to_corner(DL, buff=0.4)
        self.add_fixed_in_frame_mobjects(iter_)
        self.play(FadeIn(iter_), run_time=0.8)
        self.cue("no sea solo una imagen")
        self.begin_ambient_camera_rotation(rate=0.12)
        self.cierre()


class E03Triangulo(V012):
    numero = 3

    def construct(self):
        self.add(titulo("cuando la región no es un rectángulo"))
        ax = Axes(x_range=[0, 1.8, 0.5], y_range=[0, 1.8, 0.5], x_length=5.0, y_length=5.0, axis_config={"color": GRID}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        self.add(ax)
        h = PI / 2
        tri = Polygon(ax.c2p(0, 0), ax.c2p(h, 0), ax.c2p(h, h), color=MINT, fill_color=MINT, fill_opacity=0.15)
        bordes = VGroup(tex(r"y=0", 0.5, MUTED).next_to(ax.c2p(h / 2, 0), DOWN, buff=0.12), tex(r"y=x", 0.5, MUTED).next_to(ax.c2p(h / 2, h / 2), UL, buff=0.05),
                        tex(r"x=\tfrac\pi2", 0.5, MUTED).next_to(ax.c2p(h, h / 2), RIGHT, buff=0.1))
        self.cue("el triángulo delimitado")
        self.play(Create(tri), FadeIn(bordes), run_time=1.4)
        self.cue("recorremos primero en vertical")
        x = ValueTracker(0.2)
        corte = always_redraw(lambda: Line(ax.c2p(x.get_value(), 0), ax.c2p(x.get_value(), x.get_value()), color=AMBER, stroke_width=5))
        self.add(corte)
        self.play(x.animate.set_value(h - 0.05), run_time=2.0)
        self.cue("va desde cero hasta equis")
        lim = tex(r"\int_0^{\pi/2}\!\!\int_0^{x}1\,dy\,dx=\frac{\pi^2}{8}", 0.75).to_edge(RIGHT, buff=0.7).shift(UP * 1.4)
        exterior = SurroundingRectangle(lim[0][1:6], color=CYAN, buff=0.04)
        self.play(Write(lim), x.animate.set_value(0.9), run_time=1.2)
        self.play(Create(exterior), run_time=0.5)
        self.cue("la figura determina los límites")
        nota_l = VGroup(txt("exterior: 0 ≤ x ≤ π/2", 18, CYAN), txt("interior: 0 ≤ y ≤ x", 18, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(lim, DOWN, buff=0.4)
        self.play(FadeIn(nota_l), run_time=0.6)
        self.cue("dibujar la región antes de integrar")
        self.play(Indicate(tri, color=MINT, scale_factor=1.0), run_time=0.9)
        self.cierre()


class E04CambiarOrden(V012):
    numero = 4

    def construct(self):
        self.add(titulo("cambiar el orden sin cambiar la región"))
        ax = Axes(x_range=[0, 1.8, 0.5], y_range=[0, 1.8, 0.5], x_length=5.0, y_length=5.0, axis_config={"color": GRID}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        h = PI / 2
        tri = Polygon(ax.c2p(0, 0), ax.c2p(h, 0), ax.c2p(h, h), color=MINT, fill_color=MINT, fill_opacity=0.15)
        self.add(ax, tri)
        verticales = VGroup(*[Line(ax.c2p(t, 0), ax.c2p(t, t), color=AMBER, stroke_width=2) for t in np.linspace(0.08, h - 0.04, 14)])
        horizontales = VGroup(*[Line(ax.c2p(t, t), ax.c2p(h, t), color=VIOLET, stroke_width=2) for t in np.linspace(0.04, h - 0.08, 14)])
        self.add(verticales)
        self.cue("desde el otro sentido")
        self.play(verticales.animate.set_opacity(0.25), run_time=0.5)
        self.cue("fijamos ye")
        self.play(LaggedStart(*[Create(l) for l in horizontales], lag_ratio=0.08), run_time=1.6)
        self.cue("equis comienza en ye")
        orden1 = tex(r"\int_0^{\pi/2}\!\!\int_0^{x}1\,dy\,dx", 0.7, AMBER).to_edge(RIGHT, buff=0.8).shift(UP * 1.8)
        orden2 = tex(r"\int_0^{\pi/2}\!\!\int_y^{\pi/2}1\,dx\,dy", 0.7, VIOLET).next_to(orden1, DOWN, buff=0.4)
        self.play(FadeIn(orden1), Write(orden2), run_time=1.2)
        self.cue("el dibujo no cambia")
        igual = tex(r"=\frac{\pi^2}{8}\approx1.2337", 0.7, MINT).next_to(orden2, DOWN, buff=0.4)
        self.play(Write(igual), Indicate(tri, color=MINT, scale_factor=1.0), run_time=1.0)
        self.cue("la idea de Fubini")
        fub = VGroup(txt("Fubini: mismas hipótesis,", 18, MUTED), txt("misma integral doble", 18, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(igual, DOWN, buff=0.4)
        self.play(FadeIn(fub), verticales.animate.set_opacity(0.8), run_time=0.8)
        self.cierre()


class E05Polares(V012):
    numero = 5

    def construct(self):
        self.add(titulo("en polares, el área pequeña no mide lo mismo"))
        izq = Axes(x_range=[0, 2.2, 1], y_range=[0, 6.6, 1], x_length=2.8, y_length=4.6, axis_config={"color": GRID}).move_to(LEFT * 4.8 + DOWN * 0.4)
        r_iz = VGroup(tex(r"r", 0.55, MUTED).next_to(izq.x_axis.get_end(), DOWN, buff=0.1), tex(r"\theta", 0.55, MUTED).next_to(izq.y_axis.get_end(), LEFT, buff=0.1))
        der = NumberPlane(x_range=[-2.4, 2.4, 1], y_range=[-2.4, 2.4, 1], x_length=4.6, y_length=4.6,
                          background_line_style={"stroke_color": GRID, "stroke_opacity": 0.35}, axis_config={"stroke_color": MUTED}).move_to(RIGHT * 0.2 + DOWN * 0.4)
        self.cue("radio y ángulo")
        self.play(Create(izq), FadeIn(r_iz), Create(der), run_time=1.0)
        r0, dr, t0, dt = 1.4, 0.4, 0.6, 0.45
        celda = Polygon(izq.c2p(r0, t0), izq.c2p(r0 + dr, t0), izq.c2p(r0 + dr, t0 + dt), izq.c2p(r0, t0 + dt), color=AMBER, fill_color=AMBER, fill_opacity=0.35)
        self.cue("un pequeño rectángulo")
        self.play(FadeIn(celda), run_time=0.6)
        u = der.c2p(1, 0)[0] - der.c2p(0, 0)[0]
        sector = AnnularSector(inner_radius=r0 * u, outer_radius=(r0 + dr) * u, angle=dt, start_angle=t0, color=AMBER, fill_opacity=0.35).move_arc_center_to(der.c2p(0, 0))
        self.cue("un sector curvo")
        self.play(TransformFromCopy(celda, sector), run_time=1.4)
        self.cue("su ancho radial")
        marca_r = Line(der.c2p(r0 * np.cos(t0), r0 * np.sin(t0)), der.c2p((r0 + dr) * np.cos(t0), (r0 + dr) * np.sin(t0)), color=CYAN, stroke_width=5)
        r_dr = tex(r"dr", 0.55, CYAN).next_to(marca_r, DOWN, buff=0.08)
        self.play(Create(marca_r), FadeIn(r_dr), run_time=0.6)
        self.cue("erre por de theta")
        arco = Arc(radius=(r0 + dr) * u, start_angle=t0, angle=dt, color=VIOLET, stroke_width=5).move_arc_center_to(der.c2p(0, 0))
        r_arco = tex(r"r\,d\theta", 0.55, VIOLET).next_to(arco, UR, buff=0.05)
        self.play(Create(arco), FadeIn(r_arco), run_time=0.6)
        self.cue("el área local es")
        dA = tex(r"dA=r\,dr\,d\theta,\qquad |J|=r", 0.7, AMBER).to_edge(RIGHT, buff=0.4).shift(UP * 2.0)
        self.play(Write(dA), run_time=0.9)
        self.cue("no es un adorno")
        disco = tex(r"\int_0^{2\pi}\!\!\int_0^2 r\,dr\,d\theta=4\pi", 0.62, MINT).next_to(dA, DOWN, buff=0.4).align_to(dA, LEFT)
        self.play(FadeIn(disco), run_time=0.7)
        self.cierre()


class E06Volumen(V012_3D):
    numero = 6

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES, zoom=1.1)
        ax = ThreeDAxes(x_range=[0, 1.3, 1], y_range=[0, 1.3, 1], z_range=[0, 1.3, 1], x_length=3.0, y_length=3.0, z_length=3.0,
                        axis_config={"color": GRID, "stroke_width": 2})
        self.add(ax)
        self.cue("densidad por volumen")
        u = ax.c2p(1, 0, 0)[0] - ax.c2p(0, 0, 0)[0]
        voxels = VGroup()
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    c = ((i + 0.5) + 2 * (j + 0.5) + 3 * (k + 0.5)) / 3 / 6
                    v = Cube(side_length=u / 3 * 0.92, fill_color=interpolate_color(ManimColor(CYAN), ManimColor(AMBER), c), fill_opacity=0.5,
                             stroke_width=0.4, stroke_color=ManimColor(BG)).move_to(ax.c2p((i + 0.5) / 3, (j + 0.5) / 3, (k + 0.5) / 3))
                    voxels.add(v)
        self.play(LaggedStart(*[FadeIn(v) for v in voxels], lag_ratio=0.02), run_time=1.8)
        self.cue("una integral triple acumula")
        formula = tex(r"\iiint_{[0,1]^3}(x+2y+3z)^2\,dV=\tfrac{61}{6}", 0.65).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(formula)
        self.play(FadeIn(formula), run_time=0.8)
        self.cue("coordenadas cilíndricas o esféricas")
        cil = Cylinder(radius=0.5, height=1.0, fill_color=ManimColor(VIOLET), fill_opacity=0.4, checkerboard_colors=[ManimColor(VIOLET), ManimColor(VIOLET)],
                       resolution=(12, 24)).move_to(ax.c2p(0.5, 0.5, 0.5))
        esf = Sphere(radius=0.5, fill_color=ManimColor(MINT), fill_opacity=0.4, checkerboard_colors=[ManimColor(MINT), ManimColor(MINT)],
                     resolution=(12, 24)).move_to(ax.c2p(0.5, 0.5, 0.5))
        self.play(ReplacementTransform(voxels, cil), run_time=1.2)
        self.play(ReplacementTransform(cil, esf), run_time=1.2)
        self.cue("la elección no es cosmética")
        lema = txt("elegir coordenadas que simplifiquen límites y función", 18, AMBER).to_corner(DL, buff=0.4)
        self.add_fixed_in_frame_mobjects(lema)
        self.play(FadeIn(lema), run_time=0.6)
        self.cierre()


class E07CilEsf(V012_3D):
    numero = 7

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES, zoom=1.0)
        ax = ThreeDAxes(x_range=[-1.5, 1.5, 1], y_range=[-1.5, 1.5, 1], z_range=[-0.2, 1.6, 1], x_length=4.2, y_length=4.2, z_length=2.6,
                        axis_config={"color": GRID, "stroke_width": 2})
        self.add(ax)
        r0, dr, t0, dt, z0, dz = 0.9, 0.35, 0.4, 0.6, 0.3, 0.5
        cuna_c = Surface(lambda u, v: ax.c2p((r0 + dr) * np.cos(u), (r0 + dr) * np.sin(u), v), u_range=[t0, t0 + dt], v_range=[z0, z0 + dz],
                         resolution=(6, 3), fill_color=ManimColor(CYAN), fill_opacity=0.6, checkerboard_colors=[ManimColor(CYAN), ManimColor(CYAN)])
        tapa_c = Surface(lambda u, v: ax.c2p(u * np.cos(v), u * np.sin(v), z0 + dz), u_range=[r0, r0 + dr], v_range=[t0, t0 + dt], resolution=(3, 6),
                         fill_color=ManimColor(CYAN), fill_opacity=0.6, checkerboard_colors=[ManimColor(CYAN), ManimColor(CYAN)])
        self.cue("coordenadas cilíndricas")
        self.play(Create(cuna_c), Create(tapa_c), run_time=1.4)
        rc = tex(r"\text{cilíndricas: }dV=r\,dr\,d\theta\,dz", 0.62, CYAN).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(rc)
        self.cue("por eso aparece el factor erre")
        self.play(FadeIn(rc), run_time=0.6)
        self.cue("en coordenadas esféricas")
        R0, dR, f0, df = 1.1, 0.3, 0.6, 0.4
        cuna_e = Surface(lambda u, v: ax.c2p((R0 + dR) * np.sin(u) * np.cos(v), (R0 + dR) * np.sin(u) * np.sin(v), (R0 + dR) * np.cos(u)),
                         u_range=[f0, f0 + df], v_range=[-2.4, -2.4 + dt], resolution=(4, 6), fill_color=ManimColor(MINT), fill_opacity=0.6,
                         checkerboard_colors=[ManimColor(MINT), ManimColor(MINT)])
        self.play(Create(cuna_e), run_time=1.2)
        re = tex(r"\text{esféricas: }dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta", 0.62, MINT).next_to(rc, DOWN, buff=0.3).align_to(rc, LEFT)
        self.add_fixed_in_frame_mobjects(re)
        self.cue("ro al cuadrado por seno de fi")
        self.play(FadeIn(re), run_time=0.6)
        self.cue("se mide desde el eje zeta")
        brujula = VGroup(txt("φ: ángulo desde +z (polar)", 17, AMBER), txt("θ: ángulo en el plano xy (azimutal)", 17, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        brujula.to_corner(DR, buff=0.4)
        self.add_fixed_in_frame_mobjects(brujula)
        self.play(FadeIn(brujula), run_time=0.6)
        self.cue("estiran el espacio")
        self.begin_ambient_camera_rotation(rate=0.15)
        self.cierre()


class E08Jacobiano(V012):
    numero = 8

    def construct(self):
        self.add(titulo("el Jacobiano es el cambio de escala local"))
        izq = NumberPlane(x_range=[0, 2, 0.5], y_range=[0, 2, 0.5], x_length=3.6, y_length=3.6, background_line_style={"stroke_color": GRID, "stroke_opacity": 0.4},
                          axis_config={"stroke_color": MUTED}).move_to(LEFT * 4.4 + DOWN * 0.4)
        der = NumberPlane(x_range=[0, 4, 1], y_range=[-1, 3, 1], x_length=3.6, y_length=3.6, background_line_style={"stroke_color": GRID, "stroke_opacity": 0.4},
                          axis_config={"stroke_color": MUTED}).move_to(RIGHT * 0.0 + DOWN * 0.4)
        T = lambda u, v: np.array([u * u - v * v / 2 + 1, u * v + 0.3 * v])
        DT = lambda u, v: np.array([[2 * u, -v], [v, u + 0.3]])
        self.add(izq, der)
        p0 = np.array([1.0, 1.0])
        h = 0.25
        cuadro = Polygon(*[izq.c2p(*(p0 + d)) for d in ([0, 0], [h, 0], [h, h], [0, h])], color=AMBER, fill_color=AMBER, fill_opacity=0.35)
        self.cue("dos vectores pequeños")
        e1 = Arrow(izq.c2p(*p0), izq.c2p(*(p0 + [h, 0])), color=CYAN, buff=0, stroke_width=3)
        e2 = Arrow(izq.c2p(*p0), izq.c2p(*(p0 + [0, h])), color=VIOLET, buff=0, stroke_width=3)
        self.play(FadeIn(cuadro), GrowArrow(e1), GrowArrow(e2), run_time=0.8)
        self.cue("mediante la matriz Jacobiana")
        borde = [p0 + np.array(d) for d in np.vstack([np.c_[np.linspace(0, h, 10), np.zeros(10)], np.c_[np.full(10, h), np.linspace(0, h, 10)],
                                                         np.c_[np.linspace(h, 0, 10), np.full(10, h)], np.c_[np.zeros(10), np.linspace(h, 0, 10)]])]
        real = Polygon(*[der.c2p(*T(*q)) for q in borde], color=AMBER, fill_color=AMBER, fill_opacity=0.35)
        J = DT(*p0)
        lin = Polygon(*[der.c2p(*(T(*p0) + J @ (np.array(d)))) for d in ([0, 0], [h, 0], [h, h], [0, h])], color=MINT, stroke_width=3)
        self.play(TransformFromCopy(cuadro, real), run_time=1.4)
        self.cue("un paralelogramo local")
        self.play(Create(lin), run_time=0.8)
        det = np.linalg.det(J)
        r_d = VGroup(tex(r"DT(1,1)=\begin{pmatrix}2&-1\\1&1.3\end{pmatrix}", 0.55), tex(f"|\\det DT|={det:.1f}", 0.6, MINT)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        r_d.to_edge(RIGHT, buff=0.4).shift(UP * 1.8)
        self.cue("el valor absoluto de su determinante")
        self.play(FadeIn(r_d), run_time=0.8)
        self.cue("en tres dimensiones")
        tres = txt("en 3D: factor de volumen", 18, MUTED).next_to(r_d, DOWN, buff=0.35).align_to(r_d, LEFT)
        self.play(FadeIn(tres), run_time=0.5)
        self.cue("multiplica el integrando")
        cv = tex(r"\int_D f(x)\,dx=\int_{D^\ast} f(T(u))\,|\det DT(u)|\,du", 0.58, AMBER).to_edge(DOWN, buff=0.4)
        self.play(Write(cv), run_time=1.2)
        self.cierre()


class E09Elegir(V012):
    numero = 9

    def construct(self):
        self.add(titulo("elegir coordenadas también es resolver"))
        casos = [("rectángulo", MINT, "cartesianas, cualquier orden"), ("triángulo", AMBER, "orden según los bordes"), ("disco / esfera", VIOLET, "polares, cilíndricas, esféricas")]
        figuras = VGroup(Rectangle(width=2.0, height=1.2, color=MINT, fill_opacity=0.15), Polygon(LEFT, RIGHT, RIGHT + UP * 1.6, color=AMBER, fill_opacity=0.15),
                         Circle(radius=0.8, color=VIOLET, fill_opacity=0.15))
        bloques = VGroup()
        for (n, c, e), f in zip(casos, figuras):
            bloques.add(VGroup(f, txt(n, 20, c), txt(e, 16, MUTED)).arrange(DOWN, buff=0.2))
        bloques.arrange(RIGHT, buff=1.0).shift(UP * 0.4)
        frases = ["simples en vertical", "invierte el orden", "aparecen círculos"]
        for f, b in zip(frases, bloques):
            self.cue(f)
            self.play(FadeIn(b), run_time=0.6)
        self.cue("su Jacobiano")
        jac = tex(r"|J|:\ r,\quad r,\quad \rho^2\sin\varphi", 0.6, VIOLET).next_to(bloques, DOWN, buff=0.5)
        self.play(FadeIn(jac), run_time=0.6)
        self.cue("no solo calcular una cifra")
        pregunta = txt("¿qué sistema simplifica de verdad sus límites?", 22, AMBER).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(pregunta), run_time=0.7)
        self.cierre()
