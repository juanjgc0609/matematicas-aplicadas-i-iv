"""Organiza la evaluación por unidad y genera catálogos audiovisuales estáticos."""
from pathlib import Path
import csv
import html
import json
import re

ROOT = Path(__file__).resolve().parents[2]
COURSES = ("I", "II", "III", "IV")
SITE_BASE = "https://juanjgc0609.github.io/videos-matematicos-aplicadas"


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8", newline="\n")


def group_assignments(course):
    config = read(course / "myst.yml")
    units = {}
    unit = None
    for line in config.splitlines():
        match = re.match(r"    - title: Unidad (\d+)\. (.+)", line)
        if match:
            unit = int(match[1])
            units[unit] = (match[2], [])
        elif line.startswith("    - ") and not line.startswith("    - title: Unidad"):
            unit = None
        match = re.search(r"- file: (04_Evaluacion_de_resultados/(?:Entregas|Evaluaciones)/Entrega_\d+[^\s]+\.ipynb)", line)
        if match and unit is not None:
            path = course / match[1]
            cells = json.loads(read(path))["cells"]
            title = next(
                (line[2:].strip() for cell in cells if cell["cell_type"] == "markdown"
                 for line in "".join(cell["source"]).splitlines() if line.startswith("# ")),
                None,
            )
            if not title or not re.match(r"Entrega \d+\.", title):
                raise ValueError(f"Título de entrega inválido: {path}")
            units[unit][1].append(title)
    if len(units) != 3 or not all(items for _, items in units.values()):
        raise ValueError(f"Unidades sin entregas: {course}")
    blocks = ["## Entregas por unidad"]
    for number, (name, assignments) in units.items():
        blocks.append(f"::::{{div}}\n:class: academic-card\n\n### Unidad {number}. {name}\n\n"
                      + "\n\n".join(f"- {title}" for title in assignments) + "\n::::")
    return "\n\n".join(blocks)


def harmonize_readings(course):
    path = course / "05_Documentacion_y_archivo/BIBLIOGRAFIA_Y_MAPA_DE_LECTURAS.md"
    text = read(path)
    text = re.sub(r"(?m)^# Bibliografía y mapa de lecturas.*$", "# Bibliografía y mapa de lecturas", text)
    text = re.sub(r"(?m)^## (?:Bibliografía|Obras principales|Textos recomendados por el syllabus institucional)$",
                  "## Referencias principales", text)
    text = re.sub(r"(?m)^## (?:Mapa de lecturas|Mapa de lecturas por cuaderno|Correspondencia por cuaderno)$",
                  "## Lecturas por cuaderno", text)
    titles = {}
    for notebook in course.glob("03_Experimentos_de_aprendizaje/Notebooks/Unidad_*/*.ipynb"):
        number = int(re.search(r"Cuaderno_(\d+)", notebook.name)[1])
        cells = json.loads(read(notebook))["cells"]
        title = next((line[2:].strip() for cell in cells if cell["cell_type"] == "markdown"
                      for line in "".join(cell["source"]).splitlines()
                      if line.startswith(f"# Cuaderno {number}.")), None)
        if title:
            titles[number] = title
    start = text.find("## Lecturas por cuaderno")
    if start < 0:
        raise ValueError(f"Mapa de lecturas ausente: {course}")
    end = text.find("\n## ", start + 1)
    if end < 0:
        end = len(text)
    portion = text[start:end]
    def replace_title(match):
        number = int(match[1])
        return f"**{titles[number]}**" if number in titles else match[0]
    portion = re.sub(r"(?m)^\*\*(?:Cuaderno )?(\d+)(?:\.[^*]*|\.?\s*)\*\*$",
                     replace_title, portion)
    text = text[:start] + portion + text[end:]
    write(path, text)


