"""V019 — Una curva puede ajustarse y aun así no contar toda la historia. Ocho escenas.

Guion canónico: ``Guiones/V019_MINIMOS_CUADRADOS_NO_LINEALES`` (Matemáticas Aplicadas III).
Experimento A del Cuaderno 10 y Experimento B sintético del guion; los valores se recalculan aquí.
"""

from __future__ import annotations

import contourpy
import numpy as np
from manim import *
from scipy.optimize import least_squares

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada


# ---------------------------------------------------------------- modelo y datos verificados
def h(p, t):
    return p[0] * np.exp(-p[1] * t) + p[2]


def jac(p, t):
    e = np.exp(-p[1] * t)
    return np.column_stack([e, -p[0] * t * e, np.ones_like(t)])


TA = np.array([0, 1, 2, 3, 4.0])
YA = np.array([5.0, 3.1, 2.0, 1.3, 0.9])
_a = least_squares(lambda p: h(p, TA) - YA, [4, 0.5, 0.3], method="lm", xtol=1e-14, ftol=1e-14)
TH = _a.x
RA = _a.fun
assert np.allclose(TH, [4.702738, 0.512038, 0.294305], atol=1e-6) and abs(np.linalg.norm(RA) - 0.0221368) < 1e-6
_, SJ, VT = np.linalg.svd(jac(TH, TA))
assert np.allclose(SJ, [6.247545, 1.373571, 0.299021], atol=1e-6) and abs(SJ[0] / SJ[-1] - 20.89) < 0.01
V3 = VT[2] * np.sign(VT[2][2])
V1 = VT[0] * np.sign(VT[0][1])
TT = np.linspace(0, 4, 401)
SEP3 = np.abs(h(TH + 0.1 * V3, TT) - h(TH, TT)).max()
SEP1 = np.abs(h(TH + 0.1 * V1, TT) - h(TH, TT)).max()
assert abs(SEP3 - 0.024) < 0.001 and abs(SEP1 - 0.327) < 0.001
_J = jac(TH, TA)
_C = np.linalg.inv(_J.T @ _J) * (RA @ RA) / (TA.size - 3)
CORR_KC = _C[1, 2] / np.sqrt(_C[1, 1] * _C[2, 2])
assert abs(CORR_KC - 0.944) < 0.001
assert np.allclose([h(TH, 8), h(TH + 0.2 * V3, 8), h(TH, 12), h(TH + 0.2 * V3, 12)], [0.373, 0.495, 0.304, 0.443], atol=1e-3)

_rng = np.random.default_rng(13)
TB = np.linspace(0, 4, 35)
YB = 2.4 * np.exp(-0.75 * TB) + 0.35 + 0.04 * _rng.normal(size=TB.size)
P0 = np.array([1.2, 0.25, 0.1])


def costo(p):
    return 0.5 * np.sum((h(p, TB) - YB) ** 2)


def paso(mu):
    r, J = h(P0, TB) - YB, jac(P0, TB)
    return P0 + np.linalg.solve(J.T @ J + mu * np.eye(3), -J.T @ r)


PGN, PL01, PL1 = paso(0), paso(0.1), paso(1)
assert abs(costo(P0) - 4.58812) < 1e-5 and abs(costo(PGN) - 52.9201) < 1e-4
assert abs(costo(PL01) - 2.74403) < 1e-5 and abs(costo(PL1) - 0.54453) < 1e-5
assert abs(costo(paso(3)) - 0.725) < 1e-3 and abs(costo(paso(10)) - 1.568) < 1e-3
PFIN = least_squares(lambda p: h(p, TB) - YB, P0, method="lm", xtol=1e-14, ftol=1e-14).x
assert np.allclose(PFIN, [2.403887, 0.738314, 0.349615], atol=1e-6)


def ejes_datos(y_max=5.5, x_max=4.5, ancho=6.4, alto=3.8, paso_y=1):
    return Axes(x_range=[0, x_max, 1], y_range=[0, y_max, paso_y], x_length=ancho, y_length=alto,
                axis_config={"color": GRID, "include_numbers": True, "font_size": 16})


