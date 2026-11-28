# Inimigo.py - classe abstrata dos inimigos + o inimigo comum
from abc import abstractmethod

import pygame

from jogo.Const import PRETO, VERMELHO
from jogo.Entidade import Entidade


class Inimigo(Entidade):

    def __init__(self, imagem, posicao, alvo, vida, velocidade, dano):
        Entidade.__init__(self, imagem, posicao)
        self.alvo = alvo              # o Mago, que ele persegue
        self.vida = vida
        self.vida_max = vida
        self.velocidade = velocidade
        self.dano = dano              # dano ao encostar no Mago
        self.projeteis_novos = []     # o Boss coloca aqui os tiros que criou

    @abstractmethod
    def comportamento(self, dt):
        pass

    def atualizar(self, dt):
        self.comportamento(dt)
        self.manter_na_arena()

    def andar_ate(self, ponto, dt):
        caminho = ponto - self.pos
        if caminho.length() > 2:
            self.pos += caminho.normalize() * self.velocidade * dt

    def receber_dano(self, valor):
        self.vida -= valor

    def esta_vivo(self):
        return self.vida > 0

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)
        # Barrinha de vida em cima do inimigo
        barra = pygame.Rect(self.rect.left, self.rect.top - 8, self.rect.width, 5)
        pygame.draw.rect(tela, PRETO, barra)
        barra.width = int(self.rect.width * self.vida / self.vida_max)
        pygame.draw.rect(tela, VERMELHO, barra)


class InimigoComum(Inimigo):
    # Aranha, fantasma e morcego: só persegue o Mago

    def comportamento(self, dt):
        self.andar_ate(self.alvo.pos, dt)
