"""V018 — Reconstruir lo que los datos ya no distinguen. Ocho escenas.

Guion canónico: ``Guiones/V018_PROBLEMAS_INVERSOS`` (Matemáticas Aplicadas III).
Ejemplo diagonal del guion (convención λ²‖x‖², σ₂ = 0.01, como el Cuaderno 9); los valores se recalculan aquí.
"""

from __future__ import annotations

import numpy as np
from manim import *

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

# ---------------------------------------------------------------- datos verificados
SIG = np.array([1.0, 0.01])
XV = np.array([1.0, 1.0])
ETA = np.array([0.0, 0.005])
B = SIG * XV + ETA
assert np.allclose(B, [1, 0.015])


def tik(lam):
    return SIG * B / (SIG ** 2 + lam ** 2)


def residuo(lam):
    return np.linalg.norm(SIG * tik(lam) - B)


assert np.allclose(tik(0), [1, 1.5])
assert np.allclose(tik(0.005), [0.999975, 1.2]) and abs(residuo(0.005) - 0.0030) < 1e-4
assert np.allclose(tik(0.02), [0.9996, 0.3], atol=1e-6) and abs(residuo(0.02) - 0.012) < 1e-4
LAMS = np.logspace(-4, 0, 9)
LR = np.log10([residuo(l) for l in LAMS])
LX = np.log10([np.linalg.norm(tik(l)) for l in LAMS])
assert abs(LR[0] + 5.82) < 0.01 and abs(LR[-1] + 0.30) < 0.01 and abs(LX[0] - 0.256) < 0.002 and abs(LX[-1] + 0.301) < 0.002

AC = np.array([[2, -1], [-1, 2.0]])
BC = np.array([1, 0.0])


def cg_pasos():
    x = np.zeros(2)
    r = BC - AC @ x
    p = r.copy()
    tray = [x.copy()]
    for _ in range(2):
        a = r @ r / (p @ AC @ p)
        x = x + a * p
        rn = r - a * AC @ p
        p = rn + (rn @ rn) / (r @ r) * p
        r = rn
        tray.append(x.copy())
    return tray


TRAY = cg_pasos()
assert np.allclose(TRAY, [[0, 0], [0.5, 0], [2 / 3, 1 / 3]])


def ejes_log(x0, x1, y_range, x_length, y_length):
    """Ejes con el eje vertical a la izquierda: la abscisa se desplaza a u = x - x0 y se rotula con x."""
    ax = Axes(x_range=[0, x1 - x0, 1], y_range=y_range, x_length=x_length, y_length=y_length,
              axis_config={"color": GRID, "font_size": 16}, y_axis_config={"include_numbers": True})
    nums = VGroup(*[tex(str(int(x0 + i)), 0.4, GRID).next_to(ax.c2p(i, y_range[0] if y_range[0] >= 0 else 0), DOWN, buff=0.12)
                    for i in range(0, int(x1 - x0) + 1) if x0 + i != 0])
    return ax, nums


def barra(alto, color, ancho=0.7):
    return Rectangle(width=ancho, height=max(alto, 0.02), color=color, fill_opacity=0.75, stroke_width=1.5)