STYLE = """:root{color-scheme:dark;--ink:#e6edf7;--muted:#b6c5da;--line:#30425d;--accent:#a8d5f5}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;background:radial-gradient(ellipse at top left,#172b50,#0a0f1c 65%);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:1180px;margin:auto;padding:clamp(18px,4vw,48px) 18px}
header{margin-bottom:28px}h1{margin:0;font-size:clamp(1.65rem,4vw,2.5rem);letter-spacing:-.035em}
header p{color:var(--muted);margin:.4rem 0}
.units{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:18px}
section{background:#111b30;border:1px solid var(--line);border-radius:14px;padding:18px}
h2{color:#e8c88c;font-size:1rem;margin:0 0 8px}
ul{list-style:none;padding:0;margin:0}li{padding:13px 0;border-top:1px solid var(--line)}
strong{display:block;line-height:1.35}.status{display:block;color:var(--muted);font-size:.85rem;margin-top:5px}
a{color:var(--accent);font-weight:650;text-decoration:none;display:inline-block;margin-top:7px}
a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
"""


def main():
    with (ROOT / "Documentacion_transversal/MATRIZ_MAESTRA_VIDEOS.csv").open(
        encoding="utf-8-sig", newline=""
    ) as source:
        videos = list(csv.DictReader(source))
    for roman in COURSES:
        course = ROOT / f"Matematicas_Aplicadas_{roman}"
        harmonize_readings(course)
        calendar = course / "04_Evaluacion_de_resultados/Calendario_academico.md"
        text = read(calendar)
        if "## Entregas y evaluaciones" in text:
            previous = text.split("## Entregas y evaluaciones", 1)[1]
            jornadas = re.findall(
                r"::::\{div\}\s*:class: academic-card\s*(\*\*Jornada \d+\*\*.*?)\n::::",
                previous, re.S,
            )
            text = text.split("## Entregas y evaluaciones", 1)[0].rstrip()
        else:
            jornadas = []
            text = text.replace("## Entregas por unidad", "## Entregas por unidad")
        text = re.sub(r"(?ms)^## Entregas por unidad\n.*?(?=^## |\Z)", "", text).rstrip()
        text += "\n\n" + group_assignments(course)
        if jornadas:
            text += "\n\n## Jornadas de evaluación\n\n" + "\n\n".join(
                "::::{div}\n:class: academic-card\n\n" + j.strip() + "\n::::" for j in jornadas
            )
        write(calendar, text)

        resource = course / "02_Recursos_digitales"
        readme = resource / "README.md"
        text = read(readme)
        text = re.sub(r"\[Ir a los videos\]\([^)]+\)",
                      f"[Ir a los videos]({SITE_BASE}/Matematicas_Aplicadas_{roman}/videos/index.html)", text)
        write(readme, text)
        entries = [v for v in videos if v["course"] == course.name]
        unit_titles = dict(re.findall(r"(?m)^    - title: Unidad (\d+)\. (.+)$", read(course / "myst.yml")))
        sections = []
        for unit in range(1, 4):
            items = []
            for video in entries:
                # El catálogo histórico conserva algunos identificadores curriculares antiguos.
                actual_unit = {"V000": 2, "V001": 3}.get(video["production_id"])
                if actual_unit is None:
                    match = re.match(r"(?:U|Unidad )?(\d)", video["unit"])
                    if not match:
                        continue
                    actual_unit = int(match[1])
                if actual_unit != unit:
                    continue
                vid = video["production_id"]
                title = html.escape(video["title"])
                if vid in ("V000", "V001") and roman == "I":
                    action = f'<a href="{vid}_reproductor.html">Ver video</a>'
                else:
                    action = '<span class="status">En preparación</span>'
                items.append(f"<li><strong>{vid}. {title}</strong>{action}</li>")
            if items:
                name = html.escape(unit_titles.get(str(unit), ""))
                sections.append(f"<section><h2>Unidad {unit}. {name}</h2><ul>{''.join(items)}</ul></section>")
        page = ('<!doctype html><html lang="es"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>Videos · Matemáticas Aplicadas {roman}</title><style>{STYLE}</style></head>'
                f'<body><main><header><h1>Videos de Matemáticas Aplicadas {roman}</h1>'
                '<p>Catálogo de videos por unidad</p></header>'
                f'<div class="units">{"".join(sections)}</div></main></body></html>')
        write(resource / "Videos/catalogo/index.html", page)


if __name__ == "__main__":
    main()
