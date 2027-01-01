"""V015 — Qué información sobrevive a una transformación. Ocho escenas.

Guion canónico: ``Guiones/V015_SUBESPACIOS_ORTOGONALIDAD`` (Matemáticas Aplicadas III).
Matriz A₁ del Cuaderno 2, proyección y Gram–Schmidt del Cuaderno 3; los valores se recalculan aquí.
"""

from __future__ import annotations

import itertools

import numpy as np
from manim import *

from estudio.estilo import AMBER, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada, Narrada3D

A = np.array([[1, -2, -2], [3, -6, -6.0]])
assert np.linalg.matrix_rank(A) == 1
assert np.allclose(A @ [2, 1, 0], 0) and np.allclose(A @ [2, 0, 1], 0) and np.allclose(A.T @ [-3, 1], 0)

Q = np.column_stack([np.array([1, 1, 1]) / np.sqrt(3), np.array([1, 0, -1]) / np.sqrt(2)])
BV = np.array([2, -1, 2.0])
PV = Q @ Q.T @ BV
RV = BV - PV
assert np.allclose(PV, [1, 1, 1]) and np.allclose(RV, [1, -2, 1]) and np.allclose(Q.T @ RV, 0)


def _qr_errores(eps=1e-8):
    L = np.array([[1, 1, 1], [eps, 0, 0], [0, eps, 0], [0, 0, eps]])

    def cgs(M, dos=False):
        Qm = np.zeros_like(M)
        for j in range(M.shape[1]):
            v = M[:, j] - Qm[:, :j] @ (Qm[:, :j].T @ M[:, j])
            if dos:
                v = v - Qm[:, :j] @ (Qm[:, :j].T @ v)
            Qm[:, j] = v / np.linalg.norm(v)
        return Qm

    def mgs(M):
        Qm = M.copy()
        for j in range(M.shape[1]):
            for i in range(j):
                Qm[:, j] -= (Qm[:, i] @ Qm[:, j]) * Qm[:, i]
            Qm[:, j] /= np.linalg.norm(Qm[:, j])
        return Qm

    I = np.eye(3)
    return [np.linalg.norm(Qm.T @ Qm - I, 2) for Qm in (cgs(L), mgs(L), cgs(L, True), np.linalg.qr(L)[0])]


ERRQ = _qr_errores()
assert abs(ERRQ[0] - 0.5) < 1e-3 and 5e-9 < ERRQ[1] < 1e-8 and ERRQ[2] < 1e-16 and ERRQ[3] < 1e-15

E1, E2, E3 = np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])
OBL = np.array([[0.62, 0.0], [-0.32, -0.30], [0.0, 0.62]])  # proyección oblicua de R³ en el plano de la pantalla


def r3(v, origen=ORIGIN):
    x, y = np.array(v, dtype=float) @ OBL
    return origen + np.array([x, y, 0])


def ejes_r3(origen, largo=2.3):
    g = VGroup()
    for e, nom in [(E1, "x_1"), (E2, "x_2"), (E3, "x_3")]:
        g.add(Arrow(r3(-e * largo * 0.55, origen), r3(e * largo, origen), buff=0, color=GRID, stroke_width=2,
                    max_tip_length_to_length_ratio=0.06))
        g.add(tex(nom, 0.5, MUTED).next_to(r3(e * largo, origen), UR * 0.4, buff=0.05))
    return g


