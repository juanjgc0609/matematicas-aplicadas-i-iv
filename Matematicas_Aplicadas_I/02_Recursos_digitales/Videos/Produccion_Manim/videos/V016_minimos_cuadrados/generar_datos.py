"""Genera datos_validacion.json con el experimento del Cuaderno 5 de Matemáticas Aplicadas III.

Requiere scikit-learn, que no forma parte del entorno de Manim; el JSON resultante
se versiona junto a las escenas.
"""
import json
from pathlib import Path

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

rng = np.random.default_rng(77)
x = np.linspace(-2, 2, 80).reshape(-1, 1)
y = np.sin(1.4 * x[:, 0]) + 0.12 * rng.normal(size=len(x))
Xtr, Xt, ytr, yt = train_test_split(x, y, test_size=0.4, random_state=12)
Xv, Xte, yv, yte = train_test_split(Xt, yt, test_size=0.5, random_state=12)
xs = np.linspace(-2, 2, 200).reshape(-1, 1)
curvas, mse = {}, {}
for g in (1, 3, 8):
    m = make_pipeline(PolynomialFeatures(g, include_bias=False), StandardScaler(), LinearRegression()).fit(Xtr, ytr)
    curvas[g] = m.predict(xs).tolist()
    mse[g] = [float(np.mean((m.predict(a) - b) ** 2)) for a, b in ((Xtr, ytr), (Xv, yv), (Xte, yte))]
salida = {"xtr": Xtr[:, 0].tolist(), "ytr": ytr.tolist(), "xv": Xv[:, 0].tolist(), "yv": yv.tolist(),
          "xte": Xte[:, 0].tolist(), "yte": yte.tolist(), "xs": xs[:, 0].tolist(), "curvas": curvas, "mse": mse}
Path(__file__).with_name("datos_validacion.json").write_text(json.dumps(salida), encoding="utf-8")
print({g: [round(v, 4) for v in mse[g]] for g in mse})
