"""V017 — Las direcciones que una matriz prefiere. Nueve escenas.

Guion canónico: ``Guiones/V017_ESPECTRO_SVD`` (Matemáticas Aplicadas III).
Matriz A del Cuaderno 6, matriz M del Cuaderno 7 y tridiagonal T del Cuaderno 8; los valores se recalculan aquí.
"""

from __future__ import annotations

import numpy as np
from manim import *
from matplotlib import colormaps

from estudio.estilo import AMBER, BG, CYAN, FAINT, GRID, MINT, MUTED, PANEL, RED, VIOLET, nota, panel, tex, titulo, txt
from estudio.narrado import Narrada

# ---------------------------------------------------------------- datos verificados
A = np.array([[3, 1], [1, 2.0]])
LAM, VEC = np.linalg.eigh(A)
V1, V2 = VEC[:, 0] * np.sign(VEC[0, 0]), VEC[:, 1] * np.sign(VEC[0, 1])
assert np.allclose(LAM, [(5 - np.sqrt(5)) / 2, (5 + np.sqrt(5)) / 2])
assert np.allclose(V1, [0.526, -0.851], atol=1e-3) and np.allclose(V2, [0.851, 0.526], atol=1e-3)
X0 = np.array([1, 0.0])
C1, C2 = V1 @ X0, V2 @ X0
POT = [np.linalg.matrix_power(A, k) @ X0 for k in range(4)]
assert np.allclose(POT[1:], [[3, 1], [10, 5], [35, 20]])
ANG_V2 = np.degrees(np.arctan2(V2[1], V2[0]))
assert abs(ANG_V2 - 31.72) < 0.01

S = np.array([[1.3, 0.5], [-0.2, 0.8]])
US, SS, VTS = np.linalg.svd(S)
EVS = np.linalg.eigvals(S)
assert np.allclose(SS, [1.398, 0.815], atol=1e-3) and abs(EVS[0].imag) > 0.19
assert np.allclose(np.linalg.svd(np.array([[1, 1], [1, 0], [1, -1.0]]), compute_uv=False), [np.sqrt(3), np.sqrt(2)])


def matriz_M():
    rng = np.random.default_rng(21)
    M = np.outer(np.sin(np.linspace(0, 2 * np.pi, 36)), np.cos(np.linspace(0, 2 * np.pi, 28)))
    M += 0.45 * np.outer(np.cos(np.linspace(0, 4 * np.pi, 36)), np.sin(np.linspace(0, 3 * np.pi, 28)))
    M += 0.04 * rng.normal(size=M.shape)
    return M


M = matriz_M()
UM, SM, VTM = np.linalg.svd(M, full_matrices=False)
RANGOS = {k: UM[:, :k] * SM[:k] @ VTM[:k] for k in (1, 2, 3)}
ERR = {k: np.linalg.norm(M - Mk) / np.linalg.norm(M) for k, Mk in RANGOS.items()}
ENE = {k: (SM[:k] ** 2).sum() / (SM ** 2).sum() for k in RANGOS}
assert np.allclose(SM[:3], [16.82, 4.58, 0.40], atol=0.01)
assert np.allclose([ERR[1], ERR[2], ERR[3]], [0.270, 0.066, 0.062], atol=1e-3)

R = np.array([[5, 4, 1, np.nan], [5, 5, np.nan, 1], [np.nan, 1, 5, 4]])
RC = np.nan_to_num(R - np.nanmean(R, axis=1)[:, None])
assert np.allclose(np.linalg.svd(RC, compute_uv=False), [4.28, 2.60, 1.70], atol=0.01)

T = np.array([[4, 1, 0], [1, 3, 1], [0, 1, 2.0]])
ET = np.linalg.eigvalsh(T)
assert np.allclose(ET, [3 - np.sqrt(3), 3, 3 + np.sqrt(3)])


def potencias(n=50):
    x = np.ones(3) / np.sqrt(3)
    fila = []
    for k in range(1, n + 1):
        x = T @ x
        x /= np.linalg.norm(x)
        fila.append(x @ T @ x)
    return fila


RHO = potencias()
assert np.allclose([RHO[0], RHO[1], RHO[4], RHO[9]], [4.6271, 4.6941, 4.7296, 4.7320], atol=1e-4)

MU = 2.2
FACT = 1 / np.abs(ET - MU)
assert np.allclose(FACT, [1.073, 1.25, 0.395], atol=1e-3)


def qr_pasos(n):
    Ak = T.copy()
    for _ in range(n):
        Q, Rr = np.linalg.qr(Ak)
        Ak = Rr @ Q
    return Ak


