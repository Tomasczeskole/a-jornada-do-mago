# Boss.py - o chefe: persegue, para piscando (aviso) e dispara em cruz
from jogo.Const import (DANO_BOLA_SOMBRA, Direcao, TEMPO_PERSEGUIR, TEMPO_PREPARAR,
                        VELOCIDADE_BOLA_SOMBRA)
from jogo.Inimigo import Inimigo
from jogo.Projetil import Projetil


class Boss(Inimigo):

    def __init__(self, imagem, posicao, alvo, vida, velocidade, dano):
        Inimigo.__init__(self, imagem, posicao, alvo, vida, velocidade, dano)
        self.preparando = False          # False = perseguindo / True = preparando o ataque
        self.cronometro = TEMPO_PERSEGUIR

    def comportamento(self, dt):
        self.cronometro -= dt
        if not self.preparando:
            self.andar_ate(self.alvo.pos, dt)
            if self.cronometro <= 0:
                self.preparando = True               # para e começa a piscar
                self.cronometro = TEMPO_PREPARAR
        elif self.cronometro <= 0:
            self.disparar_em_cruz()
            self.preparando = False                  # volta a perseguir
            self.cronometro = TEMPO_PERSEGUIR

    def disparar_em_cruz(self):
        for direcao in Direcao:                      # cima, baixo, esquerda, direita
            bola = Projetil('ataques/bola_sombra.png', self.pos, direcao,
                            VELOCIDADE_BOLA_SOMBRA, DANO_BOLA_SOMBRA, False)
            self.projeteis_novos.append(bola)

    def desenhar(self, tela):
        # Pisca enquanto prepara o ataque: é o aviso para o jogador sair da frente
        if self.preparando and int(self.cronometro * 10) % 2 == 1:
            return
        Inimigo.desenhar(self, tela)