def puntos(ax, t, y, color=AMBER, r=0.07):
    return VGroup(*[Dot(ax.c2p(a, b), color=color, radius=r) for a, b in zip(t, y)])


def curva(ax, p, color=CYAN, x1=4.2, ancho=3):
    return ax.plot(lambda t: h(p, t), x_range=[0, x1], color=color, stroke_width=ancho)


def rotulo(s, color=AMBER):
    g = VGroup(panel(len(s) * 0.11 + 0.6, 0.55, color), txt(s, 15, color))
    g[1].move_to(g[0])
    return g


# ---------------------------------------------------------------- escenas
class E01CincoObservaciones(Narrada):
    episodio, numero = "V019", 1

    def construct(self):
        self.add(titulo("Cinco observaciones, tres parámetros"))
        self.cue("En mínimos cuadrados lineales ya vimos")
        lin = VGroup(tex(r"b\ \to\ p=Ax\in C(A)", 0.7), txt("el espacio de modelos es fijo", 16, MUTED)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.9 + UP * 1.7)
        self.play(FadeIn(lin), run_time=0.9)
        self.cue("Ahora la pregunta cambia")
        nolin = VGroup(tex(r"h(t;\theta)\ \text{no lineal en}\ \theta", 0.7, AMBER),
                       tex(r"\text{el plano tangente depende del }\theta\text{ actual}", 0.5, MUTED)).arrange(DOWN, buff=0.15).next_to(lin, DOWN, buff=0.5)
        self.play(FadeIn(nolin), run_time=0.9)
        ax = ejes_datos().move_to(LEFT * 2.6 + DOWN * 0.5)
        et = VGroup(tex("t", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("y", 0.5, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        self.cue("El Cuaderno diez comienza con cinco observaciones")
        self.play(Create(ax), FadeIn(et), run_time=1.0)
        pts = puntos(ax, TA, YA)
        self.play(LaggedStart(*[FadeIn(p, scale=1.6) for p in pts], lag_ratio=0.25), run_time=1.3)
        tabla = tex(r"t=(0,1,2,3,4),\quad y=(5.0,\,3.1,\,2.0,\,1.3,\,0.9)", 0.55).next_to(ax, DOWN, buff=0.25)
        self.play(FadeIn(tabla), run_time=0.6)
        rot = rotulo("Experimento A · 5 observaciones").to_corner(UL).shift(DOWN * 0.7)
        self.play(FadeIn(rot), run_time=0.5)
        self.cue("Una curva puede pasar muy cerca")
        c = curva(ax, TH)
        self.play(Create(c), run_time=1.2)
        preg = txt("¿buen ajuste = parámetros bien identificados?", 18, AMBER).next_to(nolin, DOWN, buff=0.5)
        self.play(FadeIn(preg), run_time=0.6)
        self.cierre()


class E02Modelo(Narrada):
    episodio, numero = "V019", 2

    def construct(self):
        self.add(titulo("El modelo y sus parámetros"))
        ax = ejes_datos().move_to(LEFT * 2.6 + DOWN * 0.6)
        pts = puntos(ax, TA, YA)
        self.add(ax, pts)
        self.cue("El cuaderno utiliza un modelo de decaimiento")
        mod = tex(r"h(t;a,k,c)=a\,e^{-kt}+c", 0.8).move_to(RIGHT * 3.8 + UP * 2.2)
        self.play(Write(mod), run_time=1.1)
        a, k, c = ValueTracker(TH[0]), ValueTracker(TH[1]), ValueTracker(TH[2])
        cur = always_redraw(lambda: curva(ax, [a.get_value(), k.get_value(), c.get_value()]))
        self.add(cur)
        asin = always_redraw(lambda: DashedLine(ax.c2p(0, c.get_value()), ax.c2p(4.4, c.get_value()), color=VIOLET, stroke_width=1.5))
        self.add(asin)
        vals = always_redraw(lambda: VGroup(
            tex(rf"a={a.get_value():.2f}", 0.55, CYAN), tex(rf"k={k.get_value():.3f}", 0.55, MINT), tex(rf"c={c.get_value():.2f}", 0.55, VIOLET)
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(mod, DOWN, buff=0.4))
        self.add(vals)
        self.cue("La amplitud controla")
        self.play(a.animate.set_value(6.0), run_time=0.8)
        self.play(a.animate.set_value(TH[0]), run_time=0.6)
        self.play(k.animate.set_value(0.8), run_time=0.8)
        self.play(k.animate.set_value(TH[1]), run_time=0.6)
        self.play(c.animate.set_value(0.6), run_time=0.8)
        self.play(c.animate.set_value(TH[2]), run_time=0.6)
        self.cue("La dificultad es que los parámetros")
        nota_nl = txt("k está dentro de la exponencial", 16, RED).next_to(vals, DOWN, buff=0.35)
        self.play(FadeIn(nota_nl), run_time=0.6)
        self.cue("Debemos buscar una combinación")
        self.play(a.animate.set_value(4.3), k.animate.set_value(0.45), c.animate.set_value(0.5), run_time=1.0)
        segs = always_redraw(lambda: VGroup(*[Line(ax.c2p(t, y), ax.c2p(t, h([a.get_value(), k.get_value(), c.get_value()], t)), color=RED, stroke_width=3)
                                              for t, y in zip(TA, YA)]))
        self.add(segs)
        lr = tex(r"r_i(\theta)=h(t_i;\theta)-y_i", 0.6, RED).next_to(nota_nl, DOWN, buff=0.35)
        self.play(FadeIn(lr), run_time=0.6)
        self.cue("La función objetivo suma los cuadrados")
        phi = tex(r"\varphi(\theta)=\tfrac12\|r(\theta)\|^2", 0.75, AMBER).next_to(lr, DOWN, buff=0.35)
        self.play(Write(phi), run_time=0.8)
        self.play(a.animate.set_value(TH[0]), k.animate.set_value(TH[1]), c.animate.set_value(TH[2]), run_time=1.5)
        self.cierre()


class E03Linealizar(Narrada):
    episodio, numero = "V019", 3

    def construct(self):
        self.add(titulo("El modelo se puede aproximar localmente por uno lineal"))
        thk = np.array([TH[0], 0.36, 0.62])
        ks, cs = np.linspace(0.2, 0.85, 120), np.linspace(-0.2, 1.1, 120)
        K, Cc = np.meshgrid(ks, cs)
        real = np.array([[0.5 * np.sum((h([thk[0], kk, cc], TA) - YA) ** 2) for kk in ks] for cc in cs])
        r0, J0 = h(thk, TA) - YA, jac(thk, TA)[:, 1:]
        loc = np.array([[0.5 * np.sum((r0 + J0 @ [kk - thk[1], cc - thk[2]]) ** 2) for kk in ks] for cc in cs])
        ax = Axes(x_range=[0.2, 0.85, 0.2], y_range=[-0.2, 1.1, 0.4], x_length=5.6, y_length=4.4,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 14}).move_to(LEFT * 3.0 + DOWN * 0.5)
        ejes = VGroup(tex("k", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("c", 0.5, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        nota_a = tex(r"a=4.70\ \text{fijo}", 0.5, MUTED).next_to(ax, UP, buff=0.12).align_to(ax, LEFT)

        def niveles(Z, color, estilo):
            gen = contourpy.contour_generator(ks, cs, Z)
            g = VGroup()
            for nv in (0.2, 0.6, 1.5, 3.0):
                for seg in gen.lines(nv):
                    if len(seg) < 3:
                        continue
                    m = VMobject(color=color, stroke_width=2).set_points_as_corners([ax.c2p(x, y) for x, y in seg])
                    g.add(DashedVMobject(m, num_dashes=40) if estilo else m)
            return g

        self.cue("Aunque el modelo completo sea no lineal")
        self.play(Create(ax), FadeIn(ejes, nota_a), run_time=0.9)
        nr = niveles(real, CYAN, False)
        self.play(Create(nr), run_time=1.6)
        pk = Dot(ax.c2p(thk[1], thk[2]), color=AMBER, radius=0.08)
        lpk = tex(r"\theta_k", 0.55, AMBER).next_to(pk, UR, buff=0.05)
        self.play(FadeIn(pk, lpk), run_time=0.5)
        self.cue("El Jacobiano reúne las sensibilidades")
        lin = VGroup(tex(r"r(\theta+p)\approx r(\theta)+Jp", 0.65),
                     tex(r"J_{ij}=\partial r_i/\partial\theta_j", 0.6, MUTED)).arrange(DOWN, buff=0.2).move_to(RIGHT * 3.6 + UP * 1.9)
        self.play(FadeIn(lin), run_time=0.9)
        nl = niveles(loc, AMBER, True)
        mloc = tex(r"m(p)=\tfrac12\|r(\theta_k)+J_kp\|^2", 0.6, AMBER).next_to(lin, DOWN, buff=0.35)
        self.play(Create(nl), FadeIn(mloc), run_time=1.6)
        ley = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.5, color=CYAN), txt("costo real", 14, CYAN)).arrange(RIGHT, buff=0.15),
                     VGroup(DashedLine(ORIGIN, RIGHT * 0.5, color=AMBER), txt("modelo local", 14, AMBER)).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(mloc, DOWN, buff=0.3)
        self.play(FadeIn(ley), run_time=0.5)
        self.cue("En vez de resolver de una vez")
        gn = tex(r"J_k^{\mathsf T}J_k\,p=-J_k^{\mathsf T}r_k", 0.7, MINT).next_to(ley, DOWN, buff=0.35)
        self.play(Write(gn), run_time=0.9)
        cerca = tex(r"\text{coinciden cerca de }\theta_k\text{; se separan lejos}", 0.5, MUTED).next_to(gn, DOWN, buff=0.25)
        self.play(FadeIn(cerca), run_time=0.5)
        self.cue("No estamos reemplazando el modelo exponencial")
        self.play(Circumscribe(pk, color=AMBER, shape=Circle), run_time=1.0)
        self.cierre()


class E04PasoGN(Narrada):
    episodio, numero = "V019", 4

    def construct(self):
        self.add(titulo("Experimento B: cuando el paso de Gauss–Newton se excede"))
        rot = rotulo("Experimento B · 35 observaciones sintéticas · rng = 13", VIOLET).to_corner(UL).shift(DOWN * 0.7)
        self.cue("Ahora cambiamos de experimento")
        self.play(FadeIn(rot), run_time=0.6)
        ax = ejes_datos(y_max=3.2, paso_y=1).move_to(LEFT * 2.6 + DOWN * 0.6)
        pts = puntos(ax, TB, YB, VIOLET, 0.05)
        self.play(Create(ax), run_time=0.8)
        self.play(FadeIn(pts), run_time=0.8)
        gen = tex(r"y=2.4e^{-0.75t}+0.35+0.04\,\varepsilon,\ \ \varepsilon\sim\text{semilla }13", 0.5, MUTED).next_to(ax, DOWN, buff=0.25)
        self.play(FadeIn(gen), run_time=0.5)
        self.cue("Partimos de una estimación inicial")
        c0 = curva(ax, P0, MUTED)
        p0 = tex(r"p_0=(1.2,\ 0.25,\ 0.1)", 0.6).move_to(RIGHT * 3.9 + UP * 1.6)
        self.play(Create(c0), FadeIn(p0), run_time=1.0)
        cst = VGroup(tex(r"\varphi(p_0)=", 0.65), DecimalNumber(costo(P0), num_decimal_places=5, color=AMBER).scale(0.75)).arrange(RIGHT, buff=0.12).next_to(p0, DOWN, buff=0.4)
        self.play(FadeIn(cst), run_time=0.5)
        self.cue("En esta realización, el paso completo es demasiado agresivo")
        cgn = curva(ax, PGN, RED)
        pgn = tex(r"p_{GN}=(-0.0685,\ 1.5041,\ 2.7555)", 0.55, RED).next_to(cst, DOWN, buff=0.4)
        self.play(TransformFromCopy(c0, cgn), FadeIn(pgn), run_time=1.2)
        cst2 = VGroup(tex(r"\varphi(p_{GN})=", 0.65), DecimalNumber(costo(PGN), num_decimal_places=4, color=RED).scale(0.75)).arrange(RIGHT, buff=0.12).next_to(pgn, DOWN, buff=0.3)
        self.play(FadeIn(cst2), run_time=0.6)
        self.cue("Debemos evaluar el resultado después de movernos")
        msg = VGroup(tex(r"\text{un paso concreto desde }p_0,", 0.55, MUTED), tex(r"\text{no la convergencia final}", 0.55, MUTED)).arrange(DOWN, buff=0.1).next_to(cst2, DOWN, buff=0.4)
        self.play(FadeIn(msg), run_time=0.6)
        self.cierre()


class E05Amortiguar(Narrada):
    episodio, numero = "V019", 5

    def construct(self):
        self.add(titulo("El mismo Experimento B, ahora con amortiguamiento"))
        rot = rotulo("mismos 35 puntos y mismo punto inicial", VIOLET).to_corner(UL).shift(DOWN * 0.7)
        ax = ejes_datos(y_max=3.2).move_to(LEFT * 2.6 + DOWN * 0.6)
        pts = puntos(ax, TB, YB, VIOLET, 0.05)
        c0 = curva(ax, P0, MUTED)
        self.add(rot, ax, pts, c0)
        self.cue("Con los mismos treinta y cinco puntos")
        lm = tex(r"(J^{\mathsf T}J+\mu I)\,p=-J^{\mathsf T}r", 0.75, AMBER).move_to(RIGHT * 3.8 + UP * 2.2)
        self.play(Write(lm), run_time=1.0)
        self.cue("Añade un término que penaliza")
        ley = tex(r"\mu\text{ grande: paso corto y conservador}", 0.5, MUTED).next_to(lm, DOWN, buff=0.2)
        self.play(FadeIn(ley), run_time=0.5)
        filas = VGroup(
            VGroup(tex(r"\mu", 0.55, MUTED), tex(r"\varphi", 0.55, MUTED)),
            VGroup(tex(r"0\ (GN)", 0.55, RED), tex("52.9201", 0.55, RED)),
            VGroup(tex("0.1", 0.55, CYAN), tex("2.74403", 0.55, CYAN)),
            VGroup(tex("1", 0.55, MINT), tex("0.54453", 0.55, MINT)),
            VGroup(tex("3", 0.55, MUTED), tex("0.725", 0.55, MUTED)),
            VGroup(tex("10", 0.55, MUTED), tex("1.568", 0.55, MUTED)))
        tabla = VGroup(*[m for f in filas for m in f]).arrange_in_grid(rows=6, cols=2, buff=(0.8, 0.2)).next_to(ley, DOWN, buff=0.35)
        inicial = tex(r"\varphi(p_0)=4.58812", 0.55).next_to(tabla, UP, buff=0.15)
        self.play(FadeIn(VGroup(*tabla[:2])), run_time=0.4)
        self.cue("En esta realización, un paso con mu igual a cero coma uno")
        c01 = curva(ax, PL01, CYAN)
        self.play(TransformFromCopy(c0, c01), FadeIn(VGroup(*tabla[4:6])), run_time=1.2)
        self.cue("con mu igual a uno")
        c1 = curva(ax, PL1, MINT)
        self.play(TransformFromCopy(c0, c1), FadeIn(VGroup(*tabla[6:8])), run_time=1.2)
        self.play(FadeIn(VGroup(*tabla[2:4])), run_time=0.5)
        self.cue("No significa que aumentar mu siempre")
        self.play(FadeIn(VGroup(*tabla[8:12])), run_time=0.8)
        nomono = tex(r"\text{con }\mu=3\text{ y }\mu=10\text{ el costo vuelve a subir}", 0.5, RED).next_to(tabla, DOWN, buff=0.25)
        self.play(FadeIn(nomono), run_time=0.5)
        fin = curva(ax, PFIN, AMBER, ancho=4)
        lf = tex(r"\text{ajuste final: }(2.404,\ 0.738,\ 0.350),\ \varphi=0.0336", 0.5, AMBER).next_to(ax, DOWN, buff=0.25)
        self.play(Create(fin), FadeIn(lf), run_time=1.2)
        self.cierre()


class E06Identificar(Narrada):
    episodio, numero = "V019", 6

    def construct(self):
        self.add(titulo("Volvemos al Experimento A: ajustar no es identificar"))
        rot = rotulo("Experimento A · 5 observaciones").to_corner(UL).shift(DOWN * 0.7)
        ax = ejes_datos().move_to(LEFT * 2.8 + DOWN * 0.7)
        pts = puntos(ax, TA, YA)
        self.cue("Regresemos ahora al Experimento A")
        self.play(FadeIn(rot), Create(ax), FadeIn(pts), run_time=1.0)
        c = curva(ax, TH)
        th = tex(r"\theta^*=(4.7027,\ 0.5120,\ 0.2943)", 0.6).move_to(RIGHT * 3.7 + UP * 2.2)
        self.play(Create(c), FadeIn(th), run_time=1.0)
        self.cue("El residuo es pequeño")
        res = tex(r"\|r\|\approx0.0221", 0.6, MINT).next_to(th, DOWN, buff=0.25)
        self.play(FadeIn(res), run_time=0.5)
        self.cue("Pero la matriz Jacobiana permite")
        self.cue("Si dos columnas del Jacobiano se parecen")
        corr = tex(r"\operatorname{corr}(k,c)\approx0.944", 0.6, AMBER).next_to(res, DOWN, buff=0.3)
        self.play(FadeIn(corr), run_time=0.6)
        self.cue("La descomposición en valores singulares del Jacobiano")
        sv = tex(r"\sigma(J)\approx(6.248,\ 1.374,\ 0.299)", 0.6).next_to(corr, DOWN, buff=0.3)
        self.play(FadeIn(sv), run_time=0.7)
        self.cue("En este ejemplo, el cociente")
        kap = tex(r"\sigma_1/\sigma_3\approx20.89", 0.65, AMBER).next_to(sv, DOWN, buff=0.3)
        self.play(FadeIn(kap), run_time=0.6)
        mod = txt("sensibilidad desigual moderada; depende de la escala", 14, MUTED).next_to(kap, DOWN, buff=0.15)
        self.play(FadeIn(mod), run_time=0.5)
        c3 = curva(ax, TH + 0.1 * V3, VIOLET)
        c1 = curva(ax, TH + 0.1 * V1, RED)
        l3 = tex(r"\theta^*+0.1\,v_3:\ \max|\Delta h|=0.024", 0.5, VIOLET).next_to(mod, DOWN, buff=0.35)
        l1 = tex(r"\theta^*+0.1\,v_1:\ \max|\Delta h|=0.327", 0.5, RED).next_to(l3, DOWN, buff=0.15)
        self.play(Create(c3), FadeIn(l3), run_time=1.0)
        self.play(Create(c1), FadeIn(l1), run_time=1.0)
        self.cue("El ajuste puede ser bueno sin que todos")
        self.play(Indicate(c3, color=VIOLET), run_time=1.0)
        self.cierre()


class E07Residuos(Narrada):
    episodio, numero = "V019", 7

    def construct(self):
        self.add(titulo("Los residuos todavía tienen algo que decir"))
        a1 = ejes_datos(ancho=3.6, alto=2.4).move_to(LEFT * 4.6 + UP * 0.6)
        a2 = Axes(x_range=[0, 4.5, 1], y_range=[-0.02, 0.02, 0.01], x_length=3.6, y_length=2.4,
                  axis_config={"color": GRID, "font_size": 12}, y_axis_config={"include_numbers": True, "decimal_number_config": {"num_decimal_places": 2}}).move_to(LEFT * 0.3 + UP * 0.6)
        a3 = Axes(x_range=[0, 4, 1], y_range=[0, 7, 2], x_length=3.0, y_length=2.4,
                  axis_config={"color": GRID, "font_size": 12}, y_axis_config={"include_numbers": True}).move_to(RIGHT * 4.3 + UP * 0.6)
        tits = VGroup(txt("curva y datos", 14, MUTED).next_to(a1, UP, buff=0.1), txt("residuos frente a t", 14, MUTED).next_to(a2, UP, buff=0.1),
                      txt("valores singulares de J", 14, MUTED).next_to(a3, UP, buff=0.1))
        self.cue("Un número pequeño de error no basta")
        self.play(Create(a1), Create(a2), Create(a3), FadeIn(tits), run_time=1.2)
        self.play(FadeIn(puntos(a1, TA, YA, AMBER, 0.05)), Create(curva(a1, TH, CYAN, ancho=2)), run_time=0.8)
        tallos = VGroup(*[VGroup(Line(a2.c2p(t, 0), a2.c2p(t, r), color=RED, stroke_width=3), Dot(a2.c2p(t, r), color=RED, radius=0.05)) for t, r in zip(TA, RA)])
        self.play(LaggedStart(*[Create(s) for s in tallos], lag_ratio=0.2), run_time=1.2)
        barras = VGroup(*[Rectangle(width=0.5, height=s * a3.y_axis.get_unit_size(), color=CYAN, fill_opacity=0.7).move_to(a3.c2p(i + 1, s / 2)) for i, s in enumerate(SJ)])
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in barras], lag_ratio=0.2), run_time=1.0)
        rtxt = tex(r"r=(-0.0030,\ 0.0125,\ -0.0168,\ 0.0064,\ 0.0008)", 0.45, RED).next_to(a2, DOWN, buff=0.15).shift(RIGHT * 0.6)
        self.play(FadeIn(rtxt), run_time=0.5)
        self.cue("Si aparece un valor atípico")
        ah = Axes(x_range=[-3, 3, 1], y_range=[0, 4.5, 1], x_length=3.6, y_length=1.9, axis_config={"color": GRID}).move_to(LEFT * 4.6 + DOWN * 2.55)
        l2 = ah.plot(lambda u: 0.5 * u ** 2, x_range=[-3, 3], color=RED, stroke_width=2.5)
        hub = ah.plot(lambda u: 0.5 * u ** 2 if abs(u) <= 1 else abs(u) - 0.5, x_range=[-3, 3], color=MINT, stroke_width=2.5)
        lh = VGroup(txt("L2", 14, RED), txt("Huber", 14, MINT)).arrange(RIGHT, buff=0.4).next_to(ah, UP, buff=0.05)
        self.play(Create(ah), Create(l2), Create(hub), FadeIn(lh), run_time=1.2)
        esc = txt("escenario del simulador: «Magnitud del dato atípico»,\nsin cifras del Experimento A; robustez no es borrar datos", 14, MUTED).next_to(ah, RIGHT, buff=0.4)
        self.play(FadeIn(esc), run_time=0.6)
        self.cue("También debemos revisar escalas")
        self.cue("En SciPy, la biblioteca científica")
        scipy_t = VGroup(
            VGroup(panel(3.0, 1.0, VIOLET), VGroup(tex(r"\texttt{method='lm'}", 0.5, VIOLET), txt("sin cotas · solo pérdida lineal", 13, VIOLET)).arrange(DOWN, buff=0.08)),
            VGroup(panel(3.0, 1.0, MINT), VGroup(tex(r"\texttt{method='trf'}", 0.5, MINT), txt("cotas · pérdidas robustas (Huber)", 13, MINT)).arrange(DOWN, buff=0.08)))
        for g in scipy_t:
            g[1].move_to(g[0])
        scipy_t.arrange(DOWN, buff=0.15).to_corner(DR, buff=0.3)
        self.play(FadeIn(scipy_t), run_time=0.9)
        self.cierre()


class E08Limites(Narrada):
    episodio, numero = "V019", 8

    def construct(self):
        self.add(titulo("La respuesta debe incluir sus límites"))
        ax = Axes(x_range=[0, 12.5, 2], y_range=[0, 5.5, 1], x_length=8.0, y_length=3.8,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 16}).move_to(LEFT * 1.6 + DOWN * 0.3)
        zona = Rectangle(width=ax.c2p(4, 0)[0] - ax.c2p(0, 0)[0], height=3.8, color=AMBER, fill_opacity=0.08, stroke_width=0).move_to(
            [(ax.c2p(0, 0)[0] + ax.c2p(4, 0)[0]) / 2, ax.get_center()[1], 0])
        lz = txt("zona medida", 14, AMBER).next_to(zona, UP, buff=0.05)
        self.cue("El ajuste termina con una curva")
        self.play(Create(ax), FadeIn(zona, lz), FadeIn(puntos(ax, TA, YA)), run_time=1.0)
        dentro = ax.plot(lambda t: h(TH, t), x_range=[0, 4], color=CYAN, stroke_width=3)
        self.play(Create(dentro), run_time=0.8)
        self.cue("Si los datos solo cubren una ventana corta")
        fuera = ax.plot(lambda t: h(TH, t), x_range=[4, 12], color=CYAN, stroke_width=3)
        alt = ax.plot(lambda t: h(TH + 0.2 * V3, t), x_range=[0, 12], color=VIOLET, stroke_width=2.5)
        self.play(Create(fuera), Create(alt), run_time=1.6)
        marcas = VGroup(
            tex(r"t=8:\ 0.373\ \text{vs}\ 0.495", 0.5).move_to(RIGHT * 4.6 + UP * 1.0),
            tex(r"t=12:\ 0.304\ \text{vs}\ 0.443", 0.5).move_to(RIGHT * 4.6 + UP * 0.4))
        ley = VGroup(tex(r"\text{ajuste }\theta^*", 0.5, CYAN), tex(r"\theta^*+0.2\,v_3", 0.5, VIOLET)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(RIGHT * 4.6 + UP * 1.9)
        pts_m = VGroup(*[VGroup(Dot(ax.c2p(t, h(TH, t)), color=CYAN, radius=0.07), Dot(ax.c2p(t, h(TH + 0.2 * V3, t)), color=VIOLET, radius=0.07),
                                DashedLine(ax.c2p(t, 0), ax.c2p(t, 1.2), color=MUTED, stroke_width=1.2)) for t in (8, 12)])
        self.play(FadeIn(ley), FadeIn(marcas), FadeIn(pts_m), run_time=0.8)
        adv = txt("extrapolar es una advertencia, no una predicción validada", 16, RED).next_to(ax, DOWN, buff=0.2)
        self.play(FadeIn(adv), run_time=0.6)
        self.cue("La pregunta final no es solamente")
        ficha = VGroup(*[VGroup(panel(1.9, 0.55, c), txt(t, 13, c)) for t, c in
                         (("modelo y datos", MUTED), ("inicialización", MUTED), ("restricciones", MUTED), ("residuos", RED),
                          ("Jacobiano", CYAN), ("validación", MINT))]).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=0.2)
        for g in ficha:
            g[1].move_to(g[0])
        self.play(FadeOut(adv), LaggedStart(*[FadeIn(g) for g in ficha], lag_ratio=0.2), run_time=1.4)
        self.cierre()
