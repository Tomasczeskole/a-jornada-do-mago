# Menu.py - tela inicial com as opções e os comandos (requisito do trabalho)
import sys

import pygame

from jogo.Const import AMARELO, BRANCO, CONTROLES, ESCALA, FPS, LARGURA, NOME_JOGO
from jogo.Recursos import carregar_imagem

OPCOES = ["Jogar", "Sair"]


class Menu:

    def __init__(self, janela, fundo):
        self.janela = janela
        self.fundo = fundo.copy()
        # Escurece o fundo com uma película preta semitransparente (texto fica legível)
        pelicula = pygame.Surface(fundo.get_size())
        pelicula.set_alpha(150)
        self.fundo.blit(pelicula, (0, 0))
        self.mago = carregar_imagem('personagens/mago.png', ESCALA * 2)
        self.fonte_titulo = pygame.font.Font(None, 84)
        self.fonte = pygame.font.Font(None, 40)
        self.fonte_pequena = pygame.font.Font(None, 30)

    def run(self):
        # Devolve True para jogar e False para sair
        opcao = 0
        relogio = pygame.time.Clock()
        while True:
            relogio.tick(FPS)
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key in (pygame.K_w, pygame.K_UP, pygame.K_s, pygame.K_DOWN):
                        opcao = 1 - opcao            # só 2 opções: alterna entre 0 e 1
                    if evento.key == pygame.K_RETURN:
                        return opcao == 0
            self.desenhar(opcao)
            pygame.display.flip()

    def escrever(self, fonte, texto, cor, y):
        imagem = fonte.render(texto, True, cor)
        self.janela.blit(imagem, imagem.get_rect(center=(LARGURA / 2, y)))

    def desenhar(self, opcao):
        self.janela.blit(self.fundo, (0, 0))
        self.escrever(self.fonte_titulo, NOME_JOGO, AMARELO, 90)
        self.janela.blit(self.mago, self.mago.get_rect(center=(LARGURA / 2, 185)))

        for i in range(len(OPCOES)):
            if i == opcao:
                self.escrever(self.fonte, "> " + OPCOES[i] + " <", AMARELO, 280 + i * 46)
            else:
                self.escrever(self.fonte, OPCOES[i], BRANCO, 280 + i * 46)

        self.escrever(self.fonte, "Comandos", AMARELO, 410)
        for i in range(len(CONTROLES)):
            self.escrever(self.fonte_pequena, CONTROLES[i], BRANCO, 450 + i * 32)
        self.escrever(self.fonte_pequena, "W/S - escolher   |   ENTER - confirmar", BRANCO, 610)
