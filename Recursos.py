# Recursos.py - encontra e carrega as imagens da pasta "asset"
import os
import sys

import pygame

from jogo.Const import ESCALA


def caminho_asset(nome_arquivo):
    # No .exe (PyInstaller), a pasta base é a pasta onde está o .exe.
    # Rodando o .py, é a pasta do projeto (uma acima da pasta "jogo").
    if getattr(sys, 'frozen', False):
        base = os.path.dirname(sys.executable)
    else:
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, 'asset', nome_arquivo)


def carregar_imagem(nome_arquivo, escala=ESCALA):
    imagem = pygame.image.load(caminho_asset(nome_arquivo)).convert_alpha()
    tamanho = (imagem.get_width() * escala, imagem.get_height() * escala)
    return pygame.transform.scale(imagem, tamanho)
