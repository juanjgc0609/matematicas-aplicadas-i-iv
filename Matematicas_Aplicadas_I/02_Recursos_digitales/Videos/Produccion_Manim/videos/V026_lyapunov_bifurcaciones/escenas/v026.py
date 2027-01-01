"""V026 — Cuando una energía demuestra estabilidad y un parámetro la cambia. Nueve escenas.

Guion canónico: ``Guiones/V026_LYAPUNOV_ENERGIA_BIFURCACIONES`` (Matemáticas Aplicadas IV).
"""

from __future__ import annotations

import numpy as np
from manim import *
from scipy.integrate import solve_ivp

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada


def pendulo(c, t1=40):
    s = solve_ivp(lambda t, X: [X[1], -np.sin(X[0]) - c * X[1]], (0, t1), [1.0, 0.0], rtol=1e-10, atol=1e-12, dense_output=True)
    ts = np.linspace(0, t1, 900)
    return ts, s.sol(ts)


def Hp(th, om):
    return 0.5 * om ** 2 + 1 - np.cos(th)


_t0, _X0 = pendulo(0.0)
_t1, _X1 = pendulo(0.25)
assert np.ptp(Hp(*_X0)) < 1e-8 and np.all(np.diff(Hp(*_X1)) <= 1e-12)


def rk4_osc(h, T):
    X, E = np.array([1.0, 0.0]), [0.5]
    f = lambda X: np.array([X[1], -X[0]])
    for _ in range(int(round(T / h))):
        k1 = f(X); k2 = f(X + h / 2 * k1); k3 = f(X + h / 2 * k2); k4 = f(X + h * k3)
        X = X + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        E.append(0.5 * X @ X)
    return np.array(E)


def verlet_osc(h, T):
    x, v, E = 1.0, 0.0, [0.5]
    for _ in range(int(round(T / h))):
        v -= h / 2 * x
        x += h * v
        v -= h / 2 * x
        E.append(0.5 * (x * x + v * v))
    return np.array(E)


ER, EV = rk4_osc(0.5, 1000) - 0.5, verlet_osc(0.5, 1000) - 0.5
assert abs(ER[-1] + 0.17) < 0.005 and np.all(np.diff(ER) < 0) and abs(np.abs(EV).max() - 0.03125) < 1e-6
assert abs(np.abs(rk4_osc(0.1, 200) - 0.5).max() - 1.4e-5) < 2e-6 and abs(np.abs(verlet_osc(0.1, 200) - 0.5).max() - 1.25e-3) < 1e-5


def fase(rx=1.3, rv=1.3, ancho=4.0, alto=4.0, nums=True):
    ax = Axes(x_range=[-rx, rx, 0.5], y_range=[-rv, rv, 0.5], x_length=ancho, y_length=alto,
              axis_config={"color": GRID, "include_numbers": nums, "font_size": 11}, tips=False)
    return ax


def curva(ax, xs, ys, color, ancho=2.5):
    return VMobject(color=color, stroke_width=ancho).set_points_smoothly([ax.c2p(x, y) for x, y in zip(xs, ys)])


def tarjeta(s, color, ancho=3.4, alto=0.6, tam=14):
    g = VGroup(panel(ancho, alto, color), txt(s, tam, color))
    g[1].move_to(g[0])
    return g