A12 = qr_pasos(12)
assert np.allclose(np.diag(A12), [4.732034, 3.000016, 1.267949], atol=1e-6)


def plano(unidad=0.75, rango=4):
    return NumberPlane(x_range=[-rango, rango, 1], y_range=[-rango + 1, rango - 1, 1],
                       x_length=2 * rango * unidad, y_length=2 * (rango - 1) * unidad,
                       background_line_style={"stroke_color": GRID, "stroke_width": 1, "stroke_opacity": 0.45},
                       axis_config={"stroke_color": GRID, "stroke_width": 1.5})


def curva(pl, M2, color=CYAN, ancho=3):
    return ParametricFunction(lambda t: pl.c2p(*(M2 @ [np.cos(t), np.sin(t)])), t_range=[0, TAU], color=color, stroke_width=ancho)


def flecha_pl(pl, v, color, ancho=4):
    return Arrow(pl.c2p(0, 0), pl.c2p(*v), buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12)


def mapa(Z, alto=2.2, vmax=None):
    vmax = vmax or np.abs(M).max()
    rgba = colormaps["RdBu_r"]((np.clip(Z / vmax, -1, 1) + 1) / 2)
    img = ImageMobject((rgba[:, :, :3] * 255).astype(np.uint8))
    img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
    img.height = alto
    return img


