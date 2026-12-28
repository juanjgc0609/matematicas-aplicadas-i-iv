"""V010 — Cambio local en varias variables: parciales, gradiente, Jacobiano y Hessiano. Once escenas.

Guion canónico: ``Guiones/V010_MAII_U2_01_CAMBIO_LOCAL_MULTIVARIABLE`` (Matemáticas Aplicadas II).
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, tex, titulo, txt
from estudio.narrado import Narrada, Narrada3D

F = lambda x, y: x * x + 2 * y * y
GRAD = np.array([2.0, 4.0])
U = np.array([0.6, 0.8])
assert abs(GRAD @ U - 4.4) < 1e-12
PLIEGUE = lambda x, y: 0.0 if x == 0 and y == 0 else x * y / np.sqrt(x * x + y * y)
SX = np.array([[0.04, 0.01], [0.01, 0.09]])
JG = np.array([[1.0, 2.0], [3.0, 2.0]])
SY = JG @ SX @ JG.T
assert np.allclose(SY, [[0.44, 0.56], [0.56, 0.84]])


def newton_sistema(x0, n):
    xs = [np.array(x0, float)]
    for _ in range(n):
        u, v = xs[-1]
        Fv = np.array([u * u + v * v - 1, u - v - 0.2])
        J = np.array([[2 * u, 2 * v], [1, -1]])
        xs.append(xs[-1] + np.linalg.solve(J, -Fv))
    return xs


def ejes3d(z_max=7, rango=1.8):
    return ThreeDAxes(x_range=[-rango, rango, 1], y_range=[-rango, rango, 1], z_range=[0, z_max, 2], x_length=4.6, y_length=4.6,
                      z_length=3.4, axis_config={"color": GRID, "stroke_width": 2})


def superficie(ax, f, rango=1.6, color=CYAN, opacidad=0.55, res=22):
    c = ManimColor(color)
    return Surface(lambda u, v: ax.c2p(u, v, f(u, v)), u_range=[-rango, rango], v_range=[-rango, rango], resolution=(res, res),
                   fill_color=c, fill_opacity=opacidad, stroke_color=ManimColor(BG), stroke_width=0.3,
                   checkerboard_colors=[c, interpolate_color(c, ManimColor(BG), 0.35)])


def mat(M, fmt="{:g}", scale=0.6, color=WHITE):
    filas = r"\\".join(" & ".join(x if isinstance(x, str) else fmt.format(x) for x in fila) for fila in M)
    return tex(r"\begin{pmatrix}" + filas + r"\end{pmatrix}", scale, color)


def elipse(Sig, centro, escala, color):
    w, v = np.linalg.eigh(Sig)
    ang = np.arctan2(v[1, 1], v[0, 1])
    return Ellipse(width=2 * escala * np.sqrt(w[1]), height=2 * escala * np.sqrt(w[0]), color=color, fill_color=color,
                   fill_opacity=0.18).rotate(ang).move_to(centro)


class V010(Narrada):
    episodio = "V010"


class V010_3D(Narrada3D):
    episodio = "V010"


class E01PequenaVariacion(V010_3D):
    numero = 1

    def construct(self):
        self.set_camera_orientation(phi=64 * DEGREES, theta=-50 * DEGREES, zoom=0.95)
        ax = ejes3d(z_max=9)
        sup = superficie(ax, F, opacidad=0.45)
        self.cue("aprendimos a leer una superficie")
        self.play(Create(ax), Create(sup), run_time=1.8)
        p0 = np.array([1.0, 1.0])
        punto = Dot3D(ax.c2p(1, 1, F(1, 1)), color=AMBER, radius=0.09)
        base = Dot3D(ax.c2p(1, 1, 0), color=AMBER, radius=0.06)
        self.cue("movemos un poco las entradas")
        self.play(FadeIn(punto), FadeIn(base), run_time=0.5)
        for frase, d, color in [("solo la entrada equis", (0.5, 0), CYAN), ("solo la entrada ye", (0, 0.5), VIOLET), ("al mismo tiempo", (0.35, 0.35), MINT)]:
            self.cue(frase)
            q = p0 + np.array(d)
            paso = Arrow(ax.c2p(*p0, 0), ax.c2p(*q, 0), color=color, buff=0, stroke_width=4)
            sube = DashedLine(ax.c2p(*q, 0), ax.c2p(*q, F(*q)), color=color)
            arriba = Dot3D(ax.c2p(*q, F(*q)), color=color, radius=0.07)
            self.play(GrowArrow(paso), Create(sube), FadeIn(arriba), run_time=0.9)
        pregunta = tex(r"\Delta z\approx\ ?\quad(\Delta x,\ \Delta y\ \text{pequeños})", 0.7, AMBER).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(pregunta)
        self.cue("predecir la respuesta")
        self.play(FadeIn(pregunta), run_time=0.6)
        self.cierre()


class E02Parciales(V010_3D):
    numero = 2

    def construct(self):
        self.set_camera_orientation(phi=64 * DEGREES, theta=-40 * DEGREES, zoom=0.95)
        ax = ejes3d(z_max=9)
        sup = superficie(ax, F, opacidad=0.3)
        punto = Dot3D(ax.c2p(1, 1, 3), color=AMBER, radius=0.09)
        self.add(ax, sup, punto)
        datos = VGroup(tex(r"f=x^2+2y^2", 0.65), tex(r"f(1,1)=3", 0.6, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(datos)
        self.cue("congelamos ye")
        corte_x = ParametricFunction(lambda t: ax.c2p(t, 1, F(t, 1)), t_range=[-1.6, 1.6], color=CYAN, stroke_width=5)
        tang_x = Line(ax.c2p(0.5, 1, 3 - 1.0), ax.c2p(1.5, 1, 3 + 1.0), color=CYAN, stroke_width=4)
        self.play(Create(corte_x), FadeIn(datos), run_time=1.2)
        self.cue("congelamos equis")
        corte_y = ParametricFunction(lambda t: ax.c2p(1, t, F(1, t)), t_range=[-1.6, 1.6], color=VIOLET, stroke_width=5)
        tang_y = Line(ax.c2p(1, 0.6, 3 - 1.6), ax.c2p(1, 1.4, 3 + 1.6), color=VIOLET, stroke_width=4)
        self.play(Create(corte_y), run_time=1.2)
        self.cue("la salida vale tres")
        self.play(Flash(punto, color=AMBER), run_time=0.6)
        self.cue("la pendiente del corte en equis es dos")
        rx = tex(r"f_x=2x\ \to\ 2", 0.6, CYAN).next_to(datos, DOWN, buff=0.3).align_to(datos, LEFT)
        self.add_fixed_in_frame_mobjects(rx)
        self.play(Create(tang_x), FadeIn(rx), run_time=0.8)
        self.cue("la del corte en ye es cuatro")
        ry = tex(r"f_y=4y\ \to\ 4", 0.6, VIOLET).next_to(rx, DOWN, buff=0.2).align_to(datos, LEFT)
        self.add_fixed_in_frame_mobjects(ry)
        self.play(Create(tang_y), FadeIn(ry), run_time=0.8)
        self.cue("una misma superficie")
        self.begin_ambient_camera_rotation(rate=0.15)
        self.cierre()


class E03PlanoTangente(V010_3D):
    numero = 3

    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-45 * DEGREES, zoom=0.95)
        ax = ejes3d(z_max=9)
        sup = superficie(ax, F, opacidad=0.4)
        punto = Dot3D(ax.c2p(1, 1, 3), color=AMBER, radius=0.09)
        self.add(ax, sup, punto)
        self.cue("se combinan en un plano tangente")
        plano = Surface(lambda u, v: ax.c2p(u, v, 2 * u + 4 * v - 3), u_range=[0.3, 1.7], v_range=[0.4, 1.6], resolution=(6, 6),
                        fill_color=ManimColor(AMBER), fill_opacity=0.45, checkerboard_colors=[ManimColor(AMBER), ManimColor(AMBER)],
                        stroke_color=ManimColor(AMBER), stroke_width=0.5)
        self.play(Create(plano), run_time=1.6)
        ecu = tex(r"z\approx3+2(x-1)+4(y-1)=2x+4y-3", 0.62, AMBER).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(ecu)
        self.cue("sumando los cambios")
        self.play(FadeIn(ecu), run_time=0.7)
        self.cue("cuanto más cerca del punto")
        h = (0.1, 0.1)
        exacta, aprox = F(1 + h[0], 1 + h[1]), 3 + 2 * h[0] + 4 * h[1]
        comp = VGroup(tex(f"f(1.1,1.1)={exacta:.2f}", 0.55, CYAN), tex(f"\\text{{plano}}={aprox:.2f}", 0.55, AMBER),
                      tex(f"\\text{{error}}={exacta - aprox:.2f}", 0.55, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        comp.next_to(ecu, DOWN, buff=0.35).align_to(ecu, LEFT)
        self.add_fixed_in_frame_mobjects(comp)
        self.play(FadeIn(comp), run_time=0.7)
        self.move_camera(zoom=2.2, frame_center=ax.c2p(1, 1, 3), run_time=2.0)
        self.cue("lejos de él")
        lejos = VGroup(tex(r"f(1.6,1.6)=7.68", 0.55, CYAN), tex(r"\text{plano}=6.6", 0.55, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        lejos.next_to(comp, DOWN, buff=0.35).align_to(ecu, LEFT)
        self.add_fixed_in_frame_mobjects(lejos)
        self.move_camera(zoom=0.95, frame_center=ORIGIN, run_time=1.6)
        self.play(FadeIn(lejos), run_time=0.6)
        self.cierre()


class E04Gradiente(V010):
    numero = 4

    def construct(self):
        self.add(titulo("el gradiente responde dónde crece más rápido"))
        ax = NumberPlane(x_range=[-2.5, 2.5, 1], y_range=[-2, 2, 1], x_length=6.0, y_length=4.8,
                         background_line_style={"stroke_color": GRID, "stroke_opacity": 0.4}, axis_config={"stroke_color": MUTED}).to_edge(LEFT, buff=0.5).shift(DOWN * 0.4)
        niveles = VGroup(*[ParametricFunction(lambda t, c=c: ax.c2p(np.sqrt(c) * np.cos(t), np.sqrt(c / 2) * np.sin(t)), t_range=[0, TAU],
                                              color=interpolate_color(ManimColor(MINT), ManimColor(AMBER), c / 6), stroke_width=2.5) for c in (1, 3, 5)])
        self.add(ax)
        self.cue("reunirse en un vector")
        self.play(Create(niveles), run_time=1.2)
        p = ax.c2p(1, 1)
        punto = Dot(p, color=AMBER, radius=0.09)
        esc = 0.25
        grad = Arrow(p, ax.c2p(1 + esc * 2, 1 + esc * 4), color=RED, buff=0, stroke_width=5)
        r_g = tex(r"\nabla f(1,1)=(2,4)", 0.6, RED).move_to(UP * 1.9).align_to(RIGHT * 0.9, LEFT)
        self.play(GrowFromCenter(punto), GrowArrow(grad), FadeIn(r_g), run_time=1.0)
        self.cue("máximo crecimiento local")
        dirs = VGroup(*[Arrow(p, p + 0.7 * np.array([np.cos(a), np.sin(a), 0]), color=FAINT, buff=0, stroke_width=2.5) for a in np.linspace(0, TAU, 13)[:-1]])
        self.play(FadeIn(dirs), run_time=0.6)
        r_n = tex(r"\|\nabla f\|=2\sqrt5", 0.6, RED).next_to(r_g, DOWN, buff=0.25).align_to(r_g, LEFT)
        self.cue("su longitud indica")
        self.play(FadeIn(r_n), FadeOut(dirs), run_time=0.6)
        self.cue("la dirección contraria")
        desc = Arrow(p, ax.c2p(1 - esc * 2, 1 - esc * 4), color=CYAN, buff=0, stroke_width=4)
        r_d = tex(r"-\nabla f:\ \text{descenso}", 0.55, CYAN).next_to(r_n, DOWN, buff=0.25).align_to(r_g, LEFT)
        self.play(GrowArrow(desc), FadeIn(r_d), run_time=0.7)
        u = Arrow(p, p + 0.9 * np.array([0.6, 0.8, 0]), color=VIOLET, buff=0, stroke_width=4)
        r_u = tex(r"u=(\tfrac35,\tfrac45):\ D_uf=4.4", 0.55, VIOLET).next_to(r_d, DOWN, buff=0.3).align_to(r_g, LEFT)
        self.play(GrowArrow(u), FadeIn(r_u), run_time=0.7)
        self.cue("a lo largo de una curva de nivel")
        tang = Line(ax.c2p(1 - 0.8, 1 + 0.4), ax.c2p(1 + 0.8, 1 - 0.4), color=MINT, stroke_width=4)
        recto = RightAngle(tang, grad, length=0.18, color=WHITE, quadrant=(1, 1))
        r_p = txt("gradiente ⟂ curva de nivel", 19, MINT).next_to(r_u, DOWN, buff=0.35).align_to(r_g, LEFT)
        self.play(Create(tang), Create(recto), FadeIn(r_p), run_time=0.9)
        self.cierre()


class E05Pliegue(V010_3D):
    numero = 5

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-30 * DEGREES, zoom=1.0)
        ax = ThreeDAxes(x_range=[-1.5, 1.5, 1], y_range=[-1.5, 1.5, 1], z_range=[-1.2, 1.2, 1], x_length=4.6, y_length=4.6, z_length=3.0,
                        axis_config={"color": GRID, "stroke_width": 2})
        self.add(ax)
        self.cue("que existan las dos derivadas parciales")
        sup = Surface(lambda r, a: ax.c2p(r * np.cos(a), r * np.sin(a), r * np.cos(a) * np.sin(a)), u_range=[0.001, 1.4], v_range=[0, TAU],
                      resolution=(14, 40), fill_color=ManimColor(VIOLET), fill_opacity=0.5, stroke_color=ManimColor(BG), stroke_width=0.3,
                      checkerboard_colors=[ManimColor(VIOLET), interpolate_color(ManimColor(VIOLET), ManimColor(BG), 0.35)])
        formula = tex(r"f=\frac{xy}{\sqrt{x^2+y^2}},\quad f(0,0)=0", 0.6).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(formula)
        self.play(Create(sup), FadeIn(formula), run_time=1.8)
        self.cue("sus dos cortes coordenados")
        cortes = VGroup(Line(ax.c2p(-1.4, 0, 0), ax.c2p(1.4, 0, 0), color=CYAN, stroke_width=5), Line(ax.c2p(0, -1.4, 0), ax.c2p(0, 1.4, 0), color=CYAN, stroke_width=5))
        r_c = tex(r"f_x(0,0)=f_y(0,0)=0", 0.6, CYAN).next_to(formula, DOWN, buff=0.3).align_to(formula, LEFT)
        self.add_fixed_in_frame_mobjects(r_c)
        self.play(Create(cortes), FadeIn(r_c), run_time=0.9)
        self.cue("sobre la diagonal forma un pliegue")
        diag = ParametricFunction(lambda t: ax.c2p(t, t, PLIEGUE(t, t)), t_range=[-0.99, 0.99], color=AMBER, stroke_width=5)
        r_d = tex(r"f(t,t)=\frac{|t|}{\sqrt2}", 0.6, AMBER).next_to(r_c, DOWN, buff=0.25).align_to(formula, LEFT)
        self.add_fixed_in_frame_mobjects(r_d)
        self.play(Create(diag), FadeIn(r_d), run_time=1.0)
        self.cue("un modelo lineal común")
        defi = tex(r"f(a+h)=f(a)+\nabla f(a)\cdot h+o(\|h\|)", 0.55).to_corner(DL, buff=0.4)
        cociente = tex(r"\frac{|f(t,t)|}{\|(t,t)\|}=\tfrac12\not\to0", 0.55, RED).next_to(defi, UP, buff=0.25).align_to(defi, LEFT)
        self.add_fixed_in_frame_mobjects(defi, cociente)
        self.play(FadeIn(defi), run_time=0.6)
        self.play(FadeIn(cociente), run_time=0.6)
        self.cue("parciales sean continuas")
        suf = txt("suficiente: parciales continuas cerca del punto", 17, MINT).to_corner(DR, buff=0.4)
        self.add_fixed_in_frame_mobjects(suf)
        self.play(FadeIn(suf), run_time=0.6)
        self.cierre()


class E06Jacobiano(V010):
    numero = 6

    def construct(self):
        self.add(titulo("varias salidas: aparece el Jacobiano"))
        izq = NumberPlane(x_range=[-1, 3, 1], y_range=[-1, 3, 1], x_length=3.6, y_length=3.6, background_line_style={"stroke_color": GRID, "stroke_opacity": 0.4},
                          axis_config={"stroke_color": MUTED}).move_to(LEFT * 4.4 + DOWN * 0.3)
        der = NumberPlane(x_range=[-1, 7, 2], y_range=[-1, 7, 2], x_length=3.6, y_length=3.6, background_line_style={"stroke_color": GRID, "stroke_opacity": 0.4},
                          axis_config={"stroke_color": MUTED}).move_to(RIGHT * 0.2 + DOWN * 0.3)
        Fm = lambda x1, x2: np.array([x1 * x1 + np.exp(x2), x1 * x2 + np.sin(x1)])
        x0 = np.array([1.0, 0.5])
        self.cue("una entrada con dos componentes")
        self.play(Create(izq), run_time=0.7)
        pin = Dot(izq.c2p(*x0), color=AMBER, radius=0.09)
        self.play(GrowFromCenter(pin), run_time=0.4)
        self.cue("dos entradas en dos salidas")
        pout = Dot(der.c2p(*Fm(*x0)), color=AMBER, radius=0.09)
        flecha = CurvedArrow(izq.get_right() + UP * 0.6, der.get_left() + UP * 0.6, angle=-0.5, color=MUTED)
        r_f = tex(r"F", 0.6, MUTED).next_to(flecha, UP, buff=0.05)
        self.play(Create(der), Create(flecha), FadeIn(r_f), GrowFromCenter(pout), run_time=1.0)
        defi = tex(r"F(x_1,x_2)=(x_1^2+e^{x_2},\ x_1x_2+\sin x_1)", 0.55).to_edge(RIGHT, buff=0.3).shift(UP * 2.3)
        self.play(FadeIn(defi), run_time=0.6)
        self.cue("ya no es un vector")
        vec = Circle(radius=0.35, color=CYAN).move_to(izq.c2p(*x0))
        pts = [x0 + 0.35 * np.array([np.cos(a), np.sin(a)]) for a in np.linspace(0, TAU, 60)]
        imagen = VMobject(color=CYAN).set_points_smoothly([der.c2p(*Fm(*q)) for q in pts])
        self.play(Create(vec), TransformFromCopy(vec, imagen), run_time=1.4)
        self.cue("cada fila registra")
        J = VGroup(tex(r"J_F=", 0.6), mat([[r"2x_1", r"e^{x_2}"], [r"x_2+\cos x_1", r"x_1"]], scale=0.6)).arrange(RIGHT, buff=0.1)
        J.to_edge(RIGHT, buff=0.4).shift(UP * 0.8)
        filas = VGroup(txt("fila 1: salida 1", 16, AMBER), txt("fila 2: salida 2", 16, VIOLET)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(J, DOWN, buff=0.25)
        self.play(FadeIn(J), FadeIn(filas), run_time=0.9)
        self.cue("la mejor transformación lineal local")
        Jx = np.array([[2 * x0[0], np.exp(x0[1])], [x0[1] + np.cos(x0[0]), x0[0]]])
        lin = VMobject(color=AMBER, stroke_width=2).set_points_smoothly([der.c2p(*(Fm(*x0) + Jx @ (q - x0))) for q in pts])
        r_l = txt("elipse del Jacobiano ≈ imagen real", 16, AMBER).next_to(filas, DOWN, buff=0.3)
        self.play(Create(lin), FadeIn(r_l), run_time=1.0)
        self.cierre()


class E07Cadena(V010):
    numero = 7

    def construct(self):
        self.add(titulo("las derivadas también se encadenan"))
        cajas = [("x", MUTED), (r"g(x)=(x^2,\ e^x)", CYAN), (r"h(u,v)=u+2v", VIOLET), (r"y", MUTED)]
        nodos = VGroup(*[VGroup(RoundedRectangle(width=2.6 if k in (1, 2) else 1.0, height=1.0, corner_radius=0.15, stroke_color=c, fill_color=PANEL, fill_opacity=1),
                                tex(t, 0.55, c)) for k, (t, c) in enumerate(cajas)])
        nodos.arrange(RIGHT, buff=0.9).shift(UP * 1.2)
        flechas = VGroup(*[Arrow(nodos[k].get_right(), nodos[k + 1].get_left(), color=GRID, buff=0.1) for k in range(3)])
        self.cue("una salida intermedia alimenta")
        self.play(LaggedStart(*[FadeIn(n) for n in nodos], lag_ratio=0.3), Create(flechas), run_time=1.6)
        self.cue("no basta con mirar una sola etapa")
        jg = VGroup(tex(r"J_g=", 0.6, CYAN), mat([[r"2x"], [r"e^x"]], scale=0.6, color=CYAN)).arrange(RIGHT, buff=0.1).next_to(nodos[1], DOWN, buff=0.6)
        jh = VGroup(tex(r"J_h=", 0.6, VIOLET), mat([["1", "2"]], scale=0.6, color=VIOLET)).arrange(RIGHT, buff=0.1).next_to(nodos[2], DOWN, buff=0.6)
        self.play(FadeIn(jg), FadeIn(jh), run_time=0.8)
        self.cue("la de la última etapa a la izquierda")
        producto = tex(r"\frac{d(h\circ g)}{dx}=J_h\,J_g=\begin{pmatrix}1&2\end{pmatrix}\begin{pmatrix}2x\\e^x\end{pmatrix}=2x+2e^x", 0.65).shift(DOWN * 1.6)
        self.play(Write(producto), run_time=1.6)
        self.cue("la regla de la cadena en forma matricial")
        self.play(Circumscribe(producto, color=AMBER), run_time=0.9)
        self.cue("retropropagación")
        retro = VGroup(txt("retropropagación: la misma estructura,", 18, MUTED), txt("de la salida hacia la entrada", 18, MUTED)).arrange(DOWN, buff=0.06)
        retro.to_edge(DOWN, buff=0.35)
        atras = VGroup(*[CurvedArrow(nodos[k + 1].get_bottom() + DOWN * 0.05, nodos[k].get_bottom() + DOWN * 0.05, angle=-0.6, color=AMBER, stroke_width=2)
                         for k in range(3)])
        self.play(FadeIn(retro), Create(atras), run_time=1.0)
        self.cierre()


class E08Hessiano(V010_3D):
    numero = 8

    def construct(self):
        self.set_camera_orientation(phi=64 * DEGREES, theta=-50 * DEGREES, zoom=0.95)
        ax = ejes3d(z_max=9)
        sup = superficie(ax, F, opacidad=0.4)
        self.add(ax, sup)
        self.cue("no toda la forma de la superficie")
        plano = Surface(lambda u, v: ax.c2p(u, v, 2 * u + 4 * v - 3), u_range=[0.4, 1.6], v_range=[0.5, 1.5], resolution=(4, 4),
                        fill_color=ManimColor(AMBER), fill_opacity=0.35, checkerboard_colors=[ManimColor(AMBER), ManimColor(AMBER)])
        self.play(Create(plano), run_time=1.0)
        self.cue("la curvatura es igual en todas las direcciones")
        cx = ParametricFunction(lambda t: ax.c2p(t, 0, F(t, 0)), t_range=[-1.6, 1.6], color=CYAN, stroke_width=5)
        cy = ParametricFunction(lambda t: ax.c2p(0, t, F(0, t)), t_range=[-1.6, 1.6], color=VIOLET, stroke_width=5)
        self.play(FadeOut(plano), Create(cx), Create(cy), run_time=1.4)
        r = VGroup(tex(r"f_{xx}=2", 0.6, CYAN), tex(r"f_{yy}=4", 0.6, VIOLET)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_corner(UL, buff=0.4)
        self.add_fixed_in_frame_mobjects(r)
        self.play(FadeIn(r), run_time=0.5)
        self.cue("reúne las segundas derivadas")
        H = VGroup(tex(r"H_f=", 0.65), mat([[r"f_{xx}", r"f_{xy}"], [r"f_{yx}", r"f_{yy}"]], scale=0.62), tex(r"=\begin{pmatrix}2&0\\0&4\end{pmatrix}", 0.65, AMBER))
        H.arrange(RIGHT, buff=0.1).to_corner(UR, buff=0.4)
        self.add_fixed_in_frame_mobjects(H)
        self.play(FadeIn(H), run_time=0.8)
        self.cue("una aproximación cuadrática")
        cuad = tex(r"f(x+h)\approx f(x)+\nabla f^\top h+\tfrac12h^\top H_f\,h", 0.58).to_edge(DOWN, buff=0.5)
        self.add_fixed_in_frame_mobjects(cuad)
        self.play(FadeIn(cuad), run_time=0.7)
        self.cue("un valle, una cima o una silla")
        formas = txt("valle · cima · silla: en V011", 18, MUTED).next_to(cuad, UP, buff=0.2)
        self.add_fixed_in_frame_mobjects(formas)
        self.play(FadeIn(formas), run_time=0.5)
        self.cierre()


class E09NewtonSistemas(V010):
    numero = 9

    def construct(self):
        self.add(titulo("el Jacobiano guía la búsqueda de una raíz"))
        ax = NumberPlane(x_range=[-1.5, 1.5, 0.5], y_range=[-1.5, 1.5, 0.5], x_length=5.0, y_length=5.0,
                         background_line_style={"stroke_color": GRID, "stroke_opacity": 0.4}, axis_config={"stroke_color": MUTED}).to_edge(LEFT, buff=0.7).shift(DOWN * 0.4)
        circ = ParametricFunction(lambda t: ax.c2p(np.cos(t), np.sin(t)), t_range=[0, TAU], color=CYAN, stroke_width=3)
        recta = Line(ax.c2p(-1.3, -1.5), ax.c2p(1.5, 1.3), color=VIOLET, stroke_width=3)
        self.add(ax)
        self.cue("un sistema de ecuaciones no lineales")
        self.play(Create(circ), Create(recta), run_time=1.0)
        sistema = tex(r"F(u,v)=\begin{pmatrix}u^2+v^2-1\\u-v-0.2\end{pmatrix}=0", 0.6).move_to(UP * 2.1).align_to(RIGHT * 1.0, LEFT)
        J = tex(r"J=\begin{pmatrix}2u&2v\\1&-1\end{pmatrix}", 0.6).next_to(sistema, DOWN, buff=0.3).align_to(sistema, LEFT)
        self.play(FadeIn(sistema), FadeIn(J), run_time=0.8)
        xs = newton_sistema([0.2, 1.2], 4)
        self.cue("cancele el residuo")
        paso = tex(r"J_F(x_k)\,s_k=-F(x_k),\quad x_{k+1}=x_k+s_k", 0.55, AMBER).next_to(J, DOWN, buff=0.3).align_to(sistema, LEFT)
        self.play(FadeIn(paso), run_time=0.7)
        puntos = VGroup(Dot(ax.c2p(*xs[0]), color=AMBER, radius=0.08))
        self.play(GrowFromCenter(puntos[0]), run_time=0.4)
        filas = VGroup()
        for k in range(4):
            a, b = xs[k], xs[k + 1]
            seg = Arrow(ax.c2p(*a), ax.c2p(*b), color=AMBER, buff=0, stroke_width=3)
            d = Dot(ax.c2p(*b), color=AMBER, radius=0.07)
            u, v = b
            r = np.linalg.norm([u * u + v * v - 1, u - v - 0.2])
            fila = tex(f"k={k + 1}:\\ \\|F\\|={r:.1e}", 0.5, MUTED)
            filas.add(fila)
            if k == 1:
                self.cue("no calculamos su inversa")
            self.play(GrowArrow(seg), FadeIn(d), run_time=0.6)
        filas.arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(paso, DOWN, buff=0.35).align_to(sistema, LEFT)
        self.play(FadeIn(filas), run_time=0.7)
        self.cue("es distinto del paso de Newton para minimizar")
        dif = VGroup(txt("raíces: F(x) = 0", 18, AMBER), txt("optimizar: ∇f(x) = 0 con el Hessiano", 18, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        dif.to_edge(DOWN, buff=0.3).to_edge(RIGHT, buff=0.4)
        self.play(FadeIn(dif), run_time=0.7)
        self.cierre()


class E10Incertidumbre(V010):
    numero = 10

    def construct(self):
        self.add(titulo("la incertidumbre también se transforma"))
        izq, der = LEFT * 4.6 + DOWN * 0.4, LEFT * 0.4 + DOWN * 0.4
        marco_i = Square(side_length=3.4, color=FAINT).move_to(izq)
        marco_d = Square(side_length=3.4, color=FAINT).move_to(der)
        r_i = tex(r"x,\ \Sigma_x", 0.6, CYAN).next_to(marco_i, UP, buff=0.15)
        r_d = tex(r"y=g(x),\ \Sigma_y", 0.6, AMBER).next_to(marco_d, UP, buff=0.15)
        rng = np.random.default_rng(3)
        muestras = rng.multivariate_normal([2, 3], SX, 160)
        esc_i, esc_d = 2.4, 0.9
        nube_i = VGroup(*[Dot(izq + esc_i * np.array([*(m - [2, 3]), 0]), radius=0.025, color=CYAN) for m in muestras])
        g = lambda m: np.array([m[0] + 2 * m[1], m[0] * m[1]])
        nube_d = VGroup(*[Dot(der + esc_d * np.array([*(g(m) - g([2, 3])), 0]), radius=0.025, color=AMBER) for m in muestras])
        self.cue("si las entradas tienen incertidumbre")
        self.play(FadeIn(marco_i), FadeIn(r_i), FadeIn(nube_i), run_time=1.0)
        e_i = elipse(SX, izq, esc_i * 1.5, CYAN)
        self.play(Create(e_i), run_time=0.6)
        self.cue("las salidas también")
        flecha = Arrow(marco_i.get_right(), marco_d.get_left(), color=MUTED, buff=0.1)
        self.play(FadeIn(marco_d), FadeIn(r_d), GrowArrow(flecha), TransformFromCopy(nube_i, nube_d), run_time=1.6)
        self.cue("aproximar cómo se transforma la covarianza")
        e_d = elipse(SY, der, esc_d * 1.5, AMBER)
        formula = tex(r"\Sigma_y\approx J\,\Sigma_x\,J^\top", 0.75).move_to(UP * 2.0).align_to(RIGHT * 2.5, LEFT)
        self.play(Create(e_d), Write(formula), run_time=1.0)
        datos = VGroup(tex(r"g=(x_1+2x_2,\ x_1x_2)", 0.48), tex(r"\mu=(2,3)", 0.48), tex(r"J=\begin{pmatrix}1&2\\3&2\end{pmatrix}", 0.5),
                       tex(r"\Sigma_y=\begin{pmatrix}0.44&0.56\\0.56&0.84\end{pmatrix}", 0.5, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        datos.next_to(formula, DOWN, buff=0.35).align_to(formula, LEFT)
        self.play(FadeIn(datos), run_time=0.8)
        self.cue("es una aproximación lineal local")
        aviso = VGroup(txt("aproximación lineal local:", 17, MUTED), txt("perturbaciones pequeñas", 17, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        aviso.next_to(datos, DOWN, buff=0.35).align_to(formula, LEFT)
        self.play(FadeIn(aviso), run_time=0.6)
        self.cierre()


class E11Decision(V010):
    numero = 11

    def construct(self):
        self.add(titulo("de la pendiente local a una decisión"))
        piezas = VGroup(VGroup(txt("parciales", 22, CYAN), tex(r"f_x,\ f_y", 0.6, CYAN)),
                        VGroup(txt("gradiente", 22, RED), tex(r"\nabla f", 0.6, RED)),
                        VGroup(txt("Hessiano", 22, VIOLET), tex(r"H_f", 0.6, VIOLET)))
        for p in piezas:
            p.arrange(DOWN, buff=0.2)
        cajas = VGroup(*[VGroup(RoundedRectangle(width=3.2, height=1.8, corner_radius=0.15, stroke_color=c, fill_color=PANEL, fill_opacity=0.6), p)
                         for p, c in zip(piezas, (CYAN, RED, VIOLET))]).arrange(RIGHT, buff=0.4).shift(UP * 0.8)
        for c in cajas:
            c[1].move_to(c[0])
        frases = ["las parciales describen", "el gradiente resume", "el Hessiano describe"]
        for f, c in zip(frases, cajas):
            self.cue(f)
            self.play(FadeIn(c), run_time=0.6)
        self.cue("decidir dónde conviene")
        aprox = tex(r"f(x+h)\approx f(x)+\nabla f^\top h+\tfrac12\,h^\top H_f\,h", 0.7).shift(DOWN * 1.2)
        self.play(Write(aprox), run_time=1.2)
        self.cue("en el siguiente video")
        puente = txt("V011: minimizar, maximizar y respetar restricciones", 19, AMBER).to_edge(DOWN, buff=0.5)
        flecha = Arrow(LEFT * 1.0, RIGHT * 1.0, color=CYAN).next_to(puente, UP, buff=0.2)
        r_f = tex(r"-\nabla f", 0.5, CYAN).next_to(flecha, UP, buff=0.05)
        self.play(FadeIn(puente), GrowArrow(flecha), FadeIn(r_f), run_time=0.8)
        self.cierre()
