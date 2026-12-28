"""V011 — Optimización multivariable: paso, curvatura y restricciones. Diez escenas.

Guion canónico: ``Guiones/V011_MAII_U2_02_OPTIMIZACION_MULTIVARIABLE`` (Matemáticas Aplicadas II).
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.optimize import minimize

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from estudio.estilo import AMBER, BG, CYAN, GRID, MINT, MUTED, PANEL, RED, VIOLET, tex, titulo, txt
from estudio.narrado import Narrada, Narrada3D

F = lambda p: 4 * (p[0] - 1) ** 2 + (p[1] + 1) ** 2
G = lambda p: np.array([8 * (p[0] - 1), 2 * (p[1] + 1)])
X0 = np.array([2.8, 1.7])
ROSEN = lambda p: 100 * (p[1] - p[0] ** 2) ** 2 + (1 - p[0]) ** 2


def armijo(x, a=0.28, c=0.3):
    p = -G(x)
    intentos = []
    while F(x + a * p) > F(x) + c * a * G(x) @ p:
        intentos.append((a, F(x + a * p), F(x) + c * a * G(x) @ p, False))
        a /= 2
    intentos.append((a, F(x + a * p), F(x) + c * a * G(x) @ p, True))
    return intentos


def plano(x_range=(-2.2, 4.2), y_range=(-6, 4), ancho=3.84, alto=6.0, centro=LEFT * 3.6 + DOWN * 0.45):
    return NumberPlane(x_range=[*x_range, 1], y_range=[*y_range, 1], x_length=ancho, y_length=alto,
                       background_line_style={"stroke_color": GRID, "stroke_opacity": 0.35}, axis_config={"stroke_color": MUTED}).move_to(centro)


def contornos(ax, f_nivel, niveles, colores=(MINT, AMBER)):
    return VGroup(*[ParametricFunction(lambda t, c=c: ax.c2p(*f_nivel(c, t)), t_range=[0, TAU], stroke_width=2,
                                       color=interpolate_color(ManimColor(colores[0]), ManimColor(colores[1]), k / max(1, len(niveles) - 1)))
                    for k, c in enumerate(niveles)])


def elipses_f(ax, niveles=(1, 4, 9, 16, 25)):
    return contornos(ax, lambda c, t: (1 + np.sqrt(c) / 2 * np.cos(t), -1 + np.sqrt(c) * np.sin(t)), niveles)


class V011(Narrada):
    episodio = "V011"


class V011_3D(Narrada3D):
    episodio = "V011"


class E01UnPaso(V011):
    numero = 1

    def construct(self):
        ax = plano()
        niv = elipses_f(ax, (1, 4, 9, 16, 20.25, 25))
        self.cue("reducir su función de pérdida")
        self.play(Create(ax), Create(niv), run_time=1.4)
        formula = tex(r"f=4(x-1)^2+(y+1)^2", 0.65).move_to(UP * 2.6).align_to(RIGHT * 0.9, LEFT)
        self.play(FadeIn(formula), run_time=0.5)
        self.cue("dos coma ocho, uno coma siete")
        p0 = Dot(ax.c2p(*X0), color=AMBER, radius=0.1)
        self.play(GrowFromCenter(p0), run_time=0.5)
        self.cue("cero coma doce")
        x1 = X0 - 0.12 * G(X0)
        t1 = Arrow(ax.c2p(*X0), ax.c2p(*x1), color=MINT, buff=0, stroke_width=4)
        self.play(GrowArrow(t1), run_time=0.9)
        self.cue("cero coma veintiocho")
        x2 = X0 - 0.28 * G(X0)
        t2 = Arrow(ax.c2p(*X0), ax.c2p(*x2), color=RED, buff=0, stroke_width=4)
        self.play(GrowArrow(t2), run_time=0.9)
        self.cue("empeoramos")
        datos = VGroup(tex(r"f(2.8,1.7)=20.25", 0.55, AMBER), tex(r"\alpha=0.12:\ (1.072,\,1.052),\ f=4.23144", 0.5, MINT),
                       tex(r"\alpha=0.28:\ (-1.232,\,0.188),\ f=21.33864", 0.5, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        datos.next_to(formula, DOWN, buff=0.4).align_to(formula, LEFT)
        self.play(FadeIn(datos), run_time=0.9)
        self.cue("cuánto avanzar")
        pregunta = txt("dirección + tamaño de paso", 22, AMBER).next_to(datos, DOWN, buff=0.5).align_to(formula, LEFT)
        self.play(FadeIn(pregunta), run_time=0.5)
        self.cierre()


class E02Direccion(V011):
    numero = 2

    def construct(self):
        self.add(titulo("el gradiente indica hacia dónde bajar"))
        ax = plano()
        niv = elipses_f(ax)
        self.add(ax, niv)
        q = np.array([2.0, 1.0])
        p = Dot(ax.c2p(*q), color=AMBER, radius=0.09)
        self.cue("apunta hacia el crecimiento más rápido")
        dirs = VGroup()
        g = G(q) / np.linalg.norm(G(q))
        for a in np.linspace(0, TAU, 17)[:-1]:
            u = np.array([np.cos(a), np.sin(a)])
            dirs.add(Arrow(ax.c2p(*q), ax.c2p(*(q + 0.8 * u)), buff=0, stroke_width=2.5,
                           color=interpolate_color(ManimColor(CYAN), ManimColor(RED), (u @ g + 1) / 2)))
        self.play(GrowFromCenter(p), LaggedStart(*[GrowArrow(d) for d in dirs], lag_ratio=0.05), run_time=1.4)
        self.cue("su opuesto")
        sube = Arrow(ax.c2p(*q), ax.c2p(*(q + 1.1 * g)), color=RED, buff=0, stroke_width=5)
        baja = Arrow(ax.c2p(*q), ax.c2p(*(q - 1.1 * g)), color=CYAN, buff=0, stroke_width=5)
        self.play(FadeOut(dirs), GrowArrow(sube), GrowArrow(baja), run_time=0.8)
        formulas = VGroup(tex(r"p_k=-\nabla f(x_k)", 0.65, CYAN), tex(r"D_uf=\nabla f\cdot u,\ \|u\|=1", 0.6)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        formulas.move_to(UP * 1.8).align_to(RIGHT * 0.9, LEFT)
        self.play(FadeIn(formulas), run_time=0.6)
        self.cue("perpendicular al contorno")
        self.play(Indicate(niv[3], color=AMBER), run_time=0.8)
        self.cue("en un valle estrecho")
        ax2 = plano(x_range=(-3, 3), y_range=(-1, 1), ancho=5.0, alto=1.8, centro=RIGHT * 3.4 + DOWN * 1.8)
        valle = contornos(ax2, lambda c, t: (np.sqrt(c) * np.cos(t), np.sqrt(c) / 6 * np.sin(t)), (1, 3, 6))
        zz = [np.array([2.6, 0.4])]
        for _ in range(7):
            x = zz[-1]
            zz.append(x - 0.025 * np.array([2 * x[0], 72 * x[1]]))
        zig = VMobject(color=AMBER, stroke_width=3).set_points_as_corners([ax2.c2p(*z) for z in zz])
        self.play(FadeIn(ax2), Create(valle), run_time=0.8)
        self.cue("producir zigzags")
        self.play(Create(zig), run_time=1.4)
        self.cierre()


class E03TamanoPaso(V011):
    numero = 3

    def construct(self):
        self.add(titulo("dirección y tamaño de paso"))
        ax = plano()
        self.add(ax, elipses_f(ax))
        regla = tex(r"x_{k+1}=x_k-\alpha_k\nabla f(x_k)", 0.75).move_to(UP * 2.2).align_to(RIGHT * 0.9, LEFT)
        self.cue("la actualización es sencilla")
        self.play(Write(regla), run_time=1.0)
        p0 = Dot(ax.c2p(*X0), color=AMBER, radius=0.09)
        self.add(p0)
        filas = VGroup()
        for frase, a, color in [("demasiado pequeño", 0.02, MUTED), ("demasiado grande", 0.12, MINT), ("incluso aumentar el objetivo", 0.28, RED)]:
            self.cue(frase)
            x = X0 - a * G(X0)
            self.play(GrowArrow(Arrow(ax.c2p(*X0), ax.c2p(*x), color=color, buff=0, stroke_width=4)), run_time=0.8)
            fila = tex(f"\\alpha={a:g}:\\ f={F(x):.3f}", 0.58, color)
            filas.add(fila)
            filas.arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(regla, DOWN, buff=0.45).align_to(regla, LEFT)
            self.play(FadeIn(fila), run_time=0.4)
        self.cue("revisan el paso")
        aviso = VGroup(txt("una constante puede servir en una región", 17, MUTED), txt("y fallar en otra", 17, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        aviso.next_to(filas, DOWN, buff=0.4).align_to(regla, LEFT)
        self.play(FadeIn(aviso), run_time=0.6)
        self.cierre()


class E04Armijo(V011):
    numero = 4

    def construct(self):
        self.add(titulo("Armijo: avanzar lo suficiente"))
        ax = plano()
        self.add(ax, elipses_f(ax))
        cond = tex(r"f(x+\alpha p)\le f(x)+c\,\alpha\,\nabla f(x)^\top p", 0.62).move_to(UP * 2.3).align_to(RIGHT * 0.7, LEFT)
        parametros = tex(r"p=-\nabla f(x),\quad c=0.3,\quad \alpha\leftarrow\alpha/2", 0.52, MUTED).next_to(cond, DOWN, buff=0.2).align_to(cond, LEFT)
        self.cue("prueba un paso")
        self.play(Write(cond), FadeIn(parametros), run_time=1.2)
        p0 = Dot(ax.c2p(*X0), color=AMBER, radius=0.09)
        self.add(p0)
        intentos = armijo(X0)
        tarjetas = VGroup()
        frases = ["si no lo es", "vuelve a probar"]
        for k, (a, real, exig, ok) in enumerate(intentos):
            color = MINT if ok else RED
            x = X0 + a * (-G(X0))
            flecha = Arrow(ax.c2p(*X0), ax.c2p(*x), color=color, buff=0, stroke_width=4)
            t = VGroup(tex(f"\\alpha={a:g}", 0.55, color), tex(f"f={real:.3f}\\ \\text{{vs}}\\ {exig:.3f}", 0.5, color),
                       txt("aceptado" if ok else "rechazado", 17, color)).arrange(RIGHT, buff=0.3)
            tarjetas.add(t)
            tarjetas.arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(parametros, DOWN, buff=0.5).align_to(cond, LEFT)
            if k < len(frases):
                self.cue(frases[k])
            self.play(GrowArrow(flecha), FadeIn(t), run_time=0.9)
        self.cue("no es una penalización")
        nota_a = VGroup(txt("mecanismo para no confiar demasiado", 17, MUTED), txt("en la aproximación local", 17, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        nota_a.next_to(tarjetas, DOWN, buff=0.4).align_to(cond, LEFT)
        self.play(FadeIn(nota_a), run_time=0.6)
        self.cierre()


class E05Curvatura(V011_3D):
    numero = 5

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-90 * DEGREES, zoom=0.75)
        formas = [(lambda u, v: 0.5 * (u * u + v * v), MINT, "mínimo", r"\lambda_1,\lambda_2>0"),
                  (lambda u, v: -0.5 * (u * u + v * v), RED, "máximo", r"\lambda_1,\lambda_2<0"),
                  (lambda u, v: 0.5 * (u * u - v * v), AMBER, "silla", r"\lambda_1>0>\lambda_2")]
        grupo = VGroup()
        for k, (f, c, nombre, eig) in enumerate(formas):
            ax = ThreeDAxes(x_range=[-1.3, 1.3, 1], y_range=[-1.3, 1.3, 1], z_range=[-1, 1, 1], x_length=2.6, y_length=2.6, z_length=2.0,
                            axis_config={"color": GRID, "stroke_width": 1.5})
            sup = Surface(lambda u, v, f=f, ax=ax: ax.c2p(u, v, f(u, v)), u_range=[-1.2, 1.2], v_range=[-1.2, 1.2], resolution=(12, 12),
                          fill_color=ManimColor(c), fill_opacity=0.6, checkerboard_colors=[ManimColor(c), interpolate_color(ManimColor(c), ManimColor(BG), 0.35)],
                          stroke_color=ManimColor(BG), stroke_width=0.3)
            g = VGroup(ax, sup).shift(np.array([(k - 1) * 3.8, 0, 0]))
            grupo.add(g)
        self.cue("un mínimo, un máximo o una silla")
        self.play(LaggedStart(*[Create(g) for g in grupo], lag_ratio=0.3), run_time=2.0)
        rotulos = VGroup(*[VGroup(txt(n, 20, c), tex(e, 0.5, c)).arrange(DOWN, buff=0.08) for _, c, n, e in formas]).arrange(RIGHT, buff=2.6).to_edge(DOWN, buff=0.5)
        self.add_fixed_in_frame_mobjects(rotulos)
        self.cue("en más de una dirección")
        self.play(FadeIn(rotulos), run_time=0.8)
        self.cue("el Hessiano reúne")
        H = tex(r"\nabla f(x^\ast)=0,\quad H_f(x^\ast)\ \text{simétrico}", 0.6).to_corner(UL, buff=0.35)
        self.add_fixed_in_frame_mobjects(H)
        self.play(FadeIn(H), run_time=0.6)
        self.cue("si alguno es cero")
        cero = txt("algún λ = 0: el criterio puede no decidir", 17, MUTED).to_corner(UR, buff=0.4)
        self.add_fixed_in_frame_mobjects(cero)
        self.play(FadeIn(cero), run_time=0.5)
        self.begin_ambient_camera_rotation(rate=0.1)
        self.cierre()


class E06Newton(V011):
    numero = 6

    def construct(self):
        self.add(titulo("Newton usa la curvatura"))
        ax = plano()
        self.add(ax, elipses_f(ax))
        modelo = tex(r"f(x+s)\approx f(x)+\nabla f^\top s+\tfrac12 s^\top H s", 0.58).move_to(UP * 2.3).align_to(RIGHT * 0.6, LEFT)
        self.cue("un modelo cuadrático")
        self.play(Write(modelo), run_time=1.1)
        self.cue("un sistema lineal")
        sist = tex(r"H\,s=-\nabla f", 0.75, AMBER).next_to(modelo, DOWN, buff=0.35).align_to(modelo, LEFT)
        self.play(Write(sist), run_time=0.8)
        H = np.diag([8.0, 2.0])
        s = np.linalg.solve(H, -G(X0))
        p0 = Dot(ax.c2p(*X0), color=AMBER, radius=0.09)
        self.add(p0)
        self.cue("el paso de Newton para optimización")
        newton = Arrow(ax.c2p(*X0), ax.c2p(*(X0 + s)), color=AMBER, buff=0, stroke_width=5)
        grad = Arrow(ax.c2p(*X0), ax.c2p(*(X0 - 0.12 * G(X0))), color=CYAN, buff=0, stroke_width=4)
        self.play(GrowArrow(grad), run_time=0.6)
        self.play(GrowArrow(newton), run_time=0.8)
        ley = VGroup(txt("gradiente (α = 0.12)", 17, CYAN), txt("Newton: llega a (1, −1) en un paso", 17, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        ley.next_to(sist, DOWN, buff=0.35).align_to(modelo, LEFT)
        self.play(FadeIn(ley), run_time=0.6)
        self.cue("definido positivo")
        cond = VGroup(txt("H definido positivo: paso de descenso", 17, MINT), txt("indefinido o casi singular:", 17, RED),
                      txt("regiones de confianza, modificar curvatura", 17, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        cond.next_to(ley, DOWN, buff=0.35).align_to(modelo, LEFT)
        self.play(FadeIn(cond[0]), run_time=0.5)
        self.cue("hacen falta salvaguardas")
        self.play(FadeIn(cond[1:]), run_time=0.6)
        self.cierre()


class E07BFGS(V011):
    numero = 7

    def construct(self):
        self.add(titulo("BFGS aprende la curvatura"))
        ax = plano(x_range=(-2, 2), y_range=(-1, 3), ancho=5.0, alto=5.0, centro=LEFT * 3.0 + DOWN * 0.4)
        niveles = VGroup()
        xs, ys = np.meshgrid(np.linspace(-2, 2, 161), np.linspace(-1, 3, 161))
        Z = ROSEN((xs, ys))
        cs = plt.contour(xs, ys, Z, levels=[0.5, 2, 8, 30, 100, 300])
        for k, segs in enumerate(cs.allsegs):
            for seg in segs:
                if len(seg) > 3:
                    niveles.add(VMobject(stroke_width=1.8, color=interpolate_color(ManimColor(MINT), ManimColor(AMBER), k / 5))
                                .set_points_as_corners([ax.c2p(*q) for q in seg]))
        plt.close("all")
        self.cue("calcular y almacenar un Hessiano")
        self.play(Create(ax), run_time=0.6)
        self.cue("Broyden, Fletcher, Goldfarb y Shanno")
        siglas = VGroup(txt("BFGS", 26, AMBER), txt("Broyden · Fletcher · Goldfarb · Shanno", 15, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        siglas.move_to(UP * 2.3).align_to(RIGHT * 0.9, LEFT)
        self.play(FadeIn(siglas), run_time=0.6)
        self.cue("el valle estrecho de Rosenbrock")
        self.play(Create(niveles), run_time=1.6)
        formula = tex(r"f=100(y-x^2)^2+(1-x)^2", 0.55).next_to(siglas, DOWN, buff=0.35).align_to(siglas, LEFT)
        self.play(FadeIn(formula), run_time=0.5)
        tr = [np.array([-1.2, 1.0])]
        minimize(ROSEN, tr[0], method="BFGS", callback=lambda xk: tr.append(xk.copy()))
        camino = VMobject(color=AMBER, stroke_width=3).set_points_as_corners([ax.c2p(*q) for q in tr])
        self.cue("la va aprendiendo")
        self.play(Create(camino), run_time=2.4)
        r_it = tex(f"\\text{{BFGS: }}{len(tr) - 1}\\ \\text{{iteraciones hasta }}(1,1)", 0.5, AMBER).next_to(formula, DOWN, buff=0.3).align_to(siglas, LEFT)
        self.play(FadeIn(r_it), run_time=0.5)
        self.cue("Nesterov")
        mom = VGroup(txt("momentum y Nesterov:", 17, MUTED), txt("extensiones del descenso", 17, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        mom.next_to(r_it, DOWN, buff=0.35).align_to(siglas, LEFT)
        self.play(FadeIn(mom), run_time=0.5)
        self.cue("ganadores universales")
        aviso = txt("el desempeño depende del problema", 18, RED).next_to(mom, DOWN, buff=0.35).align_to(siglas, LEFT)
        self.play(FadeIn(aviso), run_time=0.5)
        self.cierre()


class E08Lagrange(V011):
    numero = 8

    def construct(self):
        self.add(titulo("¿de dónde salen los multiplicadores?"))
        ax = plano(x_range=(-1.5, 2), y_range=(-1.5, 2), ancho=5.2, alto=5.2, centro=LEFT * 3.0 + DOWN * 0.4)
        self.add(ax)
        r = ValueTracker(0.25)
        unidad = ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0]
        circ = always_redraw(lambda: Circle(radius=r.get_value() * unidad, color=CYAN).move_to(ax.c2p(0, 0)))
        self.cue("minimizar la distancia al origen")
        self.play(Create(circ), run_time=0.6)
        self.cue("permanecer sobre la recta")
        recta = Line(ax.c2p(-0.5, 1.5), ax.c2p(1.5, -0.5), color=VIOLET, stroke_width=4)
        r_r = tex(r"x+y=1", 0.55, VIOLET).next_to(ax.c2p(1.5, -0.5), DOWN, buff=0.1)
        self.play(Create(recta), FadeIn(r_r), run_time=0.8)
        self.play(r.animate.set_value(np.sqrt(0.5)), run_time=2.0)
        self.cue("toca la restricción sin cruzarla")
        toque = Dot(ax.c2p(0.5, 0.5), color=AMBER, radius=0.1)
        self.play(GrowFromCenter(toque), run_time=0.5)
        self.cue("sus normales")
        g1 = Arrow(ax.c2p(0.5, 0.5), ax.c2p(1.0, 1.0), color=CYAN, buff=0, stroke_width=5)
        g2 = Arrow(ax.c2p(0.5, 0.5), ax.c2p(0.85, 0.85), color=VIOLET, buff=0, stroke_width=4).shift(RIGHT * 0.08 + DOWN * 0.08)
        self.play(GrowArrow(g1), GrowArrow(g2), run_time=0.8)
        self.cue("el gradiente del objetivo es un múltiplo")
        ecs = VGroup(tex(r"\nabla f=\lambda\,\nabla g", 0.7, AMBER), tex(r"(2x,\,2y)=\lambda(1,1),\ x+y=1", 0.55),
                     tex(r"(x^\ast,y^\ast)=(0.5,\,0.5),\ \lambda=1", 0.6, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        ecs.move_to(UP * 0.8).align_to(RIGHT * 0.9, LEFT)
        self.play(LaggedStart(*[FadeIn(e) for e in ecs], lag_ratio=0.5), run_time=1.6)
        self.cierre()


class E09KKT(V011):
    numero = 9

    def construct(self):
        self.add(titulo("con desigualdades, importa qué borde está activo"))
        ax = plano(x_range=(-0.6, 3.6), y_range=(-1, 2.6), ancho=5.04, alto=4.32)
        self.add(ax)
        self.cue("las restricciones reales")
        cuadrante = Polygon(ax.c2p(0, 0), ax.c2p(3.6, 0), ax.c2p(3.6, 2.6), ax.c2p(0, 2.6), stroke_width=0, fill_color=MINT, fill_opacity=0.06)
        self.play(FadeIn(cuadrante), run_time=0.5)
        self.cue("ka ka te")
        kkt = VGroup(txt("factibilidad", 18), txt("estacionariedad", 18), txt("multiplicadores con signo", 18), txt("complementariedad", 18, AMBER))
        kkt.arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(UP * 1.9).align_to(RIGHT * 0.9, LEFT)
        self.play(LaggedStart(*[FadeIn(k) for k in kkt], lag_ratio=0.3), run_time=1.4)
        self.cue("el punto más cercano a dos, uno")
        seg = Line(ax.c2p(0, 1), ax.c2p(1, 0), color=VIOLET, stroke_width=5)
        objetivo = Dot(ax.c2p(2, 1), color=RED, radius=0.09)
        r_o = tex(r"(2,1)", 0.5, RED).next_to(objetivo, UR, buff=0.05)
        self.play(Create(seg), GrowFromCenter(objetivo), FadeIn(r_o), run_time=0.9)
        unidad = ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0]
        r = ValueTracker(0.5)
        circ = always_redraw(lambda: Circle(radius=r.get_value() * unidad, color=CYAN).move_to(ax.c2p(2, 1)))
        self.add(circ)
        self.cue("la solución es el extremo uno, cero")
        self.play(r.animate.set_value(np.sqrt(2)), run_time=1.8)
        sol = Dot(ax.c2p(1, 0), color=AMBER, radius=0.1)
        self.play(GrowFromCenter(sol), run_time=0.4)
        self.cue("sobre la recta completa")
        completa = DashedLine(ax.c2p(-0.5, 1.5), ax.c2p(2.0, -1.0), color=VIOLET, dash_length=0.08)
        self.play(Create(completa), run_time=0.8)
        self.cue("su multiplicador vale cero")
        mult = VGroup(tex(r"\nabla f(1,0)=(-2,-2)", 0.52), tex(r"\lambda=2,\ \mu_x=0,\ \mu_y=0", 0.55, AMBER),
                      tex(r"\text{holgura}\times\mu=0", 0.52, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        mult.next_to(kkt, DOWN, buff=0.45).align_to(kkt, LEFT)
        self.play(FadeIn(mult), run_time=0.9)
        self.cue("estar activa no es lo mismo que ser decisiva")
        lema = txt("activa ≠ decisiva", 22, RED).next_to(mult, DOWN, buff=0.35).align_to(kkt, LEFT)
        self.play(FadeIn(lema), run_time=0.5)
        self.cierre()


class E10Justificar(V011):
    numero = 10

    def construct(self):
        self.add(titulo("el algoritmo propone; las condiciones justifican"))
        capas = VGroup(VGroup(txt("descenso", 20, CYAN), tex(r"x_{k+1}=x_k-\alpha_k\nabla f", 0.5)),
                       VGroup(txt("Newton / BFGS", 20, AMBER), tex(r"Hs=-\nabla f", 0.5)),
                       VGroup(txt("Lagrange", 20, VIOLET), tex(r"\nabla f=\lambda\nabla g", 0.5)),
                       VGroup(txt("KKT", 20, MINT), txt("desigualdades", 15, MUTED)))
        for c in capas:
            c.arrange(DOWN, buff=0.15)
        cajas = VGroup(*[VGroup(RoundedRectangle(width=3.0, height=1.5, corner_radius=0.12, stroke_color=col, fill_color=PANEL, fill_opacity=0.6), c)
                         for c, col in zip(capas, (CYAN, AMBER, VIOLET, MINT))]).arrange_in_grid(2, 2, buff=0.3).to_edge(LEFT, buff=0.7).shift(DOWN * 0.2)
        for c in cajas:
            c[1].move_to(c[0])
        frases = ["usa la pendiente", "Newton incorpora curvatura", "la geometría de Lagrange", "ka ka te describen"]
        for f, c in zip(frases, cajas):
            self.cue(f)
            self.play(FadeIn(c), run_time=0.6)
        self.cue("ese ele ese cu pe")
        slsqp = VGroup(txt("SLSQP: el mensaje de éxito", 17, MUTED), txt("no sustituye la verificación", 17, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        slsqp.move_to(UP * 2.2).align_to(RIGHT * 1.6, LEFT)
        self.play(FadeIn(slsqp), run_time=0.6)
        self.cue("no basta con reportar un punto")
        lista = VGroup(*[txt(f"☐ {t}", 20) for t in ("objetivo", "variables", "restricciones", "candidato", "verificación")]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        lista.next_to(slsqp, DOWN, buff=0.45).align_to(slsqp, LEFT)
        self.play(LaggedStart(*[FadeIn(l) for l in lista], lag_ratio=0.25), run_time=1.4)
        self.cierre()
