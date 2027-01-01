"""V016 — Cuando una aproximación se convierte en una proyección. Ocho escenas.

Guion canónico: ``Guiones/V016_MINIMOS_CUADRADOS`` (Matemáticas Aplicadas III).
Ejemplo de tres puntos y matriz de la celda comparar_qr del Cuaderno 4; experimento de
validación del Cuaderno 5 en ``datos_validacion.json`` (ver ``generar_datos.py``).
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from manim import *

from estudio.estilo import AMBER, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt, BG
from estudio.narrado import Narrada, Narrada3D

T = np.array([1, 0, -1.0])
B = np.array([2, -1, 2.0])
A = np.column_stack([np.ones(3), T])
XH = np.linalg.solve(A.T @ A, A.T @ B)
P = A @ XH
R = B - P
assert np.allclose(XH, [1, 0]) and np.allclose(P, [1, 1, 1]) and np.allclose(R, [1, -2, 1]) and np.isclose(R @ R, 6)
assert np.allclose(A.T @ R, 0)


def kappas(eps):
    M = np.array([[1, 1], [1, 1 + eps], [1, 1 - eps], [1, 1 + 2 * eps]])
    c1, c2 = M[:, 0], M[:, 1]
    ang = np.degrees(np.arccos(c1 @ c2 / np.linalg.norm(c1) / np.linalg.norm(c2)))
    return ang, np.linalg.cond(M), np.linalg.cond(M.T @ M)


KAP = {e: kappas(e) for e in (0.5, 0.08, 0.01, 0.001)}
assert abs(KAP[0.08][1] - 23.32) < 0.01 and abs(KAP[0.001][2] - 3.20e6) < 0.01e6

DATOS = json.loads((Path(__file__).resolve().parents[1] / "datos_validacion.json").read_text(encoding="utf-8"))
MSE = {int(k): v for k, v in DATOS["mse"].items()}
assert [round(v, 4) for v in MSE[3]] == [0.0145, 0.0117, 0.0207]


def vista_datos(escala=1.0):
    ax = Axes(x_range=[-1.6, 1.6, 1], y_range=[-1.8, 3.2, 1], x_length=5.4 * escala, y_length=4.4 * escala,
              axis_config={"color": GRID, "include_numbers": escala > 0.6, "font_size": 18})
    puntos = VGroup(*[Dot(ax.c2p(t, b), color=AMBER, radius=0.09 * max(escala, 0.6)) for t, b in zip(T, B)])
    return ax, puntos


class E01TresObservaciones(Narrada):
    episodio, numero = "V016", 1

    def construct(self):
        self.add(titulo("Tres observaciones que ninguna recta puede satisfacer"))
        ax, pts = vista_datos()
        ax.shift(LEFT * 2.2 + DOWN * 0.4)
        pts.shift(LEFT * 2.2 + DOWN * 0.4)
        etq = VGroup(*[tex(f"({int(t)},\\,{int(b)})", 0.55, AMBER).next_to(p, UR, buff=0.08) for p, t, b in zip(pts, T, B)])
        self.play(Create(ax), run_time=0.8)
        for k, frase in enumerate(["cuando la entrada vale uno", "cuando vale cero", "cuando vale menos uno"]):
            self.cue(frase)
            self.play(FadeIn(pts[k], scale=1.5), FadeIn(etq[k]), run_time=0.5)
        self.cue("Son datos sintéticos")
        sint = nota("Datos sintéticos", size=15).next_to(ax, DOWN, buff=0.2)
        self.play(FadeIn(sint), run_time=0.4)
        self.cue("Busquemos una recta")
        rectas = [(lambda x: 3 * x - 1, VIOLET, "y=3x-1"), (lambda x: -3 * x - 1, CYAN, "y=-3x-1"), (lambda x: 2 + 0 * x, MINT, "y=2")]
        grafs = VGroup(*[ax.plot(f, x_range=[-1.5, 1.5] if k == 2 else [-0.6, 1.35] if k == 0 else [-1.35, 0.6], color=c, stroke_width=3)
                         for k, (f, c, _) in enumerate(rectas)])
        nombres = VGroup(*[tex(n, 0.55, c) for _, c, n in rectas]).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(RIGHT * 3.8 + UP * 1.6)
        self.cue("Si intentamos ajustar primero dos")
        for g, n in zip(grafs, nombres):
            self.play(Create(g), FadeIn(n), run_time=0.7)
        self.cue("La pregunta ya no es cómo resolver")
        self.play(FadeOut(grafs), nombres.animate.set_opacity(0.35), run_time=0.6)
        prueba = ax.plot(lambda x: 1 + 0 * x, x_range=[-1.5, 1.5], color=WHITE, stroke_width=3)
        lp = tex("y=1", 0.6).next_to(ax.c2p(1.5, 1), RIGHT, buff=0.1)
        self.play(Create(prueba), FadeIn(lp), run_time=0.8)
        self.cue("Sumar los residuos con signo")
        segs = VGroup(*[DashedLine(ax.c2p(t, 1), ax.c2p(t, b), color=RED) for t, b in zip(T, B)])
        sig = VGroup(*[tex(s, 0.55, RED).next_to(seg, RIGHT, buff=0.08) for s, seg in zip(["+1", "-2", "+1"], segs)])
        self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.2), FadeIn(sig), run_time=1.0)
        suma = tex(r"(+1) + (-2) + (+1) = 0", 0.65, MUTED).move_to(RIGHT * 3.8 + DOWN * 0.4)
        self.play(Write(suma), run_time=0.8)
        self.cue("Por eso usaremos cuadrados")
        cuad = tex(r"1^2 + (-2)^2 + 1^2 = 6", 0.7, AMBER).next_to(suma, DOWN, buff=0.35)
        self.play(Write(cuad), run_time=0.8)
        self.cierre()


def escena_3d(scene, etiqueta=True):
    ax = ThreeDAxes(x_range=[-2, 3, 1], y_range=[-2.5, 2.5, 1], z_range=[-1.5, 3, 1], x_length=5, y_length=5, z_length=4.5,
                    axis_config={"color": GRID, "stroke_width": 1.5})
    labs = VGroup(*[tex(f"o_{k}", 0.5, MUTED) for k in (1, 2, 3)])
    labs[0].move_to(ax.c2p(3.3, 0, 0))
    labs[1].move_to(ax.c2p(0, 2.8, 0))
    labs[2].move_to(ax.c2p(0, 0, 3.3))
    for l in labs:
        scene.add_fixed_orientation_mobjects(l)
    c1, c2 = A[:, 0], A[:, 1]
    plano = Polygon(*[ax.c2p(*(a * c1 + b * c2)) for a, b in ((-0.9, -1.3), (1.8, -1.3), (1.8, 1.3), (-0.9, 1.3))],
                    color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=1)
    return ax, labs, plano


class E02EspacioObservaciones(Narrada3D):
    episodio, numero = "V016", 2

    def construct(self):
        self.set_camera_orientation(phi=64 * DEGREES, theta=-40 * DEGREES, zoom=0.95, frame_center=OUT * 0.5)
        tit = titulo("El mismo ajuste visto como un vector en R³")
        self.add_fixed_in_frame_mobjects(tit)
        rot = txt("misma información; otro espacio", 18, MUTED).next_to(tit, DOWN, buff=0.2)
        self.add_fixed_in_frame_mobjects(rot)
        ax, labs, plano = escena_3d(self)
        self.cue("Ahora no cambiaremos los datos")
        self.play(FadeIn(rot), Create(ax), FadeIn(labs), run_time=1.4)
        self.cue("las reunimos en un vector")
        fb = Arrow3D(ax.c2p(0, 0, 0), ax.c2p(*B), color=AMBER, thickness=0.025)
        lb = tex(r"b=(2,-1,2)", 0.65, AMBER).to_corner(UL).shift(DOWN * 1.1)
        self.add_fixed_in_frame_mobjects(lb)
        self.play(Create(fb), FadeIn(lb), run_time=1.0)
        self.cue("La matriz de diseño contiene una columna de unos")
        am = tex(r"A=\begin{pmatrix}1&1\\1&0\\1&-1\end{pmatrix}", 0.65).to_corner(UR).shift(DOWN * 1.1)
        self.add_fixed_in_frame_mobjects(am)
        self.play(FadeIn(am), run_time=0.8)
        self.cue("Las predicciones posibles son combinaciones")
        f1 = Arrow3D(ax.c2p(0, 0, 0), ax.c2p(*A[:, 0]), color=CYAN, thickness=0.02)
        f2 = Arrow3D(ax.c2p(0, 0, 0), ax.c2p(*A[:, 1]), color=VIOLET, thickness=0.02)
        lc = VGroup(tex(r"c_1=(1,1,1)", 0.55, CYAN), tex(r"c_2=(1,0,-1)", 0.55, VIOLET)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(am, DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(lc)
        self.play(Create(f1), Create(f2), FadeIn(lc), run_time=1.0)
        self.cue("generan un plano que pasa por el origen")
        lca = tex(r"C(A)=\{\alpha c_1+\beta c_2\}", 0.6, CYAN).next_to(lc, DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(lca)
        self.play(FadeIn(plano), FadeIn(lca), run_time=1.2)
        self.cue("Nuestro vector de datos no está en ese plano")
        nop = tex(r"b \notin C(A)", 0.7, RED).next_to(lb, DOWN, buff=0.3, aligned_edge=LEFT)
        self.add_fixed_in_frame_mobjects(nop)
        self.play(FadeIn(nop), run_time=0.6)
        self.cue("La mejor predicción será el punto del plano")
        self.begin_ambient_camera_rotation(rate=0.1)
        self.cierre()


class E03Proyeccion(Narrada3D):
    episodio, numero = "V016", 3

    def construct(self):
        self.set_camera_orientation(phi=64 * DEGREES, theta=-40 * DEGREES, zoom=0.95, frame_center=OUT * 0.5)
        tit = titulo("La proyección y el residuo perpendicular")
        self.add_fixed_in_frame_mobjects(tit)
        ax, labs, plano = escena_3d(self)
        fb = Arrow3D(ax.c2p(0, 0, 0), ax.c2p(*B), color=AMBER, thickness=0.025)
        self.add(ax, labs, plano, fb)
        rad = ValueTracker(0.01)
        esfera = always_redraw(lambda: Sphere(center=ax.c2p(*B), radius=rad.get_value() * ax.x_axis.get_unit_size(), resolution=(10, 20),
                                              fill_opacity=0.18, stroke_width=0.3, checkerboard_colors=[RED, RED], stroke_color=RED))
        self.cue("Imaginemos una esfera centrada")
        self.add(esfera)
        self.cue("lo hacemos crecer")
        self.play(rad.animate.set_value(np.sqrt(6)), run_time=1.6, rate_func=linear)
        self.cue("La esfera toca el plano por primera vez")
        dp = Dot3D(ax.c2p(*P), color=CYAN, radius=0.09)
        self.play(FadeIn(dp), run_time=0.5)
        self.remove(esfera)
        self.cue("los parámetros son uno y cero")
        panel = VGroup(tex(r"\hat x=(1,0)", 0.56), tex(r"p=A\hat x=(1,1,1)", 0.56, CYAN), tex(r"r=b-p=(1,-2,1)", 0.56, RED),
                       tex(r"A^{\mathsf T}r=(0,0)", 0.56, RED), tex(r"\|r\|^2=6", 0.56, AMBER), tex(r"\|r\|=\sqrt6\approx 2.449", 0.56, AMBER)
                       ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).to_corner(UR, buff=0.45).shift(DOWN * 0.8)
        lado = VGroup(panel[0], panel[1])
        self.add_fixed_in_frame_mobjects(lado)
        self.play(FadeIn(lado), run_time=0.8)
        self.cue("El residuo —definido aquí como observado menos proyectado")
        fr = Arrow3D(ax.c2p(*P), ax.c2p(*B), color=RED, thickness=0.02)
        lr = panel[2]
        self.add_fixed_in_frame_mobjects(lr)
        self.play(Create(fr), FadeIn(lr), run_time=1.0)
        self.cue("Por eso su producto interno con cada columna")
        atr = panel[3]
        self.add_fixed_in_frame_mobjects(atr)
        self.play(FadeIn(atr), run_time=0.6)
        self.cue("La norma del residuo es la distancia mínima")
        nr = VGroup(panel[4], panel[5])
        self.add_fixed_in_frame_mobjects(nr)
        self.play(FadeIn(nr), run_time=0.6)
        self.cue("Es Pitágoras trabajando")
        mini, mpts = vista_datos(0.42)
        linea = mini.plot(lambda x: 1 + 0 * x, x_range=[-1.5, 1.5], color=CYAN, stroke_width=2)
        segs = VGroup(*[DashedLine(mini.c2p(t, 1), mini.c2p(t, b), color=RED, stroke_width=2) for t, b in zip(T, B)])
        caja = VGroup(mini, mpts, linea, segs)
        titm = txt("vista de datos", 14, MUTED).next_to(caja, UP, buff=0.08)
        g = VGroup(caja, titm).to_corner(DL).shift(UP * 0.2)
        tit3 = txt("espacio de observaciones", 15, MUTED).to_edge(DOWN, buff=0.25)
        self.add_fixed_in_frame_mobjects(g, tit3)
        self.play(FadeIn(g), FadeIn(tit3), run_time=0.8)
        self.cierre()


class E04EcuacionesNormales(Narrada):
    episodio, numero = "V016", 4

    def construct(self):
        self.add(titulo("De la geometría a la suma de cuadrados"))
        pasos = VGroup(tex(r"A^{\mathsf T} r = 0", 0.8, RED), tex(r"A^{\mathsf T}(b - A\hat x) = 0", 0.8),
                       tex(r"A^{\mathsf T}A\,\hat x = A^{\mathsf T}b", 0.85, AMBER),
                       tex(r"\begin{pmatrix}3&0\\0&2\end{pmatrix}\hat x=\begin{pmatrix}3\\0\end{pmatrix}\;\Rightarrow\;\hat x=(1,0)", 0.62)
                       ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(LEFT * 3.5 + UP * 0.4)
        self.cue("Nos da una condición algebraica")
        self.play(Write(pasos[0]), run_time=0.8)
        self.cue("Sustituimos el residuo por datos observados menos predicciones")
        self.play(Write(pasos[1]), run_time=0.9)
        self.cue("obtenemos las ecuaciones normales")
        self.play(Write(pasos[2]), run_time=0.9)
        self.play(FadeIn(pasos[3]), run_time=0.8)
        self.cue("escribimos la suma de residuos cuadrados")
        ax = Axes(x_range=[-1, 3, 1], y_range=[-2.5, 2.5, 1], x_length=4.6, y_length=4.6,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 16}).move_to(RIGHT * 3.4 + DOWN * 0.6)
        ejes_l = VGroup(tex(r"\theta_0\ \text{(intercepto)}", 0.45, MUTED).next_to(ax, DOWN, buff=0.08).align_to(ax, RIGHT),
                        tex(r"\theta_1\ \text{(pendiente)}", 0.45, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.15))
        phi = tex(r"\varphi(\theta)=\tfrac12\|A\theta-b\|^2=3+\tfrac12\left[3(\theta_0-1)^2+2\theta_1^2\right]", 0.55).next_to(ax, UP, buff=0.2)
        self.play(Create(ax), FadeIn(ejes_l), Write(phi), run_time=1.4)
        self.cue("Sus curvas de nivel son elipses")
        elipses = VGroup()
        for nivel, c in zip((3.5, 4, 5, 7), (MINT, CYAN, VIOLET, MUTED)):
            a, b = np.sqrt(2 * (nivel - 3) / 3), np.sqrt(nivel - 3)
            elipses.add(ParametricFunction(lambda s, a=a, b=b: ax.c2p(1 + a * np.cos(s), b * np.sin(s)), t_range=[0, TAU], color=c, stroke_width=2.5))
        self.play(LaggedStart(*[Create(e) for e in elipses], lag_ratio=0.2), run_time=1.6)
        self.cue("el centro de esas curvas es el mínimo")
        cen = Dot(ax.c2p(1, 0), color=AMBER, radius=0.09)
        lcen = tex(r"\hat x=(1,0),\ \varphi=3", 0.5, AMBER).next_to(cen, DR, buff=0.08)
        lcen = VGroup(BackgroundRectangle(lcen, color=BG, fill_opacity=0.85, buff=0.05), lcen)
        self.play(FadeIn(cen, scale=1.5), FadeIn(lcen), run_time=0.8)
        self.cue("Allí el gradiente de la función se anula")
        grad = tex(r"\nabla\varphi(\hat x)=A^{\mathsf T}(A\hat x-b)=0", 0.6, RED).next_to(pasos, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(grad), run_time=1.0)
        self.cue("Así conectamos tres objetos")
        tri = txt("vector observado  ·  proyección  ·  mínimo de φ", 19, AMBER).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(tri), run_time=0.8)
        self.cierre()


class E05QR(Narrada):
    episodio, numero = "V016", 5

    def construct(self):
        self.add(titulo("Por qué QR importa después de encontrar el óptimo"))
        r1 = VGroup(panel(5.2, 1.0, RED), tex(r"A^{\mathsf T}A\,x = A^{\mathsf T}b", 0.75, RED))
        r2 = VGroup(panel(5.2, 1.0, MINT), tex(r"A=QR\;\Rightarrow\; R\,x = Q^{\mathsf T}b", 0.75, MINT))
        for r in (r1, r2):
            r[1].move_to(r[0])
        rutas = VGroup(r1, r2).arrange(DOWN, buff=0.35).move_to(LEFT * 3.5 + UP * 1.2)
        self.cue("Las ecuaciones normales describen el óptimo")
        self.play(FadeIn(r1), run_time=0.8)
        self.cue("el número de condición en norma dos se eleva al cuadrado")
        kk = tex(r"\kappa_2(A^{\mathsf T}A)=\kappa_2(A)^2", 0.75, AMBER).next_to(rutas, DOWN, buff=0.5)
        self.play(Write(kk), run_time=1.0)
        self.cue("Por eso el cuaderno compara esa ruta")
        self.play(FadeIn(r2), run_time=0.8)
        self.cue("resolvemos un sistema triangular")
        self.play(Circumscribe(r2[0], color=MINT), run_time=1.0)
        mat = tex(r"A=\begin{pmatrix}1&1\\1&1+\varepsilon\\1&1-\varepsilon\\1&1+2\varepsilon\end{pmatrix}", 0.6).move_to(RIGHT * 3.6 + UP * 1.6)
        self.cue("La geometría de la proyección no cambia")
        self.play(FadeIn(mat), run_time=0.8)
        cab = VGroup(tex(r"\varepsilon", 0.6), txt("ángulo", 16, MUTED), tex(r"\kappa(A)", 0.6), tex(r"\kappa(A^{\mathsf T}A)", 0.6))
        filas = [cab]
        for e, (ang, ka, kaa) in KAP.items():
            kaa_s = f"{kaa:.1f}" if kaa < 1000 else rf"{kaa / 10 ** int(np.log10(kaa)):.2f}\times 10^{{{int(np.log10(kaa))}}}"
            filas.append(VGroup(tex(f"{e:g}", 0.6), tex(rf"{ang:.3g}^\circ", 0.6), tex(f"{ka:.4g}", 0.6), tex(kaa_s, 0.6, RED)))
        tabla = VGroup(*filas)
        xs = [0, 1.3, 2.6, 4.2]
        for f in tabla:
            for k, m in enumerate(f):
                m.set_x(xs[k])
        tabla.arrange(DOWN, buff=0.22)
        for f in tabla:
            for k, m in enumerate(f):
                m.set_x(xs[k])
        tabla.move_to(RIGHT * 3.4 + DOWN * 1.3)
        self.cue("Lo que cambia es la estabilidad")
        self.play(FadeIn(tabla[0]), run_time=0.4)
        for f in tabla[1:]:
            self.play(FadeIn(f, shift=DOWN * 0.1), run_time=0.5)
        self.cue("QR no cura un problema mal condicionado")
        msg = txt("QR no cura el mal condicionamiento; evita agravarlo", 19, AMBER).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(msg), run_time=0.8)
        self.cierre()


def ejes_validacion(escala=1.0):
    return Axes(x_range=[-2.2, 2.2, 1], y_range=[-1.6, 1.6, 0.5], x_length=6.2 * escala, y_length=4.0 * escala,
                axis_config={"color": GRID, "include_numbers": True, "font_size": 16}, tips=False)


def curva(ax, g, color):
    xs, ys = np.array(DATOS["xs"]), np.clip(np.array(DATOS["curvas"][str(g)]), -1.6, 1.6)
    return VMobject(color=color, stroke_width=3).set_points_smoothly([ax.c2p(x, y) for x, y in zip(xs, ys)])


GCOL = {1: MUTED, 3: MINT, 8: VIOLET}


class E06Familia(Narrada):
    episodio, numero = "V016", 6

    def construct(self):
        self.add(titulo("La familia de curvas también cambia el ajuste"))
        ax = ejes_validacion().move_to(LEFT * 1.8 + DOWN * 0.4)
        pts = VGroup(*[Dot(ax.c2p(x, y), color=AMBER, radius=0.05) for x, y in zip(DATOS["xtr"], DATOS["ytr"])])
        sint = nota("Datos sintéticos del Cuaderno 5: 48 puntos de entrenamiento", size=14).next_to(ax, DOWN, buff=0.2)
        self.cue("Hasta ahora hemos elegido una recta")
        self.play(Create(ax), FadeIn(pts), FadeIn(sint), run_time=1.2)
        self.play(Create(curva(ax, 1, GCOL[1])), run_time=1.0)
        self.cue("Si agregamos columnas con potencias")
        cols = tex(r"A=\begin{pmatrix}1 & x_i & x_i^2 & \cdots & x_i^{g}\end{pmatrix}", 0.6).move_to(RIGHT * 4.2 + UP * 1.8)
        self.play(Write(cols), run_time=1.0)
        self.cue("El modelo sigue siendo lineal respecto de sus coeficientes")
        self.play(Circumscribe(cols, color=AMBER), run_time=1.0)
        self.cue("Con más flexibilidad, el error de entrenamiento puede bajar")
        c3, c8 = curva(ax, 3, GCOL[3]), curva(ax, 8, GCOL[8])
        self.play(Create(c3), run_time=1.0)
        self.play(Create(c8), run_time=1.0)
        tabla = VGroup(*[VGroup(txt(f"grado {g}", 17, GCOL[g]), tex(f"{MSE[g][0]:.4f}", 0.6, GCOL[g])).arrange(RIGHT, buff=0.4) for g in (1, 3, 8)])
        tabla.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        cab = txt("MSE de entrenamiento", 16, MUTED).next_to(tabla, UP, buff=0.2)
        VGroup(cab, tabla).move_to(RIGHT * 4.3 + DOWN * 0.3)
        self.play(FadeIn(cab), LaggedStart(*[FadeIn(f) for f in tabla], lag_ratio=0.2), run_time=1.2)
        self.cue("Pero eso no demuestra")
        preg = txt("¿Y con datos nuevos?", 22, AMBER).next_to(tabla, DOWN, buff=0.5)
        self.play(Write(preg), run_time=0.8)
        self.cierre()


class E07Validacion(Narrada):
    episodio, numero = "V016", 7

    def construct(self):
        self.add(titulo("La validación revela lo que el ajuste no ve"))
        ax = ejes_validacion(0.9).move_to(LEFT * 2.5 + DOWN * 0.3)
        tr = VGroup(*[Dot(ax.c2p(x, y), color=AMBER, radius=0.05) for x, y in zip(DATOS["xtr"], DATOS["ytr"])])
        va = VGroup(*[Square(0.13, color=CYAN, fill_opacity=0.9).move_to(ax.c2p(x, y)) for x, y in zip(DATOS["xv"], DATOS["yv"])])
        te = VGroup(*[Triangle(color=RED, fill_opacity=0.9).scale(0.08).move_to(ax.c2p(x, y)) for x, y in zip(DATOS["xte"], DATOS["yte"])])
        ley = VGroup(VGroup(Dot(color=AMBER, radius=0.05), txt("entrenamiento 48", 14, AMBER)).arrange(RIGHT, buff=0.1),
                     VGroup(Square(0.13, color=CYAN, fill_opacity=0.9), txt("validación 16", 14, CYAN)).arrange(RIGHT, buff=0.1),
                     VGroup(Triangle(color=RED, fill_opacity=0.9).scale(0.08), txt("prueba 16", 14, RED)).arrange(RIGHT, buff=0.1)
                     ).arrange(RIGHT, buff=0.35).next_to(ax, DOWN, buff=0.25)
        sint = nota("Datos sintéticos; semilla 77; partición con random_state = 12", size=13).next_to(ley, DOWN, buff=0.12)
        self.cue("los datos se generan a partir de una función seno")
        self.play(Create(ax), FadeIn(sint), run_time=1.0)
        self.cue("Se separan en entrenamiento, validación y prueba")
        self.play(FadeIn(tr), FadeIn(ley[0]), run_time=0.6)
        self.play(FadeIn(va), FadeIn(ley[1]), run_time=0.6)
        self.play(FadeIn(te), FadeIn(ley[2]), run_time=0.6)
        self.cue("Los modelos se ajustan únicamente con entrenamiento")
        curvas = VGroup(*[curva(ax, g, GCOL[g]) for g in (1, 3, 8)])
        self.play(LaggedStart(*[Create(c) for c in curvas], lag_ratio=0.3), run_time=1.6)
        cab = VGroup(txt("grado", 15, MUTED), txt("entren.", 15, AMBER), txt("valid.", 15, CYAN), txt("prueba", 15, RED))
        filas = [cab] + [VGroup(txt(str(g), 17, GCOL[g]), *[tex(f"{v:.4f}", 0.55, GCOL[g]) for v in MSE[g]]) for g in (1, 3, 8)]
        tabla = VGroup(*filas)
        xs = [0, 1.1, 2.3, 3.5]
        for f in tabla:
            for k, m in enumerate(f):
                m.set_x(xs[k])
        tabla.arrange(DOWN, buff=0.25)
        for f in tabla:
            for k, m in enumerate(f):
                m.set_x(xs[k])
        tabla.move_to(RIGHT * 4.0 + UP * 0.6)
        tit_t = txt("MSE", 16, MUTED).next_to(tabla, UP, buff=0.2)
        self.cue("el modelo cúbico obtiene un error de validación menor")
        self.play(FadeIn(tit_t), FadeIn(tabla), run_time=1.0)
        marco = SurroundingRectangle(tabla[2][2], color=MINT, buff=0.08)
        self.play(Create(marco), run_time=0.6)
        self.cue("El polinomio de grado ocho ajusta mejor los datos de entrenamiento")
        m8 = SurroundingRectangle(tabla[3][1], color=VIOLET, buff=0.08)
        self.play(Create(m8), run_time=0.6)
        self.cue("No es una ley universal")
        msg = txt("La generalización exige evidencia separada", 18, AMBER).next_to(tabla, DOWN, buff=0.6)
        self.play(FadeIn(msg), run_time=0.8)
        self.cierre()


class E08Confiar(Narrada):
    episodio, numero = "V016", 8

    def construct(self):
        self.add(titulo("Una proyección explica; la validación decide si confiar"))
        pasos = VGroup(*[VGroup(panel(2.9, 0.95, c), txt(s, 18, c)) for s, c in
                         [("datos", AMBER), ("espacio de predicciones", CYAN), ("proyección", MINT), ("validación", VIOLET)]]).arrange(RIGHT, buff=0.45).shift(UP * 1.0)
        for p in pasos:
            p[1].move_to(p[0])
        flechas = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.05, color=MUTED, stroke_width=2) for a, b in zip(pasos, pasos[1:])])
        self.cue("La geometría nos enseñó")
        self.play(FadeIn(pasos[0]), FadeIn(pasos[1]), GrowArrow(flechas[0]), run_time=1.0)
        self.play(FadeIn(pasos[2]), GrowArrow(flechas[1]), run_time=0.7)
        self.cue("La factorización QR nos dio una ruta")
        qr = txt("calculada con QR", 15, MINT).next_to(pasos[2], DOWN, buff=0.15)
        self.play(FadeIn(qr), run_time=0.5)
        self.cue("Y la validación nos recordó")
        self.play(FadeIn(pasos[3]), GrowArrow(flechas[2]), run_time=0.7)
        self.cue("En el simulador de proyección")
        sim = VGroup(txt("Simulador de proyección: mueve", 17, MUTED), tex(r"b", 0.6, AMBER), txt("y el plano", 17, MUTED)).arrange(RIGHT, buff=0.15).next_to(pasos, DOWN, buff=0.9)
        self.play(FadeIn(sim), run_time=0.6)
        self.cue("En el Laboratorio dos aplicarás")
        lab = txt("Laboratorio 2: demanda eléctrica de un edificio, validación temporal", 17, MUTED).next_to(sim, DOWN, buff=0.3)
        self.play(FadeIn(lab), run_time=0.6)
        self.cue("La pregunta no es solo qué curva se ajusta mejor")
        preg = txt("¿Qué evidencia tienes de que el ajuste generaliza?", 23, AMBER).to_edge(DOWN, buff=0.4)
        self.play(Write(preg), run_time=1.4)
        self.cierre()