# ---------------------------------------------------------------- escenas
class E01Amplifica(Narrada):
    episodio, numero = "V018", 1

    def construct(self):
        self.add(titulo("La inversión amplifica lo que apenas se midió"))
        sis = tex(r"A=\begin{pmatrix}1&0\\0&0.01\end{pmatrix}", 0.75).move_to(UP * 2.1)
        self.cue("Imagina que dos componentes de una señal")
        self.play(FadeIn(sis), run_time=0.8)
        u = 1.5
        base = DOWN * 1.6
        cols = {}
        titulos = [r"\text{entrada } x", r"\text{salida } Ax", r"\text{observación } b", r"A^{-1}b"]
        xs = [-5.0, -1.8, 1.4, 4.6]
        for t, xpos in zip(titulos, xs):
            cols[t] = tex(t, 0.55, MUTED).move_to(RIGHT * xpos + base + DOWN * 0.45)
        ent = VGroup(barra(u * 1, CYAN).move_to(RIGHT * (xs[0] - 0.45) + base, aligned_edge=DOWN),
                     barra(u * 1, VIOLET).move_to(RIGHT * (xs[0] + 0.45) + base, aligned_edge=DOWN))
        self.play(FadeIn(cols[titulos[0]]), GrowFromEdge(ent[0], DOWN), GrowFromEdge(ent[1], DOWN), run_time=1.0)
        lab0 = tex(r"(1,\ 1)", 0.55).next_to(ent, UP, buff=0.15)
        self.play(FadeIn(lab0), run_time=0.4)
        sal = VGroup(barra(u * 1, CYAN).move_to(RIGHT * (xs[1] - 0.45) + base, aligned_edge=DOWN),
                     barra(u * 0.01, VIOLET).move_to(RIGHT * (xs[1] + 0.45) + base, aligned_edge=DOWN))
        self.play(FadeIn(cols[titulos[1]]), TransformFromCopy(ent, sal), run_time=1.2)
        lab1 = tex(r"(1,\ 0.01)", 0.55).next_to(sal, UP, buff=0.15)
        self.play(FadeIn(lab1), run_time=0.4)
        self.cue("Después medimos la salida con un pequeño error")
        obs = VGroup(barra(u * 1, CYAN).move_to(RIGHT * (xs[2] - 0.45) + base, aligned_edge=DOWN),
                     barra(u * 0.015, VIOLET).move_to(RIGHT * (xs[2] + 0.45) + base, aligned_edge=DOWN))
        self.play(FadeIn(cols[titulos[2]]), TransformFromCopy(sal, obs), run_time=1.0)
        lab2 = tex(r"(1,\ 0.015)", 0.55).next_to(obs, UP, buff=0.15)
        ruido = tex(r"\eta=(0,\ 0.005)", 0.5, RED).next_to(lab2, UP, buff=0.2)
        self.play(FadeIn(lab2), FadeIn(ruido), run_time=0.6)
        self.cue("Si queremos reconstruir la entrada")
        rec1 = barra(u * 1, CYAN).move_to(RIGHT * (xs[3] - 0.45) + base, aligned_edge=DOWN)
        self.play(FadeIn(cols[titulos[3]]), TransformFromCopy(obs[0], rec1), run_time=0.9)
        self.cue("En la débil, el ruido también se divide")
        verdad = barra(u * 1, VIOLET).move_to(RIGHT * (xs[3] + 0.45) + base, aligned_edge=DOWN)
        extra = Rectangle(width=0.7, height=u * 0.5, color=RED, fill_opacity=0.75, stroke_width=1.5).next_to(verdad, UP, buff=0)
        self.play(TransformFromCopy(obs[1], verdad), run_time=0.9)
        self.play(GrowFromEdge(extra, DOWN), run_time=0.8)
        lab3 = tex(r"(1,\ 1.5)", 0.55).next_to(VGroup(rec1, extra), UP, buff=0.15)
        mult = tex(r"0.005\times100=0.5", 0.55, RED).next_to(lab3, UP, buff=0.2)
        self.play(FadeIn(lab3), FadeIn(mult), run_time=0.6)
        self.cue("La inversión ha recuperado una señal")
        pregunta = txt("¿Qué venía de la entrada y qué llegó con el ruido?", 20, AMBER).next_to(sis, DOWN, buff=0.35)
        self.play(FadeIn(pregunta), run_time=0.6)
        sint = nota("Ejemplo sintético y determinista", size=14).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(sint), run_time=0.4)
        self.cierre()


