"""
gerar_imagens.py
----------------
Cria as duas imagens SINTÉTICAS usadas no trabalho:

    imagens/circulos.png  -> imagem com elementos predominantemente circulares
    imagens/formas.png    -> imagem com formas geométricas variadas

A terceira imagem (retangular) é uma FOTO REAL fornecida pelo aluno.

Basta rodar este arquivo uma vez. As imagens são salvas na pasta "imagens/".
"""

import os
import cv2
import numpy as np

# Garante que a pasta de saída exista
os.makedirs("imagens", exist_ok=True)


def gerar_circulos():
    """Imagem 1 - objetos predominantemente circulares (estilo 'moedas')."""
    # Fundo claro uniforme (cinza bem claro, para contrastar com os objetos)
    img = np.full((400, 600, 3), 245, dtype=np.uint8)

    # Lista de círculos: (centro_x, centro_y, raio, cor_BGR)
    circulos = [
        (120, 120, 60, (96, 125, 180)),   # tom terroso
        (300, 110, 45, (140, 160, 70)),   # verde-azulado
        (470, 140, 70, (70, 90, 160)),    # avermelhado
        (160, 290, 50, (150, 110, 60)),   # azulado
        (340, 300, 65, (90, 140, 150)),   # oliva
        (490, 300, 40, (120, 90, 170)),   # roxo-avermelhado
    ]

    for (cx, cy, r, cor) in circulos:
        cv2.circle(img, (cx, cy), r, cor, -1)

    cv2.imwrite("imagens/circulos.png", img)
    print("Criada: imagens/circulos.png  (6 circulos)")


def gerar_retangulos():
    """Imagem 2 - objetos predominantemente quadrados/retangulares (estilo 'livros/caixas')."""
    img = np.full((400, 600, 3), 245, dtype=np.uint8)

    # Lista de retangulos: (x1, y1, x2, y2, cor_BGR)
    retangulos = [
        (40, 50, 180, 180, (150, 110, 60)),    # quadrado-ish
        (220, 40, 420, 150, (90, 140, 150)),   # retangulo largo
        (460, 60, 560, 200, (70, 90, 160)),    # retangulo alto
        (60, 230, 250, 350, (140, 160, 70)),   # retangulo largo
        (300, 240, 410, 360, (96, 125, 180)),  # retangulo
        (450, 250, 560, 360, (120, 90, 170)),  # quadrado-ish
    ]

    for (x1, y1, x2, y2, cor) in retangulos:
        cv2.rectangle(img, (x1, y1), (x2, y2), cor, -1)

    cv2.imwrite("imagens/retangulos.png", img)
    print("Criada: imagens/retangulos.png  (6 objetos quadrados/retangulares)")


def gerar_formas():
    """Imagem 3 - formas geometricas variadas (triangulo, circulo, quadrado, retangulo)."""
    img = np.full((400, 600, 3), 245, dtype=np.uint8)

    # Cores em BGR
    c1 = (180, 150, 110)  # azul claro
    c2 = (130, 80, 40)    # azul escuro

    # --- Quadrado (lado ~140) ---
    cv2.rectangle(img, (40, 70), (180, 210), c1, -1)

    # --- Retangulo (largura != altura) ---
    cv2.rectangle(img, (70, 270), (250, 360), c2, -1)

    # --- Circulo ---
    cv2.circle(img, (350, 140), 70, c2, -1)

    # --- Circulo menor ---
    cv2.circle(img, (400, 310), 50, c1, -1)

    # --- Triangulo ---
    pts = np.array([[510, 80], [450, 220], [570, 220]], dtype=np.int32)
    cv2.fillPoly(img, [pts], c1)

    cv2.imwrite("imagens/formas.png", img)
    print("Criada: imagens/formas.png  (5 formas: quadrado, retangulo, 2 circulos, triangulo)")


if __name__ == "__main__":
    gerar_circulos()
    gerar_retangulos()
    gerar_formas()
    print("\nImagens sinteticas geradas com sucesso na pasta 'imagens/'.")