# ---------------------------------------------------------------- escenas
class E01DireccionQueNoCambia(Narrada):
    episodio, numero = "V017", 1

    def construct(self):
        self.add(titulo("Una dirección que no cambia de rumbo"))
        pl = plano().shift(LEFT * 2.2 + DOWN * 0.3)
        circ = curva(pl, np.eye(2), MUTED)
        angs = np.linspace(0, TAU, 12, endpoint=False)
        flechas = VGroup(*[flecha_pl(pl, [np.cos(a), np.sin(a)], FAINT, 3) for a in angs])
        self.cue("Dibuja un círculo y aplica una transformación lineal")
        self.play(Create(pl), Create(circ), FadeIn(flechas), run_time=1.6)
        am = tex(r"A=\begin{pmatrix}3&1\\1&2\end{pmatrix}", 0.8).move_to(RIGHT * 4.3 + UP * 2.0)
        self.play(FadeIn(am), run_time=0.6)
        self.cue("En general, cada vector cambia de longitud y dirección")
        elip = curva(pl, A, CYAN)
        nuevas = VGroup(*[flecha_pl(pl, A @ [np.cos(a), np.sin(a)], FAINT, 3) for a in angs])
        self.play(Transform(circ, elip), Transform(flechas, nuevas), run_time=2.0)
        self.cue("hay algunas direcciones especiales")
        ejes = VGroup(*[DashedLine(pl.c2p(*(-3.6 * v)), pl.c2p(*(3.6 * v)), color=c, stroke_width=2)
                        for v, c in ((V1, VIOLET), (V2, AMBER))])
        self.play(Create(ejes), run_time=1.0)
        e1, e2 = flecha_pl(pl, V1, VIOLET, 5), flecha_pl(pl, V2, AMBER, 5)
        self.play(GrowArrow(e1), GrowArrow(e2), run_time=0.8)
        self.play(Transform(e1, flecha_pl(pl, LAM[0] * V1, VIOLET, 5)), Transform(e2, flecha_pl(pl, LAM[1] * V2, AMBER, 5)), run_time=1.4)
        self.cue("Pueden crecer, encogerse o incluso invertir su sentido")
        lam = VGroup(tex(r"\lambda_1=\tfrac{5-\sqrt5}{2}\approx 1.382", 0.62, VIOLET),
                     tex(r"\lambda_2=\tfrac{5+\sqrt5}{2}\approx 3.618", 0.62, AMBER)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(am, DOWN, buff=0.5)
        self.play(FadeIn(lam), run_time=0.8)
        semi = txt("Semiejes de la elipse: 3.618 y 1.382", 17, CYAN).next_to(lam, DOWN, buff=0.45)
        self.play(FadeIn(semi), run_time=0.6)
        self.cue("En lugar de mirar todas las flechas")
        self.play(flechas.animate.set_opacity(0.15), run_time=0.8)
        sup = nota("A es simétrica y definida positiva: no toda matriz se ve así", size=15).next_to(semi, DOWN, buff=0.35)
        self.play(FadeIn(sup), run_time=0.6)
        self.cierre()


class E02Modos(Narrada):
    episodio, numero = "V017", 2

    def construct(self):
        self.add(titulo("Valores propios: modos que solo se escalan"))
        ec = tex(r"A\,v=\lambda\,v", 1.1).move_to(UP * 2.2 + LEFT * 3.6)
        self.cue("La condición matemática es que A por un vector uve")
        self.play(Write(ec), run_time=1.0)
        self.cue("aparecen dos direcciones ortogonales")
        vv = VGroup(tex(r"v_1\approx(0.526,\,-0.851),\ \ \lambda_1\approx1.382", 0.58, VIOLET),
                    tex(r"v_2\approx(0.851,\,0.526),\ \ \lambda_2\approx3.618", 0.58, AMBER)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(ec, DOWN, buff=0.45)
        self.play(FadeIn(vv), run_time=1.0)
        desc = tex(r"x_0=(1,0)=0.526\,v_1+0.851\,v_2", 0.6).next_to(vv, DOWN, buff=0.45, aligned_edge=LEFT)
        self.play(FadeIn(desc), run_time=0.8)
        pl = plano(0.62, 4).move_to(RIGHT * 3.2 + DOWN * 0.2)
        ejes = VGroup(*[DashedLine(pl.c2p(*(-4 * v)), pl.c2p(*(4 * v)), color=c, stroke_width=2) for v, c in ((V1, VIOLET), (V2, AMBER))])
        self.play(Create(pl), Create(ejes), run_time=1.0)
        self.cue("Si repetimos la transformación")
        cab = VGroup(tex("k", 0.55, MUTED), tex(r"0.526\cdot1.382^k", 0.55, VIOLET), tex(r"0.851\cdot3.618^k", 0.55, AMBER), tex(r"A^kx_0", 0.55, MUTED))
        filas = [cab]
        for k in range(4):
            filas.append(VGroup(tex(str(k), 0.55), tex(f"{C1 * LAM[0] ** k:.3f}", 0.55, VIOLET), tex(f"{C2 * LAM[1] ** k:.2f}", 0.55, AMBER),
                                tex(rf"({int(POT[k][0])},\,{int(POT[k][1])})", 0.55)))
        tabla = VGroup(*[m for f in filas for m in f]).arrange_in_grid(rows=5, cols=4, buff=(0.45, 0.22)).next_to(desc, DOWN, buff=0.45).align_to(desc, LEFT)
        self.play(FadeIn(VGroup(*filas[0])), run_time=0.5)
        dirs = VGroup()
        colores = [MUTED, CYAN, MINT, AMBER]
        for k in range(4):
            d = POT[k] / np.linalg.norm(POT[k]) * 3.2
            f = flecha_pl(pl, d, colores[k], 4)
            self.play(FadeIn(VGroup(*filas[k + 1])), GrowArrow(f), *[x.animate.set_opacity(0.35) for x in dirs], run_time=0.9)
            dirs.add(f)
        ang = txt("ángulos: 0°, 18.4°, 26.6°, 29.7° → eje de v₂ a 31.7°", 15, MUTED).next_to(pl, DOWN, buff=0.15)
        self.play(FadeIn(ang), run_time=0.6)
        self.cue("Aquí aparece la idea de modo")
        modo = txt("modo: una dirección que evoluciona con su propio factor", 18, AMBER).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(modo), run_time=0.6)
        self.cierre()


class E03Diagonalizar(Narrada):
    episodio, numero = "V017", 3

    def construct(self):
        self.add(titulo("Diagonalizar es cambiar a coordenadas que desacoplan"))
        pl = plano(0.6, 4).move_to(LEFT * 3.3 + DOWN * 0.4)
        self.add(pl)
        self.cue("podemos colocarlos como columnas")
        xm = tex(r"X=\begin{pmatrix}v_1 & v_2\end{pmatrix}\approx\begin{pmatrix}0.526&0.851\\-0.851&0.526\end{pmatrix}", 0.62).move_to(RIGHT * 3.2 + UP * 2.0)
        self.play(FadeIn(xm), run_time=0.8)
        nueva = NumberPlane(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=6 * 0.6, y_length=6 * 0.6,
                            background_line_style={"stroke_color": AMBER, "stroke_width": 1, "stroke_opacity": 0.5},
                            axis_config={"stroke_color": AMBER, "stroke_width": 1.5}).move_to(pl.c2p(0, 0))
        nueva.rotate(ANG_V2 * DEGREES, about_point=pl.c2p(0, 0))
        self.play(Create(nueva), pl.animate.set_opacity(0.25), run_time=1.6)
        self.cue("Eso es diagonalizar")
        diag = VGroup(tex(r"A=X\Lambda X^{-1}", 0.9, AMBER),
                      tex(r"\Lambda=\begin{pmatrix}1.382&0\\0&3.618\end{pmatrix}", 0.65)).arrange(DOWN, buff=0.3).next_to(xm, DOWN, buff=0.45)
        self.play(Write(diag[0]), run_time=0.8)
        self.play(FadeIn(diag[1]), run_time=0.6)
        self.cue("No hemos cambiado la transformación")
        self.play(Circumscribe(diag[1], color=AMBER), run_time=1.0)
        self.cue("Pero hay una advertencia")
        self.play(FadeOut(nueva), pl.animate.set_opacity(1), run_time=0.8)
        nm = tex(r"N=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad p(\lambda)=\lambda^2", 0.65, RED)
        caja = VGroup(panel(6.0, 2.1, RED), nm).arrange(ORIGIN)
        nm.move_to(caja[0]).shift(UP * 0.45)
        mult = tex(r"m_a(0)=2,\qquad m_g(0)=\dim\operatorname{span}\{(1,0)\}=1", 0.55).next_to(nm, DOWN, buff=0.3)
        caja.add(mult).move_to(RIGHT * 3.2 + DOWN * 1.9)
        self.play(FadeIn(caja), run_time=0.9)
        unica = flecha_pl(pl, [2.5, 0], RED, 5)
        e2 = flecha_pl(pl, [0, 2], MUTED, 4)
        self.play(GrowArrow(unica), GrowArrow(e2), run_time=0.8)
        self.cue("Su multiplicidad algebraica es dos")
        self.play(Transform(e2, flecha_pl(pl, [1, 0.001], MUTED, 4)), run_time=1.2)
        no = txt("N no puede diagonalizarse", 18, RED).next_to(pl, DOWN, buff=0.15)
        self.play(FadeIn(no), run_time=0.6)
        self.cierre()


class E04FormaCuadratica(Narrada):
    episodio, numero = "V017", 4

    def construct(self):
        self.add(titulo("Las formas cuadráticas también tienen ejes"))
        pl = plano(0.72, 3).move_to(LEFT * 3.3 + DOWN * 0.3)
        self.add(pl)
        self.cue("Una forma cuadrática asigna un número")
        q = tex(r"q(x,y)=x^{\mathsf T}Ax=3x^2+2xy+2y^2", 0.68).move_to(RIGHT * 3.4 + UP * 2.2)
        self.play(Write(q), run_time=1.2)
        niveles = VGroup()
        for c, col in zip((0.6, 1.5, 3, 4.5), (MINT, CYAN, VIOLET, MUTED)):
            Minv = VEC @ np.diag(np.sqrt(c / LAM)) @ VEC.T
            niveles.add(curva(pl, Minv, col, 2.5))
        self.play(LaggedStart(*[Create(n) for n in niveles], lag_ratio=0.2), run_time=1.6)
        cruz = tex(r"2xy", 0.7, RED).next_to(q, DOWN, buff=0.25).shift(RIGHT * 0.4)
        self.play(FadeIn(cruz), run_time=0.5)
        self.cue("El teorema espectral permite rotar")
        ejes = VGroup(*[DashedLine(pl.c2p(*(-2.3 * v)), pl.c2p(*(2.3 * v)), color=c, stroke_width=2) for v, c in ((V1, VIOLET), (V2, AMBER))])
        self.play(Create(ejes), run_time=0.9)
        canon = tex(r"q=3.618\,u^2+1.382\,v^2", 0.75, AMBER).next_to(q, DOWN, buff=0.5)
        self.play(FadeOut(cruz), Write(canon), run_time=1.1)
        sup = nota("A real y simétrica; u y v son coordenadas sobre los ejes propios", size=15).next_to(canon, DOWN, buff=0.25)
        self.play(FadeIn(sup), run_time=0.5)
        self.cue("En el círculo unitario, el valor mínimo")
        circ = curva(pl, np.eye(2), WHITE, 2)
        self.play(Create(circ), run_time=0.8)
        th = ValueTracker(0.0)
        punto = always_redraw(lambda: Dot(pl.c2p(np.cos(th.get_value()), np.sin(th.get_value())), color=AMBER, radius=0.08))
        valor = always_redraw(lambda: VGroup(tex(r"q(\cos\theta,\sin\theta)=", 0.6),
                                             DecimalNumber(np.array([np.cos(th.get_value()), np.sin(th.get_value())]) @ A @
                                                           np.array([np.cos(th.get_value()), np.sin(th.get_value())]),
                                                           num_decimal_places=3, color=AMBER).scale(0.7)).arrange(RIGHT, buff=0.15).next_to(sup, DOWN, buff=0.5))
        self.add(punto, valor)
        a1 = np.arctan2(V1[1], V1[0])
        a2 = np.radians(ANG_V2)
        self.play(th.animate.set_value(a2), run_time=1.6)
        mx = tex(r"\max=\lambda_2\approx3.618\ \text{en } v_2", 0.6, AMBER).next_to(valor, DOWN, buff=0.35)
        self.play(FadeIn(mx), run_time=0.5)
        self.play(th.animate.set_value(a1 + TAU), run_time=2.0)
        mn = tex(r"\min=\lambda_1\approx1.382\ \text{en } v_1", 0.6, VIOLET).next_to(mx, DOWN, buff=0.25)
        self.play(FadeIn(mn), run_time=0.5)
        self.cierre()


class E05SVD(Narrada):
    episodio, numero = "V017", 5

    def construct(self):
        self.add(titulo("Cuando entrada y salida no tienen la misma dimensión"))
        self.cue("Los valores propios necesitan una matriz cuadrada")
        ej = VGroup(txt("imagen: matriz de píxeles", 17, MUTED), txt("tabla: más filas que columnas", 17, MUTED),
                    txt("mediciones: salidas ≠ parámetros", 17, MUTED)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(UP * 0.8)
        self.play(LaggedStart(*[FadeIn(e) for e in ej], lag_ratio=0.3), run_time=1.5)
        self.cue("Para esas matrices generales tenemos")
        svd = tex(r"A=U\,\Sigma\,V^{\mathsf T}", 1.0, AMBER).next_to(ej, DOWN, buff=0.5)
        self.play(Write(svd), run_time=1.0)
        self.cue("V organiza las direcciones de entrada")
        self.play(FadeOut(ej), svd.animate.move_to(UP * 2.35).scale(0.8), run_time=0.8)
        pe = plano(0.55, 3).move_to(LEFT * 3.4 + DOWN * 0.5)
        ps = plano(0.55, 3).move_to(RIGHT * 2.0 + DOWN * 0.5)
        te, ts = txt("entrada", 16, MUTED).next_to(pe, UP, buff=0.1), txt("salida", 16, MUTED).next_to(ps, UP, buff=0.1)
        sm = tex(r"S=\begin{pmatrix}1.3&0.5\\-0.2&0.8\end{pmatrix}", 0.6).move_to(RIGHT * 5.5 + UP * 1.4)
        self.play(FadeIn(pe, ps, te, ts, sm), run_time=0.6)
        circ = curva(pe, np.eye(2), MUTED)
        v1 = flecha_pl(pe, VTS[0], CYAN)
        v2 = flecha_pl(pe, VTS[1], VIOLET)
        self.play(Create(circ), GrowArrow(v1), GrowArrow(v2), run_time=0.7)
        flecha = Arrow(pe.get_right(), ps.get_left(), color=MUTED, buff=0.1, stroke_width=2)
        self.play(GrowArrow(flecha), run_time=0.3)
        self.cue("Sigma indica cuánto se estira")
        elip = curva(ps, S, CYAN)
        u1 = flecha_pl(ps, SS[0] * US[:, 0], CYAN)
        u2 = flecha_pl(ps, SS[1] * US[:, 1], VIOLET)
        self.play(TransformFromCopy(circ, elip), TransformFromCopy(v1, u1), TransformFromCopy(v2, u2), run_time=1.6)
        sig = VGroup(tex(r"\sigma_1\approx1.398", 0.6, CYAN), tex(r"\sigma_2\approx0.815", 0.6, VIOLET)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(sm, DOWN, buff=0.4)
        self.play(FadeIn(sig), run_time=0.6)
        ev = VGroup(tex(r"\lambda=1.05\pm0.194\,i", 0.55, RED), txt("sin direcciones propias reales", 14, RED)).arrange(DOWN, buff=0.1).next_to(sig, DOWN, buff=0.35)
        self.play(FadeIn(ev), run_time=0.6)
        self.cue("La imagen geométrica es un círculo")
        rect = tex(r"\begin{pmatrix}1&1\\1&0\\1&-1\end{pmatrix}:\ \mathbb R^2\to\mathbb R^3,\quad \sigma=\sqrt3,\ \sqrt2", 0.6)
        tarjeta = VGroup(panel(rect.width + 0.6, 1.2, AMBER), rect)
        rect.move_to(tarjeta[0])
        txt_r = txt("el círculo de R² va a una elipse plana dentro de R³", 15, MUTED)
        VGroup(tarjeta, txt_r).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(tarjeta), FadeIn(txt_r), run_time=0.9)
        self.cierre()


class E06BajoRango(Narrada):
    episodio, numero = "V017", 6

    def construct(self):
        self.add(titulo("Comprimir sin conservar todos los detalles"))
        orig = mapa(M)
        cab = txt("M (36 × 28)", 16, MUTED)
        col0 = Group(cab, orig).arrange(DOWN, buff=0.12).move_to(LEFT * 5.0 + UP * 0.9)
        self.cue("La SVD también permite aproximar")
        self.play(FadeIn(col0), run_time=1.0)
        sint = nota("Datos sintéticos del Cuaderno 7:\ndos patrones de rango 1 más ruido", size=13).next_to(col0, DOWN, buff=0.15)
        self.play(FadeIn(sint), run_time=0.5)
        sig = tex(r"\sigma\approx16.82,\ 4.58,\ 0.40,\ \ldots", 0.6).next_to(sint, DOWN, buff=0.3)
        self.play(FadeIn(sig), run_time=0.6)
        self.cue("Al conservar solo las componentes más importantes")
        cols = Group()
        for j, k in enumerate((1, 2, 3)):
            img = mapa(RANGOS[k])
            et = VGroup(tex(f"k={k}", 0.55, AMBER), tex(rf"\text{{error}}={ERR[k]:.3f}", 0.48),
                        tex(rf"\text{{energía}}={100 * ENE[k]:.2f}\,\%", 0.48, MUTED)).arrange(DOWN, buff=0.08)
            cols.add(Group(img, et).arrange(DOWN, buff=0.15))
        cols.arrange(RIGHT, buff=0.35).move_to(RIGHT * 1.6 + UP * 0.7)
        for c in cols:
            self.play(FadeIn(c), run_time=0.9)
        self.cue("No existe un número universal")
        formula = tex(r"M\approx U_k\Sigma_kV_k^{\mathsf T}", 0.7, AMBER).next_to(cols, DOWN, buff=0.3)
        self.play(FadeIn(formula), run_time=0.6)
        self.cue("La misma idea sirve para entender factores latentes")
        self.play(FadeOut(cols), FadeOut(formula), run_time=0.6)
        filas = [["5", "4", "1", r"\cdot"], ["5", "5", r"\cdot", "1"], [r"\cdot", "1", "5", "4"]]
        celdas = VGroup(*[tex(v, 0.65, RED if v == r"\cdot" else WHITE) for f in filas for v in f]).arrange_in_grid(rows=3, cols=4, buff=(0.45, 0.25))
        rm = VGroup(tex("R=", 0.7), celdas).arrange(RIGHT, buff=0.25).move_to(RIGHT * 1.4 + UP * 1.3)
        self.play(FadeIn(rm), run_time=0.8)
        medias = tex(r"\text{medias por fila: }3.33,\ 3.67,\ 3.33", 0.5, MUTED).next_to(rm, DOWN, buff=0.3)
        sr = tex(r"\sigma\approx4.28,\ 2.60,\ 1.70", 0.6, CYAN).next_to(medias, DOWN, buff=0.25)
        dec = txt("Faltantes → 0 tras centrar: decisión didáctica del cuaderno, no una regla", 15, RED).next_to(sr, DOWN, buff=0.3)
        self.play(FadeIn(medias), FadeIn(sr), run_time=0.8)
        self.play(FadeIn(dec), run_time=0.6)
        self.cue("Una aproximación matemática no debe confundirse")
        adv = txt("Aproximar no es recomendar ni explicar causas", 19, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(adv), run_time=0.6)
        self.cierre()


class E07Gershgorin(Narrada):
    episodio, numero = "V017", 7

    def construct(self):
        self.add(titulo("Localizar el espectro y aproximar la dirección dominante"))
        tm = tex(r"T=\begin{pmatrix}4&1&0\\1&3&1\\0&1&2\end{pmatrix}", 0.65).move_to(LEFT * 5.3 + UP * 1.8)
        self.add(tm)
        ax = Axes(x_range=[0, 6, 1], y_range=[-2.3, 2.3, 1], x_length=5.6, y_length=4.6,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 16}).move_to(RIGHT * 1.1 + DOWN * 0.5)
        et = VGroup(txt("Re", 14, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1), txt("Im", 14, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.1))
        self.cue("Los discos de Gershgorin permiten localizar")
        self.play(Create(ax), FadeIn(et), run_time=1.0)
        u = ax.x_axis.get_unit_size()
        discos = VGroup()
        for c, r, col in ((4, 1, CYAN), (3, 2, VIOLET), (2, 1, MINT)):
            discos.add(Circle(radius=r * u, color=col, fill_opacity=0.12, stroke_width=2).move_to(ax.c2p(c, 0)))
        self.play(LaggedStart(*[Create(d) for d in discos], lag_ratio=0.3), run_time=1.5)
        leyes = tex(r"|\lambda-t_{ii}|\le\sum_{j\ne i}|t_{ij}|", 0.6).next_to(tm, DOWN, buff=0.4)
        self.play(FadeIn(leyes), run_time=0.6)
        puntos = VGroup(*[Dot(ax.c2p(l, 0), color=AMBER, radius=0.07) for l in ET])
        lab = tex(r"3-\sqrt3,\ 3,\ 3+\sqrt3", 0.55, AMBER).next_to(leyes, DOWN, buff=0.3)
        self.play(FadeIn(puntos), FadeIn(lab), run_time=0.8)
        self.cue("El método de potencias busca una dirección dominante")
        self.play(VGroup(ax, et, discos, puntos).animate.set_opacity(0.3), run_time=0.6)
        self.remove(ax, et, discos, puntos)
        ax2 = Axes(x_range=[0, 20, 5], y_range=[-9, 0, 3], x_length=5.4, y_length=4.0,
                   axis_config={"color": GRID, "include_numbers": True, "font_size": 16}).move_to(RIGHT * 0.4 + DOWN * 0.7)
        ejey = tex(r"\log_{10}|\rho_k-\lambda_{\max}|", 0.45, MUTED).next_to(ax2, UP, buff=0.1).align_to(ax2, LEFT)
        ejex = tex("k", 0.5, MUTED).next_to(ax2.x_axis.get_end(), DOWN, buff=0.1)
        self.play(FadeIn(ax2, ejey, ejex), run_time=0.8)
        self.cue("el cociente de Rayleigh ofrece")
        rayleigh = tex(r"\rho_k=\dfrac{x_k^{\mathsf T}Tx_k}{x_k^{\mathsf T}x_k}", 0.6).next_to(lab, DOWN, buff=0.35)
        self.play(FadeIn(rayleigh), run_time=0.6)
        k = ValueTracker(1)
        cont = always_redraw(lambda: VGroup(tex(r"\rho=", 0.65), DecimalNumber(RHO[int(k.get_value()) - 1], num_decimal_places=4, color=AMBER).scale(0.75),
                                            tex(rf"\ (k={int(k.get_value())})", 0.55, MUTED)).arrange(RIGHT, buff=0.12).move_to(RIGHT * 5.0 + UP * 1.6))
        self.add(cont)
        pts = VGroup(*[Dot(ax2.c2p(i + 1, np.log10(abs(RHO[i] - ET[2]))), color=AMBER, radius=0.05) for i in range(20)])
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.15), k.animate.set_value(20), run_time=3.0, rate_func=linear)
        ref = VGroup(*[tex(s, 0.5) for s in (r"k=1:\ 4.6271", r"k=2:\ 4.6941", r"k=5:\ 4.7296", r"k=10:\ 4.7320", r"\lambda_{\max}=4.7321")]).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(cont, DOWN, buff=0.4)
        self.play(FadeIn(ref), run_time=0.8)
        self.cue("Para las matrices simétricas del ejemplo")
        rango = tex(r"\lambda_{\min}\le\rho_k\le\lambda_{\max}", 0.6, MINT).next_to(ref, DOWN, buff=0.35)
        self.play(FadeIn(rango), run_time=0.6)
        self.cierre()


