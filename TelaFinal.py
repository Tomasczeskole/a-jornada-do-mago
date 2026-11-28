# TelaFinal.py - tela de vitória ou de derrota (muda só o texto e a cor)
import sys

import pygame

from jogo.Const import ALTURA, BRANCO, FPS, LARGURA, PRETO


class TelaFinal:

    def __init__(self, janela):
        self.janela = janela
        self.fonte_titulo = pygame.font.Font(None, 110)
        self.fonte = pygame.font.Font(None, 34)

    def run(self, titulo, cor, mensagem):
        relogio = pygame.time.Clock()
        while True:
            relogio.tick(FPS)
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                    return

            self.janela.fill(PRETO)
            self.escrever(self.fonte_titulo, titulo, cor, ALTURA / 2 - 50)
            self.escrever(self.fonte, mensagem, BRANCO, ALTURA / 2 + 20)
            self.escrever(self.fonte, "ENTER - voltar ao menu", BRANCO, ALTURA / 2 + 90)
            pygame.display.flip()

    def escrever(self, fonte, texto, cor, y):
        imagem = fonte.render(texto, True, cor)
        self.janela.blit(imagem, imagem.get_rect(center=(LARGURA / 2, y)))
