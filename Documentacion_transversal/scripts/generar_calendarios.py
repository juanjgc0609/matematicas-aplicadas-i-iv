"""Genera el calendario académico de los cuatro cursos con la misma estructura.

Cada curso tiene 16 semanas y dos clases por semana. Tres clases quedan reservadas
para las Jornadas de Solución de Problemas, una al cierre de cada unidad, y no
llevan temas. Los temas de cada clase se toman de las secciones de los cuadernos,
de modo que el calendario no se separa del material.
"""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# Reparto de clases por cuaderno (número de clases que ocupa cada uno) y unidades.
# Cada unidad termina con una clase reservada para su jornada.
PLAN = {
    "I": {"horas": 5, "unidades": [[(1, 2), (2, 2), (3, 2), (4, 2), (5, 3)],
                                   [(6, 2), (7, 2), (8, 2), (9, 3)],
                                   [(10, 3), (11, 3), (12, 3)]]},
    "II": {"horas": 4, "unidades": [[(1, 3), (2, 2), (3, 3), (4, 3)],
                                    [(5, 2), (6, 2), (7, 3), (8, 2)],
                                    [(9, 2), (10, 2), (11, 2), (12, 3)]]},
    "III": {"horas": 5, "unidades": [[(1, 3), (2, 3), (3, 3)],
                                     [(4, 3), (5, 2), (6, 2), (7, 2), (8, 2)],
                                     [(9, 2), (10, 3), (11, 2), (12, 2)]]},
    "IV": {"horas": 4, "unidades": [[(1, 3), (2, 3), (3, 2), (4, 3)],
                                    [(5, 3), (6, 2), (7, 2), (8, 2)],
                                    [(9, 3), (10, 2), (11, 2), (12, 2)]]},
}
CON_PROYECTO = {"II", "III", "IV"}
LAB_CALIFICADO = {"I"}


def secciones(cuaderno):
    nb = json.loads(cuaderno.read_text(encoding="utf-8"))
    titulos = []
    for celda in nb["cells"]:
        if celda["cell_type"] != "markdown":
            continue
        dentro = False
        for linea in "".join(celda["source"]).split("\n"):
            if linea.strip().startswith("```"):
                dentro = not dentro
                continue
            m = re.match(r"^## \d+\. (.+)$", linea)
            if m and not dentro:
                titulos.append(m.group(1).strip())
    return titulos


def repartir(items, k):
    n = len(items)
    cortes = [round(i * n / k) for i in range(k + 1)]
    return [items[cortes[i]:cortes[i + 1]] for i in range(k)]


def frase(titulos):
    partes = []
    for t in titulos:
        t = t.rstrip(".")
        partes.append(t if t.endswith("?") else t + ".")
    return " ".join(partes)


def leer_toc(curso):
    texto = (RAIZ / f"Matematicas_Aplicadas_{curso}" / "myst.yml").read_text(encoding="utf-8")
    unidades, orden = [], []
    for linea in texto.split("\n"):
        m = re.match(r"\s*- title: (Unidad \d\..*)$", linea)
        if m:
            unidades.append(m.group(1).strip())
        m = re.search(r"file: (\S*(Cuaderno|Entrega)_(\d+)\S*\.ipynb)", linea)
        if m:
            orden.append((m.group(2), int(m.group(3)), m.group(1)))
    return unidades, orden


def entregas_por_cuaderno(base, orden):
    """Asigna cada entrega al último cuaderno que declara en su encabezado."""
    por_cuaderno, asignacion = {}, {}
    for tipo, num, ruta in orden:
        if tipo != "Entrega":
            continue
        nb = json.loads((base / ruta).read_text(encoding="utf-8"))
        cabeza = "".join(nb["cells"][0]["source"])
        m = re.search(r"Cuadernos? ([\d ,y]+)\*\*", cabeza)
        ultimo = max(int(x) for x in re.findall(r"\d+", m.group(1)))
        asignacion[num] = ultimo
        por_cuaderno.setdefault(ultimo, []).append(num)
    return por_cuaderno, asignacion


def tarjeta_semana(n, unidad, clases, trabajo):
    bloques = []
    for i, (texto, es_jornada) in enumerate(clases, 1):
        clase = "calendar-class calendar-jornada" if es_jornada else "calendar-class"
        bloques.append(f":::{{div}}\n:class: {clase}\n\n**Clase {i}**\n\n{texto}\n:::")
    return (":::::{div}\n:class: calendar-week-card\n\n"
            f"### Semana {n}\n\n**{unidad}**\n\n::::{{div}}\n:class: calendar-classes\n\n"
            + "\n\n".join(bloques) + "\n::::\n\n"
            f"**Trabajo académico.** {trabajo}\n:::::\n")