class E02Inverso(Narrada):
    episodio, numero = "V018", 2

    def construct(self):
        self.add(titulo("Qué hace inverso a un problema"))

        def caja(t, c):
            g = VGroup(panel(2.6, 0.9, c), txt(t, 18, c))
            g[1].move_to(g[0])
            return g

        est, op, ob = caja("estado x", CYAN), caja("operador A", MUTED), caja("observación b", AMBER)
        fila = VGroup(est, op, ob).arrange(RIGHT, buff=1.0).move_to(UP * 1.6)
        f1 = Arrow(est.get_right(), op.get_left(), buff=0.08, color=MUTED, stroke_width=3)
        f2 = Arrow(op.get_right(), ob.get_left(), buff=0.08, color=MUTED, stroke_width=3)
        self.cue("En un problema directo conocemos el estado")
        self.play(FadeIn(est), run_time=0.5)
        self.play(GrowArrow(f1), FadeIn(op), GrowArrow(f2), FadeIn(ob), run_time=1.2)
        self.cue("En uno inverso conocemos las observaciones")
        vuelta = CurvedArrow(ob.get_bottom() + DOWN * 0.05, est.get_bottom() + DOWN * 0.05, angle=-TAU / 6, color=RED, stroke_width=3)
        inv = txt("inverso", 16, RED).next_to(vuelta, DOWN, buff=0.05)
        self.play(Create(vuelta), FadeIn(inv), run_time=1.2)
        self.cue("En forma discreta, escribimos A por equis")
        ec = tex(r"b=Ax+\eta", 0.95).move_to(DOWN * 0.9)
        self.play(Write(ec), run_time=0.9)
        eta = txt("η: ruido y discrepancias del modelo", 16, RED).next_to(ec, DOWN, buff=0.2)
        self.play(FadeIn(eta), run_time=0.6)
        self.cue("Un problema está bien planteado si existe solución")
        conds = VGroup(*[VGroup(panel(3.6, 0.7, c), txt(t, 17, c)) for t, c in
                         (("existe solución", MINT), ("es única", CYAN), ("depende continuamente de b", AMBER))]).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.45)
        for g in conds:
            g[1].move_to(g[0])
        self.play(FadeOut(eta), ec.animate.shift(UP * 0.2), LaggedStart(*[FadeIn(g) for g in conds], lag_ratio=0.4), run_time=1.8)
        had = nota("condiciones de Hadamard", size=15).next_to(conds, UP, buff=0.12)
        self.play(FadeIn(had), run_time=0.4)
        self.cue("Incluso cuando una solución única existe")
        self.play(Circumscribe(conds[2], color=RED), run_time=1.2)
        self.cierre()


