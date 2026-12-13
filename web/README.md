# Quanto vale este imóvel?

Site estático (HTML, CSS e JavaScript em um arquivo). O preço é calculado no navegador, sem servidor.

## Publicar na Vercel (plano Hobby, uso não comercial)

1. Coloque estes arquivos em um repositório do GitHub (pode ser uma pasta `web/` no repositório atual).
2. Em vercel.com, escolha **Add New > Project** e importe o repositório.
3. Em **Framework Preset**, escolha **Other**. Se usou a pasta `web/`, selecione-a em **Root Directory**.
4. Clique em **Deploy**. Não há comando de build.

## Ver localmente
Abra o `index.html` no navegador.

## Retreinar o modelo
    pip install pandas scikit-learn
    python treinar_modelo.py

## O que mudou em relação à versão Streamlit
- Regressão linear no lugar da rede neural (R² 0,89 contra 0,69 da rede salva com os bairros na ordem certa).
- Imóveis com menos de 25 m² saíram do treino.
- Latitude e longitude saíram: não melhoravam a previsão.
- Os campos aceitam só os intervalos presentes nos dados.

Os dados são sintéticos. O valor não é uma avaliação imobiliária.
