"""V006 — Ecuaciones separables: el enfriamiento de Newton. Nueve escenas.

Guion canónico: ``Guiones/V006_EDO_SEPARABLES``. Caso de referencia: T'=-0.35(T-22),
T(0)=80; Euler explícito y ajuste exploratorio del Cuaderno 12 (semilla 7).
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.optimize import least_squares

from estudio.estilo import (AMBER, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET,
                            ejes, nota, tex, titulo, txt)
from estudio.narrado import Narrada

K, TA, T0 = 0.35, 22.0, 80.0
EXACTA = lambda t, t0=T0: TA + (t0 - TA) * np.exp(-K * t)
PASOS = (2.0, 1.0, 0.5, 0.25)


def euler(h, tf=12.0):
    ts, xs = [0.0], [T0]
    for _ in range(int(round(tf / h))):
        xs.append(xs[-1] + h * (-K * (xs[-1] - TA)))
        ts.append(ts[-1] + h)
    return np.array(ts), np.array(xs)


ERRORES = {h: abs(euler(h)[1][-1] - EXACTA(12)) for h in PASOS}
EXCESO = EXACTA(12) - TA


def datos_c20():
    rng = np.random.default_rng(7)
    t = np.arange(8.0)
    obs = 22 + 63 * np.exp(-0.32 * t) + rng.normal(0, 0.8, 8)
    res = lambda th, tt, d: th[2] + (th[0] - th[2]) * np.exp(-th[1] * tt) - d
    aj = least_squares(res, [80, 0.2, 20], args=(t[:5], obs[:5]), bounds=([0, 0, -10], [150, 3, 50]))
    return t, obs, aj.x, res(aj.x, t, obs)


def plano_temp(y_rango=(0, 90), colocar=None, ancho=8.0, alto=4.4, paso_y=20, t_max=12.6):
    ax = ejes([0, t_max, 2], [y_rango[0], y_rango[1], paso_y], x_length=ancho, y_length=alto,
              axis_config={"include_numbers": False})
    if colocar is not None:
        colocar(ax)
    return ax


def marcas(ax, xs=(0, 4, 8, 12), ys=(20, 40, 60, 80), size=15):
    return VGroup(*[txt(f"{v:g}", size, MUTED).next_to(ax.c2p(v, ax.y_range[0]), DOWN, buff=0.12) for v in xs],
                  *[txt(f"{v:g}", size, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in ys])


def rotulos(ax):
    return VGroup(txt("t", 18, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.3),
                  txt("T (°C)", 17, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.15))


def ambiente(ax, x_max=12.6):
    return VGroup(DashedLine(ax.c2p(0, TA), ax.c2p(x_max, TA), color=CYAN, dash_length=0.08),
                  tex(r"T_a=22", 0.5, CYAN).next_to(ax.c2p(0.4, TA), DOWN, buff=0.1, aligned_edge=LEFT))


class V006(Narrada):
    episodio = "V006"


class E01RapidezConstante(V006):
    numero = 1

    def construct(self):
        ax = plano_temp(y_rango=(-180, 100), colocar=lambda a: a.shift(RIGHT * 0.8 + DOWN * 0.1), ancho=7.6, alto=5.6, paso_y=40)
        self.add(ax, marcas(ax, ys=(-160, -80, 0, 80)), rotulos(ax))
        termo = VGroup(RoundedRectangle(width=0.4, height=3.2, corner_radius=0.2, stroke_color=GRID, fill_color=PANEL, fill_opacity=1),
                       Circle(radius=0.36, stroke_color=GRID, fill_color=RED, fill_opacity=0.9))
        termo[1].next_to(termo[0], DOWN, buff=-0.2)
        termo.to_edge(LEFT, buff=0.8)
        columna = Rectangle(width=0.18, height=2.4, stroke_width=0, fill_color=RED, fill_opacity=0.9).align_to(termo[0], DOWN).shift(UP * 0.15)
        columna.set_x(termo[0].get_x())
        r80 = tex(r"80\ ^\circ\mathrm{C}", 0.6, RED).next_to(termo, UP, buff=0.15)
        self.cue("ochenta grados")
        self.play(FadeIn(termo), GrowFromEdge(columna, DOWN), FadeIn(r80), GrowFromCenter(Dot(ax.c2p(0, 80), color=RED)), run_time=1.0)
        self.cue("un ambiente a veintidós")
        self.play(FadeIn(ambiente(ax)), run_time=0.6)
        self.cue("veinte coma tres")
        pend = tex(r"T'(0)=-0.35\,(80-22)=-20.3", 0.6, AMBER).to_edge(UP, buff=0.35).shift(RIGHT * 0.8)
        tang = Line(ax.c2p(0, 80), ax.c2p(1.5, 80 - 20.3 * 1.5), color=AMBER, stroke_width=3)
        self.play(FadeIn(pend), Create(tang), run_time=0.9)
        self.cue("durante doce unidades")
        recta = Line(ax.c2p(0, 80), ax.c2p(12, 80 - 20.3 * 12), color=AMBER, stroke_width=3)
        self.play(Transform(tang, recta), run_time=2.2, rate_func=linear)
        self.cue("menos ciento sesenta y tres")
        fin = Dot(ax.c2p(12, -163.6), color=RED, radius=0.09)
        r_fin = tex(r"80-20.3\times12=-163.6", 0.6, RED).next_to(fin, LEFT, buff=0.2)
        self.play(GrowFromCenter(fin), FadeIn(r_fin), run_time=0.8)
        aviso = nota("extrapolación de rapidez inicial constante; no es una predicción física", MUTED, 15).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(aviso), run_time=0.5)
        self.cue("algo debe cambiar")
        pregunta = txt("¿qué variable controla el cambio?", 22, AMBER).next_to(pend, DOWN, buff=0.3)
        self.play(FadeIn(pregunta), run_time=0.6)
        self.cierre()


class E02Diferencia(V006):
    numero = 2

    def construct(self):
        self.add(titulo("la rapidez depende de la diferencia"))
        base_y = -1.8
        piso = Line(LEFT * 5.5 + UP * base_y, RIGHT * 0.5 + UP * base_y, color=CYAN)
        r_a = tex(r"T_a", 0.6, CYAN).next_to(piso, LEFT, buff=0.15)
        T = ValueTracker(80)
        escala = 0.07
        barra = always_redraw(lambda: Rectangle(width=0.8, height=max(0.01, (T.get_value() - TA) * escala), stroke_width=0,
                                                fill_color=RED, fill_opacity=0.75).move_to([-3.4, base_y, 0], aligned_edge=DOWN))
        r_bar = always_redraw(lambda: tex(r"T-T_a", 0.55, RED).next_to(barra, LEFT, buff=0.2))
        flecha = always_redraw(lambda: Arrow([-1.6, base_y + (T.get_value() - TA) * escala, 0],
                                             [-1.6, base_y + (T.get_value() - TA) * escala - max(0.05, 0.35 * (T.get_value() - TA) * escala), 0],
                                             color=AMBER, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.35))
        r_fl = always_redraw(lambda: txt("rapidez", 17, AMBER).next_to(flecha, RIGHT, buff=0.15))
        lect = always_redraw(lambda: tex(f"T={T.get_value():.0f}" + r"\ ^\circ\mathrm{C}", 0.6).to_edge(LEFT, buff=0.7).shift(UP * 2.3))
        self.cue("mucho más caliente")
        self.play(Create(piso), FadeIn(r_a), FadeIn(barra), FadeIn(r_bar), FadeIn(flecha), FadeIn(r_fl), FadeIn(lect), run_time=1.0)
        self.cue("la diferencia se reduce")
        self.play(T.animate.set_value(30), run_time=3.5, rate_func=smooth)
        self.cue("el modelo de Newton")
        ecuacion = tex(r"\frac{dT}{dt}=-k\,(T-T_a),\qquad k>0", 0.85).to_edge(RIGHT, buff=0.6).shift(UP * 0.8)
        self.play(Write(ecuacion), run_time=1.4)
        self.cue("el signo negativo")
        signo = SurroundingRectangle(ecuacion[0][5:7], color=AMBER, buff=0.05)
        r_s = tex(r"T>T_a\ \Rightarrow\ T\ \text{disminuye}", 0.6, AMBER).next_to(ecuacion, DOWN, buff=0.4)
        self.play(Create(signo), FadeIn(r_s), run_time=0.8)
        self.cue("ya no es constante")
        self.play(FadeOut(signo), T.animate.set_value(60), run_time=1.0)
        self.play(T.animate.set_value(26), run_time=1.6)
        self.cierre()


class E03CondicionInicial(V006):
    numero = 3

    def construct(self):
        self.add(titulo("la condición inicial selecciona una solución"))
        ax = plano_temp(colocar=lambda a: a.to_edge(LEFT, buff=0.7).shift(DOWN * 0.35), ancho=7.6, alto=4.6)
        self.add(ax, marcas(ax), rotulos(ax))
        campo = VGroup()
        for t in np.arange(0.5, 12.5, 1.0):
            for T in np.arange(5, 90, 8):
                m = -K * (T - TA)
                d = np.array([ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0], (ax.c2p(0, m)[1] - ax.c2p(0, 0)[1]), 0])
                d = 0.22 * d / np.linalg.norm(d)
                c = ax.c2p(t, T)
                campo.add(Line(c - d, c + d, color=FAINT, stroke_width=2))
        self.cue("describe cómo cambia")
        self.play(FadeIn(campo, lag_ratio=0.01), run_time=1.6)
        self.cue("todavía no determina")
        familia = VGroup(*[ax.plot(lambda t, a=a: EXACTA(t, a), x_range=[0, 12.4], color=MUTED, stroke_width=2) for a in (5, 40, 60, 88)])
        self.play(LaggedStart(*[Create(c) for c in familia], lag_ratio=0.2), run_time=1.6)
        self.cue("el ambiente está a veintidós")
        eq = ax.plot(lambda t: TA, x_range=[0, 12.4], color=CYAN, stroke_width=3)
        r_eq = txt("equilibrio T = Ta", 17, CYAN).next_to(ax.c2p(12.4, TA), DOWN, buff=0.12).shift(LEFT * 0.8)
        self.play(Create(eq), FadeIn(r_eq), run_time=0.8)
        self.cue("empieza a ochenta")
        p0 = Dot(ax.c2p(0, 80), color=AMBER, radius=0.1)
        sol = ax.plot(EXACTA, x_range=[0, 12.4], color=AMBER, stroke_width=4.5)
        self.play(GrowFromCenter(p0), run_time=0.4)
        self.play(Create(sol), familia.animate.set_stroke(opacity=0.35), run_time=1.4)
        datos = tex(r"T'=-0.35\,(T-22),\quad T(0)=80", 0.6).to_edge(RIGHT, buff=0.4).shift(UP * 1.6)
        self.play(FadeIn(datos), run_time=0.5)
        self.cue("Lipschitz")
        unic = VGroup(txt("lado derecho afín en T", 19), txt("⇒ Lipschitz", 19, MINT), txt("⇒ una sola trayectoria", 19, MINT))
        unic.arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(datos, DOWN, buff=0.4).align_to(datos, LEFT)
        self.play(LaggedStart(*[FadeIn(u) for u in unic], lag_ratio=0.4), run_time=1.4)
        self.cue("otra solución de la misma ecuación")
        otra = ax.plot(lambda t: EXACTA(t, 55), x_range=[0, 12.4], color=VIOLET, stroke_width=3.5)
        self.play(Create(otra), GrowFromCenter(Dot(ax.c2p(0, 55), color=VIOLET)), run_time=1.0)
        self.cierre()


class E04Separar(V006):
    numero = 4

    def construct(self):
        self.add(titulo("separar variables sin perder el equilibrio"))
        self.cue("separando las variables")
        ec = tex(r"\frac{dT}{dt}=-k\,(T-T_a)", 0.8).to_edge(UP, buff=0.95)
        self.play(Write(ec), run_time=0.9)
        self.cue("estamos suponiendo")
        cuidado = tex(r"\text{dividir por } T-T_a\ \text{exige}\ T\ne T_a", 0.62, AMBER).next_to(ec, DOWN, buff=0.35)
        self.play(FadeIn(cuidado), run_time=0.7)
        izq = VGroup(txt("si T₀ = Ta", 21, CYAN), tex(r"T(t)=T_a", 0.75, CYAN), txt("equilibrio: no cambia", 18, MUTED))
        izq.arrange(DOWN, buff=0.3).move_to(LEFT * 4.2 + DOWN * 0.6)
        der_pasos = [tex(r"\frac{dT}{T-T_a}=-k\,dt", 0.7), tex(r"\ln|T-T_a|=-kt+C", 0.7),
                     tex(r"T-T_a=(T_0-T_a)\,e^{-kt}", 0.7), tex(r"T(t)=T_a+(T_0-T_a)\,e^{-kt}", 0.8, MINT)]
        der = VGroup(txt("si T₀ ≠ Ta", 21, AMBER), *der_pasos).arrange(DOWN, buff=0.28).move_to(RIGHT * 2.2 + DOWN * 0.8)
        rama = VGroup(Arrow(cuidado.get_bottom(), izq.get_top(), color=CYAN, buff=0.15), Arrow(cuidado.get_bottom(), der.get_top(), color=AMBER, buff=0.15))
        self.cue("exactamente a la temperatura ambiente")
        self.play(GrowArrow(rama[0]), FadeIn(izq), run_time=1.0)
        self.cue("sí podemos dividir")
        self.play(GrowArrow(rama[1]), FadeIn(der[0]), run_time=0.6)
        self.play(Write(der[1]), run_time=0.9)
        self.cue("integrar y despejar")
        self.play(Write(der[2]), run_time=0.8)
        self.play(Write(der[3]), run_time=0.8)
        self.cue("aparece una exponencial")
        self.play(Write(der[4]), run_time=1.0)
        self.play(Circumscribe(der[4], color=MINT), run_time=0.8)
        self.cue("de manera asintótica")
        mini = plano_temp(ancho=3.4, alto=2.0).next_to(izq, DOWN, buff=0.5)
        curva = mini.plot(EXACTA, x_range=[0, 12.4], color=MINT, stroke_width=3)
        asint = DashedLine(mini.c2p(0, TA), mini.c2p(12.6, TA), color=CYAN, dash_length=0.06)
        self.play(Create(mini), Create(asint), Create(curva), run_time=1.2)
        self.cierre()


class E05CasoReferencia(V006):
    numero = 5

    def construct(self):
        self.add(titulo("la solución exacta del caso de referencia"))
        ax = plano_temp(colocar=lambda a: a.to_edge(LEFT, buff=0.7).shift(DOWN * 0.35), ancho=7.6)
        self.add(ax, marcas(ax), rotulos(ax), ambiente(ax))
        self.cue("sustituyamos los valores")
        sol = tex(r"T(t)=22+58\,e^{-0.35t}", 0.8, MINT).to_edge(RIGHT, buff=0.5).shift(UP * 1.8)
        self.play(Write(sol), run_time=1.0)
        curva = ax.plot(EXACTA, x_range=[0, 12], color=MINT, stroke_width=4)
        self.play(Create(curva), run_time=1.6)
        t = ValueTracker(0)
        marcador = always_redraw(lambda: Dot(ax.c2p(t.get_value(), EXACTA(t.get_value())), color=AMBER, radius=0.09))
        lect = always_redraw(lambda: tex(f"T({t.get_value():.1f})\\approx{EXACTA(t.get_value()):.2f}", 0.6, AMBER)
                             .next_to(sol, DOWN, buff=0.35))
        self.cue("después de doce unidades")
        self.add(marcador, lect)
        self.play(t.animate.set_value(12), run_time=2.4, rate_func=smooth)
        final = VGroup(tex(r"T(12)\approx22.869743", 0.6, AMBER), tex(r"T(12)-T_a\approx0.869743", 0.6, RED))
        final.arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(sol, DOWN, buff=0.35)
        self.remove(lect)
        self.play(FadeIn(final), run_time=0.6)
        self.cue("menos de un grado")
        lupa = Rectangle(width=1.2, height=0.5, color=RED).move_to(ax.c2p(12, 22.4))
        self.play(Create(lupa), run_time=0.5)
        self.cue("cae con rapidez al principio")
        t1 = Line(ax.c2p(0, 80), ax.c2p(2, 80 - 2 * 20.3), color=AMBER, stroke_width=3)
        t2 = Line(ax.c2p(8, EXACTA(8) + 2 * K * (EXACTA(8) - TA)), ax.c2p(11, EXACTA(8) - 1 * K * (EXACTA(8) - TA)), color=AMBER, stroke_width=3)
        self.play(Create(t1), run_time=0.6)
        self.cue("después se aplana")
        self.play(Create(t2), run_time=0.6)
        self.cue("la propia ecuación explica")
        self.play(Indicate(sol, color=MINT), run_time=0.9)
        self.cierre()


class E06Euler(V006):
    numero = 6

    def construct(self):
        self.add(titulo("Euler: caminar sobre el campo"))
        ax = plano_temp(colocar=lambda a: a.to_edge(LEFT, buff=0.6).shift(DOWN * 0.35), ancho=7.0, alto=4.4)
        self.add(ax, marcas(ax), rotulos(ax), ambiente(ax))
        exacta = ax.plot(EXACTA, x_range=[0, 12], color=MINT, stroke_width=3.5)
        self.add(exacta)
        self.cue("con pasos")
        regla = tex(r"T_{n+1}=T_n+h\,(-k)(T_n-T_a)", 0.62).to_edge(RIGHT, buff=0.4).shift(UP * 2.2)
        self.play(Write(regla), run_time=1.0)
        colores = {2.0: RED, 1.0: AMBER, 0.5: VIOLET, 0.25: CYAN}
        self.cue("la longitud de una zancada")
        poligonales = {}
        for h in PASOS:
            ts, xs = euler(h)
            pol = VMobject(color=colores[h], stroke_width=2.5).set_points_as_corners([ax.c2p(a, b) for a, b in zip(ts, xs)])
            poligonales[h] = pol
        self.play(Create(poligonales[2.0]), run_time=1.6)
        tabla = VGroup(VGroup(tex("h", 0.5, MUTED), txt("error final", 16, MUTED), txt("/ exceso", 16, MUTED)))
        for h in PASOS:
            e = ERRORES[h]
            tabla.add(VGroup(tex(f"{h:g}", 0.55, colores[h]), tex(f"{e:.5f}", 0.55, colores[h]), tex(f"{100 * e / EXCESO:.0f}\\,\\%", 0.55, colores[h])))
        for fila in tabla:
            for k, m in enumerate(fila):
                m.move_to([k * 1.45, 0, 0])
        tabla.arrange(DOWN, buff=0.22)
        for fila in tabla:
            for k, m in enumerate(fila):
                m.set_x(k * 1.45)
        tabla.to_edge(RIGHT, buff=0.4).shift(UP * 0.4)
        self.cue("cero coma ochenta y tres")
        self.play(FadeIn(tabla[0]), FadeIn(tabla[1][:2]), run_time=0.6)
        self.cue("noventa y cinco por ciento")
        barra_ref = Rectangle(width=2.6, height=0.28, stroke_color=MUTED, fill_opacity=0).next_to(tabla, DOWN, buff=0.6).align_to(tabla, LEFT)
        r_ref = tex(r"\text{exceso final }0.8697", 0.45, MUTED).next_to(barra_ref, DOWN, buff=0.08).align_to(barra_ref, LEFT)
        relleno = Rectangle(width=2.6 * ERRORES[2.0] / EXCESO, height=0.28, stroke_width=0, fill_color=RED, fill_opacity=0.7).align_to(barra_ref, LEFT).set_y(barra_ref.get_y())
        self.play(Create(barra_ref), FadeIn(r_ref), GrowFromEdge(relleno, LEFT), FadeIn(tabla[1][2]), run_time=1.0)
        self.cue("cero coma veinticinco")
        for h in (1.0, 0.5, 0.25):
            self.play(Create(poligonales[h]), FadeIn(tabla[PASOS.index(h) + 1]), run_time=0.7)
        self.play(Transform(relleno, Rectangle(width=2.6 * ERRORES[0.25] / EXCESO, height=0.28, stroke_width=0, fill_color=CYAN,
                                               fill_opacity=0.7).align_to(barra_ref, LEFT).set_y(barra_ref.get_y())), run_time=0.6)
        self.cue("el episodio de integrales")
        conexion = VGroup(txt("tasa solo de t: rectángulos por la izquierda", 15, MUTED),
                          txt("aquí la tasa depende también de T", 15, AMBER)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        conexion.to_edge(DOWN, buff=0.25).to_edge(RIGHT, buff=0.4)
        self.play(FadeIn(conexion[0]), run_time=0.6)
        self.cue("se actualiza en cada paso")
        self.play(FadeIn(conexion[1]), run_time=0.6)
        self.cierre()


class E07Orden(V006):
    numero = 7

    def construct(self):
        self.add(titulo("reducir el paso revela el orden"))
        base = ejes([0, 1.3, 0.2], [0, 1.1, 0.2], x_length=6.0, y_length=4.4, axis_config={"include_numbers": False})
        base.to_edge(LEFT, buff=0.9).shift(DOWN * 0.3)

        class LogLog:
            def c2p(self, lx, ly):
                return base.c2p(lx + 0.8, ly + 1.0)

        ax = LogLog()
        ax.x_axis, ax.y_axis = base.x_axis, base.y_axis
        xm = VGroup(*[tex(f"{h:g}", 0.45, MUTED).next_to(ax.c2p(np.log10(h), -1.0), DOWN, buff=0.1) for h in PASOS])
        ym = VGroup(*[tex(f"{v:g}", 0.45, MUTED).next_to(ax.c2p(-0.8, np.log10(v)), LEFT, buff=0.1) for v in (0.1, 0.2, 0.5, 1.0)])
        rx = tex(r"h\ (\log)", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.35)
        ry = txt("error final (log)", 16, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.15)
        self.add(base, xm, ym, rx, ry)
        pts = VGroup(*[Dot(ax.c2p(np.log10(h), np.log10(ERRORES[h])), color=AMBER, radius=0.08) for h in PASOS])
        self.cue("otra forma de leer la tabla")
        self.play(LaggedStart(*[GrowFromCenter(p) for p in pts], lag_ratio=0.25), run_time=1.2)
        union = VMobject(color=AMBER, stroke_width=2.5).set_points_as_corners([p.get_center() for p in pts])
        self.play(Create(union), run_time=0.6)
        razones = [ERRORES[a] / ERRORES[b] for a, b in zip(PASOS[:-1], PASOS[1:])]
        cocientes = VGroup(*[tex(f"{ERRORES[a]:.6f}/{ERRORES[b]:.6f}\\approx{r:.2f}", 0.48) for (a, b), r in zip(zip(PASOS[:-1], PASOS[1:]), razones)])
        cocientes.arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(UP * 1.4).align_to(RIGHT * 0.9, LEFT)
        self.cue("uno coma cincuenta y tres")
        self.play(FadeIn(cocientes[0]), run_time=0.5)
        self.cue("uno coma ochenta y dos")
        self.play(FadeIn(cocientes[1]), run_time=0.5)
        self.cue("uno coma noventa y dos")
        self.play(FadeIn(cocientes[2]), run_time=0.5)
        self.cue("acercándose a dos")
        dos = tex(r"\to 2", 0.7, MINT).next_to(cocientes[2], DOWN, buff=0.2).align_to(cocientes, RIGHT)
        self.play(FadeIn(dos), run_time=0.5)
        self.cue("orden global uno")
        y0 = np.log10(ERRORES[0.25])
        ref = Line(ax.c2p(np.log10(0.25), y0 - 0.12), ax.c2p(np.log10(2.0), y0 - 0.12 + np.log10(8)), color=MINT, stroke_width=2.5)
        ref = DashedLine(ref.get_start(), ref.get_end(), color=MINT, dash_length=0.08)
        r_ref = txt("pendiente 1", 17, MINT).next_to(ref.get_center(), RIGHT, buff=0.3)
        self.play(Create(ref), FadeIn(r_ref), run_time=1.0)
        self.cue("cuando este es pequeño")
        prop = tex(r"e(h)\approx C\,h", 0.7, MINT).next_to(dos, DOWN, buff=0.35).align_to(cocientes, LEFT)
        self.play(Write(prop), run_time=0.7)
        self.cue("una expectativa cuantitativa")
        factor = tex(r"T_{n+1}-T_a=(1-hk)\,(T_n-T_a)", 0.55, AMBER).next_to(prop, DOWN, buff=0.4).align_to(cocientes, LEFT)
        self.play(FadeIn(factor), run_time=0.7)
        self.cierre()


class E08Estabilidad(V006):
    numero = 8

    def construct(self):
        self.add(titulo("precisión y estabilidad no son lo mismo"))
        formula = tex(r"T_{n+1}-T_a=(1-hk)\,(T_n-T_a)", 0.72).to_edge(UP, buff=0.9)
        self.cue("multiplica en cada paso")
        self.play(Write(formula), run_time=1.0)
        casos = [(0.7, MINT, "0 < 1-hk < 1: monótono"), (-0.6, AMBER, "-1 < 1-hk < 0: alterna"), (-1.3, RED, "|1-hk| > 1: inestable")]
        frases = ["entre cero y uno", "si es negativo", "supera uno"]
        filas = VGroup()
        for k, ((fac, color, texto), frase) in enumerate(zip(casos, frases)):
            y = 1.0 - 1.35 * k
            eje = Line(LEFT * 3.2, RIGHT * 3.2, color=GRID).move_to([-1.6, y, 0])
            cero = Line(UP * 0.18, DOWN * 0.18, color=CYAN).move_to(eje.get_center())
            r_c = tex(r"T_a", 0.42, CYAN).next_to(cero, DOWN, buff=0.06)
            r_t = txt(texto, 17, color).next_to(eje, RIGHT, buff=0.3)
            filas.add(VGroup(eje, cero, r_c, r_t))
            self.cue(frase)
            self.play(FadeIn(filas[-1]), run_time=0.4)
            x = 2.4
            punto = Dot(eje.get_center() + RIGHT * x, color=color, radius=0.08)
            self.play(GrowFromCenter(punto), run_time=0.2)
            rastro = VGroup()
            for _ in range(4):
                xn = fac * x
                if abs(xn) > 3.2:
                    flecha = Arrow(eje.get_center() + RIGHT * x, eje.get_center() + RIGHT * np.sign(xn) * 3.4, color=color, buff=0,
                                   stroke_width=3, path_arc=0.6)
                    self.play(GrowArrow(flecha), run_time=0.3)
                    break
                arco = ArcBetweenPoints(eje.get_center() + RIGHT * x, eje.get_center() + RIGHT * xn, angle=-0.8 if xn < x else 0.8,
                                        color=color, stroke_width=2)
                nuevo = Dot(eje.get_center() + RIGHT * xn, color=color, radius=0.06)
                rastro.add(arco, nuevo)
                self.play(Create(arco), FadeIn(nuevo), run_time=0.28)
                x = xn
        self.cue("los cuatro pasos de la tabla")
        lab = VGroup(txt("caso de referencia", 19, MINT), tex(r"hk=0.7,\ 0.35,\ 0.175,\ 0.0875", 0.55, MINT),
                     tex(r"\text{estable: }0<hk<2", 0.5, MUTED), tex(r"\text{monótono: }0<hk\le1", 0.5, MUTED))
        lab.arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.35).to_edge(RIGHT, buff=0.5)
        self.play(FadeIn(lab), run_time=0.8)
        self.cue("pruebas diagnósticas")
        diag = nota("filas 2 y 3: diagnóstico del algoritmo, no del objeto", MUTED, 15).to_edge(DOWN, buff=0.3).to_edge(LEFT, buff=0.5)
        self.play(FadeIn(diag), run_time=0.5)
        self.cue("el comportamiento del algoritmo")
        self.play(Indicate(filas[1][3], color=AMBER), Indicate(filas[2][3], color=RED), run_time=0.9)
        self.cierre()


class E09Ajuste(V006):
    numero = 9

    def construct(self):
        self.add(titulo("ajustar parámetros no es conocerlos"))
        t, obs, (t0h, kh, tah), res = datos_c20()
        ax = plano_temp(colocar=lambda a: a.to_edge(LEFT, buff=0.7).shift(DOWN * 0.35), ancho=7.0, alto=4.4, t_max=7.8)
        self.add(ax, marcas(ax, xs=(0, 2, 4, 6)), rotulos(ax))
        puntos = VGroup(*[Dot(ax.c2p(a, b), color=AMBER if a <= 4 else VIOLET, radius=0.08) for a, b in zip(t, obs)])
        self.cue("estimarlos a partir de observaciones")
        self.play(LaggedStart(*[GrowFromCenter(p) for p in puntos], lag_ratio=0.1), run_time=1.2)
        self.cue("ocho observaciones sintéticas")
        corte = DashedLine(ax.c2p(4.5, 0), ax.c2p(4.5, 88), color=FAINT, dash_length=0.08)
        r_aj = txt("ajuste (5)", 17, AMBER).next_to(ax.c2p(2, 88), DOWN, buff=0.1)
        r_va = txt("validación (3)", 17, VIOLET).next_to(ax.c2p(6.2, 88), DOWN, buff=0.1)
        self.play(Create(corte), FadeIn(r_aj), FadeIn(r_va), run_time=0.8)
        nota_s = nota("datos sintéticos; 5 puntos de ajuste / 3 de validación temporal", MUTED, 14).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(nota_s), run_time=0.4)
        modelo = lambda s: tah + (t0h - tah) * np.exp(-kh * s)
        curva = ax.plot(modelo, x_range=[0, 7.6], color=MINT, stroke_width=3.5)
        self.cue("veinte coma cuatro")
        self.play(Create(curva), run_time=1.2)
        estim = VGroup(tex(r"\hat T_0\approx85\ ^\circ\mathrm{C}", 0.58, MINT), tex(r"\hat k\approx0.313", 0.58, MINT),
                       tex(r"\hat T_a\approx20.4\ ^\circ\mathrm{C}", 0.58, MINT), tex(r"\text{generador: } T_a=22", 0.5, MUTED))
        estim.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(UP * 1.7).align_to(RIGHT * 1.2, LEFT)
        self.play(FadeIn(estim), run_time=0.8)
        self.cue("parámetros que se compensan")
        self.play(Indicate(estim[2], color=AMBER), Indicate(estim[3], color=AMBER), run_time=0.9)
        self.cue("cero coma veintiún grados")
        rmse = VGroup(tex(r"\mathrm{RMSE}_{\text{ajuste}}\approx0.21\ ^\circ\mathrm{C}", 0.55, AMBER),
                      tex(r"\mathrm{RMSE}_{\text{validación}}\approx1.33\ ^\circ\mathrm{C}", 0.55, VIOLET))
        rmse.arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(estim, DOWN, buff=0.4).align_to(estim, LEFT)
        self.play(FadeIn(rmse[0]), run_time=0.5)
        self.cue("uno coma treinta y tres")
        self.play(FadeIn(rmse[1]), run_time=0.5)
        self.cue("menos un grado y menos dos grados")
        barras = VGroup()
        for a, r in zip(t[5:], res[5:]):
            barras.add(Line(ax.c2p(a, modelo(a)), ax.c2p(a, modelo(a) - r), color=RED, stroke_width=4))
        r_res = tex(r"\text{residuos}\approx+0.05,\,-0.95,\,-2.10", 0.5, RED).next_to(rmse, DOWN, buff=0.3).align_to(estim, LEFT)
        self.play(Create(barras), FadeIn(r_res), run_time=0.9)
        self.cue("no una validación experimental robusta")
        self.play(Indicate(nota_s, color=AMBER), run_time=0.9)
        self.cierre()