class E01Energia(Narrada):
    episodio, numero = "V026", 1

    def construct(self):
        self.add(titulo("La trayectoria cuenta una historia; la energía cuenta otra"))
        ax = fase().move_to(LEFT * 3.6 + DOWN * 0.4)
        lf = VGroup(tex(r"\theta", 0.5, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.08), tex(r"\omega", 0.5, MUTED).next_to(ax.y_axis.get_end(), UP, buff=0.08))
        eq = tex(r"\theta'=\omega,\ \ \omega'=-\sin\theta-c\,\omega", 0.6).to_edge(UP, buff=0.95)
        self.cue("Un péndulo oscila")
        self.play(FadeIn(eq), Create(ax), FadeIn(lf), run_time=0.9)
        self.cue("Si no hay amortiguamiento")
        o0 = curva(ax, _X0[0][:250], _X0[1][:250], CYAN)
        self.play(Create(o0), run_time=1.2)
        self.cue("si hay fricción")
        o1 = curva(ax, _X1[0], _X1[1], AMBER)
        ley = VGroup(tex("c=0", 0.5, CYAN), tex("c=0.25", 0.5, AMBER)).arrange(DOWN, buff=0.1).next_to(ax, DOWN, buff=0.15)
        self.play(Create(o1), FadeIn(ley), run_time=1.8)
        g = Axes(x_range=[0, 40, 10], y_range=[0, 0.5, 0.1], x_length=5.6, y_length=3.0, axis_config={"color": GRID, "include_numbers": True, "font_size": 11}).move_to(RIGHT * 3.0 + DOWN * 0.4)
        lg = VGroup(tex("t", 0.45, MUTED).next_to(g.x_axis.get_end(), DOWN, buff=0.1), txt("energía", 14, MUTED).next_to(g.y_axis.get_end(), UP, buff=0.08))
        self.cue("La energía permite responder otra pregunta")
        h0 = g.plot(lambda t: Hp(1, 0), x_range=[0, 40], color=CYAN, stroke_width=3)
        h1 = curva(g, _t1, Hp(*_X1), AMBER, 3)
        self.play(Create(g), FadeIn(lg), run_time=0.7)
        self.play(Create(h0), Create(h1), run_time=1.6)
        self.cue("Esa función puede convertirse")
        m = txt("herramienta para demostrar estabilidad\nsin solución explícita", 15, MINT).next_to(g, UP, buff=0.4)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()


class E02Derivada(Narrada):
    episodio, numero = "V026", 2

    def construct(self):
        self.add(titulo("La derivada de la energía muestra el mecanismo"))
        self.cue("Para el péndulo amortiguado")
        h = tex(r"H(\theta,\omega)=\tfrac12\omega^2+1-\cos\theta", 0.8).move_to(UP * 2.0)
        self.play(Write(h), run_time=1.0)
        self.cue("Al derivarla y sustituir")
        p1 = tex(r"\dot H=\omega\,\omega'+\sin\theta\,\theta'", 0.7).next_to(h, DOWN, buff=0.45)
        t1, t2, t3 = tex(r"=-\omega\sin\theta", 0.7), tex(r"-c\,\omega^2", 0.7), tex(r"+\omega\sin\theta", 0.7)
        p2 = VGroup(t1, t2, t3).arrange(RIGHT, buff=0.12).next_to(p1, DOWN, buff=0.25)
        p3 = tex(r"=-c\,\omega^2\le0", 0.85, AMBER).next_to(p2, DOWN, buff=0.3)
        self.play(FadeIn(p1), run_time=0.7)
        self.play(FadeIn(p2), run_time=0.8)
        tach = VGroup(*[Line(t[0][1:].get_corner(DL), t[0][1:].get_corner(UR), color=RED) for t in (t1, t3)])
        self.play(Create(tach), run_time=0.6)
        self.play(Write(p3), run_time=0.8)
        self.cue("Si ce es cero, se conserva")
        casos = VGroup(tex(r"c=0:\ \dot H=0\ \ (\text{se conserva})", 0.6, CYAN), tex(r"c>0:\ \dot H\le0\ \ (=0\ \text{solo si}\ \omega=0)", 0.6, AMBER)).arrange(DOWN, buff=0.2).next_to(p3, DOWN, buff=0.45)
        self.play(FadeIn(casos), run_time=0.9)
        self.cierre()


class E03Lyapunov(Narrada):
    episodio, numero = "V026", 3

    def construct(self):
        self.add(titulo("Una función de Lyapunov no necesita ser la energía física"))
        self.cue("La idea se generaliza")
        cond = VGroup(tex(r"V(0)=0", 0.65), tex(r"V(X)>0\ \ \text{para}\ X\neq0\ \text{cerca de }0", 0.65), tex(r"\dot V(X)\le0\ \Rightarrow\ \text{estable}", 0.65, CYAN),
                      tex(r"\dot V(X)<0,\ X\neq0\ \Rightarrow\ \text{asintóticamente estable (local)}", 0.6, MINT)).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(RIGHT * 2.3 + UP * 0.4)
        self.play(LaggedStart(*[FadeIn(c) for c in cond[:2]], lag_ratio=0.4), run_time=1.0)
        ax = fase(ancho=3.8, alto=3.8, nums=False).move_to(LEFT * 4.2 + DOWN * 0.2)
        nivel = VGroup(*[Circle(radius=r * ax.x_axis.get_unit_size(), color=FAINT, stroke_width=2).move_to(ax.c2p(0, 0)) for r in (0.3, 0.6, 0.9, 1.2)])
        self.play(Create(ax), LaggedStart(*[Create(n) for n in nivel], lag_ratio=0.15), run_time=1.0)
        self.cue("no aumenta a lo largo de las soluciones")
        self.play(FadeIn(cond[2]), run_time=0.6)
        s = solve_ivp(lambda t, X: [X[1], -X[0] - 0.6 * X[1]], (0, 14), [1.15, 0.2], dense_output=True, rtol=1e-9)
        ts = np.linspace(0, 14, 400)
        tr = curva(ax, *s.sol(ts), AMBER)
        self.play(Create(tr), run_time=1.6)
        self.cue("Si su derivada es estrictamente negativa")
        self.play(FadeIn(cond[3]), run_time=0.7)
        self.cue("Si solo es no positiva")
        adv = VGroup(tex(r"\text{solo }\dot V\le0:\ V\ \text{no crece, pero}", 0.55, RED), tex(r"\text{el estado podría moverse donde }\dot V=0", 0.55, RED)).arrange(DOWN, buff=0.1).next_to(cond, DOWN, buff=0.45)
        self.play(FadeIn(adv), run_time=0.7)
        self.cierre()


