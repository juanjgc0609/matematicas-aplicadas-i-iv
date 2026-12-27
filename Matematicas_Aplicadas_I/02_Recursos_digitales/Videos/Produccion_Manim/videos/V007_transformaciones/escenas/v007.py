"""V007 — Vectores, matrices y transformaciones lineales. Diez escenas.

Guion canónico: ``Guiones/V007_MAII_U1_01_VECTORES_MATRICES_TRANSFORMACIONES``
(Matemáticas Aplicadas II). Matrices y vectores del guion; cálculos en el archivo.
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, RED, VIOLET, nota, tex, titulo, txt
from estudio.narrado import Narrada

A = np.array([[2.0, 1.0], [1.0, 3.0]])
C = np.array([[1.0, 1.0], [0.0, 1.0]])
D = np.array([[1.0, 0.0], [1.0, 1.0]])
assert np.allclose(C @ D, [[2, 1], [1, 1]]) and np.allclose(D @ C, [[1, 1], [1, 2]])
assert np.allclose(A @ (2 * np.array([3, 4]) - np.array([-1, 2])), [20, 25])


def plano(rango=5, escala=0.55, centro=ORIGIN, opacidad=0.6):
    p = NumberPlane(x_range=[-rango, rango, 1], y_range=[-rango, rango, 1], x_length=2 * rango * escala, y_length=2 * rango * escala,
                    background_line_style={"stroke_color": GRID, "stroke_width": 1.5, "stroke_opacity": opacidad},
                    axis_config={"stroke_color": MUTED, "stroke_width": 2},
                    faded_line_ratio=1)
    p.move_to(centro)
    p.set_z_index(-5)
    return p


def cortina(x0=0.7, banda=True):
    """Fondo opaco a la derecha de x0 (y franja superior) para que las cuadrículas transformadas no tapen el texto."""
    piezas = VGroup(Rectangle(width=8.0 - x0, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([(x0 + 8.0) / 2, 0, 0]))
    if banda:
        piezas.add(Rectangle(width=14.4, height=0.95, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([0, 3.6, 0]))
    return piezas.set_z_index(-1)


def mat_tex(M, color=WHITE, scale=0.6):
    filas = r"\\".join(" & ".join(f"{v:g}" for v in fila) for fila in M)
    return tex(r"\begin{pmatrix}" + filas + r"\end{pmatrix}", scale, color)


def aplicar(p: NumberPlane, M):
    """Transformación lineal en coordenadas del plano ``p`` (no en coordenadas de pantalla)."""
    o = p.c2p(0, 0)
    u = p.c2p(1, 0)[0] - o[0]

    def f(pt):
        x, y = (pt[0] - o[0]) / u, (pt[1] - o[1]) / u
        nx, ny = M @ np.array([x, y])
        return np.array([o[0] + nx * u, o[1] + ny * u, 0])

    return f


def flecha(p, v, color, ancho=4):
    return Arrow(p.c2p(0, 0), p.c2p(*v), color=color, buff=0, stroke_width=ancho, max_tip_length_to_length_ratio=0.15).set_z_index(-4)


class V007(Narrada):
    episodio = "V007"


class E01Cuadricula(V007):
    numero = 1

    def construct(self):
        p = plano(rango=7, escala=0.52)
        p.prepare_for_nonlinear_transform()
        recta = Line(p.c2p(-6, 1.5), p.c2p(6, 1.5), color=AMBER, stroke_width=4)
        recta.insert_n_curves(40)
        self.cue("dibujado sobre una lámina")
        self.play(Create(p), run_time=1.6)
        self.cue("a todos los puntos a la vez")
        self.play(Create(recta), run_time=0.6)
        self.cue("puede girar o estirarse")
        R = np.array([[np.cos(0.4), -np.sin(0.4)], [np.sin(0.4), np.cos(0.4)]]) @ np.diag([1.2, 0.8])
        self.play(ApplyPointwiseFunction(aplicar(p, R), VGroup(p, recta)), run_time=1.6)
        self.play(ApplyPointwiseFunction(aplicar(p, np.linalg.inv(R)), VGroup(p, recta)), run_time=1.0)
        self.cue("puede curvarse")
        o = p.c2p(0, 0)
        u = p.c2p(1, 0)[0] - o[0]
        alfa = 0.25

        def curvar(pt):
            x, y = (pt[0] - o[0]) / u, (pt[1] - o[1]) / u
            return np.array([o[0] + x * u, o[1] + (y + alfa * x * x) * u, 0])

        self.play(ApplyPointwiseFunction(curvar, VGroup(p, recta)), run_time=2.2)
        regla = tex(r"T_\alpha(x,y)=(x,\ y+0.25\,x^2)", 0.65, AMBER).to_corner(UL, buff=0.4)
        fondo = BackgroundRectangle(regla, fill_opacity=0.85, buff=0.12)
        self.play(FadeIn(fondo), FadeIn(regla), run_time=0.6)
        self.cue("cómo distinguirlas")
        preguntas = VGroup(txt("¿rectas?", 20), txt("¿origen?", 20), txt("¿sumas?", 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        preguntas.to_corner(UR, buff=0.5)
        self.play(FadeIn(BackgroundRectangle(preguntas, fill_opacity=0.85, buff=0.15)), FadeIn(preguntas), run_time=0.6)
        self.cierre(retencion=1.0)


class E02Homogeneidad(V007):
    numero = 2

    def construct(self):
        self.add(titulo("una prueba más fuerte que la apariencia"))
        p = plano(rango=3, escala=1.0, centro=LEFT * 2.6 + DOWN * 0.4, opacidad=0.4)
        self.add(p)
        T = lambda x, y: (x, y + 0.25 * x * x)
        self.cue("uno, cero")
        u = Dot(p.c2p(1, 0), color=CYAN)
        tu = Dot(p.c2p(*T(1, 0)), color=CYAN)
        r_u = tex(r"T(1,0)=(1,\,0.25)", 0.55, CYAN).move_to(UP * 1.8).align_to(RIGHT * 0.9, LEFT)
        self.play(GrowFromCenter(u), run_time=0.3)
        self.play(TransformFromCopy(u, tu), FadeIn(r_u), run_time=0.8)
        self.cue("duplicar primero el vector")
        d_in = Dot(p.c2p(*T(2, 0)), color=AMBER, radius=0.1)
        r_in = tex(r"T(2,0)=(2,\,1)", 0.55, AMBER).next_to(r_u, DOWN, buff=0.3).align_to(r_u, LEFT)
        ruta_in = Arrow(p.c2p(0, 0), p.c2p(2, 1), color=AMBER, buff=0, stroke_width=3)
        self.cue("la imagen del punto dos, cero")
        self.play(GrowArrow(ruta_in), GrowFromCenter(d_in), FadeIn(r_in), run_time=0.9)
        self.cue("el doble de la imagen")
        d_out = Dot(p.c2p(2, 0.5), color=MINT, radius=0.1)
        r_out = tex(r"2\,T(1,0)=(2,\,0.5)", 0.55, MINT).next_to(r_in, DOWN, buff=0.3).align_to(r_u, LEFT)
        ruta_out = Arrow(p.c2p(0, 0), p.c2p(2, 0.5), color=MINT, buff=0, stroke_width=3)
        self.play(GrowArrow(ruta_out), GrowFromCenter(d_out), FadeIn(r_out), run_time=0.9)
        self.cue("no coinciden")
        llave = BraceBetweenPoints(p.c2p(2, 0.5), p.c2p(2, 1), direction=RIGHT, color=RED)
        self.play(GrowFromCenter(llave), run_time=0.6)
        self.cue("falla la homogeneidad")
        concl = tex(r"T(2u)\ne 2\,T(u)\ \Rightarrow\ T\ \text{no es lineal}", 0.6, RED).next_to(r_out, DOWN, buff=0.45).align_to(r_u, LEFT)
        self.play(Write(concl), run_time=1.0)
        self.cue("puede parecer visualmente sencilla")
        formal = tex(r"T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)", 0.55, MUTED).next_to(concl, DOWN, buff=0.35).align_to(r_u, LEFT)
        self.play(FadeIn(formal), run_time=0.7)
        self.cierre()


class E03Afin(V007):
    numero = 3

    def construct(self):
        self.add(titulo("no lineal no significa siempre curvo"), cortina(x0=8.0))
        izq = plano(rango=4, escala=0.62, centro=LEFT * 3.4 + DOWN * 0.5, opacidad=0.5)
        der = plano(rango=4, escala=0.62, centro=RIGHT * 3.4 + DOWN * 0.5, opacidad=0.5)
        der.prepare_for_nonlinear_transform()
        self.add(izq, der)
        o_izq = Dot(izq.c2p(0, 0), color=RED, radius=0.09)
        self.cue("una traslación")
        b = np.array([1.2, 0.8])
        vb = Arrow(izq.c2p(0, 0), izq.c2p(*b), color=AMBER, buff=0, stroke_width=4)
        r_b = tex(r"b", 0.6, AMBER).next_to(vb, UP, buff=0.05)
        self.play(GrowFromCenter(o_izq), GrowArrow(vb), FadeIn(r_b), run_time=0.8)
        self.cue("el origen ya no queda fijo")
        self.play(izq.background_lines.animate.shift(izq.c2p(*b) - izq.c2p(0, 0)), o_izq.animate.move_to(izq.c2p(*b)), run_time=1.6)
        r_o = tex(r"T(0)=b\ne0", 0.55, RED).next_to(o_izq, UR, buff=0.08)
        self.play(FadeIn(r_o), run_time=0.4)
        self.cue("las rectas siguen siendo rectas")
        self.play(Indicate(izq.background_lines, color=MINT, scale_factor=1.0), run_time=0.8)
        o = der.c2p(0, 0)
        u = der.c2p(1, 0)[0] - o[0]
        curvar = lambda pt: np.array([pt[0], o[1] + ((pt[1] - o[1]) / u + 0.25 * ((pt[0] - o[0]) / u) ** 2) * u, 0])
        self.cue("no debemos usar")
        self.play(ApplyPointwiseFunction(curvar, der), run_time=1.6)
        etiquetas = VGroup(txt("afín, no lineal como aplicación vectorial", 17, AMBER).next_to(izq, DOWN, buff=0.15),
                           txt("no lineal que curva rectas", 17, RED).next_to(der, DOWN, buff=0.15))
        self.play(FadeIn(etiquetas), run_time=0.6)
        self.cue("la propiedad decisiva")
        afin = tex(r"T(x)=Ax+b,\ b\ne0", 0.6, AMBER).to_edge(UP, buff=0.85).shift(LEFT * 3.4)
        self.play(FadeIn(BackgroundRectangle(afin, fill_opacity=0.85)), FadeIn(afin), run_time=0.6)
        self.cierre()


class E04QueEsLineal(V007):
    numero = 4

    def construct(self):
        self.add(titulo("qué significa ser lineal"), cortina())
        M = np.array([[1.2, 0.5], [-0.3, 1.0]])
        p = plano(rango=4, escala=0.68, centro=LEFT * 2.4 + DOWN * 0.45, opacidad=0.5)
        self.add(p)
        u, v = np.array([1.5, 0.5]), np.array([0.5, 1.5])
        fu, fv, fs = flecha(p, u, CYAN), flecha(p, v, VIOLET), flecha(p, u + v, AMBER)
        paral = Polygon(p.c2p(0, 0), p.c2p(*u), p.c2p(*(u + v)), p.c2p(*v), stroke_color=FAINT, fill_color=AMBER, fill_opacity=0.08).set_z_index(-4)
        self.cue("conserva las combinaciones lineales")
        self.play(GrowArrow(fu), GrowArrow(fv), run_time=0.7)
        self.cue("sumamos dos vectores")
        self.play(Create(paral), GrowArrow(fs), run_time=0.9)
        self.cue("transformamos cada uno")
        grupo = VGroup(p, paral, fu, fv, fs)
        self.play(ApplyPointwiseFunction(aplicar(p, M), grupo), run_time=1.8)
        prop1 = tex(r"T(u+v)=T(u)+T(v)", 0.65).move_to(UP * 1.8).align_to(RIGHT * 0.9, LEFT)
        self.play(Write(prop1), run_time=0.8)
        self.cue("multiplicamos un vector por un escalar")
        prop2 = tex(r"T(\alpha u)=\alpha\,T(u)", 0.65).next_to(prop1, DOWN, buff=0.3).align_to(prop1, LEFT)
        dos = Arrow(p.c2p(0, 0), p.c2p(*(M @ (2 * u))), color=CYAN, buff=0, stroke_width=2.5).set_opacity(0.6).set_z_index(-4)
        self.play(GrowArrow(dos), Write(prop2), run_time=0.9)
        self.cue("el origen permanece fijo")
        origen = Dot(p.c2p(0, 0), color=MINT, radius=0.1)
        cero = tex(r"T(0)=0", 0.65, MINT).next_to(prop2, DOWN, buff=0.3).align_to(prop1, LEFT)
        self.play(Flash(origen, color=MINT), FadeIn(origen), Write(cero), run_time=0.8)
        self.cue("puede colapsar en el propio origen")
        rectas = VGroup(txt("rectas → rectas", 18, MUTED), txt("(o un punto, si es singular)", 18, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(cero, DOWN, buff=0.35).align_to(prop1, LEFT)
        self.play(FadeIn(rectas), run_time=0.6)
        self.cierre()


class E05Columnas(V007):
    numero = 5

    def construct(self):
        self.add(titulo("dos vectores determinan el plano"), cortina())
        p = plano(rango=4, escala=0.62, centro=LEFT * 2.6 + DOWN * 0.5, opacidad=0.5)
        self.add(p)
        e1, e2 = flecha(p, (1, 0), CYAN), flecha(p, (0, 1), VIOLET)
        r1 = tex(r"e_1", 0.6, CYAN).next_to(e1, DOWN, buff=0.05)
        r2 = tex(r"e_2", 0.6, VIOLET).next_to(e2, LEFT, buff=0.05)
        self.cue("una horizontal y otra vertical")
        self.play(GrowArrow(e1), GrowArrow(e2), FadeIn(r1), FadeIn(r2), run_time=0.8)
        self.cue("cualquier vector puede escribirse")
        x = np.array([1.0, 1.0])
        fx = flecha(p, x, AMBER)
        r_x = tex(r"x=x_1e_1+x_2e_2", 0.6, AMBER).move_to(UP * 2.0).align_to(RIGHT * 0.9, LEFT)
        self.play(GrowArrow(fx), FadeIn(r_x), run_time=0.8)
        self.cue("a dónde envía")
        grupo = VGroup(p, e1, e2, fx)
        self.play(FadeOut(r1), FadeOut(r2), ApplyPointwiseFunction(aplicar(p, A), grupo), run_time=2.0)
        r1n = tex(r"Ae_1=(2,1)", 0.55, CYAN).next_to(e1.get_end(), DOWN, buff=0.1)
        r2n = tex(r"Ae_2=(1,3)", 0.55, VIOLET).next_to(e2.get_end(), LEFT, buff=0.1)
        self.play(FadeIn(r1n), FadeIn(r2n), run_time=0.6)
        self.cue("las columnas de la matriz")
        columnas = tex(r"A=\big[\,Ae_1\ \big|\ Ae_2\,\big]", 0.7).next_to(r_x, DOWN, buff=0.45).align_to(r_x, LEFT)
        matriz = VGroup(tex(r"A=", 0.75), mat_tex(A, scale=0.75)).arrange(RIGHT, buff=0.15).next_to(columnas, DOWN, buff=0.3).align_to(r_x, LEFT)
        self.play(FadeIn(columnas), run_time=0.6)
        self.play(FadeIn(matriz), run_time=0.6)
        self.cue("reconstruyendo la transformación")
        formula = tex(r"Ax=x_1\,Ae_1+x_2\,Ae_2", 0.6, AMBER).next_to(matriz, DOWN, buff=0.45).align_to(r_x, LEFT)
        self.play(Write(formula), run_time=0.9)
        self.cierre()


class E06Familias(V007):
    numero = 6

    def construct(self):
        th = np.pi / 6
        familias = [("gira sin cambiar", "rotación", np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]), r"R_{\pi/6}", CYAN),
                    ("se estira más en una dirección", "escalamiento", np.diag([2.0, 0.5]), r"S=\mathrm{diag}(2,0.5)", MINT),
                    ("mediante una cizalla", "cizalla", C, r"H=\begin{pmatrix}1&1\\0&1\end{pmatrix}", AMBER),
                    ("invierte la orientación", "reflexión", np.diag([-1.0, 1.0]), r"R_f=\mathrm{diag}(-1,1)", VIOLET),
                    ("desaparecer por completo", "proyección", np.diag([1.0, 0.0]), r"P=\mathrm{diag}(1,0)", RED)]
        self.add(cortina(banda=False))
        self.cue("una sola cuadrícula")
        base = plano(rango=4, escala=0.62, centro=LEFT * 2.2 + DOWN * 0.3, opacidad=0.5)
        self.play(Create(base), run_time=0.8)
        for frase, nombre, M, latex, color in familias:
            p = base.copy()
            circ = Circle(radius=p.c2p(1, 0)[0] - p.c2p(0, 0)[0], color=MUTED, stroke_width=2).move_to(p.c2p(0, 0)).set_z_index(-4)
            circ.insert_n_curves(30)
            v1, v2 = flecha(p, (1, 0), CYAN, 3), flecha(p, (0, 1), VIOLET, 3)
            grupo = VGroup(p, circ, v1, v2)
            cab = VGroup(txt(nombre, 24, color), tex(latex, 0.62, color),
                         tex(f"\\det={np.linalg.det(M):.0f}" if abs(np.linalg.det(M)) > 1e-9 else r"\det=0", 0.55, MUTED))
            cab.arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(UP * 0.8).align_to(RIGHT * 1.2, LEFT)
            self.cue(frase)
            self.remove(base)
            self.add(grupo, cab)
            self.play(ApplyPointwiseFunction(aplicar(p, M), grupo), run_time=1.6)
            self.wait(0.3)
            self.remove(grupo, cab)
            self.add(base)
        self.cue("todas estas reglas son lineales")
        lema = VGroup(txt("origen fijo · combinaciones conservadas", 20, MINT),
                      txt("cambia qué geometría se preserva", 20, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        lema.move_to(UP * 0.5).align_to(RIGHT * 1.0, LEFT)
        self.play(FadeIn(lema), run_time=0.8)
        self.cierre()


class E07Determinante(V007):
    numero = 7

    def construct(self):
        self.add(titulo("el determinante mide cuánto espacio sobrevive"), cortina())
        p = plano(rango=4, escala=0.62, centro=LEFT * 2.6 + DOWN * 0.4, opacidad=0.45)
        self.add(p)
        cuadro = Polygon(p.c2p(0, 0), p.c2p(1, 0), p.c2p(1, 1), p.c2p(0, 1), color=AMBER, fill_color=AMBER, fill_opacity=0.35).set_z_index(-4)
        self.cue("el cuadrado unitario")
        self.play(FadeIn(cuadro), run_time=0.6)
        r1 = tex(r"\text{área}=1", 0.6, AMBER).move_to(UP * 1.8).align_to(RIGHT * 0.9, LEFT)
        self.play(FadeIn(r1), run_time=0.4)
        self.cue("cinco veces mayor")
        grupo = VGroup(p.copy(), cuadro)
        self.remove(cuadro)
        self.add(grupo)
        self.play(ApplyPointwiseFunction(aplicar(p, A), grupo), run_time=1.8)
        calc = tex(r"\det A=2\cdot3-1\cdot1=5", 0.65).next_to(r1, DOWN, buff=0.35).align_to(r1, LEFT)
        self.play(Write(calc), run_time=0.9)
        self.cue("el valor absoluto del determinante")
        factor = tex(r"\text{factor de área}=|\det A|=5", 0.58, MINT).next_to(calc, DOWN, buff=0.3).align_to(r1, LEFT)
        self.play(FadeIn(factor), run_time=0.6)
        self.cue("el signo indica")
        signo = VGroup(txt("signo: conserva o invierte", 18, MUTED), txt("la orientación", 18, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(factor, DOWN, buff=0.3).align_to(r1, LEFT)
        self.play(FadeIn(signo), run_time=0.6)
        self.cue("el paralelogramo se aplasta")
        p2 = plano(rango=4, escala=0.62, centro=LEFT * 2.6 + DOWN * 0.4, opacidad=0.45)
        cuadro2 = Polygon(p2.c2p(0, 0), p2.c2p(1, 0), p2.c2p(1, 1), p2.c2p(0, 1), color=RED, fill_color=RED, fill_opacity=0.35).set_z_index(-4)
        g2 = VGroup(p2, cuadro2)
        self.play(FadeOut(grupo), FadeIn(g2), run_time=0.6)
        self.play(ApplyPointwiseFunction(aplicar(p2, np.diag([1.0, 0.0])), g2), run_time=1.6)
        cero = tex(r"\det P=0", 0.65, RED).next_to(signo, DOWN, buff=0.35).align_to(r1, LEFT)
        self.play(FadeIn(cero), run_time=0.5)
        self.cue("no puede invertirse de forma única")
        perdida = VGroup(txt("pérdida de área", 18, RED), txt("y de una dirección (rango 1)", 18, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        perdida.next_to(cero, DOWN, buff=0.2).align_to(r1, LEFT)
        self.play(FadeIn(perdida), run_time=0.6)
        self.cierre()


class E08Orden(V007):
    numero = 8

    def construct(self):
        self.add(titulo("el orden de las reglas importa"))
        izq = plano(rango=3, escala=0.62, centro=LEFT * 3.4 + DOWN * 0.6, opacidad=0.45)
        der = plano(rango=3, escala=0.62, centro=RIGHT * 3.4 + DOWN * 0.6, opacidad=0.45)

        def figura(p, color):
            return Polygon(p.c2p(0, 0), p.c2p(1, 0), p.c2p(1, 1), p.c2p(0, 1), color=color, fill_color=color, fill_opacity=0.35)

        fa, fb = figura(izq, AMBER), figura(der, VIOLET)
        cab = VGroup(txt("primero D, después C", 20, AMBER).next_to(izq, UP, buff=0.15),
                     txt("primero C, después D", 20, VIOLET).next_to(der, UP, buff=0.15))
        self.cue("una después de otra")
        self.play(FadeIn(izq), FadeIn(der), FadeIn(fa), FadeIn(fb), FadeIn(cab), run_time=0.9)
        self.cue("cambiar el orden")
        self.play(ApplyPointwiseFunction(aplicar(izq, D), fa), ApplyPointwiseFunction(aplicar(der, C), fb), run_time=1.4)
        self.cue("primero una cizalla y luego otra")
        self.play(ApplyPointwiseFunction(aplicar(izq, C), fa), ApplyPointwiseFunction(aplicar(der, D), fb), run_time=1.4)
        self.cue("al revés")
        fantasma = fb.copy().set_fill(opacity=0).set_stroke(VIOLET, 2).move_to(izq.c2p(0, 0) + (fb.get_center() - der.c2p(0, 0)))
        self.play(TransformFromCopy(fb, fantasma), run_time=1.0)
        self.cue("el producto de matrices representa composición")
        cd = VGroup(tex(r"CD=", 0.6, AMBER), mat_tex(C @ D, AMBER)).arrange(RIGHT, buff=0.1).next_to(izq, DOWN, buff=0.25)
        dc = VGroup(tex(r"DC=", 0.6, VIOLET), mat_tex(D @ C, VIOLET)).arrange(RIGHT, buff=0.1).next_to(der, DOWN, buff=0.25)
        self.play(FadeIn(cd), FadeIn(dc), run_time=0.8)
        self.cue("actúa primero de y luego ce")
        orden = tex(r"CDx=C(Dx)", 0.6, MUTED).to_edge(UP, buff=0.9)
        self.play(FadeIn(orden), run_time=0.5)
        self.cue("no es conmutativa")
        neq = tex(r"CD\ne DC", 0.8, RED).move_to(DOWN * 3.3)
        self.play(Write(neq), run_time=0.7)
        self.cierre()


class E09Estados(V007):
    numero = 9

    def construct(self):
        self.add(titulo("combinar estados y transformarlos"))
        ax = Axes(x_range=[-2, 22, 2], y_range=[-1, 27, 3], x_length=6.0, y_length=5.2,
                  axis_config={"color": GRID, "stroke_width": 2, "include_tip": True}).to_edge(LEFT, buff=0.7).shift(DOWN * 0.3)
        self.add(ax)
        u, v = np.array([3, 4]), np.array([-1, 2])
        w = 2 * u - v
        aw = A @ w
        o = ax.c2p(0, 0)
        fu = Arrow(o, ax.c2p(*u), color=CYAN, buff=0, stroke_width=4)
        fv = Arrow(o, ax.c2p(*v), color=VIOLET, buff=0, stroke_width=4)
        self.cue("con el vector u igual a tres, cuatro")
        self.play(GrowArrow(fu), FadeIn(tex(r"u=(3,4)", 0.55, CYAN).next_to(fu.get_end(), RIGHT, buff=0.08)), run_time=0.7)
        self.cue("menos uno, dos")
        self.play(GrowArrow(fv), FadeIn(tex(r"v=(-1,2)", 0.55, VIOLET).next_to(fv.get_end(), LEFT, buff=0.08)), run_time=0.7)
        self.cue("dos u menos uve")
        dos_u = Arrow(o, ax.c2p(*(2 * u)), color=CYAN, buff=0, stroke_width=2.5).set_opacity(0.6)
        menos_v = Arrow(ax.c2p(*(2 * u)), ax.c2p(*w), color=VIOLET, buff=0, stroke_width=2.5)
        fw = Arrow(o, ax.c2p(*w), color=AMBER, buff=0, stroke_width=4.5)
        r_w = tex(r"w=2u-v=(7,6)", 0.6, AMBER).move_to(UP * 1.9).align_to(RIGHT * 0.6, LEFT)
        self.play(GrowArrow(dos_u), run_time=0.5)
        self.play(GrowArrow(menos_v), run_time=0.5)
        self.play(GrowArrow(fw), FadeIn(r_w), run_time=0.7)
        self.cue("al aplicar la matriz")
        faw = Arrow(o, ax.c2p(*aw), color=MINT, buff=0, stroke_width=4.5)
        r_aw = tex(r"Aw=\begin{pmatrix}2&1\\1&3\end{pmatrix}\begin{pmatrix}7\\6\end{pmatrix}=\begin{pmatrix}20\\25\end{pmatrix}", 0.6, MINT)
        r_aw.next_to(r_w, DOWN, buff=0.35).align_to(r_w, LEFT)
        self.play(TransformFromCopy(fw, faw), Write(r_aw), run_time=1.4)
        self.cue("dos operaciones distintas")
        pasos = VGroup(txt("1. construir un estado", 19), txt("2. aplicar la transformación", 19)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        pasos.next_to(r_aw, DOWN, buff=0.4).align_to(r_w, LEFT)
        self.play(FadeIn(pasos), run_time=0.7)
        self.cue("las normas")
        normas = tex(r"\|u\|_1=7,\ \|u\|_2=5,\ \|u\|_\infty=4", 0.55, MUTED).next_to(pasos, DOWN, buff=0.35).align_to(r_w, LEFT)
        self.play(FadeIn(normas), run_time=0.7)
        self.cue("sus unidades")
        sin_u = nota("ejemplo algebraico, sin unidades físicas", MUTED, 15).next_to(normas, DOWN, buff=0.2).align_to(r_w, LEFT)
        self.play(FadeIn(sin_u), run_time=0.5)
        self.cierre()


class E10Predice(V007):
    numero = 10

    def construct(self):
        p = plano(rango=6, escala=0.55, centro=LEFT * 2.6, opacidad=0.5)
        self.cue("simulador de transformaciones")
        self.play(Create(p), run_time=1.0)
        M = VGroup(tex(r"A=\begin{pmatrix}a&b\\c&d\end{pmatrix}", 0.8, AMBER)).move_to(UP * 2.2).align_to(RIGHT * 1.0, LEFT)
        self.play(FadeIn(M), run_time=0.6)
        preguntas = [("antes de mover cada control", r"T(0)\,?"), ("con una recta", r"\text{¿rectas?}"),
                     ("con el área", r"\det A\,?"), ("con la orientación", r"\text{¿orientación?}"),
                     ("conserva sumas y escalas", r"\text{¿aditividad y homogeneidad?}")]
        lista = VGroup()
        for frase, t in preguntas:
            item = tex(t, 0.6)
            lista.add(item)
        lista.arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(M, DOWN, buff=0.5).align_to(M, LEFT)
        for (frase, _), item in zip(preguntas, lista):
            self.cue(frase)
            self.play(FadeIn(item, shift=LEFT * 0.1), run_time=0.5)
        self.cue("qué propiedades matemáticas sobreviven")
        sim = nota("simulador de transformaciones · Cuaderno 2", MUTED, 16).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(sim), Indicate(lista, color=AMBER), run_time=0.9)
        self.cierre()
