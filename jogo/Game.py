# Game.py - cria a janela e controla a sequência: Menu -> Fase -> Tela final -> Menu...
import sys

import pygame

from jogo.Const import ALTURA, AMARELO, LARGURA, NOME_JOGO, Resultado, VERMELHO
from jogo.Fase import Fase
from jogo.Menu import Menu
from jogo.TelaFinal import TelaFinal


class Game:

    def __init__(self):
        pygame.init()
        self.janela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(NOME_JOGO)

    def run(self):
        while True:
            fase = Fase(self.janela)       # fase nova a cada partida
            menu = Menu(self.janela, fase.fundo)
            if not menu.run():
                pygame.quit()
                sys.exit()

            resultado = fase.run()
            if resultado == Resultado.VITORIA:
                TelaFinal(self.janela).run("VITÓRIA!", AMARELO, "O chefe foi derrotado!")
            elif resultado == Resultado.DERROTA:
                TelaFinal(self.janela).run("GAME OVER", VERMELHO, "O Mago caiu...")
            # Resultado.SAIR (ESC): volta direto ao menu
