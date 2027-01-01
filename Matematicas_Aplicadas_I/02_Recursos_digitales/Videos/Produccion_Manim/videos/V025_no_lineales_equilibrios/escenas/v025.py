"""V025 — Los puntos donde nada cambia no cuentan toda la historia. Ocho escenas.

Guion canónico: ``Guiones/V025_SISTEMAS_NO_LINEALES_EQUILIBRIOS_NULCLINAS`` (Matemáticas Aplicadas IV).
"""

from __future__ import annotations

import contourpy
import numpy as np
from manim import *
from scipy.integrate import solve_ivp

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

AL, BE, DE, GA = 0.1, 0.00002, 0.0001, 0.04
RS, FS = GA / DE, AL / BE
assert (round(RS, 9), round(FS, 9)) == (400.0, 5000.0)


def G(R, F):
    return np.array([AL * R - BE * R * F, DE * R * F - GA * F])


JAC = np.array([[AL - BE * FS, -BE * RS], [DE * FS, DE * RS - GA]])
assert np.allclose(JAC, [[0, -0.008], [0.5, 0]])
assert np.allclose(np.linalg.eigvals(JAC), [0.0632456j, -0.0632456j], atol=1e-7) and abs(2 * np.pi / np.sqrt(0.004) - 99.35) < 0.01


def H(R, F):
    return DE * R - GA * np.log(R) + BE * F - AL * np.log(F)


SOL = solve_ivp(lambda t, X: G(*X), (0, 300), [600.0, 5000.0], rtol=1e-10, atol=1e-8, dense_output=True)
_hs = H(*SOL.y)
assert np.ptp(_hs) < 1e-9


def plano(ancho=6.0, alto=4.2):
    ax = Axes(x_range=[0, 1000, 200], y_range=[0, 10000, 2000], x_length=ancho, y_length=alto,
              axis_config={"color": GRID, "include_numbers": True, "font_size": 12})
    et = VGroup(txt("presas R", 13, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.15), txt("depredadores F", 13, MUTED).next_to(ax.y_axis.get_end(), UP, buff=0.1))
    return ax, et


def orbita(ax, X0, t1, color=AMBER, ancho=3):
    s = solve_ivp(lambda t, X: G(*X), (0, t1), X0, rtol=1e-9, atol=1e-8, dense_output=True)
    ts = np.linspace(0, t1, 600)
    return VMobject(color=color, stroke_width=ancho).set_points_smoothly([ax.c2p(*s.sol(t)) for t in ts])


def campo(ax, color=FAINT):
    g = VGroup()
    for R in np.linspace(50, 950, 10):
        for F in np.linspace(500, 9500, 10):
            v = G(R, F)
            d = np.array([v[0] * ax.x_axis.get_unit_size(), v[1] * ax.y_axis.get_unit_size(), 0])
            n = np.linalg.norm(d)
            if n < 1e-12:
                continue
            c = ax.c2p(R, F)
            g.add(Arrow(c - 0.16 * d / n, c + 0.16 * d / n, buff=0, color=color, stroke_width=2, max_tip_length_to_length_ratio=0.35))
    return g


class E01Interactuar(Narrada):
    episodio, numero = "V025", 1

    def construct(self):
        self.add(titulo("Dos poblaciones cambian al interactuar"))
        a1 = Axes(x_range=[0, 300, 50], y_range=[0, 700, 200], x_length=7.0, y_length=1.8, axis_config={"color": GRID, "include_numbers": True, "font_size": 12}).move_to(UP * 0.9 + LEFT * 1.6)
        a2 = Axes(x_range=[0, 300, 50], y_range=[0, 7000, 2000], x_length=7.0, y_length=1.8, axis_config={"color": GRID, "include_numbers": True, "font_size": 12}).move_to(DOWN * 1.9 + LEFT * 1.6)
        l = VGroup(txt("presas R(t)", 15, CYAN).next_to(a1, RIGHT, buff=0.3), txt("depredadores F(t)", 15, RED).next_to(a2, RIGHT, buff=0.3),
                   tex("t", 0.45, MUTED).next_to(a2.x_axis.get_end(), DOWN, buff=0.1))
        self.cue("Imaginemos una población de presas")
        self.play(Create(a1), Create(a2), FadeIn(l), run_time=1.0)
        ts = np.linspace(0, 300, 600)
        cR = VMobject(color=CYAN, stroke_width=3).set_points_smoothly([a1.c2p(t, SOL.sol(t)[0]) for t in ts])
        cF = VMobject(color=RED, stroke_width=3).set_points_smoothly([a2.c2p(t, SOL.sol(t)[1]) for t in ts])
        self.cue("Si hay muchas presas")
        self.play(Create(cR), Create(cF), run_time=3.0, rate_func=linear)
        self.cue("Ninguna de las dos poblaciones evoluciona aislada")
        m = VGroup(txt("dos variables de estado", 16, AMBER), txt("dos tasas que dependen de ambas", 16, AMBER)).arrange(DOWN, buff=0.1).to_edge(UP, buff=0.9).shift(RIGHT * 3.6)
        self.play(FadeIn(m), run_time=0.7)
        self.cierre()


