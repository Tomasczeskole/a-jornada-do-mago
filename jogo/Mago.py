# Mago.py - o personagem do jogador
import pygame

from jogo.Const import (CUSTO_ATAQUE, DANO_MAGO, Direcao, MANA_MAX, REGENERACAO_MANA,
                        TEMPO_INVENCIVEL, VELOCIDADE_BOLA_FOGO, VELOCIDADE_MAGO, VIDA_MAGO)
from jogo.Entidade import Entidade
from jogo.Projetil import Projetil
from jogo.Recursos import carregar_imagem


class Mago(Entidade):

    def __init__(self, posicao):
        Entidade.__init__(self, carregar_imagem('personagens/mago.png'), posicao)
        self.imagem_direita = self.imagem
        self.imagem_esquerda = pygame.transform.flip(self.imagem, True, False)
        self.vida = VIDA_MAGO
        self.mana = MANA_MAX
        self.direcao = Direcao.DIREITA
        self.tempo_invencivel = 0

    def atualizar(self, dt):
        self.mover(dt)
        # Recupera mana aos poucos, até o máximo
        self.mana = min(MANA_MAX, self.mana + REGENERACAO_MANA * dt)
        if self.tempo_invencivel > 0:
            self.tempo_invencivel -= dt

    def mover(self, dt):
        teclas = pygame.key.get_pressed()
        movimento = pygame.Vector2(0, 0)
        if teclas[pygame.K_w]:
            movimento.y -= 1
        if teclas[pygame.K_s]:
            movimento.y += 1
        if teclas[pygame.K_a]:
            movimento.x -= 1
        if teclas[pygame.K_d]:
            movimento.x += 1
        if movimento.length() == 0:
            return

        # Segurando SHIFT, a direção não muda (dá para recuar atirando)
        if not (teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]):
            self.virar_para(movimento)

        # normalize(): na diagonal o Mago não anda mais rápido
        self.pos += movimento.normalize() * VELOCIDADE_MAGO * dt
        self.manter_na_arena()

    def virar_para(self, movimento):
        # Na diagonal, a direção horizontal tem prioridade
        if movimento.x > 0:
            self.direcao = Direcao.DIREITA
            self.imagem = self.imagem_direita
        elif movimento.x < 0:
            self.direcao = Direcao.ESQUERDA
            self.imagem = self.imagem_esquerda
        elif movimento.y < 0:
            self.direcao = Direcao.CIMA
        else:
            self.direcao = Direcao.BAIXO

    def atacar(self):
        # Sem mana suficiente, não ataca
        if self.mana < CUSTO_ATAQUE:
            return None
        self.mana -= CUSTO_ATAQUE
        saida = self.pos + pygame.Vector2(self.direcao.value) * 30   # um pouco à frente
        return Projetil('ataques/bola_fogo.png', saida, self.direcao,
                        VELOCIDADE_BOLA_FOGO, DANO_MAGO, True)

    def receber_dano(self, valor):
        # Logo depois de levar dano, fica invencível por um instante.
        # Sem isso, um inimigo encostado tiraria vida 60 vezes por segundo.
        if self.tempo_invencivel > 0:
            return
        self.vida -= valor
        self.tempo_invencivel = TEMPO_INVENCIVEL

    def esta_vivo(self):
        return self.vida > 0

    def desenhar(self, tela):
        # Pisca enquanto está invencível (some em um décimo de segundo, aparece no outro)
        if self.tempo_invencivel > 0 and int(self.tempo_invencivel * 10) % 2 == 1:
            return
        tela.blit(self.imagem, self.rect)