class E03Singulares(Narrada):
    episodio, numero = "V018", 3

    def construct(self):
        self.add(titulo("Los valores singulares revelan las direcciones débiles"))
        self.cue("La descomposición en valores singulares permite ver")
        svd = tex(r"A=U\Sigma V^{\mathsf T},\qquad x=\sum_i \frac{u_i^{\mathsf T}b}{\sigma_i}\,v_i", 0.75).move_to(UP * 2.2)
        self.play(Write(svd), run_time=1.4)
        ax = Axes(x_range=[0, 3, 1], y_range=[-2.5, 0.5, 1], x_length=4.0, y_length=3.6,
                  axis_config={"color": GRID}, y_axis_config={"include_numbers": True, "font_size": 16}).move_to(LEFT * 3.6 + DOWN * 0.7)
        ejey = tex(r"\log_{10}\sigma_i", 0.5, MUTED).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.play(Create(ax), FadeIn(ejey), run_time=0.8)
        cero = ax.c2p(0, -2.5)[1]

        def b_log(i, v, c):
            top = ax.c2p(i, np.log10(v))[1]
            return Rectangle(width=0.8, height=top - cero, color=c, fill_opacity=0.75).move_to([ax.c2p(i, 0)[0], (top + cero) / 2, 0])

        b1, b2 = b_log(1, 1, CYAN), b_log(2, 0.01, VIOLET)
        self.cue("Cuando un valor singular es grande")
        self.play(GrowFromEdge(b1, DOWN), FadeIn(tex(r"\sigma_1=1", 0.55, CYAN).next_to(b1, UP, buff=0.1)), run_time=0.9)
        self.cue("Cuando es pequeño")
        self.play(GrowFromEdge(b2, DOWN), FadeIn(tex(r"\sigma_2=0.01", 0.55, VIOLET).next_to(b2, UP, buff=0.1)), run_time=0.9)
        atenua = txt("atenuación del operador", 15, MUTED).next_to(ax, DOWN, buff=0.15)
        self.play(FadeIn(atenua), run_time=0.4)
        self.cue("Al invertir, dividiríamos")
        paso = VGroup(tex(r"\frac{u_2^{\mathsf T}b}{\sigma_2}=\frac{0.01+0.005}{0.01}", 0.75),
                      tex(r"=\ \underbrace{1}_{\text{señal}}\ +\ \underbrace{0.5}_{\text{ruido}}", 0.75)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.0 + UP * 0.3)
        self.play(Write(paso[0]), run_time=1.2)
        self.play(Write(paso[1]), run_time=1.2)
        self.cue("En el ejemplo, los factores son uno")
        res = tex(r"x_2=1.5\ \ \text{frente a}\ \ 1", 0.75, RED).next_to(paso, DOWN, buff=0.5)
        self.play(FadeIn(res), run_time=0.7)
        cien = txt("la dirección débil es cien veces más débil", 17, AMBER).next_to(res, DOWN, buff=0.35)
        self.play(FadeIn(cien), run_time=0.6)
        self.cierre()


class E04Tikhonov(Narrada):
    episodio, numero = "V018", 4

    def construct(self):
        self.add(titulo("El mejor ajuste no siempre es la solución más creíble"))
        self.cue("Si minimizamos únicamente el desacuerdo")
        ls = tex(r"\min_x\ \|Ax-b\|_2^2", 0.9).move_to(UP * 1.8)
        self.play(Write(ls), run_time=1.0)
        cons = txt("puede usar componentes enormes para explicar ruido", 17, RED).next_to(ls, DOWN, buff=0.3)
        self.play(FadeIn(cons), run_time=0.6)
        self.cue("Necesitamos introducir una preferencia adicional")
        self.cue("La regularización de Tikhonov formaliza")
        tk = tex(r"\min_x\ \underbrace{\|Ax-b\|_2^2}_{\text{ajuste}}\ +\ \lambda^2\underbrace{\|Lx\|_2^2}_{\text{penalización}}", 0.85)
        tk.move_to(UP * 1.6)
        self.play(FadeOut(cons), ReplacementTransform(ls, tk), run_time=1.4)
        norm = tex(r"(A^{\mathsf T}A+\lambda^2L^{\mathsf T}L)\,x_\lambda=A^{\mathsf T}b", 0.7, AMBER).next_to(tk, DOWN, buff=0.35)
        self.play(FadeIn(norm), run_time=0.8)
        self.cue("Si L es la identidad")
        c1 = VGroup(panel(5.2, 1.4, CYAN), VGroup(tex(r"L=I", 0.7, CYAN), tex(r"\text{penaliza el tamaño } \|x\|_2", 0.55, CYAN)).arrange(DOWN, buff=0.15))
        c1[1].move_to(c1[0])
        c2 = VGroup(panel(5.2, 1.4, VIOLET), VGroup(tex(r"L=\begin{pmatrix}-1&1\end{pmatrix}", 0.6, VIOLET), tex(r"\text{penaliza el cambio } x_2-x_1", 0.55, VIOLET)).arrange(DOWN, buff=0.12))
        c2[1].move_to(c2[0])
        VGroup(c1, c2).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.2)
        self.play(FadeIn(c1), run_time=0.8)
        self.cue("Si L representa diferencias")
        self.play(FadeIn(c2), run_time=0.8)
        self.cue("La elección de L expresa una hipótesis")
        hip = txt("Regularizar introduce información previa: no es una corrección neutral", 18, AMBER).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(hip), run_time=0.7)
        self.cierre()


