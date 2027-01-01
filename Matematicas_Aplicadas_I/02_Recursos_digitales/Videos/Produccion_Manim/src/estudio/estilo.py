"""Paleta, tipografía y componentes visuales comunes de la serie.

Los valores reproducen la identidad de V000 y V001. Las representaciones
pedagógicas se construyen en cada episodio; aquí solo viven piezas de
composición que se repiten con el mismo significado.
"""

from __future__ import annotations

import os

from manim import (DOWN, LEFT, PI, UP, Arrow, Axes, Line, MathTex,
                   RoundedRectangle, Text, VGroup, WHITE)

BG = "#071321"
PANEL = "#102638"
CYAN = "#56D7E8"
AMBER = "#FFC95C"
MINT = "#68E0B4"
RED = "#FF7181"
VIOLET = "#B49CFF"
MUTED = "#9DB3C8"
GRID = "#58758D"
FAINT = "#28445B"

# En el equipo de producción se respeta la fuente por defecto del sistema;
# en la nube se fija Latin Modern para acercarse al aspecto de los finales.
FUENTE = os.environ.get("ESTUDIO_FUENTE") or None


def txt(s: str, size: int = 24, color=WHITE, **kw) -> Text:
    if FUENTE and "font" not in kw:
        kw["font"] = FUENTE
    return Text(s, font_size=size, color=color, **kw)


def tex(s: str, scale: float = 0.8, color=WHITE, **kw) -> MathTex:
    return MathTex(s, color=color, **kw).scale(scale)


def titulo(s: str, color=MUTED) -> Text:
    """Rótulo superior en versalitas, como en los finales de la serie."""
    t = txt(s.upper(), 21, color, weight="SEMIBOLD")
    if t.width > 13.2:
        t.scale_to_fit_width(13.2)
    return t.to_edge(UP, buff=0.32)


def nota(s: str, color=MUTED, size: int = 15) -> Text:
    """Aclaración breve de alcance (por ejemplo, datos sintéticos)."""
    return txt(s, size, color)


def ejes(x_range, y_range, x_length=7.4, y_length=3.5, numeros=False, **kw) -> Axes:
    cfg = {"color": GRID, "stroke_width": 2, "include_tip": True}
    if numeros:
        cfg.update({"include_numbers": True, "font_size": 18})
    cfg.update(kw.pop("axis_config", {}))
    return Axes(x_range=x_range, y_range=y_range, x_length=x_length,
                y_length=y_length, axis_config=cfg, tips=True, **kw)


def rotular_ejes(ax: Axes, x_label: str, y_label: str, size: int = 16) -> VGroup:
    xl = txt(x_label, size, MUTED).next_to(ax.x_axis, DOWN, buff=0.14)
    yl = txt(y_label, size, MUTED).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.12)
    return VGroup(xl, yl)


def panel(width: float, height: float, color=GRID) -> RoundedRectangle:
    return RoundedRectangle(width=width, height=height, corner_radius=0.14,
                            stroke_color=color, stroke_width=1.6,
                            fill_color=PANEL, fill_opacity=0.85)


def flecha(a, b, color=AMBER, **kw) -> Arrow:
    return Arrow(a, b, color=color, buff=0.08, stroke_width=3,
                 max_tip_length_to_length_ratio=0.18, **kw)


def guia(a, b, color=MUTED) -> Line:
    return Line(a, b, color=color, stroke_width=1.5).set_opacity(0.7)


def tarjeta(s: str, color=AMBER, size: int = 20) -> VGroup:
    """Rótulo dentro de un panel ajustado a su texto."""
    t = txt(s, size, color)
    fondo = panel(t.width + 0.6, t.height + 0.45, color)
    t.move_to(fondo)
    return VGroup(fondo, t)
