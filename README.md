# Trabalho Final — Processamento de Imagens

Pipeline completo de Processamento Digital de Imagens: leitura, conversão de cor,
amostragem/quantização/histograma, operações pontuais, suavização, segmentação por
limiarização (Otsu), morfologia matemática, detecção de contornos e classificação de
formas geométricas.

## Conteúdo do projeto

```
.
├── pipeline_processamento_imagens.ipynb   <- NOTEBOOK PRINCIPAL (pipeline por etapas)
├── gerar_imagens.py                       <- Gera as imagens sintéticas de teste
├── Relatorio_Trabalho_Final.docx          <- Relatório explicativo
├── imagens/                               <- Imagens de entrada
│   ├── circulos.png                       (objetos circulares)
│   ├── retangulos.png                     (objetos quadrados/retangulares)
│   └── formas.png                         (formas variadas)
└── resultados/                            <- Imagens de saída do pipeline
    ├── resultado_circulares.png
    ├── resultado_retangulares.png
    └── resultado_variadas.png
```

## Como executar

1. Instale as dependências:

   ```
   pip install opencv-python numpy matplotlib jupyter
   ```

2. (Opcional) Para regenerar as imagens de entrada:

   ```
   python gerar_imagens.py
   ```

3. Abra e execute o notebook:

   ```
   jupyter notebook pipeline_processamento_imagens.ipynb
   ```

   Execute as células na ordem (menu: Cell > Run All). O notebook está dividido em:
   - PARTE A: cada etapa do pipeline demonstrada passo a passo;
   - PARTE B: o pipeline completo aplicado automaticamente às três imagens.

## Observações

- As três imagens foram geradas sinteticamente para garantir controle sobre as formas
  e validar objetivamente a classificação. A imagem `retangulos.png` pode ser substituída
  por uma foto real de objetos retangulares, se desejado.
- O critério de classificação combina número de vértices (approxPolyDP), proporção da
  bounding box e circularidade (4·π·área / perímetro²).
