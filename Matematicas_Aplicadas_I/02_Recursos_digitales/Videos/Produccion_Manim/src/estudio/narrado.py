"""Escena narrada: las acciones se programan en frases del guion.

Mientras no exista la locución, los tiempos se estiman a partir de la
narración del guion canónico a ``PPM`` palabras por minuto (animatic). Cuando
existan ``media/audio/<EP>/escena_NN.wav`` y su alineación por palabra
``media/audio/<EP>/palabras/escena_NN.json`` (lista de objetos con
``word`` y ``start`` en segundos), los mismos cues se sitúan sobre el audio
real y la pista se incorpora al render sin cambiar el código de la escena.
"""

from __future__ import annotations

import json
import os
import re
import unicodedata
import wave
from pathlib import Path

from manim import Scene, ThreeDScene, Wait

from .estilo import BG

PPM = float(os.environ.get("ESTUDIO_PPM", "150"))
PAUSA_PARRAFO = 0.6
COLA = 0.8

PROD = Path(__file__).resolve().parents[2]
REPO = PROD.parents[3]


def normalizar(texto: str) -> list[str]:
    texto = unicodedata.normalize("NFKD", texto.casefold())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", texto)


def guion_de(episodio: str) -> Path:
    hits = sorted(REPO.glob(f"Matematicas_Aplicadas_*/02_Recursos_digitales/Videos/Guiones/{episodio}_*/guion.md"))
    if not hits:
        raise FileNotFoundError(f"No encontré el guion de {episodio}")
    return hits[0]


def narracion(episodio: str, escena: int) -> list[str]:
    """Párrafos que se pronuncian en la escena, tal como están en el guion."""
    texto = guion_de(episodio).read_text(encoding="utf-8")
    bloques = re.split(r"^## Escena (\d+) — .*$", texto, flags=re.M)
    for i in range(1, len(bloques), 2):
        if int(bloques[i]) == escena:
            cuerpo = bloques[i + 1].split("\n## ")[0]
            m = re.search(r"^\*\*Narración\*\*\s*$(.*?)(?=^\*\*[^*]+\*\*\s*$|\Z)", cuerpo, re.M | re.S)
            return [p.strip() for p in m.group(1).strip().split("\n\n") if p.strip()]
    raise KeyError(f"{episodio} no tiene escena {escena}")


class Narrada(Scene):
    """Base de las escenas del estudio con cues por frase."""

    episodio = ""
    numero = 0
    pre_roll = 0.3

    def setup(self):
        self.camera.background_color = BG
        audio_dir = PROD / "media" / "audio" / self.episodio
        wav = audio_dir / f"escena_{self.numero:02}.wav"
        alineacion = audio_dir / "palabras" / f"escena_{self.numero:02}.json"
        self._registro = []
        if wav.exists() and alineacion.exists():
            filas = json.loads(alineacion.read_text(encoding="utf-8"))
            self._palabras = [(normalizar(f["word"])[0] if normalizar(f["word"]) else "",
                               self.pre_roll + float(f["start"])) for f in filas]
            with wave.open(str(wav)) as w:
                self._fin = self.pre_roll + w.getnframes() / w.getframerate()
            self.add_sound(str(wav), time_offset=self.pre_roll)
            self.modo = "audio"
        else:
            t = self.pre_roll
            self._palabras = []
            for k, parrafo in enumerate(narracion(self.episodio, self.numero)):
                if k:
                    t += PAUSA_PARRAFO
                for palabra in normalizar(parrafo):
                    self._palabras.append((palabra, t))
                    t += 60.0 / PPM
            self._fin = t
            self.modo = "estimado"

    def momento(self, frase: str, ocurrencia: int = 1) -> float:
        objetivo = normalizar(frase)
        palabras = [p for p, _ in self._palabras]
        vistas = 0
        for i in range(len(palabras) - len(objetivo) + 1):
            if palabras[i:i + len(objetivo)] == objetivo:
                vistas += 1
                if vistas == ocurrencia:
                    return self._palabras[i][1]
        raise ValueError(f"{self.episodio} E{self.numero}: no encontré {frase!r}")

    def cue(self, frase: str, ocurrencia: int = 1, despues: float = 0.0):
        """Espera hasta que la voz llega a la frase (o la deja atrás si la acción va tarde)."""
        objetivo = self.momento(frase, ocurrencia) + despues
        retraso = self.renderer.time - objetivo
        self._registro.append({"frase": frase, "objetivo": round(objetivo, 3),
                               "retraso": round(max(0.0, retraso), 3)})
        if retraso < -0.02:
            super().play(Wait(run_time=-retraso))

    def cierre(self, retencion: float = COLA):
        restante = self._fin + retencion - self.renderer.time
        if restante > 0.02:
            super().play(Wait(run_time=restante))
        destino = PROD / "media" / "registro" / self.episodio
        destino.mkdir(parents=True, exist_ok=True)
        (destino / f"escena_{self.numero:02}.json").write_text(json.dumps({
            "modo": self.modo, "fin_narracion": round(self._fin, 3),
            "duracion": round(self.renderer.time, 3), "cues": self._registro},
            ensure_ascii=False, indent=1), encoding="utf-8")


class Narrada3D(Narrada, ThreeDScene):
    """Variante con cámara 3D; los textos fijos se añaden con ``add_fixed_in_frame_mobjects``."""
