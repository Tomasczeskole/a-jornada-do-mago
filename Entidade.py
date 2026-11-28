# Entidade.py - classe abstrata de tudo que aparece no mapa
from abc import ABC, abstractmethod

import pygame

from jogo.Const import ARENA


class Entidade(ABC):

    def __init__(self, imagem, posicao):
        self.imagem = imagem
        self.pos = pygame.Vector2(posicao)                # posição do centro
        self.rect = self.imagem.get_rect(center=posicao)  # usado para desenhar e colidir

    @abstractmethod
    def atualizar(self, dt):
        pass

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)

    def sincronizar_rect(self):
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    def manter_na_arena(self):
        self.sincronizar_rect()
        self.rect.clamp_ip(ARENA)          # empurra o retângulo para dentro da arena
        self.pos.x = self.rect.centerx
        self.pos.y = self.rect.centery
