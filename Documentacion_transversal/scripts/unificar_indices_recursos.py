"""Unifica el diseño de los índices de simuladores y de videos de los cuatro cursos.

El índice de videos se genera con la misma estructura, tipografía y colores del
índice de simuladores (SIP/index.html), y ambos llevan una barra de navegación
común: Simuladores · Videos · Volver al curso.
"""
import html
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CURSOS = ["I", "II", "III", "IV"]

NAV_CSS = (".nav-recursos{display:flex;gap:18px;flex-wrap:wrap;margin:0 0 18px;font-size:.85rem}"
           ".nav-recursos a{color:var(--muted);text-decoration:none;padding-bottom:2px;border-bottom:2px solid transparent}"
           ".nav-recursos a:hover{color:var(--ink)}"
           ".nav-recursos a[aria-current=page]{color:var(--amber);border-bottom-color:var(--amber)}"
           ".temas span.estado{display:block;color:var(--muted);font-size:.79rem;margin-top:2px}"
           ".temas li.pendiente{padding:9px 0;border-top:1px solid var(--line)}")


def nav(actual, sim, vid, curso):
    def enlace(nombre, href, clave):
        marca = ' aria-current="page"' if clave == actual else ""
        return f'<a href="{href}"{marca}>{nombre}</a>'
    return ('<nav class="nav-recursos" aria-label="Recursos del curso">'
            + enlace("Simuladores", sim, "sim") + enlace("Videos", vid, "vid")
            + enlace(f"Volver a Matemáticas Aplicadas {curso}", curso_href(actual), "curso") + "</nav>")


def curso_href(actual):
    return "../../index.html" if actual == "sim" else "../index.html"


def con_nav(pagina, bloque):
    pagina = re.sub(r'<nav class="nav-recursos".*?</nav>', "", pagina, flags=re.S)
    if ".nav-recursos{" not in pagina:
        pagina = pagina.replace("</style></head>", NAV_CSS + "</style></head>", 1)
    return pagina.replace("<main>", "<main>" + bloque, 1)


def cuadernos(ficha):
    texto = ficha.read_text(encoding="utf-8")
    linea = re.search(r"^- \*\*Cuadernos[^*]*:\*\*(.*)$", texto, re.M)
    if not linea:
        return ""
    numeros = []
    for n in re.findall(r"Cuaderno (\d+)", linea.group(1)):
        n = int(n)
        if n not in numeros:
            numeros.append(n)
    numeros.sort()
    if not numeros:
        return ""
    if len(numeros) == 1:
        return f"Cuaderno {numeros[0]}"
    return "Cuadernos " + ", ".join(map(str, numeros[:-1])) + f" y {numeros[-1]}"


def unificar(curso):
    recursos = RAIZ / f"Matematicas_Aplicadas_{curso}" / "02_Recursos_digitales"
    sip_index = recursos / "Simuladores_y_herramientas" / "SIP" / "index.html"
    cat_index = recursos / "Videos" / "catalogo" / "index.html"
    guiones = recursos / "Videos" / "Guiones"

    sip = sip_index.read_text(encoding="utf-8")
    sip = con_nav(sip, nav("sim", "index.html", "../../videos/index.html", curso))
    sip_index.write_text(sip, encoding="utf-8")

    viejo = cat_index.read_text(encoding="utf-8")
    if 'class="temas"' in viejo:
        print(curso, "el índice de videos ya tiene el diseño unificado")
        return
    secciones = re.findall(r"<section><h2>Unidad (\d)\.[^<]*</h2><ul>(.*?)</ul></section>", viejo, re.S)
    fichas = {p.name.split("_")[0]: p / "ficha.md" for p in guiones.glob("V*") if (p / "ficha.md").exists()}
    partes = []
    for unidad, items in secciones:
        partes.append(f"<section><h2>Unidad {unidad}</h2><ul>")
        for li in re.findall(r"<li>(.*?)</li>", items, re.S):
            m = re.match(r"<strong>(V\d+)\. (.*?)</strong>(.*)", li, re.S)
            vid, titulo, resto = m.groups()
            fuente = cuadernos(fichas[vid]) if vid in fichas else ""
            linea = f"{vid}" + (f" · {fuente}" if fuente else "")
            enlace = re.search(r'href="([^"]+)"', resto)
            if enlace:
                partes.append(f'<li><a href="{enlace.group(1)}"><strong>{titulo}</strong>'
                              f'<span class="cuaderno">{html.escape(linea)}</span>'
                              f'<span class="d">Ver video</span></a></li>')
            else:
                partes.append(f'<li class="pendiente"><strong>{titulo}</strong>'
                              f'<span class="cuaderno">{html.escape(linea)}</span>'
                              f'<span class="estado">En preparación</span></li>')
        partes.append("</ul></section>")

    cabeza = sip.split("<body>", 1)[0]
    cabeza = re.sub(r"<title>.*?</title>", f"<title>Videos · Matemáticas Aplicadas {curso}</title>", cabeza)
    cabeza = cabeza.replace('href="assets/', 'href="../simuladores/SIP/assets/')
    estilo_cuerpo = re.search(r"<body>(<style>.*?</style>)", sip, re.S).group(1)
    pagina = (cabeza + "<body>" + estilo_cuerpo
              + "<main>" + nav("vid", "../simuladores/SIP/index.html", "index.html", curso)
              + f"<h1>Matemáticas Aplicadas {curso}</h1><p>Videos · Orden de los cuadernos</p>"
              + '<div class="temas">' + "".join(partes) + "</div></main></body></html>")
    cat_index.write_text(pagina, encoding="utf-8")
    print(curso, "listo")


if __name__ == "__main__":
    for c in CURSOS:
        unificar(c)
