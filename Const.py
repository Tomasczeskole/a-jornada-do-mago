# Const.py - todas as constantes do jogo. Para ajustar a dificuldade, mexa aqui.
from enum import Enum

import pygame

NOME_JOGO = "A Jornada do Mago"

# Janela: sprites de 16x16 desenhados 3x maiores -> cada tile tem 48 px
ESCALA = 3
TILE = 16 * ESCALA
LARGURA = TILE * 20          # 960
ALTURA = TILE * 14           # 672
FPS = 60

# Área onde dá para andar: o mapa menos a borda de árvores
ARENA = pygame.Rect(TILE, TILE, LARGURA - 2 * TILE, ALTURA - 2 * TILE)

# Cores (R, G, B)
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (70, 70, 80)
AMARELO = (255, 220, 90)
VERMELHO = (220, 60, 60)
AZUL = (80, 140, 255)
ROXO = (170, 90, 230)

# Comandos mostrados no menu (requisito do trabalho)
CONTROLES = [
    "W A S D  -  Andar",
    "ESPAÇO  -  Soltar bola de fogo",
    "SHIFT (segurar)  -  Travar a direção",
    "ESC  -  Voltar ao menu",
]


class Resultado(Enum):
    VITORIA = 1
    DERROTA = 2
    SAIR = 3


class Direcao(Enum):
    # o valor de cada direção é o próprio vetor (x, y)
    CIMA = (0, -1)
    BAIXO = (0, 1)
    ESQUERDA = (-1, 0)
    DIREITA = (1, 0)


# Mago
VIDA_MAGO = 100
VELOCIDADE_MAGO = 220        # pixels por segundo
DANO_MAGO = 25
MANA_MAX = 100
CUSTO_ATAQUE = 20
REGENERACAO_MANA = 15        # mana por segundo
TEMPO_INVENCIVEL = 0.6       # segundos piscando depois de levar dano

# Projéteis
VELOCIDADE_BOLA_FOGO = 420
VELOCIDADE_BOLA_SOMBRA = 260
DANO_BOLA_SOMBRA = 18

# Inimigos: imagem, vida, velocidade e dano ao encostar
INIMIGOS = {
    'aranha': {'imagem': 'inimigos/aranha.png', 'vida': 40, 'velocidade': 90, 'dano': 10},
    'fantasma': {'imagem': 'inimigos/fantasma.png', 'vida': 55, 'velocidade': 105, 'dano': 12},
    'morcego': {'imagem': 'inimigos/morcego.png', 'vida': 30, 'velocidade': 140, 'dano': 8},
    'boss': {'imagem': 'inimigos/boss.png', 'vida': 400, 'velocidade': 80, 'dano': 20},
}

# As 3 waves: cada uma é a lista de inimigos que nascem juntos
WAVES = [
    ['aranha', 'aranha', 'aranha', 'aranha'],
    ['fantasma', 'fantasma', 'fantasma', 'fantasma'],
    ['boss', 'morcego', 'morcego'],
]

# Boss: persegue por um tempo, para piscando (aviso) e dispara em cruz
TEMPO_PERSEGUIR = 3.0
TEMPO_PREPARAR = 1.0