class E04LaSalle(Narrada):
    episodio, numero = "V026", 4

    def construct(self):
        self.add(titulo("LaSalle examina el conjunto donde la energía deja de bajar"))
        ax = fase(ancho=4.6, alto=4.6).move_to(LEFT * 3.5 + DOWN * 0.4)
        lf = VGroup(tex("x", 0.5, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.08), tex("v", 0.5, MUTED).next_to(ax.y_axis.get_end(), UP, buff=0.08))
        self.add(ax, lf)
        self.cue("El principio de invariancia de LaSalle")
        f = VGroup(tex(r"x'=v,\ \ v'=-x-c\,v", 0.6), tex(r"V=\tfrac12(x^2+v^2),\ \ \dot V=-c\,v^2", 0.6, AMBER)).arrange(DOWN, buff=0.2).move_to(RIGHT * 3.3 + UP * 2.0)
        self.play(FadeIn(f), run_time=0.8)
        self.cue("Se identifica el conjunto")
        eje = Line(ax.c2p(-1.3, 0), ax.c2p(1.3, 0), color=RED, stroke_width=6)
        le = tex(r"\{\dot V=0\}=\{v=0\}", 0.6, RED).next_to(f, DOWN, buff=0.4)
        self.play(Create(eje), FadeIn(le), run_time=0.9)
        self.cue("En el oscilador lineal amortiguado")
        s = solve_ivp(lambda t, X: [X[1], -X[0] - 0.4 * X[1]], (0, 18), [1.1, 0.0], dense_output=True, rtol=1e-9)
        ts = np.linspace(0, 18, 500)
        tr = curva(ax, *s.sol(ts), AMBER)
        self.play(Create(tr), run_time=2.0)
        self.cue("Pero si la posición no es cero")
        p = Dot(ax.c2p(0.8, 0), color=MINT, radius=0.08)
        fl = Arrow(ax.c2p(0.8, 0), ax.c2p(0.8, -0.6), color=MINT, buff=0, stroke_width=4)
        lp = tex(r"x\neq0,\ v=0\ \Rightarrow\ v'=-x\neq0", 0.55, MINT).next_to(le, DOWN, buff=0.35)
        self.play(FadeIn(p), GrowArrow(fl), FadeIn(lp), run_time=0.9)
        self.cue("El único conjunto invariante")
        o = Dot(ax.c2p(0, 0), color=AMBER, radius=0.1)
        lo = txt("mayor conjunto invariante: solo (0, 0)", 15, AMBER).next_to(lp, DOWN, buff=0.35)
        self.play(FadeIn(o, scale=1.8), FadeIn(lo), run_time=0.8)
        self.cue("Esa es la pieza que faltaba")
        self.play(Circumscribe(lo, color=AMBER), run_time=1.0)
        self.cierre()


