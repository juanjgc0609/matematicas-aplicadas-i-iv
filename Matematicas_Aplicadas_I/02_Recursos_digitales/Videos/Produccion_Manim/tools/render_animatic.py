"""Renderiza todas las escenas de un episodio y las une en un animatic.

Uso, desde ``Produccion_Manim``::

    python tools/render_animatic.py V003            # calidad baja (480p15)
    python tools/render_animatic.py V003 --calidad h  # 1080p60
    python tools/render_animatic.py V003 --solo E05PuntoFijo

Busca ``videos/<EP>_*/escenas/*.py``, renderiza cada clase ``E##...`` en orden y
concatena los MP4 en ``media/animatics/<EP>_animatic_<res>.mp4``. Cada escena usa
la voz real si existe ``media/audio/<EP>/escena_NN.wav``; si no, el tiempo estimado
desde la narración del guion canónico (ver ``docs/animatics_nube.md``).
"""

from __future__ import annotations

import argparse
import ast
import os
import shutil
import subprocess
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parents[1]
RES = {"l": "480p15", "m": "720p30", "h": "1080p60", "p": "1440p60", "k": "2160p60"}


def escenas_de(archivo: Path) -> list[str]:
    arbol = ast.parse(archivo.read_text(encoding="utf-8"))
    nombres = [n.name for n in arbol.body if isinstance(n, ast.ClassDef) and n.name[:1] == "E" and n.name[1:3].isdigit()]
    return sorted(nombres, key=lambda s: int(s[1:3]))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("episodio")
    ap.add_argument("--calidad", default="l", choices=sorted(RES))
    ap.add_argument("--solo", nargs="*")
    ap.add_argument("--fuente", default=os.environ.get("ESTUDIO_FUENTE", "Latin Modern Roman"))
    a = ap.parse_args()

    carpetas = sorted((PROD / "videos").glob(f"{a.episodio}_*/escenas"))
    if not carpetas:
        print(f"No hay escenas para {a.episodio}", file=sys.stderr)
        return 1
    archivos = sorted(carpetas[0].glob("*.py"))
    entorno = {**os.environ, "PYTHONPATH": str(PROD / "src"), "ESTUDIO_FUENTE": a.fuente}
    salidas = []
    for archivo in archivos:
        for escena in escenas_de(archivo):
            if a.solo and escena not in a.solo:
                continue
            cmd = [sys.executable, "-m", "manim", f"-q{a.calidad}", "--disable_caching",
                   "--media_dir", str(PROD / "media"), str(archivo), escena]
            print(" ".join(cmd[3:]))
            subprocess.run(cmd, check=True, env=entorno, cwd=PROD)
            salidas.append(PROD / "media" / "videos" / archivo.stem / RES[a.calidad] / f"{escena}.mp4")
    if a.solo or not shutil.which("ffmpeg"):
        return 0
    destino = PROD / "media" / "animatics"
    destino.mkdir(parents=True, exist_ok=True)
    lista = destino / f"{a.episodio}_lista.txt"
    lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in salidas), encoding="utf-8")
    final = destino / f"{a.episodio}_animatic_{RES[a.calidad]}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(final)],
                   check=True)
    print(final)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
