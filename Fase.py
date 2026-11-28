# Fase.py - o mapa onde o jogo acontece: 3 waves de inimigos (a última com o Boss)
import random
import sys

import pygame

from jogo.Const import (ALTURA, ARENA, AZUL, BRANCO, CINZA, FPS, LARGURA, MANA_MAX,
                        PRETO, Resultado, ROXO, TILE, VERMELHO, VIDA_MAGO, WAVES)
from jogo.GerenciadorCombate import GerenciadorCombate
from jogo.InimigoFactory import InimigoFactory
from jogo.Mago import Mago
from jogo.Recursos import carregar_imagem


class Fase:

    def __init__(self, janela):
        self.janela = janela
        self.fundo = self.criar_fundo()
        self.fonte = pygame.font.Font(None, 28)
        self.combate = GerenciadorCombate()
        self.mago = Mago((TILE * 2, ALTURA / 2))
        self.inimigos = []
        self.projeteis = []
        self.wave = 0                 # índice da wave atual em WAVES
        self.boss = None
        self.iniciar_wave()

    def criar_fundo(self):
        # Desenha o mapa UMA vez: grama no meio, árvores na borda, umas flores
        grama = carregar_imagem('mapas/grama.png')
        flor = carregar_imagem('mapas/grama_flor.png')
        arvore = carregar_imagem('mapas/arvore.png')
        fundo = pygame.Surface((LARGURA, ALTURA))
        for linha in range(ALTURA // TILE):
            for coluna in range(LARGURA // TILE):
                posicao = (coluna * TILE, linha * TILE)
                if random.randint(1, 12) == 1:      # de vez em quando, uma flor
                    fundo.blit(flor, posicao)
                else:
                    fundo.blit(grama, posicao)
                borda = linha == 0 or coluna == 0 or linha == ALTURA // TILE - 1 or coluna == LARGURA // TILE - 1
                if borda:
                    fundo.blit(arvore, posicao)
        return fundo

    def iniciar_wave(self):
        # Os inimigos nascem em pontos aleatórios da metade direita do mapa
        for tipo in WAVES[self.wave]:
            x = random.randint(LARGURA // 2 + 50, ARENA.right - 40)
            y = random.randint(ARENA.top + 40, ARENA.bottom - 40)
            inimigo = InimigoFactory.criar(tipo, (x, y), self.mago)
            self.inimigos.append(inimigo)
            if tipo == 'boss':
                self.boss = inimigo

    def run(self):
        relogio = pygame.time.Clock()
        while True:
            dt = relogio.tick(FPS) / 1000    # segundos desde o último quadro
            if dt > 0.05:
                dt = 0.05                    # evita "saltos" se o jogo travar um instante

            # 1) Eventos
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_ESCAPE:
                        return Resultado.SAIR
                    if evento.key == pygame.K_SPACE:
                        bola = self.mago.atacar()
                        if bola is not None:
                            self.projeteis.append(bola)

            # 2) Atualizar
            resultado = self.atualizar(dt)
            if resultado is not None:
                return resultado

            # 3) Desenhar
            self.desenhar()
            pygame.display.flip()

    def atualizar(self, dt):
        self.mago.atualizar(dt)
        for inimigo in self.inimigos:
            inimigo.atualizar(dt)
            self.projeteis += inimigo.projeteis_novos   # tiros do Boss
            inimigo.projeteis_novos = []
        for projetil in self.projeteis:
            projetil.atualizar(dt)

        self.combate.processar(self.mago, self.inimigos, self.projeteis)

        # Remove mortos e projéteis usados (list comprehension: lista nova só com quem fica)
        self.inimigos = [i for i in self.inimigos if i.esta_vivo()]
        self.projeteis = [p for p in self.projeteis if p.ativo]

        if not self.mago.esta_vivo():
            return Resultado.DERROTA
        if len(self.inimigos) == 0:
            self.wave += 1
            if self.wave == len(WAVES):
                return Resultado.VITORIA     # venceu a última wave (a do Boss)
            self.iniciar_wave()
        return None

    def desenhar(self):
        self.janela.blit(self.fundo, (0, 0))
        for inimigo in self.inimigos:
            inimigo.desenhar(self.janela)
        self.mago.desenhar(self.janela)
        for projetil in self.projeteis:
            projetil.desenhar(self.janela)

        # Barras do Mago e texto da wave
        self.desenhar_barra(12, 12, self.mago.vida, VIDA_MAGO, VERMELHO, "Vida")
        self.desenhar_barra(12, 40, self.mago.mana, MANA_MAX, AZUL, "Mana")
        texto = "Wave " + str(self.wave + 1) + " de " + str(len(WAVES))
        imagem = self.fonte.render(texto, True, BRANCO)
        self.janela.blit(imagem, (LARGURA - imagem.get_width() - 14, 14))
        if self.boss is not None and self.boss.esta_vivo():
            self.desenhar_barra(LARGURA // 2 - 200, 70, self.boss.vida, self.boss.vida_max,
                                ROXO, "Chefe", 400)

    def desenhar_barra(self, x, y, valor, maximo, cor, nome, largura=220):
        if valor < 0:
            valor = 0
        pygame.draw.rect(self.janela, PRETO, (x - 2, y - 2, largura + 4, 22))
        pygame.draw.rect(self.janela, CINZA, (x, y, largura, 18))
        pygame.draw.rect(self.janela, cor, (x, y, int(largura * valor / maximo), 18))
        rotulo = self.fonte.render(nome + ": " + str(int(valor)), True, BRANCO)
        self.janela.blit(rotulo, (x + 6, y))