class E02Campo(Narrada):
    episodio, numero = "V025", 2

    def construct(self):
        self.add(titulo("El campo vectorial describe todas las direcciones posibles"))
        ax, et = plano()
        VGroup(ax, et).move_to(LEFT * 2.4 + DOWN * 0.4)
        self.add(ax, et)
        self.cue("En cada estado")
        mod = VGroup(tex(r"R'=0.1R-0.00002RF", 0.6, CYAN), tex(r"F'=0.0001RF-0.04F", 0.6, RED)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(RIGHT * 4.3 + UP * 2.0)
        self.play(FadeIn(mod), run_time=0.8)
        p = ax.c2p(700, 3000)
        v = G(700, 3000)
        d = np.array([v[0] * ax.x_axis.get_unit_size(), v[1] * ax.y_axis.get_unit_size(), 0])
        un = Arrow(p, p + 0.9 * d / np.linalg.norm(d), buff=0, color=AMBER, stroke_width=5)
        lu = tex(r"G(700,3000)=(28,\,90)", 0.5, AMBER).next_to(ax, RIGHT, buff=0.3).shift(DOWN * 0.6)
        assert np.allclose(v, [28, 90])
        self.play(FadeIn(Dot(p, color=AMBER, radius=0.07)), GrowArrow(un), FadeIn(lu), run_time=0.9)
        self.cue("Ese vector no es la trayectoria")
        nt = txt("vector = dirección inicial, no la trayectoria", 15, MUTED).next_to(mod, DOWN, buff=0.4)
        self.play(FadeIn(nt), run_time=0.6)
        self.cue("Al dibujar muchos vectores")
        cam = campo(ax)
        self.play(LaggedStart(*[GrowArrow(a) for a in cam], lag_ratio=0.01), run_time=1.8)
        self.cue("Las curvas solución deben seguir esas flechas")
        o = orbita(ax, [700.0, 3000.0], 100)
        self.play(Create(o), run_time=2.0)
        self.cierre()


class E03Nulclinas(Narrada):
    episodio, numero = "V025", 3

    def construct(self):
        self.add(titulo("Las nulclinas separan dónde sube y dónde baja cada población"))
        ax, et = plano()
        VGroup(ax, et).move_to(LEFT * 2.4 + DOWN * 0.4)
        self.add(ax, et, campo(ax))
        self.cue("Para el modelo clásico del cuaderno")
        n1 = VGroup(Line(ax.c2p(0, 5000), ax.c2p(1000, 5000), color=CYAN, stroke_width=4), Line(ax.c2p(0, 0), ax.c2p(0, 10000), color=CYAN, stroke_width=4))
        l1 = tex(r"R'=0:\ R=0\ \text{o}\ F=5000", 0.55, CYAN).move_to(RIGHT * 4.2 + UP * 2.0)
        self.play(Create(n1), FadeIn(l1), run_time=1.0)
        self.cue("La tasa de los depredadores se anula")
        n2 = VGroup(Line(ax.c2p(400, 0), ax.c2p(400, 10000), color=RED, stroke_width=4), Line(ax.c2p(0, 0), ax.c2p(1000, 0), color=RED, stroke_width=4))
        l2 = tex(r"F'=0:\ F=0\ \text{o}\ R=400", 0.55, RED).next_to(l1, DOWN, buff=0.25)
        self.play(Create(n2), FadeIn(l2), run_time=1.0)
        sig = VGroup(*[tex(s, 0.45, MUTED).move_to(ax.c2p(*c)) for s, c in (
            (r"R'>0,\ F'<0", (200, 2500)), (r"R'>0,\ F'>0", (700, 2500)), (r"R'<0,\ F'>0", (700, 7500)), (r"R'<0,\ F'<0", (200, 7500)))])
        for s_ in sig:
            s_.add_background_rectangle(color=BG, opacity=0.85)
        self.play(FadeIn(sig), run_time=0.8)
        self.cue("Esas curvas se llaman nulclinas")
        m = VGroup(txt("nulclina: una sola componente vale cero", 15, AMBER), txt("no es trayectoria ni, en general, equilibrio", 14, MUTED)).arrange(DOWN, buff=0.1).next_to(l2, DOWN, buff=0.45)
        self.play(FadeIn(m), run_time=0.7)
        self.cierre()


class E04Equilibrios(Narrada):
    episodio, numero = "V025", 4

    def construct(self):
        self.add(titulo("Los equilibrios son intersecciones simultáneas"))
        ax, et = plano()
        VGroup(ax, et).move_to(LEFT * 2.4 + DOWN * 0.4)
        n = VGroup(Line(ax.c2p(0, 5000), ax.c2p(1000, 5000), color=CYAN, stroke_width=3), Line(ax.c2p(400, 0), ax.c2p(400, 10000), color=RED, stroke_width=3))
        self.add(ax, et, n)
        self.cue("Un equilibrio aparece donde ambas tasas")
        e0 = Dot(ax.c2p(0, 0), color=AMBER, radius=0.1)
        e1 = Dot(ax.c2p(400, 5000), color=AMBER, radius=0.1)
        ge = tex(r"G(X^*)=0", 0.7, AMBER).move_to(RIGHT * 4.2 + UP * 2.0)
        self.play(FadeIn(ge), run_time=0.6)
        self.cue("En este modelo hay dos")
        l0 = tex(r"(0,0)", 0.5, AMBER).next_to(e0, UR, buff=0.05)
        l1 = tex(r"(400,\,5000)", 0.55, AMBER).next_to(e1, UR, buff=0.08)
        self.play(FadeIn(e0, scale=1.8), FadeIn(l0), run_time=0.6)
        self.play(FadeIn(e1, scale=1.8), FadeIn(l1), run_time=0.6)
        self.cue("En el segundo punto no significa")
        m = VGroup(txt("coexistencia:", 16, AMBER), txt("aumentos y disminuciones\nse compensan exactamente", 15, MUTED)).arrange(DOWN, buff=0.12).next_to(ge, DOWN, buff=0.5)
        self.play(FadeIn(m), Indicate(e1, color=AMBER), run_time=1.0)
        self.cierre()


class E05Jacobiana(Narrada):
    episodio, numero = "V025", 5

    def construct(self):
        self.add(titulo("La Jacobiana aproxima el campo cerca del equilibrio"))
        self.cue("La matriz de derivadas parciales")
        j = tex(r"J=\begin{pmatrix}\alpha-\beta F&-\beta R\\ \delta F&\delta R-\gamma\end{pmatrix}", 0.7).move_to(UP * 1.9 + LEFT * 3.2)
        self.play(Write(j), run_time=1.0)
        self.cue("Evaluada en un equilibrio")
        je = tex(r"J(400,5000)=\begin{pmatrix}0&-0.008\\0.5&0\end{pmatrix}", 0.7, AMBER).next_to(j, DOWN, buff=0.4)
        self.play(FadeIn(je), run_time=0.8)
        self.cue("Para el punto de coexistencia")
        lam = VGroup(tex(r"\lambda=\pm i\sqrt{0.004}\approx\pm0.0632\,i", 0.65, CYAN), tex(r"T_{\text{lineal}}=2\pi/\sqrt{0.004}\approx99.35", 0.6, CYAN)).arrange(DOWN, buff=0.15).next_to(je, DOWN, buff=0.4)
        self.play(FadeIn(lam), run_time=0.9)
        pf = Axes(x_range=[-200, 200, 100], y_range=[-2500, 2500, 1000], x_length=3.8, y_length=3.8, axis_config={"color": GRID}, tips=False).move_to(RIGHT * 3.6 + DOWN * 0.2)
        lp = VGroup(tex(r"R-400", 0.45, MUTED).next_to(pf.x_axis.get_end(), DOWN, buff=0.1), tex(r"F-5000", 0.45, MUTED).next_to(pf.y_axis.get_end(), UP, buff=0.08))
        ts = np.linspace(0, 2 * np.pi / np.sqrt(0.004), 200)
        w = np.sqrt(0.004)
        elips = VGroup(*[VMobject(color=CYAN, stroke_width=2).set_points_smoothly([pf.c2p(a * np.cos(w * t), a * 0.5 / w * np.sin(w * t)) for t in ts]) for a in (50, 100, 150)])
        self.cue("La linealización muestra un centro")
        self.play(Create(pf), FadeIn(lp), LaggedStart(*[Create(e) for e in elips], lag_ratio=0.2), run_time=1.6)
        self.cue("ese resultado por sí solo no basta")
        m = txt("autovalores imaginarios: la linealización\nno decide el caso no lineal", 15, RED).next_to(pf, DOWN, buff=0.2)
        self.play(FadeIn(m), run_time=0.7)
        self.cierre()


class E06Conservada(Narrada):
    episodio, numero = "V025", 6

    def construct(self):
        self.add(titulo("Aquí existe una cantidad que permanece constante"))
        ax, et = plano()
        VGroup(ax, et).move_to(LEFT * 2.4 + DOWN * 0.4)
        self.add(ax, et)
        self.cue("En el modelo clásico de Lotka-Volterra")
        hf = tex(r"H=\delta R-\gamma\ln R+\beta F-\alpha\ln F", 0.6, AMBER).move_to(RIGHT * 3.9 + UP * 2.1)
        self.play(FadeIn(hf), run_time=0.8)
        self.cue("Sus curvas de nivel rodean")
        Rg, Fg = np.linspace(20, 1000, 300), np.linspace(200, 10000, 300)
        Rm, Fm = np.meshgrid(Rg, Fg)
        gen = contourpy.contour_generator(Rg, Fg, H(Rm, Fm))
        h0 = H(RS, FS)
        niveles = VGroup()
        for dh in (0.01, 0.04, 0.09, 0.16):
            for seg in gen.lines(h0 + dh):
                if len(seg) > 5:
                    niveles.add(VMobject(color=FAINT, stroke_width=2).set_points_smoothly([ax.c2p(x, y) for x, y in seg[::3]]))
        self.play(LaggedStart(*[Create(n) for n in niveles], lag_ratio=0.15), run_time=1.6)
        eq = Dot(ax.c2p(RS, FS), color=AMBER, radius=0.08)
        self.play(FadeIn(eq), run_time=0.3)
        o = VMobject(color=AMBER, stroke_width=4).set_points_smoothly([ax.c2p(*SOL.sol(t)) for t in np.linspace(0, 101, 400)])
        lo = tex(r"H\ \text{constante a lo largo de la órbita}", 0.5, AMBER).next_to(hf, DOWN, buff=0.35)
        self.play(Create(o), FadeIn(lo), run_time=2.0)
        self.cue("Esto resuelve la duda")
        r = txt("órbitas cerradas: la duda de los autovalores\nimaginarios queda resuelta", 15, MINT).next_to(lo, DOWN, buff=0.35)
        self.play(FadeIn(r), run_time=0.6)
        self.cue("Pero también revela una limitación")
        lim = txt("el modelo ideal no incluye capacidad de carga\nni mecanismos que amortigüen las oscilaciones", 14, RED).next_to(r, DOWN, buff=0.35)
        self.play(FadeIn(lim), run_time=0.6)
        self.cierre()


class E07Local(Narrada):
    episodio, numero = "V025", 7

    def construct(self):
        self.add(titulo("Local no significa global"))
        ax, et = plano()
        VGroup(ax, et).move_to(LEFT * 2.4 + DOWN * 0.4)
        self.add(ax, et, campo(ax))
        self.cue("La linealización responde")
        caja = Rectangle(width=ax.x_axis.get_unit_size() * 120, height=ax.y_axis.get_unit_size() * 1500, color=CYAN).move_to(ax.c2p(RS, FS))
        lc = txt("vecindad del equilibrio", 13, CYAN).next_to(caja, UP, buff=0.05)
        self.play(Create(caja), FadeIn(lc), run_time=0.9)
        self.cue("No determina por sí sola")
        grandes = VGroup(*[orbita(ax, X0, 200, VIOLET, 2) for X0 in ([250.0, 2600.0], [700.0, 7000.0])])
        self.play(LaggedStart(*[Create(g) for g in grandes], lag_ratio=0.3), run_time=2.0)
        self.cue("En otros sistemas no lineales pueden coexistir")
        lista = VGroup(*[txt(s, 15, MUTED) for s in ("regiones de atracción", "separatrices", "varios equilibrios", "salidas del dominio físico")]).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 1.2)
        self.play(LaggedStart(*[FadeIn(x) for x in lista], lag_ratio=0.25), run_time=1.2)
        inv = txt("aquí: el primer cuadrante es invariante", 15, MINT).next_to(lista, DOWN, buff=0.4).align_to(lista, LEFT)
        self.play(FadeIn(inv), run_time=0.5)
        self.cue("Una clasificación local debe decir")
        m = txt("declarar hasta dónde llega la conclusión", 16, AMBER).next_to(inv, DOWN, buff=0.4).align_to(lista, LEFT)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E08Explorar(Narrada):
    episodio, numero = "V025", 8

    def construct(self):
        self.add(titulo("Explorar un sistema exige mirar más de una gráfica"))
        self.cue("En el simulador de sistemas no lineales")
        rec = VGroup(*[VGroup(panel(3.3, 0.9, c), VGroup(txt(a, 15, c), txt(b, 12, MUTED)).arrange(DOWN, buff=0.06)) for a, b, c in (
            ("Simulador no lineal", "otra escala: equilibrio (20, 10)", CYAN), ("Cuaderno 10", "nulclinas, equilibrios y trayectorias", AMBER),
            ("Laboratorio 3", "modelo epidémico con cantidad conservada", MINT))]).arrange(RIGHT, buff=0.3).move_to(UP * 1.6)
        for g in rec:
            g[1].move_to(g[0])
        self.play(LaggedStart(*[FadeIn(g) for g in rec[:2]], lag_ratio=0.3), run_time=1.0)
        self.cue("En el Laboratorio tres")
        self.play(FadeIn(rec[2]), run_time=0.6)
        self.cue("La gráfica temporal responde")
        a1 = Axes(x_range=[0, 300, 100], y_range=[0, 700, 200], x_length=4.2, y_length=2.2, axis_config={"color": GRID}, tips=False).move_to(LEFT * 3.2 + DOWN * 1.3)
        ts = np.linspace(0, 300, 400)
        c1 = VMobject(color=CYAN).set_points_smoothly([a1.c2p(t, SOL.sol(t)[0]) for t in ts])
        t1 = txt("cómo cambia una población", 14, CYAN).next_to(a1, DOWN, buff=0.1)
        ax, _ = plano(3.2, 2.4)
        ax.move_to(RIGHT * 3.2 + DOWN * 1.3)
        c2 = VMobject(color=AMBER).set_points_smoothly([ax.c2p(*SOL.sol(t)) for t in np.linspace(0, 101, 300)])
        t2 = txt("cómo evoluciona el estado conjunto", 14, AMBER).next_to(ax, DOWN, buff=0.1)
        self.play(Create(a1), Create(c1), FadeIn(t1), run_time=1.0)
        self.cue("el retrato de fase muestra")
        self.play(Create(ax), Create(c2), FadeIn(t2), run_time=1.0)
        self.cue("Ninguna vista basta por sí sola")
        m = txt("conectar ambas con el modelo, sus hipótesis y el alcance", 15, MUTED).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()