class E05Filtro(Narrada):
    episodio, numero = "V018", 5

    def construct(self):
        self.add(titulo("Qué hace lambda a cada dirección"))
        self.cue("Para L igual a la identidad")
        fx = VGroup(tex(r"x_\lambda=\sum_i f_i\,\frac{u_i^{\mathsf T}b}{\sigma_i}\,v_i", 0.75),
                    tex(r"f_i=\frac{\sigma_i^2}{\sigma_i^2+\lambda^2}", 0.75, AMBER)).arrange(RIGHT, buff=0.8).move_to(UP * 2.1)
        self.play(Write(fx[0]), run_time=1.0)
        self.play(Write(fx[1]), run_time=0.9)
        ax, nums = ejes_log(-4, -1, [0, 1.6, 0.5], 6.0, 3.4)
        VGroup(ax, nums).move_to(LEFT * 2.2 + DOWN * 0.9)
        ax.add(nums)
        X0 = 4
        ejx = tex(r"\log_{10}\lambda", 0.5, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15)
        self.cue("Si sigma es mucho mayor que lambda")
        f2 = ax.plot(lambda u: 0.01 ** 2 / (0.01 ** 2 + 10 ** (2 * (u - X0))), x_range=[0, 3], color=AMBER, stroke_width=3)
        x2 = ax.plot(lambda u: tik(10 ** (u - X0))[1], x_range=[0, 3], color=VIOLET, stroke_width=3)
        ley = VGroup(tex(r"f_2", 0.55, AMBER), tex(r"x_{\lambda,2}", 0.55, VIOLET)).arrange(RIGHT, buff=0.5).next_to(ax, UP, buff=0.1).align_to(ax, RIGHT).shift(LEFT * 0.4)
        self.play(Create(ax), FadeIn(ejx), run_time=0.8)
        self.play(Create(f2), Create(x2), FadeIn(ley), run_time=1.6)
        verdad = DashedLine(ax.c2p(0, 1), ax.c2p(3, 1), color=MINT, stroke_width=2)
        lv = tex(r"x_2\ \text{verdadero}=1", 0.45, MINT).next_to(verdad, UP, buff=0.05).align_to(verdad, LEFT)
        self.play(Create(verdad), FadeIn(lv), run_time=0.6)
        t = ValueTracker(-4)
        lin = always_redraw(lambda: DashedLine(ax.c2p(t.get_value() + X0, 0), ax.c2p(t.get_value() + X0, 1.6), color=MUTED, stroke_width=1.5))
        dot = always_redraw(lambda: Dot(ax.c2p(t.get_value() + X0, tik(10 ** t.get_value())[1]), color=VIOLET, radius=0.07))
        self.cue("Volvamos al ejemplo")
        self.add(lin, dot)
        tabla = VGroup(
            VGroup(tex(r"\lambda", 0.55, MUTED), tex(r"f_2", 0.55, MUTED), tex(r"x_\lambda", 0.55, MUTED), tex(r"\|Ax-b\|", 0.55, MUTED)),
            VGroup(tex("0", 0.55), tex("1", 0.55), tex(r"(1,\ 1.5)", 0.55), tex("0", 0.55)),
            VGroup(tex("0.005", 0.55), tex("0.8", 0.55, AMBER), tex(r"(0.999975,\ 1.2)", 0.55), tex("0.0030", 0.55)),
            VGroup(tex("0.02", 0.55), tex("0.2", 0.55, AMBER), tex(r"(0.999600,\ 0.3)", 0.55), tex("0.012", 0.55)))
        tabla = VGroup(*[m for f in tabla for m in f]).arrange_in_grid(rows=4, cols=4, buff=(0.35, 0.28)).move_to(RIGHT * 4.3 + DOWN * 0.6)
        filas = [VGroup(*tabla[4 * i:4 * i + 4]) for i in range(4)]
        self.play(FadeIn(filas[0]), FadeIn(filas[1]), run_time=0.8)
        self.cue("Con lambda igual a cero coma cero cero cinco")
        self.play(t.animate.set_value(np.log10(0.005)), run_time=1.5)
        self.play(FadeIn(filas[2]), run_time=0.6)
        self.cue("Con lambda igual a cero coma cero dos")
        self.play(t.animate.set_value(np.log10(0.02)), run_time=1.2)
        self.play(FadeIn(filas[3]), run_time=0.6)
        sobre = txt("ya borra señal: x₂ = 0.3 frente a 1", 15, RED).next_to(tabla, DOWN, buff=0.3)
        self.play(FadeIn(sobre), run_time=0.5)
        self.cue("Una regularización más fuerte reduce")
        nouni = txt("No hay un λ mejor para todos los datos", 19, AMBER).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(nouni), run_time=0.6)
        self.cierre()