class E05Simplectico(Narrada):
    episodio, numero = "V026", 5

    def construct(self):
        self.add(titulo("Conservar energía no es lo mismo que calcularla sin error"))
        self.cue("En un sistema conservativo")
        eq = tex(r"x'=v,\ v'=-x,\quad E=\tfrac12(x^2+v^2),\ E_0=0.5", 0.6).to_edge(UP, buff=0.95)
        self.play(FadeIn(eq), run_time=0.7)
        ax = Axes(x_range=[0, 1000, 200], y_range=[-0.2, 0.05, 0.05], x_length=8.2, y_length=3.8,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 12},
                  x_axis_config={"decimal_number_config": {"num_decimal_places": 0}},
                  y_axis_config={"decimal_number_config": {"num_decimal_places": 2}}).move_to(LEFT * 1.6 + DOWN * 0.6)
        lx = VGroup(tex("t", 0.45, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex(r"E-E_0", 0.5, MUTED).next_to(ax.y_axis.get_end(), UP, buff=0.08))
        self.play(Create(ax), FadeIn(lx), run_time=0.8)
        ts = np.arange(len(ER)) * 0.5
        self.cue("Un integrador numérico genérico")
        cr = VMobject(color=RED, stroke_width=3).set_points_as_corners([ax.c2p(t, e) for t, e in zip(ts[::4], ER[::4])])
        self.play(Create(cr), run_time=1.6)
        lr = tex(r"\text{RK4},\ h=0.5:\ E-E_0\approx-0.17", 0.55, RED).next_to(ax, RIGHT, buff=0.2).shift(DOWN * 1.0)
        self.cue("la energía de erre ka cuatro cae")
        self.play(FadeIn(lr), run_time=0.6)
        self.cue("Störmer-Verlet es un método simpléctico")
        cv = VMobject(color=MINT, stroke_width=1.5).set_points_as_corners([ax.c2p(t, e) for t, e in zip(ts[::2], EV[::2])])
        self.play(Create(cv), run_time=1.6)
        lv = tex(r"\text{Verlet}:\ |E-E_0|\le0.031\approx h^2/8", 0.55, MINT).next_to(lr, UP, buff=1.0)
        self.play(FadeIn(lv), run_time=0.6)
        self.cue("Con pasos pequeños y horizontes cortos")
        cmp = tex(r"h=0.1,\ T=200:\ \ \text{RK4}\ 1.4\times10^{-5}\quad\text{Verlet}\ 1.25\times10^{-3}", 0.55, MUTED).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(cmp), run_time=0.7)
        self.cierre()


