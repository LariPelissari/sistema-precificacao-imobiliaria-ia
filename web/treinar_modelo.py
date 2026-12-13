"""Treina a regressão linear e grava os coeficientes dentro do index.html.

Uso: pip install pandas scikit-learn && python treinar_modelo.py
"""
import json, re
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_predict

pasta = Path(__file__).parent
df = pd.read_csv(pasta / "dados_imoveis_sinteticos.csv")
df = df[df.area_m2 >= 25]  # remove áreas irreais (há imóveis com menos de 1 m²)

numericas = ["area_m2", "quartos", "banheiros", "garagem", "idade_do_imovel", "seguranca"]
X = pd.get_dummies(df[numericas + ["bairro"]], columns=["bairro"], dtype=float)
y = df.preco

# erro medido em dados que o modelo não viu (validação cruzada, 10 partes)
pred = cross_val_predict(LinearRegression(), X, y, cv=KFold(10, shuffle=True, random_state=42))
erro = np.abs(y - pred)
r2 = 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()
modelo = LinearRegression().fit(X, y)
coef = dict(zip(X.columns, modelo.coef_))

dados = {
    "base": float(modelo.intercept_),
    "coef": {c: float(coef[c]) for c in numericas},
    "bairros": {c[7:]: float(v) for c, v in coef.items() if c.startswith("bairro_")},
    "media": {c: float(df[c].mean()) for c in numericas},
    "precoMedio": float(y.mean()),
    "precoMinimo": float(y.min()),
    "margem80": float(np.quantile(erro, 0.8)),
    "erroMedio": float(erro.mean()),
    "r2": float(r2),
    "n": len(df),
}
html = pasta / "index.html"
novo = re.sub(r"const MODELO = .*?;\n", lambda _: f"const MODELO = {json.dumps(dados, ensure_ascii=False)};\n",
              html.read_text(encoding="utf-8"), count=1)
html.write_text(novo, encoding="utf-8")
print(f"erro médio R$ {dados['erroMedio']:,.0f} | R² {r2:.3f} | {len(df)} imóveis")