class E08InversaQR(Narrada):
    episodio, numero = "V017", 8

    def construct(self):
        self.add(titulo("Iteración inversa y QR: cada método con sus condiciones"))
        self.cue("Si buscamos un valor propio cercano a un número mu")
        sis = tex(r"(T-\mu I)\,y=x_k,\quad x_{k+1}=\frac{y}{\|y\|},\quad \mu=2.2", 0.62).move_to(UP * 2.2 + LEFT * 2.3)
        self.play(Write(sis), run_time=1.2)
        ax = Axes(x_range=[0, 3.5, 1], y_range=[0, 1.5, 0.5], x_length=4.6, y_length=2.6,
                  axis_config={"color": GRID, "include_numbers": False}).move_to(LEFT * 3.6 + DOWN * 0.5)
        barras = VGroup()
        etq = VGroup()
        for i, (f, lam, col) in enumerate(zip(FACT, ET, (MINT, AMBER, CYAN))):
            b = Rectangle(width=0.7, height=f * ax.y_axis.get_unit_size(), color=col, fill_opacity=0.7).move_to(ax.c2p(i + 0.8, f / 2))
            barras.add(b)
            etq.add(VGroup(tex(rf"{f:.3f}", 0.5, col).next_to(b, UP, buff=0.08), tex(rf"\lambda={lam:.3f}".replace("3.000", "3"), 0.45, MUTED).next_to(ax.c2p(i + 0.8, 0), DOWN, buff=0.12)))
        tit_b = tex(r"\frac{1}{|\lambda_i-\mu|}", 0.6).next_to(ax, UP, buff=0.15)
        self.play(Create(ax), FadeIn(tit_b), run_time=0.8)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in barras], lag_ratio=0.2), FadeIn(etq), run_time=1.4)
        self.cue("Elegir mu cerca del valor buscado")
        lento = txt("1.073 / 1.25 ≈ 0.86: converge a λ = 3, pero despacio (161 pasos)", 15, MUTED).next_to(ax, DOWN, buff=0.55)
        self.play(FadeIn(lento), run_time=0.6)
        self.cue("No hace falta formar la inversa explícita")
        noinv = txt("se resuelve el sistema; nunca se calcula (T − μI)⁻¹", 15, RED).next_to(lento, DOWN, buff=0.15)
        self.play(FadeIn(noinv), run_time=0.6)
        self.cue("La iteración QR, por su parte")
        qr = tex(r"A_k=Q_kR_k,\qquad A_{k+1}=R_kQ_k", 0.62, AMBER).move_to(RIGHT * 3.6 + UP * 1.2)
        self.play(Write(qr), run_time=1.0)

        def mat(Ak, k):
            def celda(i, j):
                v = Ak[i, j]
                if i == j:
                    return f"{v:.6f}"
                if abs(v) < 1e-12:
                    return "0"
                m, e = f"{v:.1e}".split("e")
                return rf"{m}\times10^{{{int(e)}}}"
            cuerpo = r"\\".join("&".join(r"\scriptstyle " + celda(i, j) for j in range(3)) for i in range(3))
            return VGroup(tex(rf"A_{{{k}}}=", 0.55, MUTED), tex(r"\begin{pmatrix}" + cuerpo + r"\end{pmatrix}", 0.75)).arrange(RIGHT, buff=0.1)

        actual = mat(qr_pasos(1), 1).next_to(qr, DOWN, buff=0.4)
        self.play(FadeIn(actual), run_time=0.6)
        for k in (5, 12):
            nuevo = mat(qr_pasos(k), k).move_to(actual)
            self.play(Transform(actual, nuevo), run_time=1.0)
        dif = tex(r"\max|\text{diag}(A_{12})-\lambda|\approx1.6\times10^{-5}", 0.55, MINT).next_to(actual, DOWN, buff=0.3)
        self.play(FadeIn(dif), run_time=0.6)
        self.cue("para una matriz real general")
        schur = VGroup(panel(5.2, 0.8, VIOLET), txt("real general → forma de Schur real, con bloques 2 × 2", 15, VIOLET))
        schur[1].move_to(schur[0])
        schur.next_to(dif, DOWN, buff=0.3)
        self.play(FadeIn(schur), run_time=0.7)
        self.cue("Comprobamos el resultado con el residuo propio")
        res = tex(r"\|Av-\lambda v\|", 0.9, AMBER).to_edge(DOWN, buff=0.35)
        self.play(Write(res), run_time=0.8)
        self.cierre()


