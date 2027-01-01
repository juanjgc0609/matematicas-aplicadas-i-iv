"""V021 — La ley del cambio no es la trayectoria. Ocho escenas.

Guion canónico: ``Guiones/V021_EDO_MODELOS_PROBLEMAS_VALOR_INICIAL`` (Matemáticas Aplicadas IV).
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

TA, T0 = 22.0, 85.0
K1, K2 = 0.08, 0.15


def T(t, k=K1, t0=T0):
    return TA + (t0 - TA) * np.exp(-k * t)


# comprobaciones: la solución cumple la ley y el dato inicial
_t = np.linspace(0, 40, 401)
assert np.allclose(np.gradient(T(_t), _t, edge_order=2), -K1 * (T(_t) - TA), atol=1e-3) and T(0) == T0
_s = np.linspace(0, 0.9, 4000)
assert np.allclose(np.gradient(1 / (1 - _s), _s, edge_order=2), (1 / (1 - _s)) ** 2, rtol=2e-3)
assert np.allclose(np.gradient(_s ** 3, _s, edge_order=2), 3 * np.cbrt(_s ** 3) ** 2, atol=1e-3)


def ejes_T(ancho=7.0, alto=4.2, t1=40):
    return Axes(x_range=[0, t1, 10], y_range=[0, 100, 20], x_length=ancho, y_length=alto,
                axis_config={"color": GRID, "include_numbers": True, "font_size": 15})


def rot_ejes(ax, xl=r"t\ (\text{min})", yl=r"T\ (^\circ\text{C})"):
    return VGroup(tex(xl, 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.12),
                  tex(yl, 0.45, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))


def tarjeta(s, color, ancho=3.6):
    g = VGroup(panel(ancho, 0.62, color), txt(s, 15, color))
    g[1].move_to(g[0])
    return g


class E01Punto(Narrada):
    episodio, numero = "V021", 1

    def construct(self):
        self.add(titulo("La temperatura inicial no cuenta toda la historia"))
        ax = ejes_T().move_to(LEFT * 1.8 + DOWN * 0.5)
        self.cue("Un componente electrónico acaba de salir")
        self.play(Create(ax), FadeIn(rot_ejes(ax)), run_time=1.0)
        amb = DashedLine(ax.c2p(0, TA), ax.c2p(40, TA), color=MUTED)
        la = tex(r"T_a=22^\circ\text{C}", 0.5, MUTED).next_to(amb, RIGHT, buff=0.1)
        p0 = Dot(ax.c2p(0, T0), color=AMBER, radius=0.09)
        l0 = tex(r"T_0=85^\circ\text{C}", 0.55, AMBER).next_to(p0, RIGHT, buff=0.15)
        self.play(Create(amb), FadeIn(la), FadeIn(p0, scale=1.8), FadeIn(l0), run_time=1.0)
        self.cue("obtendremos exactamente la misma curva")
        c1 = ax.plot(lambda t: T(t, K1), x_range=[0, 40], color=CYAN, stroke_width=3)
        c2 = ax.plot(lambda t: T(t, K2), x_range=[0, 40], color=VIOLET, stroke_width=3)
        lk = VGroup(tex(r"k=0.08\ \text{min}^{-1}", 0.5, CYAN), tex(r"k=0.15\ \text{min}^{-1}", 0.5, VIOLET)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(RIGHT * 4.8 + UP * 1.2)
        self.play(Create(c1), Create(c2), FadeIn(lk), run_time=1.8)
        self.cue("conocer el punto de partida no basta")
        self.play(Circumscribe(p0, color=AMBER, shape=Circle), run_time=1.0)
        self.cue("Necesitamos una regla")
        regla = VGroup(txt("regla de cambio = modelo", 17, AMBER), txt("curva = una solución del modelo", 17, CYAN)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(RIGHT * 4.6 + DOWN * 0.8)
        self.play(FadeIn(regla[0]), run_time=0.6)
        self.cue("la curva que veremos después")
        self.play(FadeIn(regla[1]), run_time=0.6)
        self.cierre()


class E02Ley(Narrada):
    episodio, numero = "V021", 2

    def construct(self):
        self.add(titulo("De la observación a una ley de cambio"))
        self.cue("La variable de estado es la temperatura")
        eq = tex(r"\frac{dT}{dt}=-k\,(T-T_a)", 1.1).move_to(UP * 1.6)
        self.play(Write(eq), run_time=1.2)
        rots = VGroup(
            VGroup(txt("estado", 15, CYAN), tex("T", 0.6, CYAN)).arrange(DOWN, buff=0.1),
            VGroup(txt("variable independiente", 15, MUTED), tex("t", 0.6, MUTED)).arrange(DOWN, buff=0.1),
            VGroup(txt("parámetro", 15, AMBER), tex(r"k>0", 0.6, AMBER)).arrange(DOWN, buff=0.1)).arrange(RIGHT, buff=1.0).next_to(eq, DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(r) for r in rots], lag_ratio=0.3), run_time=1.2)
        self.cue("La hipótesis de Newton")
        hip = txt("rapidez de cambio ∝ diferencia con el ambiente", 17).next_to(rots, DOWN, buff=0.45)
        self.play(FadeIn(hip), run_time=0.6)
        self.cue("Por eso la derivada es negativa")
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 60, 20], x_length=3.2, y_length=2.0, axis_config={"color": GRID}, tips=False).move_to(DOWN * 2.3 + LEFT * 3.0)
        amb = DashedLine(ax.c2p(0, 22), ax.c2p(10, 22), color=MUTED)
        arr = VGroup(Arrow(ax.c2p(3, 48), ax.c2p(3, 30), color=RED, buff=0), Arrow(ax.c2p(7, 4), ax.c2p(7, 16), color=CYAN, buff=0))
        sig = VGroup(tex(r"T>T_a\Rightarrow T'<0", 0.5, RED), tex(r"T<T_a\Rightarrow T'>0", 0.5, CYAN)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.3)
        self.play(Create(ax), Create(amb), GrowArrow(arr[0]), GrowArrow(arr[1]), FadeIn(sig), run_time=1.2)
        self.cue("El parámetro ka tiene unidades")
        un = VGroup(tex(r"[k]=\text{min}^{-1}", 0.7, AMBER), txt("Entrega 1: k = 0.08 por minuto", 14, MUTED)).arrange(DOWN, buff=0.15).move_to(DOWN * 2.3 + RIGHT * 3.8)
        self.play(FadeIn(un), run_time=0.7)
        self.cierre()


class E03Familia(Narrada):
    episodio, numero = "V021", 3

    def construct(self):
        self.add(titulo("Una ecuación diferencial admite muchas trayectorias"))
        ax = ejes_T().move_to(LEFT * 2.0 + DOWN * 0.5)
        self.add(ax, rot_ejes(ax))
        self.cue("La ecuación por sí sola no indica")
        fam = VGroup(*[ax.plot(lambda t, c=c: T(t, K1, c), x_range=[0, 40], color=FAINT, stroke_width=2) for c in (0, 10, 35, 50, 65, 95)])
        self.play(LaggedStart(*[Create(f) for f in fam], lag_ratio=0.15), run_time=1.8)
        self.cue("Una familia de soluciones reúne")
        ff = tex(r"T(t)=T_a+(T_0-T_a)\,e^{-kt}", 0.7).move_to(RIGHT * 4.0 + UP * 2.0)
        self.play(FadeIn(ff), run_time=0.7)
        self.cue("la condición inicial selecciona uno")
        sel = ax.plot(lambda t: T(t), x_range=[0, 40], color=AMBER, stroke_width=4)
        p0 = Dot(ax.c2p(0, T0), color=AMBER, radius=0.09)
        self.play(Create(sel), FadeIn(p0, scale=1.8), run_time=1.2)
        self.cue("Escribimos un problema de valor inicial")
        pvi = VGroup(tex(r"y'=f(t,y)", 0.75), tex(r"y(t_0)=y_0", 0.75, AMBER)).arrange(DOWN, buff=0.2).next_to(ff, DOWN, buff=0.6)
        br = Brace(pvi, LEFT, color=MUTED)
        self.play(FadeIn(pvi), GrowFromCenter(br), run_time=0.9)
        self.cue("En este curso no volveremos")
        foco = txt("foco: qué significa el dato inicial\ny qué garantías tenemos", 15, MUTED).next_to(pvi, DOWN, buff=0.45)
        self.play(FadeIn(foco), run_time=0.6)
        self.cierre()


class E04Campo(Narrada):
    episodio, numero = "V021", 4

    def construct(self):
        self.add(titulo("El campo de direcciones anticipa el comportamiento"))
        ax = ejes_T().move_to(LEFT * 1.6 + DOWN * 0.5)
        self.add(ax, rot_ejes(ax))
        self.cue("Cada punto del plano de tiempo y estado")
        sx, sy = ax.x_axis.get_unit_size(), ax.y_axis.get_unit_size()
        flechas = VGroup()
        for t in np.arange(2, 40, 4):
            for y in np.arange(5, 100, 10):
                m = -K1 * (y - TA)
                d = np.array([sx, m * sy, 0])
                d = 0.26 * d / np.linalg.norm(d)
                c = ax.c2p(t, y)
                flechas.add(Line(c - d, c + d, color=CYAN if y < TA else (RED if y > TA else MINT), stroke_width=2))
        self.play(LaggedStart(*[Create(f) for f in flechas], lag_ratio=0.005), run_time=1.8)
        self.cue("Donde la temperatura del componente coincide")
        eqm = Line(ax.c2p(0, TA), ax.c2p(40, TA), color=MINT, stroke_width=4)
        le = tex(r"T=T_a:\ T'=0\ (\text{equilibrio})", 0.55, MINT).move_to(RIGHT * 4.6 + UP * 0.2)
        self.play(Create(eqm), FadeIn(le), run_time=0.9)
        self.cue("Por encima, las flechas apuntan hacia abajo")
        s1 = VGroup(txt("encima: bajan", 15, RED), txt("debajo: suben", 15, CYAN)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(le, DOWN, buff=0.35)
        self.play(FadeIn(s1), run_time=0.6)
        self.cue("Sin conocer una fórmula explícita")
        sols = VGroup(*[ax.plot(lambda t, c=c: T(t, K1, c), x_range=[0, 40], color=AMBER, stroke_width=2.5) for c in (3, 85, 60)])
        self.play(LaggedStart(*[Create(s) for s in sols], lag_ratio=0.3), run_time=1.8)
        self.cierre()


class E05Destinos(Narrada):
    episodio, numero = "V021", 5

    def construct(self):
        self.add(titulo("La misma condición inicial puede tener destinos muy distintos"))
        ax = Axes(x_range=[0, 1.5, 0.5], y_range=[0, 10, 2], x_length=6.2, y_length=4.2,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 15}).move_to(LEFT * 2.2 + DOWN * 0.5)
        self.add(ax, rot_ejes(ax, "t", "y"))
        self.cue("comparemos ahora dos modelos")
        p0 = Dot(ax.c2p(0, 1), color=AMBER, radius=0.08)
        self.play(FadeIn(p0, scale=1.8), run_time=0.5)
        lin = ax.plot(lambda t: np.exp(-t), x_range=[0, 1.5], color=CYAN, stroke_width=3)
        ll = tex(r"y'=-y:\ y=e^{-t}", 0.55, CYAN).move_to(RIGHT * 4.3 + UP * 1.8)
        self.cue("En uno, lineal como el de enfriamiento")
        self.play(Create(lin), FadeIn(ll), run_time=1.2)
        self.cue("En otro, no lineal")
        nl = ax.plot(lambda t: 1 / (1 - t), x_range=[0, 0.9], color=RED, stroke_width=3)
        ln = tex(r"y'=y^2:\ y=\frac{1}{1-t}", 0.6, RED).next_to(ll, DOWN, buff=0.4)
        self.play(FadeIn(ln), run_time=0.5)
        self.cue("Si empezamos con ye igual a uno")
        asin = DashedLine(ax.c2p(1, 0), ax.c2p(1, 10), color=RED, stroke_width=2)
        la = tex(r"t=1", 0.5, RED).next_to(asin, UP, buff=0.05)
        self.play(Create(nl), run_time=1.6)
        self.play(Create(asin), FadeIn(la), run_time=0.7)
        self.cue("la solución deja de ser finita")
        iv = tex(r"\text{intervalo maximal: }(-\infty,\,1)", 0.55, AMBER).next_to(ln, DOWN, buff=0.4)
        self.play(FadeIn(iv), run_time=0.6)
        self.cue("Una ecuación diferencial no garantiza")
        g = txt("no hay garantía de trayectoria global", 16, MUTED).next_to(iv, DOWN, buff=0.35)
        self.play(FadeIn(g), run_time=0.6)
        self.cierre()


class E06Unicidad(Narrada):
    episodio, numero = "V021", 6

    def construct(self):
        self.add(titulo("Existencia y unicidad responden preguntas distintas"))
        self.cue("Antes de simular conviene saber")
        teo = VGroup(
            tex(r"f\ \text{y}\ \partial f/\partial y\ \text{continuas cerca de}\ (t_0,y_0)", 0.6),
            tex(r"\Longrightarrow\ \text{una única solución en algún intervalo alrededor de }t_0", 0.6, MINT)).arrange(DOWN, buff=0.2).move_to(UP * 2.0)
        self.cue("El teorema de existencia y unicidad responde")
        self.play(FadeIn(teo[0]), run_time=0.8)
        self.play(FadeIn(teo[1]), run_time=0.8)
        self.cue("El teorema no dice cuán largo")
        ej = tex(r"y'=y^2,\ y(0)=1:\ \text{cumple las hipótesis y existe solo para }t<1", 0.55, RED).next_to(teo, DOWN, buff=0.3)
        self.play(FadeIn(ej), run_time=0.7)
        a1 = Axes(x_range=[0, 40, 10], y_range=[0, 100, 20], x_length=4.6, y_length=2.8, axis_config={"color": GRID}).move_to(LEFT * 3.3 + DOWN * 1.7)
        a2 = Axes(x_range=[-0.5, 1.5, 0.5], y_range=[-0.5, 3, 1], x_length=4.6, y_length=2.8, axis_config={"color": GRID}).move_to(RIGHT * 3.3 + DOWN * 1.7)
        self.cue("dos soluciones distintas no se cruzan")
        fam = VGroup(*[a1.plot(lambda t, c=c: T(t, K1, c), x_range=[0, 40], color=CYAN, stroke_width=2) for c in (5, 35, 60, 85)])
        t1 = txt("soluciones distintas no se cruzan", 14, CYAN).next_to(a1, UP, buff=0.1)
        self.play(Create(a1), LaggedStart(*[Create(f) for f in fam], lag_ratio=0.2), FadeIn(t1), run_time=1.6)
        self.cue("cuando la hipótesis falla")
        z = a2.plot(lambda t: 0.0, x_range=[-0.5, 1.5], color=AMBER, stroke_width=3)
        cu = a2.plot(lambda t: max(t, 0) ** 3, x_range=[0, 1.42], color=RED, stroke_width=3)
        t2 = tex(r"y'=3y^{2/3},\ y(0)=0:\ y\equiv0\ \text{y}\ y=t^3", 0.5).next_to(a2, UP, buff=0.1)
        p = Dot(a2.c2p(0, 0), color=MUTED, radius=0.07)
        self.play(Create(a2), FadeIn(t2), FadeIn(p), run_time=0.8)
        self.play(Create(z), Create(cu), run_time=1.2)
        falla = tex(r"\partial f/\partial y=2y^{-1/3}\ \text{no es continua en }y=0", 0.45, RED).next_to(a2, DOWN, buff=0.1)
        self.play(FadeIn(falla), run_time=0.6)
        self.cierre()


class E07Supuestos(Narrada):
    episodio, numero = "V021", 7

    def construct(self):
        self.add(titulo("Un modelo también tiene supuestos y límites"))
        self.cue("La solución matemática responde")
        sup = VGroup(*[tarjeta(s, MINT) for s in ("ambiente constante", "coeficiente k constante", "temperatura uniforme")]).arrange(DOWN, buff=0.25).move_to(LEFT * 3.3 + UP * 0.3)
        ts = txt("supuestos del modelo", 17, MINT).next_to(sup, UP, buff=0.3)
        self.cue("En el enfriamiento supusimos")
        self.play(FadeIn(ts), LaggedStart(*[FadeIn(s) for s in sup], lag_ratio=0.3), run_time=1.4)
        fuera = VGroup(*[tarjeta(s, RED) for s in ("el ambiente cambia", "la potencia interna varía", "la temperatura no es uniforme")]).arrange(DOWN, buff=0.25).move_to(RIGHT * 3.3 + UP * 0.3)
        tf = txt("entonces el modelo debe ampliarse", 17, RED).next_to(fuera, UP, buff=0.3)
        self.cue("si el ambiente cambia")
        self.play(FadeIn(tf), LaggedStart(*[FadeIn(s) for s in fuera], lag_ratio=0.3), run_time=1.4)
        self.cue("La calidad de un integrador")
        m1 = txt("un buen integrador no corrige una ecuación mal formulada", 17, AMBER).move_to(DOWN * 2.0)
        self.play(FadeIn(m1), run_time=0.7)
        self.cue("Antes de confiar en una trayectoria")
        m2 = txt("¿qué representa cada parámetro? ¿qué mecanismos quedaron fuera?", 16, MUTED).next_to(m1, DOWN, buff=0.3)
        self.play(FadeIn(m2), run_time=0.7)
        self.cierre()


class E08Sistemas(Narrada):
    episodio, numero = "V021", 8

    def construct(self):
        self.add(titulo("Del estado escalar al sistema de estados"))
        ax = Axes(x_range=[0, 10, 2], y_range=[-1.6, 1.6, 1], x_length=6.0, y_length=3.4,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 14}).move_to(LEFT * 2.6 + DOWN * 0.4)
        self.cue("Un solo estado basta para algunos procesos")
        self.play(Create(ax), FadeIn(rot_ejes(ax, "t", "x")), run_time=0.8)
        self.cue("conocer la posición sin conocer la velocidad")
        p = Dot(ax.c2p(0, 1), color=AMBER, radius=0.08)
        c1 = ax.plot(lambda t: np.cos(t), x_range=[0, 10], color=CYAN, stroke_width=3)
        c2 = ax.plot(lambda t: np.cos(t) + 0.5 * np.sin(t), x_range=[0, 10], color=VIOLET, stroke_width=3)
        lv = VGroup(tex(r"x(0)=1,\ v(0)=0", 0.5, CYAN), tex(r"x(0)=1,\ v(0)=0.5", 0.5, VIOLET)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(ax, DOWN, buff=0.2)
        self.play(FadeIn(p, scale=1.8), Create(c1), Create(c2), FadeIn(lv), run_time=1.6)
        self.cue("Entonces una ecuación de segundo orden")
        X = VGroup(tex(r"X=\begin{pmatrix}x\\ v\end{pmatrix}", 0.8, AMBER), txt("varias variables de estado", 15, MUTED)).arrange(DOWN, buff=0.2).move_to(RIGHT * 4.2 + UP * 1.5)
        self.play(FadeIn(X), run_time=0.8)
        self.cue("Esa transición la desarrollaremos")
        an = txt("bloque de sistemas: tasas acopladas\ny trayectorias en el plano de fase", 15, MUTED).next_to(X, DOWN, buff=0.4)
        self.play(FadeIn(an), run_time=0.6)
        self.cue("Por ahora, la idea fundamental")
        rec = VGroup(*[tarjeta(s, c, 1.7) for s, c in (("variables", CYAN), ("ley", AMBER), ("parámetros", MINT), ("dato inicial", VIOLET))]).arrange(RIGHT, buff=0.15).to_edge(DOWN, buff=0.25)
        self.play(FadeOut(lv), LaggedStart(*[FadeIn(r) for r in rec], lag_ratio=0.25), run_time=1.2)
        self.cierre()