class E01Comprime(Narrada):
    episodio, numero = "V015", 1

    def construct(self):
        self.add(titulo("Tres dimensiones entran; una dirección sale"))
        o3 = LEFT * 3.9 + DOWN * 0.4
        ax3 = ejes_r3(o3)
        puntos = list(itertools.product([-1, 0, 1], repeat=3))
        nube = VGroup(*[Dot(r3(np.array(p) * 0.85, o3), radius=0.05, color=CYAN) for p in puntos])
        ax2 = Axes(x_range=[-6, 6, 2], y_range=[-16, 16, 4], x_length=3.6, y_length=4.8,
                   axis_config={"color": GRID, "stroke_width": 2}, tips=False).move_to(RIGHT * 3.6 + DOWN * 0.4)
        r2 = tex(r"\mathbb{R}^2", 0.7, MUTED).next_to(ax2, UP, buff=0.1)
        r3l = tex(r"\mathbb{R}^3", 0.7, MUTED).move_to(o3 + UP * 2.4)
        flecha = Arrow(LEFT * 1.2, RIGHT * 1.0, color=AMBER).shift(DOWN * 0.4)
        am = tex(r"A=\begin{pmatrix}1&-2&-2\\3&-6&-6\end{pmatrix}", 0.6).next_to(flecha, UP, buff=0.2)
        aviso = nota("Mapa lineal definido por la matriz, no una reducción física del espacio", size=14).to_edge(DOWN, buff=0.25)
        self.cue("Imagina que un sistema recibe tres cantidades")
        self.play(FadeIn(ax3), FadeIn(r3l), LaggedStart(*[FadeIn(d) for d in nube], lag_ratio=0.02), run_time=1.6)
        self.cue("solo entrega dos mediciones")
        self.play(Create(ax2), FadeIn(r2), GrowArrow(flecha), Write(am), FadeIn(aviso), run_time=1.4)
        self.cue("las dos filas de la matriz son múltiplos")
        self.play(Indicate(am, color=AMBER), run_time=1.0)
        self.cue("ambas se mueven siempre en la misma dirección")
        imgs = VGroup(*[Dot(ax2.c2p(*(A @ p)), radius=0.06, color=AMBER) for p in puntos])
        self.play(LaggedStart(*[TransformFromCopy(d, i) for d, i in zip(nube, imgs)], lag_ratio=0.03), run_time=2.4)
        self.cue("La imagen completa no llena el plano")
        recta = ax2.plot(lambda s: 3 * s, x_range=[-5.3, 5.3], color=AMBER, stroke_width=3)
        et = tex(r"\operatorname{gen}\{(1,3)\}", 0.6, AMBER).next_to(ax2.c2p(5, 15), LEFT, buff=0.2)
        self.play(Create(recta), FadeIn(et), run_time=1.0)
        self.cue("Eso significa que el sistema comprime información")
        cuenta = txt("27 entradas distintas; sus imágenes caen en una recta", 18, MUTED).next_to(ax2, DOWN, buff=0.15)
        self.play(FadeIn(cuenta), run_time=0.6)
        self.cue("Hay cambios en la entrada que no alteran la salida")
        a, b = np.array([0, 0, 0]), np.array([1, 1, -0.5]) * 0.85
        d1 = Dot(r3(a, o3), color=RED, radius=0.08)
        d2 = Dot(r3(b, o3), color=RED, radius=0.08)
        self.play(FadeIn(d1), FadeIn(d2), Flash(ax2.c2p(0, 0), color=RED), run_time=1.0)
        self.cierre()