def generar(curso):
    base = RAIZ / f"Matematicas_Aplicadas_{curso}"
    ruta = base / "04_Evaluacion_de_resultados" / "Calendario_academico.md"
    viejo = ruta.read_text(encoding="utf-8")
    unidades, orden = leer_toc(curso)
    rutas_cuadernos = {num: base / r for tipo, num, r in orden if tipo == "Cuaderno"}
    entregas_cuaderno, entrega_a_cuaderno = entregas_por_cuaderno(base, orden)
    plan = PLAN[curso]

    semanas, jornadas, organizacion = [], [], []
    clase_actual, semana = [], 1
    entregas_unidad = {}
    for u, reparto in enumerate(plan["unidades"], 1):
        nombre_unidad = unidades[u - 1]
        semana_inicio = semana
        clases = []  # (texto, cuadernos que toca, termina_cuaderno, es_jornada)
        for cuaderno, k in reparto:
            trozos = repartir(secciones(rutas_cuadernos[cuaderno]), k)
            for j, trozo in enumerate(trozos):
                clases.append((frase(trozo), cuaderno, j == k - 1, False))
        clases.append((f"Jornada de Solución de Problemas {u}. Evaluación individual de la Unidad {u}; "
                       "esta clase no tiene temas nuevos.", None, False, True))
        assert len(clases) % 2 == 0, (curso, u, len(clases))
        entregas_u = sorted(e for c, _ in reparto for e in entregas_cuaderno.get(c, []))
        entregas_unidad[u] = entregas_u
        for s in range(0, len(clases), 2):
            par = clases[s:s + 2]
            trabajo = []
            cuadernos = sorted({c for _, c, _, _ in par if c})
            if cuadernos:
                trabajo.append(("Cuaderno " if len(cuadernos) == 1 else "Cuadernos ")
                               + " y ".join(map(str, cuadernos)) + ".")
            for _, c, termina, _ in par:
                if c and termina:
                    for e in sorted(entregas_cuaderno.get(c, [])):
                        trabajo.append(f"Entrega {e}.")
            es_ultima = s + 2 >= len(clases)
            es_penultima = s + 4 >= len(clases) and not es_ultima
            if es_penultima:
                trabajo.append(f"Laboratorio {u}" + (" (informe en formato IEEE)." if curso in LAB_CALIFICADO
                                                     else " (práctica formativa)."))
            if es_ultima:
                if entregas_u:
                    rango = (f"Entregas {entregas_u[0]} a {entregas_u[-1]}" if len(entregas_u) > 1
                             else f"Entrega {entregas_u[0]}")
                    trabajo.append(f"Cierre del Cuaderno Colab {u} ({rango}). Jornada {u}.")
                else:
                    trabajo.append(f"Jornada {u}.")
                if curso in CON_PROYECTO and u == 3:
                    trabajo.append("Entrega del proyecto.")
            if curso in CON_PROYECTO and u == 3 and s == 0:
                trabajo.append("Inicio del proyecto.")
            semanas.append(tarjeta_semana(semana, nombre_unidad, [(t, j) for t, _, _, j in par], " ".join(trabajo)))
            if es_ultima:
                jornadas.append((u, semana))
            semana += 1
        organizacion.append((nombre_unidad, semana_inicio, semana - 1, reparto[0][0], reparto[-1][0]))
    assert semana - 1 == 16, (curso, semana - 1)

    intro = (f"El semestre tiene 16 semanas y dos clases por semana, con {plan['horas']} horas de clase semanales; "
             "el horario institucional fija la duración de cada clase. Tres clases quedan reservadas para las "
             "Jornadas de Solución de Problemas, una al cierre de cada unidad, y no tienen temas nuevos. "
             "Cada cuaderno se estudia antes de la clase en que se discute y la entrega correspondiente se "
             "trabaja en grupo durante la semana indicada; las preguntas que surjan se traen a la siguiente sesión.")

    org = ["## Organización curricular", ""]
    for nombre, a, b, c1, c2 in organizacion:
        org += ["::::{div}", ":class: academic-card", "", f"**{nombre}**", "",
                f"**Semanas.** {a}–{b}", "", f"**Cuadernos.** {c1}–{c2}", "::::", ""]
    jor = ["## Jornadas de Solución de Problemas", ""]
    for u, s in jornadas:
        jor += ["::::{div}", ":class: academic-card", "", f"**Jornada {u}**", "",
                f"**Fecha.** Semana {s}, clase 2.", "",
                f"**Contenido.** {unidades[u - 1]}.", "", "**Modalidad.** Resolución individual.", "::::", ""]
    entregas = viejo[viejo.index("## Entregas por unidad"):].rstrip() + "\n"
    texto = ("# Calendario académico\n\n## Distribución del trabajo\n\n" + intro + "\n\n"
             + "\n\n".join(semanas) + "\n\n" + "\n".join(org) + "\n" + "\n".join(jor) + "\n" + entregas)
    ruta.write_text(texto, encoding="utf-8")
    return jornadas


if __name__ == "__main__":
    for c in PLAN:
        print(c, generar(c))
