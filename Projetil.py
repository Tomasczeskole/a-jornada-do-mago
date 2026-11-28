# Projetil.py - bola que voa em linha reta (do Mago ou do Boss)
import pygame

from jogo.Const import ARENA
from jogo.Entidade import Entidade
from jogo.Recursos import carregar_imagem


class Projetil(Entidade):

    def __init__(self, nome_imagem, posicao, direcao, velocidade, dano, do_jogador):
        Entidade.__init__(self, carregar_imagem(nome_imagem), posicao)
        self.direcao = pygame.Vector2(direcao.value)   # Direcao.CIMA -> (0, -1)
        self.velocidade = velocidade
        self.dano = dano
        self.do_jogador = do_jogador   # True: machuca inimigos / False: machuca o Mago
        self.ativo = True              # False: a Fase remove o projétil

    def atualizar(self, dt):
        self.pos += self.direcao * self.velocidade * dt
        self.sincronizar_rect()
        if not ARENA.colliderect(self.rect):   # saiu do mapa
            self.ativo = False

    def acertar(self, alvo):
        alvo.receber_dano(self.dano)
        self.ativo = False                     # acerta um alvo e some