class E02CuatroSubespacios(Narrada):
    episodio, numero = "V015", 2

    def construct(self):
        self.add(titulo("Los cuatro subespacios responden preguntas distintas"))
        preguntas = VGroup(*[txt(s, 17, c) for s, c in [
            ("¿Qué salidas puede producir?", AMBER), ("¿Qué entradas se pierden?", VIOLET),
            ("¿Qué direcciones de entrada distingue?", CYAN), ("¿Qué relaciones entre salidas son redundantes?", MINT)]])
        preguntas.arrange_in_grid(rows=2, cols=2, buff=(0.6, 0.15)).next_to(titulo("x"), DOWN, buff=0.3)
        frases = ["Qué salidas puede producir", "Qué entradas se pierden", "Qué direcciones de entrada distingue", "Qué relaciones entre las ecuaciones"]
        for p, f in zip(preguntas, frases):
            self.cue(f)
            self.play(FadeIn(p, shift=DOWN * 0.1), run_time=0.6)
        o3 = LEFT * 3.6 + DOWN * 1.2
        ax3 = ejes_r3(o3, 2.0)
        div = DashedLine(UP * 0.9, DOWN * 3.7, color=FAINT)
        ax2 = NumberPlane(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=3.6, y_length=3.6,
                          background_line_style={"stroke_color": FAINT, "stroke_width": 1},
                          axis_config={"stroke_color": GRID}).move_to(RIGHT * 2.6 + DOWN * 1.5)
        et3 = VGroup(txt("entrada", 16, MUTED), tex(r"\mathbb{R}^3", 0.6, MUTED)).arrange(RIGHT, buff=0.15).move_to(LEFT * 5.6 + UP * 0.4)
        et2 = VGroup(txt("salida", 16, MUTED), tex(r"\mathbb{R}^2", 0.6, MUTED)).arrange(RIGHT, buff=0.15).next_to(ax2, LEFT, buff=0.3).shift(UP * 1.4)
        self.cue("Para la matriz del cuaderno")
        self.play(FadeIn(ax3), Create(div), Create(ax2), FadeIn(et3), FadeIn(et2), run_time=1.2)
        self.cue("La imagen de A es la recta")
        ca = Line(ax2.c2p(-1, -3), ax2.c2p(1, 3), color=AMBER, stroke_width=4)
        lca = tex(r"C(A)=\operatorname{gen}\{(1,3)\}", 0.5, AMBER).next_to(ax2, RIGHT, buff=0.15).shift(UP * 1.2)
        self.play(Create(ca), Write(lca), Indicate(preguntas[0], color=AMBER), run_time=1.2)
        self.cue("El núcleo contiene las entradas")
        u, v = np.array([2, 1, 0.0]) * 0.5, np.array([2, 0, 1.0]) * 0.5
        plano = Polygon(*[r3(p, o3) for p in (-u - v, u - v, u + v, -u + v)], color=VIOLET, fill_color=VIOLET,
                        fill_opacity=0.25, stroke_width=1.5)
        self.play(FadeIn(plano), Indicate(preguntas[1], color=VIOLET), run_time=1.0)
        self.cue("los vectores dos, uno, cero y dos, cero, uno")
        fu = Arrow(r3([0, 0, 0], o3), r3(u * 1.6, o3), buff=0, color=VIOLET, stroke_width=3)
        fv = Arrow(r3([0, 0, 0], o3), r3(v * 1.6, o3), buff=0, color=VIOLET, stroke_width=3)
        lna = tex(r"N(A)=\operatorname{gen}\{(2,1,0),(2,0,1)\}", 0.5, VIOLET).move_to(LEFT * 3.6 + DOWN * 3.1)
        self.play(GrowArrow(fu), GrowArrow(fv), Write(lna), run_time=1.2)
        self.cue("forman el espacio fila")
        w = np.array([1, -2, -2.0]) / 3
        fila = Line(r3(-w * 2.4, o3), r3(w * 2.4, o3), color=CYAN, stroke_width=4)
        lfi = tex(r"C(A^{\mathsf T})=\operatorname{gen}\{(1,-2,-2)\}", 0.5, CYAN).move_to(LEFT * 3.6 + DOWN * 3.55)
        self.play(Create(fila), Write(lfi), Indicate(preguntas[2], color=CYAN), run_time=1.2)
        self.cue("Los espacios columna y núcleo izquierdo viven en erre dos")
        nat = Line(ax2.c2p(-3, 1), ax2.c2p(3, -1), color=MINT, stroke_width=4)
        lnat = tex(r"N(A^{\mathsf T})=\operatorname{gen}\{(-3,1)\}", 0.5, MINT).next_to(lca, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(Create(nat), Write(lnat), Indicate(preguntas[3], color=MINT), run_time=1.2)
        self.cue("No son cuatro nombres para lo mismo")
        rango = tex(r"\operatorname{rango}A = 1", 0.6).next_to(lnat, DOWN, buff=0.35, aligned_edge=LEFT)
        self.play(Write(rango), run_time=0.8)
        self.cierre()


class E03Bases(Narrada):
    episodio, numero = "V015", 3

    def construct(self):
        self.add(titulo("Rango, independencia y bases"))
        ax = NumberPlane(x_range=[-3, 2, 1], y_range=[-7, 4, 1], x_length=3.4, y_length=5.2,
                         background_line_style={"stroke_color": FAINT, "stroke_width": 1},
                         axis_config={"stroke_color": GRID}).move_to(LEFT * 3.6 + DOWN * 0.4)
        self.cue("Una base es un conjunto de direcciones")
        self.play(Create(ax), run_time=1.0)
        cols = [(np.array([1, 3]), CYAN, "(1,3)"), (np.array([-2, -6]), VIOLET, "(-2,-6)"), (np.array([-2, -6]), RED, "(-2,-6)")]
        flechas = VGroup(*[Arrow(ax.c2p(0, 0), ax.c2p(*c), buff=0, color=k, stroke_width=5 - 1.5 * i) for i, (c, k, _) in enumerate(cols)])
        rot = VGroup(tex(r"a_1=(1,3)", 0.6, CYAN), tex(r"a_2=(-2,-6)", 0.6, VIOLET), tex(r"a_3=(-2,-6)", 0.6, RED)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        rot.move_to(RIGHT * 0.9 + UP * 1.6)
        self.play(LaggedStart(*[GrowArrow(f) for f in flechas], lag_ratio=0.3), FadeIn(rot), run_time=1.6)
        self.cue("Si una columna puede construirse como combinación")
        rel = tex(r"a_2 = a_3 = -2\,a_1", 0.7, AMBER).next_to(rot, RIGHT, buff=0.6)
        self.play(Write(rel), run_time=1.0)
        self.play(FadeOut(flechas[1]), FadeOut(flechas[2]), rot[1].animate.set_opacity(0.3), rot[2].animate.set_opacity(0.3), run_time=1.0)
        base = tex(r"\text{base de } C(A):\ \{(1,3)\}", 0.7, CYAN).next_to(rot, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(Write(base), run_time=0.8)
        self.cue("El rango cuenta cuántas columnas independientes")
        rn = tex(r"\operatorname{rango}A = 1", 0.75).next_to(base, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(Write(rn), run_time=0.8)
        self.cue("El teorema rango-nulidad completa la cuenta")
        t1 = tex(r"\operatorname{rango}A + \dim N(A) = 1 + 2 = 3\ \text{columnas}", 0.7, VIOLET).next_to(rn, DOWN, buff=0.35, aligned_edge=LEFT)
        self.play(Write(t1), run_time=1.2)
        self.cue("Para el núcleo izquierdo")
        t2 = tex(r"\operatorname{rango}A + \dim N(A^{\mathsf T}) = 1 + 1 = 2\ \text{filas}", 0.7, MINT).next_to(t1, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(Write(t2), run_time=1.2)
        self.cue("La independencia no es una propiedad decorativa")
        msg = txt("Con una base, las coordenadas de cada vector son únicas", 19, AMBER).to_edge(DOWN, buff=0.3).shift(RIGHT * 1.5)
        self.play(FadeIn(msg), run_time=0.8)
        self.cierre()


def _marca_recta(p, d1, d2, lado=0.22, color=WHITE):
    d1, d2 = np.array(d1) / np.linalg.norm(d1), np.array(d2) / np.linalg.norm(d2)
    pts = [p + lado * d1, p + lado * (d1 + d2), p + lado * d2]
    return VMobject(color=color, stroke_width=2).set_points_as_corners(pts)


class E04Proyeccion(Narrada3D):
    episodio, numero = "V015", 4

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-28 * DEGREES, zoom=1.25)
        tit = titulo("La ortogonalidad separa lo explicable de lo que queda")
        self.add_fixed_in_frame_mobjects(tit)
        ax = ThreeDAxes(x_range=[-2.5, 2.5, 1], y_range=[-2.5, 2.5, 1], z_range=[-2, 2.5, 1], x_length=5, y_length=5, z_length=4.5,
                        axis_config={"color": GRID, "stroke_width": 1.5})
        q1, q2 = Q[:, 0], Q[:, 1]
        s = 1.9
        plano = Polygon(*[ax.c2p(*(a * q1 + b * q2)) for a, b in ((-s, -s), (s, -s), (s, s), (-s, s))],
                        color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=1)
        self.cue("Cuando buscamos la parte de un vector")
        self.play(Create(ax), FadeIn(plano), run_time=1.4)
        fb = Arrow3D(ax.c2p(0, 0, 0), ax.c2p(*BV), color=AMBER, thickness=0.025)
        lb = tex("b=(2,-1,2)", 0.6, AMBER).to_corner(UL).shift(DOWN * 0.9)
        self.add_fixed_in_frame_mobjects(lb)
        self.play(Create(fb), FadeIn(lb), run_time=1.0)
        self.cue("la proyección ortogonal elige el punto más cercano")
        fp = Arrow3D(ax.c2p(0, 0, 0), ax.c2p(*PV), color=CYAN, thickness=0.025)
        lp = tex("p=(1,1,1)", 0.6, CYAN).next_to(lb, DOWN, buff=0.2, aligned_edge=LEFT)
        self.add_fixed_in_frame_mobjects(lp)
        self.play(Create(fp), FadeIn(lp), run_time=1.0)
        self.cue("La diferencia entre el vector original y su proyección es el residuo")
        fr = Arrow3D(ax.c2p(*PV), ax.c2p(*BV), color=RED, thickness=0.02)
        lr = tex("r=b-p=(1,-2,1)", 0.6, RED).next_to(lp, DOWN, buff=0.2, aligned_edge=LEFT)
        self.add_fixed_in_frame_mobjects(lr)
        self.play(Create(fr), FadeIn(lr), run_time=1.0)
        self.cue("ese residuo es perpendicular al subespacio")
        marca = _marca_recta(ax.c2p(*PV), ax.c2p(*(PV + RV * 0.3)) - ax.c2p(*PV), ax.c2p(*(PV - q1)) - ax.c2p(*PV), 0.3, WHITE)
        self.play(Create(marca), run_time=0.6)
        self.cue("Si Q contiene columnas ortonormales")
        f1 = tex(r"P = QQ^{\mathsf T}", 0.7).to_corner(UR).shift(DOWN * 0.9)
        self.add_fixed_in_frame_mobjects(f1)
        self.play(FadeIn(f1), run_time=0.8)
        self.cue("El residuo queda fuera del subespacio")
        f2 = tex(r"Q^{\mathsf T} r = (0,\,0)", 0.7, RED).next_to(f1, DOWN, buff=0.25, aligned_edge=RIGHT)
        self.add_fixed_in_frame_mobjects(f2)
        self.play(FadeIn(f2), run_time=0.8)
        self.cue("No estamos borrando el residuo")
        sep = txt("b = parte explicada + parte que el modelo no representa", 19, AMBER).to_edge(DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(sep)
        self.play(FadeIn(sep), run_time=0.8)
        self.begin_ambient_camera_rotation(rate=0.08)
        self.cierre()


class E05GramSchmidt(Narrada):
    episodio, numero = "V015", 5

    def construct(self):
        self.add(titulo("Construir una base ortogonal"))
        ax = NumberPlane(x_range=[-0.3, 1.3, 0.5], y_range=[-0.3, 1.1, 0.5], x_length=5.6, y_length=4.9,
                         background_line_style={"stroke_color": FAINT, "stroke_width": 1},
                         axis_config={"stroke_color": GRID}).move_to(LEFT * 2.9 + DOWN * 0.5)
        th = ValueTracker(60.0)
        v1 = Arrow(ax.c2p(0, 0), ax.c2p(1, 0), buff=0, color=CYAN, stroke_width=5)
        lv1 = tex("v_1=q_1", 0.6, CYAN).next_to(ax.c2p(1, 0), DOWN, buff=0.15)

        def v2():
            t = np.radians(th.get_value())
            return np.array([np.cos(t), np.sin(t)])

        fv2 = always_redraw(lambda: Arrow(ax.c2p(0, 0), ax.c2p(*v2()), buff=0, color=VIOLET, stroke_width=5))
        lv2 = always_redraw(lambda: tex("v_2", 0.6, VIOLET).next_to(ax.c2p(*v2()), UP, buff=0.1))
        self.cue("Y si los vectores que recibimos")
        self.play(Create(ax), GrowArrow(v1), FadeIn(lv1), run_time=1.0)
        self.play(FadeIn(fv2), FadeIn(lv2), run_time=0.6)
        self.cue("le resta sus proyecciones")
        proy = always_redraw(lambda: DashedLine(ax.c2p(*v2()), ax.c2p(v2()[0], 0), color=MUTED))
        fu2 = always_redraw(lambda: Arrow(ax.c2p(v2()[0], 0), ax.c2p(*v2()), buff=0, color=AMBER, stroke_width=5,
                                          max_tip_length_to_length_ratio=0.25))
        self.play(FadeIn(proy), run_time=0.5)
        self.cue("conserva solo la parte nueva")
        self.play(FadeIn(fu2), run_time=0.6)
        form = VGroup(tex(r"u_2 = v_2 - (q_1\cdot v_2)\,q_1", 0.7), tex(r"q_2 = u_2/\|u_2\|", 0.7)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        form.move_to(RIGHT * 3.6 + UP * 1.9)
        self.play(Write(form[0]), run_time=1.0)
        self.cue("Después normaliza cada vector")
        self.play(Write(form[1]), run_time=0.8)
        lect = always_redraw(lambda: VGroup(tex(rf"\theta = {th.get_value():.0f}^\circ", 0.7, VIOLET),
                                            tex(rf"\|u_2\| = \sin\theta = {np.sin(np.radians(th.get_value())):.4f}", 0.7, AMBER)
                                            ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 0.1))
        self.play(FadeIn(lect), run_time=0.6)
        self.cue("Observa qué ocurre cuando dos vectores")
        tabla = VGroup()
        for t in (60, 25, 5, 1):
            self.play(th.animate.set_value(t), run_time=1.3)
            tabla.add(tex(rf"{t}^\circ \;\to\; {np.sin(np.radians(t)):.4f}", 0.6, MUTED))
            tabla.arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(RIGHT * 3.6 + DOWN * 1.9)
            self.add(tabla[-1])
        self.cue("En aritmética finita")
        aviso = txt("restar dos vectores casi iguales pierde cifras significativas", 18, RED).to_edge(DOWN, buff=0.25).shift(RIGHT * 1.6)
        self.play(FadeIn(aviso), run_time=0.8)
        self.cierre()


class E06QR(Narrada):
    episodio, numero = "V015", 6

    def construct(self):
        self.add(titulo("QR: una base ortonormal y una matriz triangular"))
        ec = tex("A = Q\\,R", 1.1).move_to(LEFT * 3.6 + UP * 2.0)
        self.cue("La factorización QR expresa una matriz")
        self.play(Write(ec), run_time=1.0)
        ax = NumberPlane(x_range=[-1.2, 1.2, 1], y_range=[-1.2, 1.2, 1], x_length=3.0, y_length=3.0,
                         background_line_style={"stroke_color": FAINT, "stroke_width": 1},
                         axis_config={"stroke_color": GRID}).move_to(LEFT * 4.6 + DOWN * 0.8)
        t = np.radians(30)
        q1 = Arrow(ax.c2p(0, 0), ax.c2p(np.cos(t), np.sin(t)), buff=0, color=CYAN)
        q2 = Arrow(ax.c2p(0, 0), ax.c2p(-np.sin(t), np.cos(t)), buff=0, color=VIOLET)
        ang = RightAngle(Line(ax.c2p(0, 0), ax.c2p(np.cos(t), np.sin(t))), Line(ax.c2p(0, 0), ax.c2p(-np.sin(t), np.cos(t))), length=0.25, color=WHITE)
        self.cue("Las columnas de Q son ortonormales")
        self.play(Create(ax), GrowArrow(q1), GrowArrow(q2), Create(ang), run_time=1.2)
        qi = tex(r"Q^{\mathsf T}Q = I", 0.75, CYAN).next_to(ax, RIGHT, buff=0.3).shift(UP * 0.6)
        self.play(Write(qi), run_time=0.8)
        self.cue("R es triangular superior")
        rm = tex(r"R=\begin{pmatrix} r_{11} & r_{12} & r_{13}\\ 0 & r_{22} & r_{23}\\ 0 & 0 & r_{33}\end{pmatrix}", 0.6, AMBER).next_to(qi, DOWN, buff=0.35)
        self.play(Write(rm), run_time=1.0)
        self.cue("el procedimiento clásico puede perder ortogonalidad")
        nombres = ["Gram–Schmidt clásico", "Gram–Schmidt modificado", "clásico con segunda pasada", "Householder"]
        colores = [RED, AMBER, MINT, CYAN]
        ejes = Axes(x_range=[-18, 0, 2], y_range=[0, 4, 1], x_length=5.0, y_length=3.0, tips=False,
                    axis_config={"color": GRID}, x_axis_config={"numbers_to_include": [-16, -12, -8, -4, 0], "font_size": 16}
                    ).move_to(RIGHT * 3.3 + DOWN * 0.7)
        cab = VGroup(tex(r"\|Q^{\mathsf T}Q-I\|_2", 0.6), txt("Läuchli,", 15, MUTED), tex(r"\varepsilon=10^{-8}", 0.55, MUTED)).arrange(RIGHT, buff=0.2).next_to(ejes, UP, buff=0.25)
        eje_x = tex(r"\log_{10}", 0.5, MUTED).next_to(ejes.x_axis, DOWN, buff=0.35)
        self.play(Create(ejes), FadeIn(cab), FadeIn(eje_x), run_time=0.8)
        barras = VGroup()
        for k, (n, c, e) in enumerate(zip(nombres, colores, ERRQ)):
            y = 3.5 - k
            barra = Rectangle(width=ejes.c2p(np.log10(e), 0)[0] - ejes.c2p(-18, 0)[0], height=0.42, stroke_width=0, fill_color=c, fill_opacity=0.85)
            barra.move_to(ejes.c2p(-18, y), aligned_edge=LEFT)
            lab = txt(f"{n}  {e:.1e}", 14, c).next_to(barra, RIGHT, buff=0.1) if k else txt(f"{n}  {e:.2f}", 14, "#071321").move_to(barra).align_to(barra, RIGHT).shift(LEFT * 0.12)
            barras.add(VGroup(barra, lab))
        self.play(GrowFromEdge(barras[0][0], LEFT), FadeIn(barras[0][1]), run_time=0.8)
        self.cue("El Gram–Schmidt modificado")
        for b in barras[1:]:
            self.play(GrowFromEdge(b[0], LEFT), FadeIn(b[1]), run_time=0.6)
        self.cue("La idea no es memorizar nombres")
        msg = txt("Q ortonormal no corrige el condicionamiento de A", 18, MUTED).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(msg), run_time=0.8)
        self.cierre()


class E07Ajuste(Narrada):
    episodio, numero = "V015", 7

    def construct(self):
        self.add(titulo("La conexión con ajustar datos"))
        ax = Axes(x_range=[-1.6, 1.6, 1], y_range=[-1.6, 2.8, 1], x_length=5.6, y_length=4.4,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 18}).move_to(LEFT * 2.8 + DOWN * 0.5)
        ts = [1, 0, -1]
        pts = VGroup(*[Dot(ax.c2p(t, b), color=AMBER, radius=0.09) for t, b in zip(ts, BV)])
        self.cue("Ahora podemos anticipar")
        self.play(Create(ax), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.2), run_time=1.4)
        self.cue("El mejor ajuste lineal será una proyección")
        recta = ax.plot(lambda t: 1.0, x_range=[-1.5, 1.5], color=CYAN, stroke_width=4)
        self.play(Create(recta), run_time=1.0)
        self.cue("El residuo será ortogonal a ese espacio")
        res = VGroup(*[DashedLine(ax.c2p(t, 1), ax.c2p(t, b), color=RED) for t, b in zip(ts, BV)])
        self.play(LaggedStart(*[Create(r) for r in res], lag_ratio=0.2), run_time=1.0)
        derecha = VGroup(tex(r"\min_x \|Ax-b\|_2", 0.8),
                         tex(r"A=\begin{pmatrix}1&1\\1&0\\1&-1\end{pmatrix},\; b=\begin{pmatrix}2\\-1\\2\end{pmatrix}", 0.6),
                         tex(r"p = (1,1,1),\quad r = (1,-2,1)", 0.65, CYAN),
                         tex(r"r \perp C(A)", 0.75, RED)).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.6 + DOWN * 0.2)
        self.play(Write(derecha[0]), FadeIn(derecha[1]), run_time=1.2)
        self.play(Write(derecha[2]), run_time=0.8)
        self.play(Write(derecha[3]), run_time=0.6)
        self.cue("Por eso las proyecciones y la ortogonalidad")
        self.play(Circumscribe(derecha[3], color=RED), run_time=1.2)
        self.cue("En el siguiente bloque")
        sig = txt("V016: de esta geometría a una solución estable", 18, MUTED).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(sig), run_time=0.6)
        self.cierre()


class E08Exploracion(Narrada):
    episodio, numero = "V015", 8

    def construct(self):
        self.add(titulo("Preparar la exploración"))
        piezas = VGroup(*[VGroup(panel(2.6, 1.0, c), txt(s, 20, c)) for s, c in
                          [("subespacio", CYAN), ("proyección", AMBER), ("residuo", RED), ("QR", VIOLET)]]).arrange(RIGHT, buff=0.55).shift(UP * 0.9)
        for p in piezas:
            p[1].move_to(p[0])
        conex = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.06, color=MUTED, stroke_width=2) for a, b in zip(piezas, piezas[1:])])
        self.cue("En los simuladores de subespacios")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in piezas], lag_ratio=0.25), run_time=1.4)
        self.play(LaggedStart(*[GrowArrow(c) for c in conex], lag_ratio=0.2), run_time=0.8)
        self.cue("En el Laboratorio dos")
        lab = txt("Laboratorio 2: regresión con datos de demanda eléctrica", 18, MUTED).next_to(piezas, DOWN, buff=0.6)
        self.play(FadeIn(lab), run_time=0.6)
        self.cue("predice qué debería ocurrir")
        pred = txt("Predice antes de mover un control", 22, AMBER).next_to(lab, DOWN, buff=0.5)
        self.play(Write(pred), run_time=1.0)
        self.cue("Después compara la predicción")
        comp = VGroup(*[txt(s, 18, c) for s, c in [("residuo", RED), ("ortogonalidad", CYAN), ("estabilidad de la base", VIOLET)]]).arrange(RIGHT, buff=0.6).next_to(pred, DOWN, buff=0.45)
        self.play(FadeIn(comp), run_time=0.8)
        self.cue("La pregunta no es solo si una factorización funciona")
        preg = txt("¿Qué información conserva y qué tan confiable es la representación?", 20, AMBER).to_edge(DOWN, buff=0.3)
        self.play(Write(preg), run_time=1.4)
        self.cierre()
