"""Sincroniza catálogos, tablas y matrices de videos con los encabezados de los guiones.

Cada guion canónico (``Matematicas_Aplicadas_*/02_Recursos_digitales/Videos/Guiones/V0NN_*/guion.md``)
declara título, unidad, resultado de aprendizaje, cuadernos, laboratorio, entregas y simuladores.
Este script propaga esos datos a:

- ``Videos/catalogo/index.html`` de cada curso (título y cuadernos de cada episodio);
- ``Videos/Guiones/README.md`` y ``Videos/README.md`` de cada curso;
- las tres matrices CSV de ``Documentacion_transversal``.

Uso, desde la raíz del repositorio: ``python Documentacion_transversal/scripts/sincronizar_videos_desde_guiones.py``.
"""

from __future__ import annotations

import csv
import html
import io
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CURSOS = ["I", "II", "III", "IV"]
ARCHIVOS = ["conceptos_visuales.md", "ficha.md", "fuentes_y_alcance.md", "guion.md", "storyboard.csv", "verificacion_y_modelo.md"]


def campo(texto: str, nombre: str) -> str:
    m = re.search(rf"^\*\*{nombre}:\*\*\s*(.*?)\s*$", texto, re.M)
    return m.group(1).strip() if m else ""


def guiones(curso: str) -> list[dict]:
    base = RAIZ / f"Matematicas_Aplicadas_{curso}" / "02_Recursos_digitales" / "Videos" / "Guiones"
    salida = []
    for carpeta in sorted(base.glob("V0*")):
        g = (carpeta / "guion.md").read_text(encoding="utf-8")
        titulo = re.match(r"# (V\d+) — (.+)", g)
        sims = ", ".join(re.findall(r"`([^`]+)`", campo(g, "Simuladores")))
        salida.append({
            "id": titulo.group(1), "titulo": titulo.group(2).strip(), "carpeta": carpeta,
            "unidad": campo(g, "Unidad"), "ra": campo(g, "Resultado de aprendizaje"),
            "curricular": campo(g, "ID curricular").strip("`"), "cuadernos": campo(g, "Cuadernos"),
            "laboratorio": campo(g, "Laboratorio"), "entregas": campo(g, "Entregas"), "simuladores": sims,
        })
    return salida


def numeros_cuaderno(texto: str) -> str:
    nums = sorted({int(n) for n in re.findall(r"Cuaderno (\d+)", texto)})
    if not nums:
        return ""
    if len(nums) == 1:
        return f"Cuaderno {nums[0]}"
    return "Cuadernos " + ", ".join(map(str, nums[:-1])) + f" y {nums[-1]}"


def lab_corto(texto: str) -> str:
    m = re.match(r"Laboratorio (\d)", texto)
    return f"Lab{m.group(1)}" if m else "No aplica"


def catalogo(curso: str, eps: list[dict]) -> None:
    p = RAIZ / f"Matematicas_Aplicadas_{curso}" / "02_Recursos_digitales" / "Videos" / "catalogo" / "index.html"
    s = p.read_text(encoding="utf-8")
    for e in eps:
        linea = html.escape(f"{e['id']} · {numeros_cuaderno(e['cuadernos'])}")
        s, n = re.subn(rf"<strong>[^<]*</strong><span class=\"cuaderno\">{e['id']} · [^<]*</span>",
                       f"<strong>{html.escape(e['titulo'])}</strong><span class=\"cuaderno\">{linea}</span>", s)
        assert n == 1, (curso, e["id"])
    p.write_text(s, encoding="utf-8")


def readmes(curso: str, eps: list[dict]) -> None:
    videos = RAIZ / f"Matematicas_Aplicadas_{curso}" / "02_Recursos_digitales" / "Videos"
    for destino in [videos / "Guiones" / "README.md",
                    RAIZ / f"Matematicas_Aplicadas_{curso}" / "Paquete_Docente" / "02_Recursos_digitales" / "Videos" / "Guiones" / "README.md"]:
        if not destino.exists():
            continue
        s = destino.read_text(encoding="utf-8")
        filas = ["| Código | Tema | Carpeta | Archivos de trabajo |", "|---|---|---|---|"]
        for e in eps:
            nombre = e["carpeta"].name
            archivos = ", ".join(f"`{a}`" for a in ARCHIVOS if (e["carpeta"] / a).exists())
            filas.append(f"| `{e['id']}` | {e['titulo']} | [`{nombre}/`]({nombre}/README.md) | {archivos} |")
        s = re.sub(r"\| Código \| Tema \| Carpeta \| Archivos de trabajo \|\n(\|.*\|\n)+", "\n".join(filas) + "\n", s)
        destino.write_text(s, encoding="utf-8")
    p = videos / "README.md"
    s = p.read_text(encoding="utf-8")
    viejas = {m.group(1): m.group(0) for m in re.finditer(r"^\| `(V\d+)` \|.*$", s, re.M)}
    for e in eps:
        if e["id"] not in viejas:
            continue
        celdas = [c.strip() for c in viejas[e["id"]].strip("|").split("|")]
        celdas[3] = e["titulo"]
        celdas[4] = lab_corto(e["laboratorio"])
        s = s.replace(viejas[e["id"]], "| " + " | ".join(celdas) + " |")
    p.write_text(s, encoding="utf-8")


def matrices(todos: dict[str, dict]) -> None:
    d = RAIZ / "Documentacion_transversal"

    def actualizar(nombre, mapa):
        p = d / nombre
        texto = p.read_text(encoding="utf-8-sig")
        filas = list(csv.DictReader(io.StringIO(texto)))
        campos = list(filas[0].keys())
        for f in filas:
            e = todos.get(f["production_id"])
            if e:
                for col, val in mapa(e).items():
                    if col in f:
                        f[col] = val
        out = io.StringIO()
        w = csv.DictWriter(out, fieldnames=campos, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
        p.write_text(out.getvalue(), encoding="utf-8")

    rel = lambda e, a: (e["carpeta"] / a).relative_to(RAIZ).as_posix()
    actualizar("MATRIZ_MAESTRA_VIDEOS.csv", lambda e: {
        "title": e["titulo"], "learning_outcome": e["ra"], "laboratory": e["laboratorio"], "notebooks": e["cuadernos"],
        "script_path": rel(e, "guion.md"), "storyboard_path": rel(e, "storyboard.csv")})
    actualizar("MATRIZ_TRAZABILIDAD_VIDEOS_LABORATORIOS.csv", lambda e: {
        "learning_outcome": e["ra"], "topic": e["titulo"], "notebooks": e["cuadernos"], "laboratory": e["laboratorio"],
        "assessment": e["entregas"], "simulator": e["simuladores"].replace(", ", "; ")})
    actualizar("MATRIZ_GENERAL_VIDEOS_SIMULADORES_LABORATORIOS.csv", lambda e: {
        "topic": e["titulo"], "laboratory": e["laboratorio"], "notebooks": e["cuadernos"],
        "simulators": e["simuladores"].replace(", ", "; "), "assessment": e["entregas"]})


def main() -> None:
    todos = {}
    for c in CURSOS:
        eps = guiones(c)
        catalogo(c, eps)
        readmes(c, eps)
        todos.update({e["id"]: e for e in eps})
    matrices(todos)
    print(f"{len(todos)} episodios sincronizados")


if __name__ == "__main__":
    main()
