"""V009 — Funciones de varias variables: dominio, superficie, niveles y límites. Nueve escenas.

Guion canónico: ``Guiones/V009_MAII_U1_03_FUNCIONES_VARIAS_VARIABLES`` (Matemáticas Aplicadas II).
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, RED, VIOLET, tex, titulo, txt
from estudio.narrado import Narrada, Narrada3D

SEMI = lambda x, y: np.sqrt(max(0.0, 4 - x * x - y * y))
F6 = lambda x, y: x * y / (x * x + y * y)
G7 = lambda x, y: x * x * y / (x ** 4 + y * y)


def ejes3d():
    return ThreeDAxes(x_range=[-2.6, 2.6, 1], y_range=[-2.6, 2.6, 1], z_range=[0, 2.6, 1], x_length=5.2, y_length=5.2, z_length=2.6,
                      axis_config={"color": GRID, "stroke_width": 2})


def semiesfera(ax, color=CYAN, opacidad=0.65):
    return Surface(lambda u, v: ax.c2p(u * np.cos(v), u * np.sin(v), np.sqrt(max(0.0, 4 - u * u))),
                   u_range=[0, 1.995], v_range=[0, TAU], resolution=(20, 40), fill_color=color, fill_opacity=opacidad,
                   stroke_color=BG, stroke_width=0.4, checkerboard_colors=[color, interpolate_color(ManimColor(color), ManimColor(BG), 0.35)])


def plano2d(rango=2.6, escala=1.0, centro=ORIGIN):
    p = NumberPlane(x_range=[-rango, rango, 1], y_range=[-rango, rango, 1], x_length=2 * rango * escala, y_length=2 * rango * escala,
                    background_line_style={"stroke_color": GRID, "stroke_width": 1.2, "stroke_opacity": 0.5},
                    axis_config={"stroke_color": MUTED, "stroke_width": 2}, faded_line_ratio=1).move_to(centro)
    return p


class V009(Narrada):
    episodio = "V009"


class V009_3D(Narrada3D):
    episodio = "V009"

    def fijo(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs


class E01DosControles(V009_3D):
    numero = 1

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES, zoom=0.9)
        ax = ejes3d()
        self.cue("un sistema puede responder")
        self.play(Create(ax), run_time=1.0)
        f = lambda x, y: 1.2 + 0.6 * np.exp(-((x - 0.5) ** 2 + (y + 0.3) ** 2)) - 0.12 * (x * x + y * y) * 0.5
        self.cue("la posición horizontal y vertical")
        punto = Dot3D(ax.c2p(1, -1, 0), color=AMBER, radius=0.08)
        altura = Line(ax.c2p(1, -1, 0), ax.c2p(1, -1, f(1, -1)), color=AMBER, stroke_width=4)
        cima = Dot3D(ax.c2p(1, -1, f(1, -1)), color=AMBER, radius=0.08)
        self.play(FadeIn(punto), run_time=0.4)
        self.play(Create(altura), FadeIn(cima), run_time=0.8)
        self.cue("solo cambiamos una coordenada")
        corte = ParametricFunction(lambda t: ax.c2p(t, -1, f(t, -1)), t_range=[-2.4, 2.4], color=MINT, stroke_width=4)
        self.play(Create(corte), run_time=1.2)
        self.cue("sobre todo el plano")
        sup = Surface(lambda u, v: ax.c2p(u, v, f(u, v)), u_range=[-2.4, 2.4], v_range=[-2.4, 2.4], resolution=(20, 20),
                      fill_color=CYAN, fill_opacity=0.55, stroke_color=BG, stroke_width=0.3,
                      checkerboard_colors=[CYAN, interpolate_color(ManimColor(CYAN), ManimColor(BG), 0.35)])
        self.play(Create(sup), run_time=2.0)
        rotulo = tex(r"z=f(x,y),\qquad f:D\subset\mathbb{R}^2\to\mathbb{R}", 0.7).to_corner(UL, buff=0.4)
        self.fijo(rotulo)
        self.play(FadeIn(rotulo), run_time=0.6)
        self.cue("cómo leerla")
        self.begin_ambient_camera_rotation(rate=0.12)
        self.cierre()


class E02Dominio(V009):
    numero = 2

    def construct(self):
        self.add(titulo("el dominio es el mapa donde la función existe"))
        izq = plano2d(escala=0.85, centro=LEFT * 3.3 + DOWN * 0.4)
        der = plano2d(escala=0.85, centro=RIGHT * 3.3 + DOWN * 0.4)
        self.cue("dónde está definida")
        self.play(Create(izq), Create(der), run_time=1.0)
        self.cue("el radicando no puede ser negativo")
        disco = Circle(radius=der.c2p(2, 0)[0] - der.c2p(0, 0)[0], color=MINT, stroke_width=4, fill_color=MINT, fill_opacity=0.2).move_to(der.c2p(0, 0))
        r_d = tex(r"\sqrt{4-x^2-y^2}:\ x^2+y^2\le4", 0.55, MINT).next_to(der, UP, buff=0.12)
        self.play(FadeIn(disco), FadeIn(r_d), run_time=0.9)
        self.cue("su argumento debe ser positivo")
        s = izq.c2p(2.6, 0)[0] - izq.c2p(0, 0)[0]
        o = izq.c2p(0, 0)
        semi = Polygon(o + np.array([-s, -s, 0]), o + np.array([s, s, 0]), o + np.array([s, -s, 0]), stroke_width=0, fill_color=AMBER, fill_opacity=0.22)
        r_l = tex(r"\log(x-y):\ x>y", 0.55, AMBER).next_to(izq, UP, buff=0.12)
        self.play(FadeIn(semi), FadeIn(r_l), run_time=0.9)
        self.cue("si el borde pertenece")
        borde_d = Circle(radius=disco.radius, color=MINT, stroke_width=5).move_to(der.c2p(0, 0))
        self.play(Create(borde_d), run_time=0.8)
        r_bd = txt("borde incluido: la raíz puede valer 0", 16, MINT).next_to(der, DOWN, buff=0.15)
        self.play(FadeIn(r_bd), run_time=0.4)
        self.cue("excluimos la recta")
        recta = DashedLine(o + np.array([-s, -s, 0]), o + np.array([s, s, 0]), color=RED, dash_length=0.12, stroke_width=4)
        r_bl = txt("recta x = y excluida", 16, RED).next_to(izq, DOWN, buff=0.15)
        self.play(Create(recta), FadeIn(r_bl), run_time=0.8)
        self.cue("donde en realidad no está definido")
        self.play(Indicate(semi, color=AMBER, scale_factor=1.0), Indicate(disco, color=MINT, scale_factor=1.0), run_time=1.0)
        self.cierre()


class E03Superficie(V009_3D):
    numero = 3

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-55 * DEGREES, zoom=0.95)
        ax = ejes3d()
        disco = Circle(radius=ax.c2p(2, 0, 0)[0] - ax.c2p(0, 0, 0)[0], color=MINT, fill_color=MINT, fill_opacity=0.15).move_to(ax.c2p(0, 0, 0))
        self.add(ax)
        self.cue("elevemos cada punto")
        self.play(FadeIn(disco), run_time=0.6)
        palos = VGroup(*[Line(ax.c2p(r * np.cos(a), r * np.sin(a), 0), ax.c2p(r * np.cos(a), r * np.sin(a), SEMI(r * np.cos(a), r * np.sin(a))),
                              color=AMBER, stroke_width=2) for r in (0.5, 1.0, 1.5, 1.9) for a in np.linspace(0, TAU, 9)[:-1]])
        self.play(LaggedStart(*[Create(p) for p in palos], lag_ratio=0.03), run_time=1.6)
        sup = semiesfera(ax)
        self.play(Create(sup), FadeOut(palos), run_time=1.8)
        self.cue("el centro del disco alcanza altura dos")
        cima = Dot3D(ax.c2p(0, 0, 2), color=AMBER, radius=0.1)
        r_c = tex(r"z_{\max}=2\ \text{en}\ (0,0)", 0.6, AMBER).to_corner(UR, buff=0.5)
        self.add_fixed_in_frame_mobjects(r_c)
        self.play(FadeIn(cima), FadeIn(r_c), run_time=0.6)
        self.cue("el borde llega a cero")
        borde = Circle(radius=disco.radius, color=MINT, stroke_width=5).move_to(ax.c2p(0, 0, 0))
        r_b = tex(r"z=0\ \text{si}\ x^2+y^2=4", 0.6, MINT).next_to(r_c, DOWN, buff=0.2)
        self.add_fixed_in_frame_mobjects(r_b)
        self.play(Create(borde), FadeIn(r_b), run_time=0.6)
        self.cue("es solo la mitad superior")
        mitad = txt("solo la mitad superior; no es un sólido", 18, MUTED).to_corner(DL, buff=0.4)
        self.add_fixed_in_frame_mobjects(mitad)
        self.play(FadeIn(mitad), run_time=0.5)
        self.cue("el dominio sigue siendo el mapa")
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=2.0)
        self.cierre()


class E04Niveles(V009_3D):
    numero = 4

    def construct(self):
        self.set_camera_orientation(phi=64 * DEGREES, theta=-55 * DEGREES, zoom=0.95)
        ax = ejes3d()
        sup = semiesfera(ax, opacidad=0.45)
        self.add(ax, sup)
        self.cue("fijar una altura")
        c = ValueTracker(1.0)
        losa = always_redraw(lambda: Square(side_length=5.2, stroke_width=0, fill_color=AMBER, fill_opacity=0.18).move_to(ax.c2p(0, 0, c.get_value())))
        anillo = always_redraw(lambda: Circle(radius=(ax.c2p(1, 0, 0)[0] - ax.c2p(0, 0, 0)[0]) * np.sqrt(max(1e-4, 4 - c.get_value() ** 2)),
                                              color=AMBER, stroke_width=4).move_to(ax.c2p(0, 0, c.get_value())))
        self.play(FadeIn(losa), Create(anillo), run_time=1.0)
        self.cue("se proyecta sobre el plano")
        sombras = VGroup()
        colores = [MINT, CYAN, VIOLET, AMBER]
        for k, nivel in enumerate((0.5, 1.0, 1.5, 1.9)):
            sombras.add(Circle(radius=(ax.c2p(1, 0, 0)[0] - ax.c2p(0, 0, 0)[0]) * np.sqrt(4 - nivel ** 2), color=colores[k], stroke_width=3).move_to(ax.c2p(0, 0, 0)))
        self.play(TransformFromCopy(anillo, sombras[1]), run_time=1.0)
        self.cue("mirar la misma función desde arriba")
        for k in (0, 2, 3):
            self.play(c.animate.set_value([0.5, 1.0, 1.5, 1.9][k]), run_time=0.6)
            self.play(TransformFromCopy(anillo, sombras[k]), run_time=0.5)
        self.cue("circunferencias concéntricas")
        self.play(FadeOut(losa), FadeOut(anillo), sup.animate.set_fill(opacity=0.12), run_time=0.6)
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=2.0)
        ecu = tex(r"f(x,y)=c\ \Leftrightarrow\ x^2+y^2=4-c^2", 0.62).to_corner(UL, buff=0.4)
        cima = tex(r"c=2:\ \text{solo }(0,0)", 0.55, AMBER).next_to(ecu, DOWN, buff=0.2).align_to(ecu, LEFT)
        etiquetas = VGroup(*[tex(f"c={n}", 0.45, col) for n, col in zip((0.5, 1.0, 1.5, 1.9), colores)]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        etiquetas.to_corner(UR, buff=0.6)
        self.add_fixed_in_frame_mobjects(ecu, cima, etiquetas)
        self.play(FadeIn(ecu), FadeIn(etiquetas), run_time=0.8)
        self.cue("en la cima se reducen a un punto")
        self.play(FadeIn(cima), Flash(ax.c2p(0, 0, 0), color=AMBER), run_time=0.8)
        self.cierre()


class E05Campo(V009):
    numero = 5

    def construct(self):
        self.add(titulo("una función no tiene por qué ser una altura"))
        p = plano2d(escala=1.0, centro=LEFT * 2.2 + DOWN * 0.35)
        self.add(p)
        self.cue("cada punto recibía un número")
        mapa = VGroup(*[Square(side_length=0.48, stroke_width=0, fill_color=interpolate_color(ManimColor(BG), ManimColor(CYAN), SEMI(x, y) / 2), fill_opacity=0.85)
                        .move_to(p.c2p(x, y)) for x in np.arange(-2.25, 2.3, 0.5) for y in np.arange(-2.25, 2.3, 0.5)])
        self.play(FadeIn(mapa), run_time=0.9)
        self.cue("asignar una flecha a cada punto")
        campo = ArrowVectorField(lambda pt: np.array([-(pt[1] - p.c2p(0, 0)[1]), pt[0] - p.c2p(0, 0)[0], 0]) * 0.45,
                                 x_range=[p.c2p(-2.4, 0)[0], p.c2p(2.4, 0)[0], 0.5], y_range=[p.c2p(0, -2.4)[1], p.c2p(0, 2.4)[1], 0.5],
                                 colors=[MINT, AMBER], length_func=lambda n: 0.4 * np.tanh(n))
        self.play(FadeOut(mapa), Create(campo), run_time=1.6)
        formula = tex(r"F(x,y)=(-y,\ x)", 0.75).to_edge(RIGHT, buff=0.8).shift(UP * 1.6)
        self.play(Write(formula), run_time=0.8)
        self.cue("tangentes a círculos")
        circ = Circle(radius=p.c2p(1.5, 0)[0] - p.c2p(0, 0)[0], color=VIOLET, stroke_width=2).move_to(p.c2p(0, 0))
        orto = tex(r"F\cdot(x,y)=-yx+xy=0", 0.6, VIOLET).next_to(formula, DOWN, buff=0.35)
        self.play(Create(circ), FadeIn(orto), run_time=0.9)
        particula = Dot(p.c2p(1.5, 0), color=AMBER, radius=0.1)
        self.play(FadeIn(particula), run_time=0.3)
        self.play(MoveAlongPath(particula, circ), run_time=2.4, rate_func=linear)
        self.cue("responden preguntas diferentes")
        preg = VGroup(txt("campo escalar: ¿cuánto vale?", 19, CYAN), txt("campo vectorial: ¿hacia dónde apunta?", 19, AMBER))
        preg.arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(orto, DOWN, buff=0.5)
        self.play(FadeIn(preg), run_time=0.8)
        self.cierre()


class E06Caminos(V009):
    numero = 6

    def construct(self):
        self.add(titulo("¿existe un límite en el punto?"))
        p = plano2d(rango=2.2, escala=1.0, centro=LEFT * 3.0 + DOWN * 0.4)
        self.add(p)
        origen = Dot(p.c2p(0, 0), color=RED, radius=0.09)
        self.cue("infinitas maneras de aproximarnos")
        rutas = VGroup(*[ParametricFunction(lambda t, a=a: p.c2p(t * np.cos(a + 2 * t), t * np.sin(a + 2 * t)), t_range=[0.02, 2.0], color=FAINT, stroke_width=2)
                         for a in np.linspace(0, TAU, 7)[:-1]])
        self.play(GrowFromCenter(origen), LaggedStart(*[Create(r) for r in rutas], lag_ratio=0.15), run_time=1.8)
        self.cue("todas deben conducir al mismo valor")
        self.play(rutas.animate.set_opacity(0.25), run_time=0.4)
        self.cue("una función que parece sencilla")
        formula = tex(r"f(x,y)=\frac{xy}{x^2+y^2}", 0.8).to_edge(RIGHT, buff=0.9).shift(UP * 1.8)
        self.play(Write(formula), run_time=0.9)
        self.cue("por el eje equis")
        t = ValueTracker(2.0)
        viajero1 = always_redraw(lambda: Dot(p.c2p(t.get_value(), 0), color=MINT, radius=0.09))
        eje = Line(p.c2p(2.0, 0), p.c2p(0.02, 0), color=MINT, stroke_width=4)
        lect1 = always_redraw(lambda: tex(f"y=0:\\ f={F6(t.get_value(), 0):.3f}", 0.6, MINT).next_to(formula, DOWN, buff=0.4).align_to(formula, LEFT))
        self.add(viajero1, lect1)
        self.play(Create(eje), t.animate.set_value(0.03), run_time=1.6)
        self.cue("donde ye es igual a equis")
        s = ValueTracker(2.0)
        viajero2 = always_redraw(lambda: Dot(p.c2p(s.get_value(), s.get_value()), color=AMBER, radius=0.09))
        diag = Line(p.c2p(2.0, 2.0), p.c2p(0.02, 0.02), color=AMBER, stroke_width=4)
        lect2 = always_redraw(lambda: tex(f"y=x:\\ f={F6(s.get_value(), s.get_value()):.3f}", 0.6, AMBER).next_to(lect1, DOWN, buff=0.3).align_to(formula, LEFT))
        self.add(viajero2, lect2)
        self.play(Create(diag), s.animate.set_value(0.03), run_time=1.6)
        self.cue("dos caminos bastan")
        concl = VGroup(tex(r"0\ne\tfrac12", 0.75, RED), txt("⇒ el límite no existe", 20, RED)).arrange(RIGHT, buff=0.3).next_to(lect2, DOWN, buff=0.5).align_to(formula, LEFT)
        self.play(FadeIn(concl), Flash(origen, color=RED), run_time=0.9)
        self.cierre()


class E07MuchosCaminos(V009):
    numero = 7

    def construct(self):
        self.add(titulo("muchos caminos no prueban que el límite exista"))
        p = plano2d(rango=1.6, escala=1.35, centro=LEFT * 3.0 + DOWN * 0.4)
        self.add(p)
        origen = Dot(p.c2p(0, 0), color=RED, radius=0.09)
        self.add(origen)
        formula = tex(r"g(x,y)=\frac{x^2y}{x^4+y^2}", 0.8).to_edge(RIGHT, buff=0.9).shift(UP * 1.9)
        self.cue("probamos diez caminos")
        self.play(Write(formula), run_time=0.9)
        self.cue("sobre los dos ejes vale cero")
        ejes_r = VGroup(Line(p.c2p(1.5, 0), p.c2p(0.02, 0), color=MINT, stroke_width=4), Line(p.c2p(0, 1.5), p.c2p(0, 0.02), color=MINT, stroke_width=4))
        self.play(Create(ejes_r), run_time=1.0)
        r1 = tex(r"\text{ejes: }g=0", 0.6, MINT).next_to(formula, DOWN, buff=0.4).align_to(formula, LEFT)
        self.play(FadeIn(r1), run_time=0.4)
        self.cue("por cualquier recta")
        rectas = VGroup(*[Line(p.c2p(1.5 * np.cos(a), 1.5 * np.sin(a)), p.c2p(0.02 * np.cos(a), 0.02 * np.sin(a)), color=CYAN, stroke_width=2.5)
                          for a in np.linspace(0, PI, 9)[1:-1] if abs(a - PI / 2) > 0.1])
        r2 = tex(r"y=mx:\ g=\frac{m\,x}{x^2+m^2}\to0", 0.6, CYAN).next_to(r1, DOWN, buff=0.3).align_to(formula, LEFT)
        self.play(LaggedStart(*[Create(r) for r in rectas], lag_ratio=0.12), FadeIn(r2), run_time=1.6)
        self.cue("la parábola ye igual a equis al cuadrado")
        parab = ParametricFunction(lambda t: p.c2p(1.22 - t, (1.22 - t) ** 2), t_range=[0, 1.2], color=AMBER, stroke_width=5)
        r3 = tex(r"y=x^2:\ g=\frac{x^4}{2x^4}=\tfrac12", 0.6, AMBER).next_to(r2, DOWN, buff=0.3).align_to(formula, LEFT)
        viajero = Dot(p.c2p(1.2, 1.44), color=AMBER, radius=0.09)
        self.play(Create(parab), MoveAlongPath(viajero, parab), run_time=1.8)
        self.play(FadeIn(r3), run_time=0.5)
        self.cue("descubrir una contradicción")
        lema = VGroup(txt("caminos: refutan,", 19, AMBER), txt("no certifican", 19, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        lema.next_to(r3, DOWN, buff=0.45).align_to(formula, LEFT)
        self.play(FadeIn(lema), run_time=0.7)
        self.cierre()


class E08TresVistas(V009):
    numero = 8

    def construct(self):
        self.add(titulo("la geometría depende de cómo miramos"))
        f = lambda x, y: 4 - x * x - 0.5 * y * y
        mapa = plano2d(rango=2, escala=0.8, centro=LEFT * 4.3 + DOWN * 0.5)
        niveles = VGroup(*[ParametricFunction(lambda t, c=c: mapa.c2p(np.sqrt(4 - c) * np.cos(t), np.sqrt(2 * (4 - c)) * np.sin(t)), t_range=[0, TAU],
                                              color=interpolate_color(ManimColor(MINT), ManimColor(AMBER), c / 4), stroke_width=2.5) for c in (1, 2, 3, 3.6)])
        cab = VGroup(txt("curvas de nivel", 18, MINT).next_to(mapa, UP, buff=0.15))
        cx = Axes(x_range=[-2, 2, 1], y_range=[0, 4.5, 2], x_length=3.0, y_length=2.0, axis_config={"color": GRID, "include_tip": False}).move_to(RIGHT * 0.3 + UP * 0.6)
        cy = Axes(x_range=[-2, 2, 1], y_range=[0, 4.5, 2], x_length=3.0, y_length=2.0, axis_config={"color": GRID, "include_tip": False}).move_to(RIGHT * 0.3 + DOWN * 2.0)
        r_cx = tex(r"f(x,\,y_0)", 0.5, CYAN).next_to(cx, UP, buff=0.05)
        r_cy = tex(r"f(x_0,\,y)", 0.5, VIOLET).next_to(cy, UP, buff=0.05)
        valor = VGroup(txt("superficie", 18, AMBER), tex(r"z=f(x,y)", 0.6, AMBER)).arrange(DOWN, buff=0.15).to_edge(RIGHT, buff=0.9).shift(UP * 1.4)
        self.cue("no son tres objetos distintos")
        self.play(FadeIn(mapa), Create(niveles), FadeIn(cab), run_time=1.2)
        self.play(Create(cx), Create(cy), FadeIn(r_cx), FadeIn(r_cy), FadeIn(valor), run_time=1.0)
        x0 = ValueTracker(0.8)
        y0 = ValueTracker(-0.6)
        punto = always_redraw(lambda: Dot(mapa.c2p(x0.get_value(), y0.get_value()), color=RED, radius=0.08))
        guia_h = always_redraw(lambda: DashedLine(mapa.c2p(-2, y0.get_value()), mapa.c2p(2, y0.get_value()), color=CYAN, dash_length=0.06))
        guia_v = always_redraw(lambda: DashedLine(mapa.c2p(x0.get_value(), -2), mapa.c2p(x0.get_value(), 2), color=VIOLET, dash_length=0.06))
        corte_x = always_redraw(lambda: cx.plot(lambda x: f(x, y0.get_value()), x_range=[-2, 2], color=CYAN, stroke_width=3))
        corte_y = always_redraw(lambda: cy.plot(lambda y: f(x0.get_value(), y), x_range=[-2, 2], color=VIOLET, stroke_width=3))
        mx = always_redraw(lambda: Dot(cx.c2p(x0.get_value(), f(x0.get_value(), y0.get_value())), color=RED, radius=0.07))
        my = always_redraw(lambda: Dot(cy.c2p(y0.get_value(), f(x0.get_value(), y0.get_value())), color=RED, radius=0.07))
        lect = always_redraw(lambda: tex(f"f({x0.get_value():.1f},{y0.get_value():.1f})={f(x0.get_value(), y0.get_value()):.2f}", 0.55, RED)
                             .next_to(valor, DOWN, buff=0.4))
        self.cue("la perspectiva muestra alturas")
        self.add(guia_h, guia_v, corte_x, corte_y, punto, mx, my, lect)
        self.play(FadeIn(punto), run_time=0.4)
        self.cue("los contornos muestran")
        self.play(x0.animate.set_value(-1.0), run_time=1.6)
        self.cue("los cortes muestran")
        self.play(y0.animate.set_value(1.2), run_time=1.6)
        self.cue("elegir una representación adecuada")
        self.play(x0.animate.set_value(0.3), y0.animate.set_value(0.0), run_time=1.4)
        self.cierre()


class E09LeerElMapa(V009):
    numero = 9

    def construct(self):
        self.add(titulo("antes de calcular, aprende a leer el mapa"))
        mapa = plano2d(rango=2.2, escala=0.95, centro=LEFT * 3.0 + DOWN * 0.4)
        disco = Circle(radius=mapa.c2p(2, 0)[0] - mapa.c2p(0, 0)[0], color=MINT, fill_color=MINT, fill_opacity=0.12).move_to(mapa.c2p(0, 0))
        niveles = VGroup(*[Circle(radius=(mapa.c2p(1, 0)[0] - mapa.c2p(0, 0)[0]) * np.sqrt(4 - c * c), color=CYAN, stroke_width=2).move_to(mapa.c2p(0, 0))
                           for c in (0.5, 1.0, 1.5)])
        self.cue("en el simulador")
        self.play(FadeIn(mapa), FadeIn(disco), Create(niveles), run_time=1.2)
        lista = VGroup(txt("1. dominio", 21, MINT), txt("2. qué representa cada eje", 21, CYAN),
                       txt("3. qué curva es cada nivel", 21, AMBER), txt("4. punto de evaluación", 21, RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        lista.to_edge(RIGHT, buff=0.8).shift(UP * 0.6)
        self.cue("identifica primero dónde existe")
        self.play(FadeIn(lista[0]), Indicate(disco, color=MINT, scale_factor=1.0), run_time=0.8)
        self.cue("qué representa cada eje")
        self.play(FadeIn(lista[1]), run_time=0.5)
        self.cue("qué curva corresponde")
        self.play(FadeIn(lista[2]), Indicate(niveles[1], color=AMBER, scale_factor=1.0), run_time=0.8)
        punto = Dot(mapa.c2p(1.0, 0.6), color=RED, radius=0.09)
        self.play(FadeIn(lista[3]), GrowFromCenter(punto), run_time=0.6)
        self.cue("en el siguiente video")
        sigue = VGroup(txt("siguiente: si cambian un poco las entradas,", 17, MUTED), txt("¿cuánto cambia la salida y hacia dónde crece más?", 17, MUTED))
        sigue.arrange(DOWN, aligned_edge=LEFT, buff=0.08).to_edge(DOWN, buff=0.3).to_edge(RIGHT, buff=0.6)
        self.play(FadeIn(sigue), run_time=0.8)
        self.cierre()
