"""Regenera MANIFIESTO_SHA256.csv e INVENTARIO_MAESTRO_ARCHIVOS.csv a partir de los
archivos versionados del repositorio.

Uso: python Documentacion_transversal/scripts/regenerar_manifiestos.py
"""
import csv
import hashlib
import io
import pathlib
import subprocess
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parents[2]
DOC = RAIZ / "Documentacion_transversal"
MANIFIESTO = DOC / "MANIFIESTO_SHA256.csv"
INVENTARIO = DOC / "INVENTARIO_MAESTRO_ARCHIVOS.csv"


def archivos():
    salida = subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard", "-z"],
        cwd=RAIZ, capture_output=True, check=True,
    ).stdout.decode("utf-8")
    rutas = sorted(r for r in salida.split("\0") if r)
    excluir = {MANIFIESTO.relative_to(RAIZ).as_posix(), INVENTARIO.relative_to(RAIZ).as_posix()}
    return [r for r in rutas if r not in excluir and (RAIZ / r).is_file()]


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def main():
    rutas = archivos()
    filas, zips = [], []
    for r in rutas:
        p = RAIZ / r
        digest = sha256(p)
        filas.append((r, p.stat().st_size, digest))
        if r.lower().endswith(".zip"):
            try:
                with zipfile.ZipFile(p) as z:
                    estado = z.testzip()
                    zips.append((r, p.stat().st_size, digest, len(z.infolist()), "OK" if estado is None else f"ERROR:{estado}"))
            except zipfile.BadZipFile:
                zips.append((r, p.stat().st_size, digest, 0, "ERROR:archivo no es ZIP"))

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["path", "bytes", "sha256"])
    w.writerows(filas)
    MANIFIESTO.write_text(buf.getvalue(), encoding="utf-8")

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["path", "bytes", "sha256", "members", "testzip"])
    w.writerows(zips)
    INVENTARIO.write_text("\ufeff" + buf.getvalue(), encoding="utf-8")
    print(f"{len(filas)} archivos en el manifiesto; {len(zips)} ZIP en el inventario")


if __name__ == "__main__":
    main()