class E06Transcritica(Narrada):
    episodio, numero = "V026", 6

    def construct(self):
        self.add(titulo("Dos equilibrios se cruzan y cambian su estabilidad"))
        ax = Axes(x_range=[-1, 1, 0.5], y_range=[-1, 1, 0.5], x_length=5.0, y_length=4.2, axis_config={"color": GRID, "include_numbers": True, "font_size": 12}).move_to(LEFT * 3.0 + DOWN * 0.5)
        lx = VGroup(tex("r", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("x^*", 0.5, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        self.cue("Una bifurcación transcrítica ocurre")
        self.play(Create(ax), FadeIn(lx), run_time=0.8)
        self.cue("usemos el modelo escalar")
        eq = VGroup(tex(r"x'=rx-x^2=x(r-x)", 0.7), tex(r"x^*=0,\ \ x^*=r", 0.65, AMBER), tex(r"f'(0)=r,\ \ f'(r)=-r", 0.6)).arrange(DOWN, buff=0.2).move_to(RIGHT * 3.6 + UP * 1.6)
        self.play(FadeIn(eq[0]), run_time=0.6)
        self.cue("Sus equilibrios son cero y erre")
        s0a = Line(ax.c2p(-1, 0), ax.c2p(0, 0), color=MINT, stroke_width=5)
        s0b = DashedLine(ax.c2p(0, 0), ax.c2p(1, 0), color=RED, stroke_width=4)
        sra = DashedLine(ax.c2p(-1, -1), ax.c2p(0, 0), color=RED, stroke_width=4)
        srb = Line(ax.c2p(0, 0), ax.c2p(1, 1), color=MINT, stroke_width=5)
        self.play(FadeIn(eq[1:]), Create(VGroup(s0a, s0b, sra, srb)), run_time=1.4)
        ley = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.5, color=MINT, stroke_width=5), txt("estable", 14, MINT)).arrange(RIGHT, buff=0.15),
                     VGroup(DashedLine(ORIGIN, RIGHT * 0.5, color=RED), txt("inestable", 14, RED)).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(eq, DOWN, buff=0.4)
        self.play(FadeIn(ley), run_time=0.5)
        self.cue("Si erre es negativo")
        def linea_fase(r, pos):
            nl = NumberLine(x_range=[-1, 1, 0.5], length=3.0, color=GRID).move_to(pos)
            eqs = sorted({0.0, r})
            fl = VGroup()
            pts = [-1] + eqs + [1]
            for a, b in zip(pts[:-1], pts[1:]):
                m = (a + b) / 2
                d = 1 if r * m - m * m > 0 else -1
                fl.add(Arrow(nl.n2p(m - 0.12 * d), nl.n2p(m + 0.12 * d), buff=0, color=MUTED, stroke_width=3, max_tip_length_to_length_ratio=0.5))
            dots = VGroup(*[Dot(nl.n2p(e), radius=0.08, color=MINT if (r - 2 * e) < 0 else RED) for e in eqs])
            return VGroup(nl, fl, dots, tex(rf"r={r:g}", 0.5).next_to(nl, LEFT, buff=0.2))
        l1 = linea_fase(-0.5, RIGHT * 3.9 + DOWN * 1.2)
        self.play(FadeIn(l1), run_time=0.8)
        self.cue("si erre es positivo")
        l2 = linea_fase(0.5, RIGHT * 3.9 + DOWN * 2.2)
        self.play(FadeIn(l2), run_time=0.8)
        self.cierre()


class E07Critico(Narrada):
    episodio, numero = "V026", 7

    def construct(self):
        self.add(titulo("En el valor crítico la linealización no decide"))
        self.cue("En erre igual a cero")
        eq = VGroup(tex(r"r=0:\ x'=-x^2", 0.8), tex(r"f'(0)=0\ \ (\text{no hiperbólico})", 0.65, AMBER)).arrange(DOWN, buff=0.25).move_to(UP * 1.8)
        self.play(FadeIn(eq[0]), run_time=0.7)
        self.cue("La derivada del campo en el equilibrio")
        self.play(FadeIn(eq[1]), run_time=0.7)
        nl = NumberLine(x_range=[-2, 2, 1], length=8, color=GRID, include_numbers=True, font_size=18).move_to(DOWN * 0.3)
        self.play(Create(nl), run_time=0.6)
        self.cue("El equilibrio es no hiperbólico")
        fl = VGroup(*[Arrow(nl.n2p(m + 0.25), nl.n2p(m - 0.25), buff=0, color=MUTED, max_tip_length_to_length_ratio=0.3) for m in (-1.4, -0.6, 0.6, 1.4)])
        semi = VGroup(Dot(nl.n2p(0), radius=0.13, color=AMBER, fill_opacity=0), AnnularSector(inner_radius=0, outer_radius=0.13, angle=PI, start_angle=-PI / 2, color=AMBER).move_arc_center_to(nl.n2p(0)))
        self.play(LaggedStart(*[GrowArrow(f) for f in fl], lag_ratio=0.2), FadeIn(semi), run_time=1.2)
        la = VGroup(txt("atrae desde x > 0", 15, MINT).next_to(nl.n2p(1), UP, buff=0.45), txt("repele desde x < 0", 15, RED).next_to(nl.n2p(-1), UP, buff=0.45))
        self.play(FadeIn(la), run_time=0.6)
        ls = txt("semiestable en la recta real", 16, AMBER).next_to(nl, DOWN, buff=0.6)
        self.play(FadeIn(ls), run_time=0.5)
        self.cue("Si equis representa una población")
        dom = VGroup(Rectangle(width=4, height=0.5, color=MINT, fill_opacity=0.12, stroke_width=0).move_to(nl.n2p(1)), txt("dominio físico: x ≥ 0", 15, MINT).next_to(ls, DOWN, buff=0.3))
        self.play(FadeIn(dom), run_time=0.7)
        self.cierre()


class E08Certificar(Narrada):
    episodio, numero = "V026", 8

    def construct(self):
        self.add(titulo("Lyapunov certifica una rama; la Entrega muestra otra bifurcación"))
        self.cue("Para erre positivo")
        v = VGroup(tex(r"V=\tfrac12(x-r)^2", 0.7), tex(r"\dot V=(x-r)\,x(r-x)=-x\,(x-r)^2", 0.65, AMBER),
                   tex(r"<0\ \ \text{para}\ x>0,\ x\neq r", 0.6, MINT)).arrange(DOWN, buff=0.2).move_to(LEFT * 3.4 + UP * 1.4)
        self.play(FadeIn(v[0]), run_time=0.6)
        self.cue("Al derivarla sobre las trayectorias")
        self.play(FadeIn(v[1]), run_time=0.8)
        self.cue("Para todo equis positivo")
        self.play(FadeIn(v[2]), run_time=0.6)
        conc = txt("toda población positiva converge a r", 15, MINT).next_to(v, DOWN, buff=0.3)
        self.play(FadeIn(conc), run_time=0.5)
        self.cue("En la Entrega seis y en el simulador")
        ax = Axes(x_range=[-1, 1, 0.5], y_range=[-1.1, 1.1, 0.5], x_length=4.0, y_length=3.0, axis_config={"color": GRID, "include_numbers": True, "font_size": 11}).move_to(RIGHT * 3.6 + UP * 0.6)
        lx = VGroup(tex(r"\mu", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), tex("x^*", 0.5, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.12))
        tp = tex(r"x'=\mu x-x^3", 0.6).next_to(ax, UP, buff=0.3)
        ramas = VGroup(Line(ax.c2p(-1, 0), ax.c2p(0, 0), color=MINT, stroke_width=5), DashedLine(ax.c2p(0, 0), ax.c2p(1, 0), color=RED),
                       ax.plot(lambda m: np.sqrt(m), x_range=[0, 1], color=MINT, stroke_width=5), ax.plot(lambda m: -np.sqrt(m), x_range=[0, 1], color=MINT, stroke_width=5))
        self.play(Create(ax), FadeIn(lx, tp), Create(ramas), run_time=1.6)
        self.cue("Su potencial tiene uno o dos mínimos")
        w1 = Axes(x_range=[-1.6, 1.6, 1], y_range=[-0.3, 1.2, 0.5], x_length=2.6, y_length=1.6, axis_config={"color": GRID}, tips=False).move_to(RIGHT * 2.2 + DOWN * 2.2)
        w2 = Axes(x_range=[-1.6, 1.6, 1], y_range=[-0.3, 1.2, 0.5], x_length=2.6, y_length=1.6, axis_config={"color": GRID}, tips=False).move_to(RIGHT * 5.2 + DOWN * 2.2)
        p1 = w1.plot(lambda x: x ** 4 / 4 + x ** 2 / 2, x_range=[-1.2, 1.2], color=CYAN)
        p2 = w2.plot(lambda x: x ** 4 / 4 - x ** 2 / 2, x_range=[-1.55, 1.55], color=AMBER)
        lw = VGroup(tex(r"\mu=-1", 0.45, CYAN).next_to(w1, UP, buff=0.05), tex(r"\mu=1", 0.45, AMBER).next_to(w2, UP, buff=0.05))
        wf = tex(r"W=\tfrac{x^4}4-\tfrac{\mu x^2}2,\ \ \dot W=-(\mu x-x^3)^2\le0", 0.5).next_to(VGroup(w1, w2), LEFT, buff=0.3)
        self.play(Create(w1), Create(w2), Create(p1), Create(p2), FadeIn(lw), run_time=1.2)
        self.play(FadeIn(wf), run_time=0.6)
        self.cue("Son dos bifurcaciones distintas")
        m = txt("transcrítica ≠ horquilla", 16, AMBER).to_edge(DOWN, buff=0.25).shift(LEFT * 3.4)
        self.play(FadeIn(m), run_time=0.5)
        self.cierre()


class E09Hipotesis(Narrada):
    episodio, numero = "V026", 9

    def construct(self):
        self.add(titulo("Estabilidad es una afirmación con hipótesis"))
        self.cue("Una gráfica puede sugerir estabilidad")
        filas = VGroup(*[VGroup(tarjeta(a, c, 3.6), txt(b, 15, MUTED)).arrange(RIGHT, buff=0.4) for a, b, c in (
            ("gráfica o simulación", "sugiere, pero no demuestra", CYAN), ("linealización", "clasifica equilibrios hiperbólicos", AMBER),
            ("función de Lyapunov", "demuestra, con sus hipótesis", MINT))]).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(UP * 0.9)
        self.play(LaggedStart(*[FadeIn(f) for f in filas], lag_ratio=0.35), run_time=1.6)
        self.cue("Pero cada herramienta tiene condiciones")
        cond = VGroup(tex(r"\dot V\le0\ \text{semidefinida}\ \to\ \text{LaSalle}", 0.55, RED), txt("no hiperbólico → términos no lineales", 15, RED),
                      txt("simulación finita → no es demostración", 15, RED)).arrange(DOWN, buff=0.15).next_to(filas, DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(c) for c in cond], lag_ratio=0.3), run_time=1.2)
        self.cue("En la Entrega seis compararás")
        m = txt("Entrega 6: evidencia computacional frente a argumentos de estabilidad", 15, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(m), run_time=0.6)
        self.cierre()