class E09Cierre(Narrada):
    episodio, numero = "V017", 9

    def construct(self):
        self.add(titulo("De la estructura a la aplicación"))
        self.cue("En la Entrega cinco")
        ent = txt("Entrega 5: diagonalización, valores singulares y bajo rango", 18, MUTED).move_to(UP * 2.3)
        self.play(FadeIn(ent), run_time=0.8)
        sig = np.geomspace(1, 0.01, 30)
        ax = Axes(x_range=[0, 31, 5], y_range=[-2.2, 0.3, 1], x_length=8.5, y_length=3.6,
                  axis_config={"color": GRID, "include_numbers": True, "font_size": 16}).move_to(DOWN * 0.3)
        ejy = tex(r"\log_{10}\sigma_i", 0.5, MUTED).next_to(ax, LEFT, buff=0.15)
        ejx = tex("i", 0.5, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.1)
        nota9 = nota("σ = geomspace(1, 0.01, 30), Cuaderno 9", size=14).next_to(ax, DOWN, buff=0.25)
        self.cue("En el siguiente bloque")
        self.play(Create(ax), FadeIn(ejy, ejx, nota9), run_time=1.0)
        pts = VGroup(*[Dot(ax.c2p(i + 1, np.log10(s)), color=AMBER, radius=0.06) for i, s in enumerate(sig)])
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.06), run_time=2.0)
        preg = txt("¿qué ocurre si queremos invertir una transformación que casi elimina direcciones?", 17, AMBER).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(preg), run_time=0.6)
        self.cue("Primero aprendimos a reconocer")
        self.play(*[p.animate.set_opacity(max(0.12, 1 - i / 24)) for i, p in enumerate(pts)], run_time=2.0)
        self.cierre()