class E06CurvaL(Narrada):
    episodio, numero = "V018", 6

    def construct(self):
        self.add(titulo("La curva L muestra el compromiso, no una respuesta automática"))
        self.cue("Para visualizar el compromiso")
        ax, nums = ejes_log(-6, 0, [-0.4, 0.4, 0.2], 7.0, 4.2)
        VGroup(ax, nums).move_to(LEFT * 1.6 + DOWN * 0.4)
        ax.add(nums)
        X0 = 6
        ejx = tex(r"\log_{10}\|Ax_\lambda-b\|_2", 0.5, MUTED).next_to(ax, DOWN, buff=0.15)
        ejy = tex(r"\log_{10}\|x_\lambda\|_2", 0.5, MUTED).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.play(Create(ax), FadeIn(ejx, ejy), run_time=1.0)
        self.cue("En este ejemplo didáctico usamos")
        datos = VGroup(tex(r"A=\operatorname{diag}(1,\,0.01)", 0.55), tex(r"b=(1,\ 0.015),\ L=I", 0.55),
                       tex(r"\lambda=10^{-4},\ldots,1\ \ (9\ \text{valores})", 0.55)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(RIGHT * 4.6 + UP * 1.6)
        self.play(FadeIn(datos), run_time=0.8)
        fina = np.logspace(-4, 0, 200)
        curva = VMobject(color=MUTED, stroke_width=2).set_points_smoothly(
            [ax.c2p(np.log10(residuo(l)) + X0, np.log10(np.linalg.norm(tik(l)))) for l in fina])
        pts = VGroup(*[Dot(ax.c2p(r + X0, x), color=AMBER, radius=0.07) for r, x in zip(LR, LX)])
        self.play(Create(curva), LaggedStart(*[FadeIn(p, scale=1.5) for p in pts], lag_ratio=0.25), run_time=3.0)
        etq = VGroup(tex(r"\lambda=10^{-4}", 0.45, MUTED).next_to(pts[0], UP, buff=0.12),
                     tex(r"\lambda=1", 0.45, MUTED).next_to(pts[-1], LEFT, buff=0.12))
        self.play(FadeIn(etq), run_time=0.5)
        self.cue("El codo sugiere una región de compromiso")
        lc = 0.037
        centro = ax.c2p(np.log10(residuo(lc)) + X0, np.log10(np.linalg.norm(tik(lc))))
        zona = Ellipse(width=1.3, height=0.9, color=CYAN, stroke_width=2).move_to(centro)
        lz = txt("región orientativa, λ ≈ 0.04", 15, CYAN).next_to(zona, DOWN, buff=0.1)
        self.play(Create(zona), FadeIn(lz), run_time=0.9)
        esc = nota("Con este operador 2 × 2 la curva es un escalón: 5.5 décadas de residuo, 0.56 de norma", size=14).next_to(ejx, DOWN, buff=0.1)
        self.play(FadeIn(esc), run_time=0.5)
        self.cue("El principio de discrepancia necesita")
        crit = VGroup(*[VGroup(panel(3.6, 0.95, c), txt(t, 15, c)) for t, c in
                        (("discrepancia:\nnecesita el nivel de ruido", VIOLET), ("validación:\nnecesita datos reservados", MINT))]).arrange(DOWN, buff=0.25).next_to(datos, DOWN, buff=0.4)
        for g in crit:
            g[1].move_to(g[0])
        self.play(LaggedStart(*[FadeIn(g) for g in crit], lag_ratio=0.4), run_time=1.0)
        self.cue("Una decisión defendible declara")
        dec = txt("Declarar L, la malla de λ,\nambas normas y el criterio", 17, AMBER).next_to(crit, DOWN, buff=0.35)
        self.play(FadeIn(dec), run_time=0.6)
        self.cierre()


class E07GradienteConjugado(Narrada):
    episodio, numero = "V018", 7

    def construct(self):
        self.add(titulo("Sistemas grandes y gradiente conjugado"))
        self.cue("Cuando el sistema es muy grande")
        txt1 = VGroup(tex(r"A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},\quad b=(1,\,0)", 0.62),
                      tex(r"\phi(x)=\tfrac12 x^{\mathsf T}Ax-b^{\mathsf T}x", 0.62)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 1.8)
        self.play(FadeIn(txt1), run_time=0.9)
        spd = txt("simétrica y definida positiva", 15, MINT).next_to(txt1, DOWN, buff=0.2)
        self.play(FadeIn(spd), run_time=0.5)
        pl = NumberPlane(x_range=[-1, 2, 0.5], y_range=[-1, 1.5, 0.5], x_length=6, y_length=5,
                         background_line_style={"stroke_color": GRID, "stroke_width": 1, "stroke_opacity": 0.4},
                         axis_config={"stroke_color": GRID}).move_to(LEFT * 2.8 + DOWN * 0.5)
        sol = np.linalg.solve(AC, BC)
        w, V = np.linalg.eigh(AC)
        niveles = VGroup()
        phimin = -0.5 * BC @ sol
        for c, col in zip((0.05, 0.2, 0.45, 0.8), (MINT, CYAN, VIOLET, MUTED)):
            M2 = V @ np.diag(np.sqrt(2 * c / w))
            niveles.add(ParametricFunction(lambda t, M2=M2: pl.c2p(*(sol + M2 @ [np.cos(t), np.sin(t)])), t_range=[0, TAU], color=col, stroke_width=2))
        self.play(Create(pl), LaggedStart(*[Create(n) for n in niveles], lag_ratio=0.15), run_time=1.6)
        self.cue("El método construye aproximaciones sucesivas")
        puntos = [Dot(pl.c2p(*p), color=AMBER, radius=0.07) for p in TRAY]
        self.play(FadeIn(puntos[0]), run_time=0.3)
        etq = [r"(0,0)", r"(0.5,\,0)", r"(0.667,\,0.333)"]
        lab = tex(etq[0], 0.5, AMBER).next_to(puntos[0], DL, buff=0.08)
        self.add(lab)
        for k in (1, 2):
            seg = Arrow(pl.c2p(*TRAY[k - 1]), pl.c2p(*TRAY[k]), buff=0, color=AMBER, stroke_width=4, max_tip_length_to_length_ratio=0.15)
            self.play(GrowArrow(seg), FadeIn(puntos[k]), run_time=1.0)
            self.play(FadeIn(tex(etq[k], 0.5, AMBER).next_to(puntos[k], DR if k == 1 else UR, buff=0.08)), run_time=0.4)
        dos = tex(r"x_2=A^{-1}b\ \text{en dos pasos}", 0.6, AMBER).next_to(spd, DOWN, buff=0.35)
        self.play(FadeIn(dos), run_time=0.6)
        sininv = txt("sin formar la inversa", 15, MUTED).next_to(dos, DOWN, buff=0.15)
        self.play(FadeIn(sininv), run_time=0.4)
        self.cue("Pero la condición de la matriz")
        ext = VGroup(panel(5.6, 1.3, VIOLET), VGroup(txt("Extensión del Cuaderno 9", 15, VIOLET),
                                                     tex(r"\text{tridiagonal }[-1,2,-1],\ n=100,\ \text{rtol}=10^{-8}", 0.5)).arrange(DOWN, buff=0.15))
        ext[1].move_to(ext[0])
        ext.next_to(sininv, DOWN, buff=0.4)
        self.play(FadeIn(ext), run_time=0.8)
        self.cue("El resultado también se comprueba")
        comp = tex(r"\text{info}=0\ \ \text{y}\ \ \|Ax-b\|\ \text{revisado}", 0.55, MINT).next_to(ext, DOWN, buff=0.3)
        self.play(FadeIn(comp), run_time=0.6)
        self.cierre()


class E08Declarar(Narrada):
    episodio, numero = "V018", 8

    def construct(self):
        self.add(titulo("Recuperar exige declarar qué estamos suponiendo"))
        self.cue("En el Cuaderno nueve")
        rec = VGroup(txt("Cuaderno 9 · simulador de regularización", 18, MUTED),
                     txt("controles «Regularización λ» y «Ruido en el dato débil»", 15, MUTED)).arrange(DOWN, buff=0.12).move_to(UP * 2.2)
        self.play(FadeIn(rec), run_time=0.8)
        self.cue("En el Laboratorio tres")
        lab = txt("Laboratorio 3: perfil de temperatura de un horno, desenfocado por el termopar", 16, MUTED).next_to(rec, DOWN, buff=0.3)
        self.play(FadeIn(lab), run_time=0.7)
        self.cue("La solución regularizada no es simplemente")
        u = 1.5
        base = DOWN * 1.3
        capas = VGroup(
            VGroup(barra(u * 0.01, VIOLET, 1.0), txt("modo débil atenuado", 15, VIOLET)),
            VGroup(barra(u * 0.5, RED, 1.0), txt("ruido amplificado", 15, RED)),
            VGroup(barra(u * 1.2, AMBER, 1.0), txt("solución con λ = 0.005", 15, AMBER)))
        for k, g in enumerate(capas):
            g[0].move_to(RIGHT * (-3.5 + 3.5 * k) + base, aligned_edge=DOWN)
            g[1].next_to(base + RIGHT * (-3.5 + 3.5 * k), DOWN, buff=0.2)
        ref = DashedLine(LEFT * 5 + base + UP * u, RIGHT * 5 + base + UP * u, color=MINT, stroke_width=1.5)
        lref = tex(r"x_2\ \text{verdadero}=1", 0.45, MINT).next_to(ref, UP, buff=0.05).align_to(ref, LEFT)
        self.play(Create(ref), FadeIn(lref), run_time=0.6)
        self.play(LaggedStart(*[GrowFromEdge(g[0], DOWN) for g in capas], lag_ratio=0.4), FadeIn(VGroup(*[g[1] for g in capas])), run_time=1.6)
        self.cue("Reconstruir no consiste en invertir a ciegas")
        decis = VGroup(*[VGroup(panel(2.4, 0.7, c), txt(t, 16, c)) for t, c in
                         (("operador A", MUTED), ("penalización L", CYAN), ("parámetro λ", AMBER), ("criterio", MINT))]).arrange(RIGHT, buff=0.25).to_edge(DOWN, buff=0.2)
        for g in decis:
            g[1].move_to(g[0])
        self.play(LaggedStart(*[FadeIn(g) for g in decis], lag_ratio=0.3), run_time=1.4)
        self.cierre()
